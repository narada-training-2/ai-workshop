"""Check that a laptop is ready for the workshop. Run it from the repository folder.

Usage: python scripts/check_setup.py   (with the virtual environment active)

It creates a practice .env file with fake values if there is none. The output
contains no names, email addresses or folder paths, so it is safe to share.
"""
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MINIMUM = (3, 12)
WORKSHOP = (3, 14)
SETUP_GUIDE = "see docs/python-setup.md"
BRANCHES = ["ex1-start", "ex2-start", "ex3-start", "ex4-start", "capstone-start"]
results = []


def run(*command, timeout=60):
    """Return (exit code, output). Finds .cmd launchers on Windows too."""
    program = shutil.which(command[0])
    if not program:
        return None, ""
    try:
        done = subprocess.run(
            [program, *command[1:]], cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None, ""
    return done.returncode, done.stdout + done.stderr


def add(status, name, detail=""):
    results.append(status)
    print(f"{status:<7} {name}" + (f": {detail}" if detail else ""))


def check(ok, name, good="", fix=""):
    add("PASS" if ok else "FAIL", name, good if ok else fix)
    return ok


def check_python():
    """Return True when Python is good enough to run the tests."""
    version = platform.python_version()
    if sys.version_info < MINIMUM:
        add("FAIL", "Python version", f"{version} is too old, {SETUP_GUIDE}")
        return False
    same = sys.version_info[:2] == WORKSHOP
    add("PASS" if same else "NOTE", "Python version",
        version if same else f"{version} is supported, but the workshop uses 3.14")

    if not check(sys.prefix != sys.base_prefix, "Virtual environment", "active",
                 f"not active, {SETUP_GUIDE}"):
        return False
    _, found = run("python", "-c", "import sys; print(sys.prefix)")
    same_python = os.path.normcase(found.strip()) == os.path.normcase(sys.prefix)
    check(same_python, "'python' uses the virtual environment (needed by the rules and the hook)", "",
          f"it starts another Python, {SETUP_GUIDE}")
    return check_packages()


def check_packages():
    from importlib import metadata

    lines = (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    wrong = []
    for name, wanted in (line.split("==") for line in lines if "==" in line):
        try:
            installed = metadata.version(name)
        except metadata.PackageNotFoundError:
            installed = "missing"
        if installed != wanted:
            wrong.append(f"{name} {installed}, needs {wanted}")
    return check(not wrong, "Python packages", "all versions match",
                 "; ".join(wrong) + ". Run: python -m pip install -r requirements.txt")


def check_git():
    code, output = run("git", "--version")
    if not check(code == 0, "Git", output.strip(), "install Git (on Windows: Git for Windows)"):
        return
    name_set = run("git", "config", "user.name")[1].strip()
    mail_set = run("git", "config", "user.email")[1].strip()
    check(bool(name_set and mail_set), "Git name and email are set", "",
          "run: git config --global user.name and git config --global user.email")
    missing = [b for b in BRANCHES if run("git", "rev-parse", "--verify", "-q", f"origin/{b}")[0] != 0]
    check(not missing, "Starting branches", "all found", "missing " + ", ".join(missing))
    if platform.system() == "Windows":
        parents = Path(shutil.which("git")).resolve().parents
        found = any((folder / "bin" / "bash.exe").exists() for folder in parents)
        add("PASS" if found else "MANUAL", "Git Bash",
            "" if found else "not found next to Git, check that Git for Windows is installed")


def main():
    python_ready = check_python()
    check_git()

    code, output = run("claude", "--version")
    check(code == 0, "Claude Code", output.strip(), "install Claude Code and reopen the terminal")

    env_file, example = ROOT / ".env", ROOT / ".env.example"
    if not env_file.exists() and example.exists():
        shutil.copy(example, env_file)
        add("PASS", "Practice .env file", "created with fake values")
    else:
        check(env_file.exists(), "Practice .env file", "found", ".env.example is missing")

    if python_ready:
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "tests/unit", "tests/integration/test_api.py"],
            cwd=ROOT, capture_output=True, text=True, timeout=120)
        check(done.returncode == 0, "Unit and API tests", "passed",
              "failed. Run: python -m pytest tests/unit tests/integration/test_api.py")
    else:
        add("FAIL", "Unit and API tests", "not started, fix the Python points first")

    code, output = run("claude", "mcp", "get", "atlassian")
    check(code == 0, "Atlassian server added to Claude Code", "", "see step 5 in docs/prework.md")
    add("MANUAL", "Claude Code sign-in and folder trust",
        "start 'claude' here, confirm the folder is trusted and send one message")
    add("MANUAL", "Atlassian sign-in", "run /mcp in Claude Code, 'atlassian' must be connected")

    failed = results.count("FAIL")
    print(f"\n{failed} failed, {results.count('MANUAL')} to confirm by hand")
    print("One other test in this repository fails on purpose. You will work on it.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
