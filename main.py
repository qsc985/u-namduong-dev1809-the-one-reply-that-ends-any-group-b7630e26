#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

A make.fun program/v1 entry: pure Python standard library, no network.
Writes a single group-chat message (25 words or fewer, 1-280 characters)
to /output/entry.txt -- a deadpan mock-official ruling that ends a heated
group chat cold by making the next reply cost something.
"""

import os
import sys

# The reply, in three deadpan beats: escalate the argument to
# "management", reveal that management is the sender, then dismiss the
# case with a penalty attached to replying again. The chat ends cold
# because restarting it now costs snacks for the whole group -- and
# nobody wants to pay to lose an argument twice.
REPLY = (
    "This has been escalated to management. Management is me. "
    "Case dismissed; the next person to reply buys snacks for everyone."
)


def output_path() -> str:
    """Return where entry.txt should be written.

    Defaults to /output/entry.txt as the program/v1 spec requires.
    MAKEFUN_OUTPUT_DIR overrides the directory for local testing.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(REPLY + "\n")
    except OSError:
        # Fallback: if the output directory is not writable (e.g. running
        # locally outside the sandbox), write next to this script instead
        # of crashing, and still print the reply.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        try:
            with open(fallback, "w", encoding="utf-8") as fh:
                fh.write(REPLY + "\n")
        except OSError:
            pass
    print(REPLY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
