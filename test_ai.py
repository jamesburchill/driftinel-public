"""Synthetic, offline checks for the local and hosted inference contracts."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import workspace as w
import intelligence as ai
import product as p


class Provider(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, {}, clear=True))
        self.post = self.enterContext(patch("httpx.post"))
        self.schema = ai.obj(value=ai.TEXT)

    def test_local_default_no_credentials(self):
        os.environ["AI_API_KEY"] = "fake"
        self.post.return_value.json.return_value = {
            "message": {"content": '{"value":"ok"}'}
        }
        self.assertEqual(
            ai.suggest("prompt", "document", schema=self.schema), {"value": "ok"}
        )
        self.assertEqual(self.post.call_args.args[0], "http://127.0.0.1:11434/api/chat")
        self.assertFalse(self.post.call_args.kwargs["headers"])

    def test_no_silent_fallback(self):
        self.post.return_value.json.return_value = {
            "message": {"content": '{"value":3}'}
        }
        with self.assertRaises(ValueError):
            ai.suggest("test", "document", schema=self.schema)
        self.post.assert_called_once()

    def test_two_cloud_choices(self):
        os.environ.update(
            AI_PROVIDER="cloud",
            AI_API_KEY="fake",
            AI_MODEL="vision",
            AI_CHAT_URL="https://test.invalid/v1/chat/completions",
        )
        with self.assertRaises(ValueError):
            ai.suggest("test", "text", schema=self.schema)
        os.environ.update(AI_ALLOW_UPLOAD="yes", AI_CHAT_URL="http://test.invalid/")
        with self.assertRaises(ValueError):
            ai.suggest("test", "text", schema=self.schema)
        self.post.assert_not_called()
        for model in ("model-one", "model-two"):
            url = f"https://{model}.invalid/v1/chat/completions"
            os.environ.update(AI_CHAT_URL=url, AI_MODEL=model)
            self.post.return_value.json.return_value = {
                "choices": [
                    {"finish_reason": "stop", "message": {"content": '{"value":"yes"}'}}
                ]
            }
            self.assertEqual(
                ai.suggest("prompt", "text", [b"png"], schema=self.schema)["value"],
                "yes",
            )
            self.assertEqual(self.post.call_args.args[0], url)
            args = self.post.call_args.kwargs
            self.assertEqual(args["json"]["model"], model)
            self.assertFalse(args["follow_redirects"])
            self.assertIn("image_url", args["json"]["messages"][1]["content"][1])
            self.assertEqual(
                args["json"]["response_format"]["json_schema"]["schema"], self.schema
            )

    def test_cloud_refusal_never_leaks_or_falls_back(self):
        os.environ.update(
            AI_PROVIDER="cloud",
            AI_ALLOW_UPLOAD="yes",
            AI_CHAT_URL="https://provider.invalid/chat",
            AI_MODEL="example",
            AI_API_KEY="synthetic-key",
        )
        self.post.return_value.json.return_value = {
            "choices": [{"finish_reason": "length"}]
        }
        with self.assertRaises(ValueError) as error:
            ai.suggest("test", "private-message", schema=self.schema)
        self.assertNotIn("synthetic-key", str(error.exception))
        self.assertNotIn("private-message", str(error.exception))
        self.post.assert_called_once()

    def test_local_rejects_cloud_weights(self):
        os.environ["OLLAMA_MODEL"] = "example:cloud"
        with self.assertRaises(ValueError):
            ai.suggest("test", "text", schema=self.schema)
        self.post.assert_not_called()


class Logic(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.dict(os.environ, {}, clear=True))
        tmp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(w, "HOME", Path(tmp)))
        w.init()
        w.load()
        self.c = self.enterContext(w.db())
        self.enterContext(
            patch("httpx.post", side_effect=AssertionError("Unexpected network call"))
        )

    def add(self, text, **updates):
        result = dict(
            prior_id="",
            description="Prepare cost estimate",
            responsible="Kim",
            state="open",
            meeting="none",
            due="",
            quote=text,
            uncertainty="",
            notify=False,
            delivery_file="",
            inline_delivery="",
            prerequisite="",
        )
        result.update(updates)
        with patch("semantic.suggest", return_value=dict(claims=[result])):
            p.add(self.c, text.encode(), "message.txt")
        return self.c.execute("select * from items").fetchone()

    def test_semantic_chain(self):
        r = self.add("Leave the estimate with me.")
        r = self.add(
            "Count on Friday instead.",
            prior_id=r["id"],
            state="updated",
            due="2031-02-07",
        )
        self.assertEqual(r["due"], "2031-02-07")
        r = self.add(
            "I sent it.",
            prior_id=r["id"],
            state="fulfilled",
            inline_delivery="I sent it.",
        )
        self.assertEqual(r["state"], "Completion claimed")
        r = self.add(
            "Here is the estimate. The price is $850.",
            prior_id=r["id"],
            state="fulfilled",
            inline_delivery="The price is $850.",
        )
        self.assertEqual(r["state"], "Fulfilled")
        self.assertEqual(len(json.loads(r["extra"])["history"]), 3)
        self.assertEqual(self.c.execute("select count(*) from items").fetchone()[0], 1)

    def test_preserve_decision(self):
        r = self.add("I can cover this.")
        p.action(self.c, "resolve", r)
        r = self.add("Count on it.", prior_id=r["id"])
        self.assertEqual(r["state"], "Resolved")

    def test_evidence(self):
        with self.assertRaises(ValueError):
            self.add("Nothing here.", quote="Pay tomorrow.")
        with self.assertRaises(ValueError):
            self.add("Specific update", prior_id="nonexistent")
        r = self.add("Maybe on Monday?", meeting="tentative")
        self.assertEqual(r["state"], "Proposed")

    def test_reply_evidence(self):
        import semantic

        with patch.object(
            semantic,
            "suggest",
            return_value=dict(
                outcome="handled", answer_id="missing", answer_quote="approved"
            ),
        ):
            with self.assertRaises(ValueError):
                semantic.reply_review(dict(text="Can you approve?"))

    def test_cancellation_without_a_new_promise(self):
        r = self.add("Leave the estimate with me.")
        with patch(
            "semantic.suggest",
            side_effect=[
                {"claims": []},
                {"prior_id": r["id"], "quote": "Cancel that estimate."},
            ],
        ):
            p.add(self.c, b"Cancel that estimate.", "note.txt")
        self.assertEqual(w.record(self.c, r["id"])["state"], "Cancelled")

    def test_claim_cannot_prove_itself(self):
        r = self.add("The report is mine.")
        r = self.add(
            "I already sent it.",
            prior_id=r["id"],
            state="fulfilled",
            inline_delivery="I already sent it.",
        )
        self.assertEqual(r["state"], "Completion claimed")

    def test_bare_evidence_can_title_the_record(self):
        r = self.add("Leave the estimate with me.", description="")
        self.assertEqual(r["title"], "Leave the estimate with me.")
