#!/usr/bin/env python3
"""Added by rqstudio.

Print a clear task brief you can paste into OpenHands, and check
whether Docker and Python are available on this machine.

Usage:
    python tools/openhands_task_brief.py "Fix the login bug" \
        --goal "Users can log in again" \
        --check "pytest tests/test_login.py"

Only the Python standard library is used. Nothing is sent anywhere.
"""

import argparse
import shutil
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an OpenHands task brief.")
    parser.add_argument("task", help="Short title of the programming task")
    parser.add_argument("--goal", default="", help="What success looks like")
    parser.add_argument("--files", default="", help="Files or folders involved")
    parser.add_argument("--check", default="", help="Command that verifies the result")
    args = parser.parse_args()

    print("Environment check:")
    for name in ("docker", "python3", "git"):
        found = shutil.which(name)
        print(f"  {name:8s} {'found: ' + found if found else 'not found'}")

    print("\n--- Paste this brief into OpenHands ---")
    print(f"Task: {args.task}")
    if args.goal:
        print(f"Goal: {args.goal}")
    if args.files:
        print(f"Files involved: {args.files}")
    print("Constraints: keep the change small, do not touch unrelated files, "
          "and explain each edit before applying it.")
    if args.check:
        print(f"Verify by running: {args.check}")
    else:
        print("Verify by running the project's existing tests.")
    print("When done, summarize the diff so I can review it before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
