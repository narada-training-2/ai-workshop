"""Stop hook: Claude may finish only when all tests pass and none were removed.

Claude Code runs this script when Claude wants to stop.
  Exit code 0: Claude may stop.
  Exit code 2: Claude must continue and receives the text on stderr.

The limit matters. Claude Code's own cap restarts after every tool call, so
without a limit here a test that can never pass could keep Claude working.

Why removed tests matter: if a test file is overwritten, the remaining tests can
still pass. The gate compares the test names with the last commit, so commit your
work before you start. Renaming a test also counts as removing it.

To adapt it: change TEST_ARGS and keep the run well under TIMEOUT_SECONDS.
Adjust TEST_FOLDER and TEST_NAME too. They are for Python tests.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

TEST_ARGS = [sys.executable, "-m", "pytest", "-q"]
TIMEOUT_SECONDS = 60
MAX_BLOCKS = 3
TEST_FOLDER = "tests"
TEST_NAME = "def test_[A-Za-z0-9_]+"

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
STATE = ROOT / ".claude" / ".stop_gate.json"


def blocks_so_far(event):
    """Blocks in this turn. A new turn or a new session starts at zero."""
    if not event.get("stop_hook_active"):
        return 0
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
        return int(state["blocks"]) if state["session"] == event.get("session_id") else 0
    except (OSError, ValueError, KeyError, TypeError):
        return 0


def run_tests():
    try:
        done = subprocess.run(
            TEST_ARGS, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        return False, f"The tests did not finish within {TIMEOUT_SECONDS} seconds."
    except OSError as error:
        return False, f"The tests could not be started: {error}"
    return done.returncode == 0, (done.stdout + done.stderr)[-2000:]


def test_names(*options, commit=()):
    """Names of the tests Git finds, or None if Git cannot search here."""
    command = ["git", "grep", "-hoE", *options, "-e", TEST_NAME, *commit, "--", TEST_FOLDER]
    try:
        done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    except OSError:
        return None
    # 0 means found and 1 means nothing found. Anything else is an error.
    return {line.split()[-1] for line in done.stdout.splitlines()} if done.returncode in (0, 1) else None


def removed_tests():
    """Tests in the last commit that are no longer in the test folder."""
    before, now = test_names(commit=["HEAD"]), test_names("--untracked")
    return [] if before is None or now is None else sorted(before - now)


def main():
    event = json.load(sys.stdin)
    blocks = blocks_so_far(event)
    passed, output = run_tests()
    removed = removed_tests()

    if passed and not removed:
        STATE.unlink(missing_ok=True)
        return 0
    if blocks >= MAX_BLOCKS:
        STATE.unlink(missing_ok=True)
        message = f"Test gate: not solved after {MAX_BLOCKS} retries. A person must decide."
        print(json.dumps({"systemMessage": message}))
        return 0

    state = {"session": event.get("session_id"), "blocks": blocks + 1}
    STATE.write_text(json.dumps(state), encoding="utf-8")
    print(f"Test gate {blocks + 1}/{MAX_BLOCKS}:", file=sys.stderr)
    if removed:
        print(f"Tests were removed: {', '.join(removed)}. Restore them.", file=sys.stderr)
    if not passed:
        print(f"The tests fail. Fix the cause and never weaken or delete a test.\n{output}",
              file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
