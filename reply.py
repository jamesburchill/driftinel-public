"""Review one message locally. Never sends a reply."""

import json
from pathlib import Path
import sys

from intelligence import mode
from semantic import reply_review


def main():
    if len(sys.argv) != 2 or mode() == "off":
        raise SystemExit("Select an AI provider and supply one JSON file.")
    path = Path(sys.argv[1])
    if path.stat().st_size > 100000:
        raise SystemExit("Split large messages.")
    try:
        print(
            json.dumps(
                reply_review(json.loads(path.read_text(encoding="utf-8"))),
                indent=2,
                ensure_ascii=False,
            )
        )
    except (KeyError, TypeError, ValueError, AttributeError):
        raise SystemExit(
            "Check message JSON, reply evidence and provider configuration."
        ) from None


if __name__ == "__main__":
    main()
