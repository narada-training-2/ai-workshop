# Python Set-up

The workshop uses **Python 3.14**. Python 3.12, 3.13 and 3.15 are supported too.

You do not need to remove or replace any Python version. The lab runs in its own **virtual environment**, a separate folder called `.venv`, so your other projects are not affected.

## 1. Which Python Do You Have?

| System | Command |
| --- | --- |
| Windows | `py -0` |
| macOS or Linux | `python3 --version` and `python3.14 --version` |

| Your result | What to do |
| --- | --- |
| **3.14** | Go to step 3 |
| **3.12, 3.13 or 3.15, but not 3.14** | Use it: go to step 3 and replace `3.14` with your version. Or install 3.14 next to it (step 2) |
| **3.11 or older** | Keep it for your other projects and install 3.14 next to it (step 2) |
| **No Python, "command not found", or the Microsoft Store opens** | Install 3.14 (step 2) |
| **You use Conda** | Run `conda deactivate` until no environment is active, then follow this guide. Do not mix Conda with `.venv` |
| **You may not install software** | Ask IT for "Python 3.14, 64-bit, with permission to create virtual environments and install packages from PyPI or your company's package server" |

## 2. Install Python 3.14

If your company has its own way to install software, use that. Otherwise choose **one** option.

### Option A: from Python.org

**Windows**

1. Install the **Python install manager** from the Microsoft Store or python.org/downloads.
2. Open a new terminal and run `py install 3.14`.
3. Check it with `py -V:3.14 --version`.

If you see "can't open file" or a message about the legacy `py.exe`, the older Python Launcher is also installed. Use `pymanager install 3.14` instead. You can keep the launcher, and `py -V:3.14` should still start Python 3.14.

**macOS:** download the latest **3.14** installer from python.org/downloads. The main download button may offer a newer version. Check it with `python3.14 --version`.

**Linux:** use your distribution's Python 3.14 package, including its `venv` package if that is separate. If there is none, use option B.

### Option B: uv (all systems)

`uv` is a free tool that can download Python for this project only. Installation instructions are at docs.astral.sh/uv. Then use the uv command in step 3, which downloads Python 3.14 if you do not have it.

## 3. Create the Virtual Environment

Run **one** of these commands in the lab folder:

| Your Python | Command |
| --- | --- |
| Windows | `py -V:3.14 -m venv .venv` |
| macOS or Linux | `python3.14 -m venv .venv` |
| uv, any system | `uv venv --python 3.14 --seed` |

`--seed` adds `pip`, which the next step needs.

## 4. Activate It

Do this in **every new terminal, before you start `claude`**:

| Terminal | Command |
| --- | --- |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Git Bash on Windows | `source .venv/Scripts/activate` |
| macOS or Linux | `source .venv/bin/activate` |

If PowerShell blocks the script, use the Command Prompt or Git Bash. Change the PowerShell policy only if your company allows it.

From now on, the command is always `python`, on every system.

## 5. Install the Packages and Check

```
python --version
python -m pip install -r requirements.txt
python scripts/check_setup.py
```

`NOTE` next to the Python version is fine. Fix every `FAIL`.

## Problems and Solutions

| Problem | Solution |
| --- | --- |
| `python --version` shows the wrong version | The virtual environment is not active (step 4), or it was made with another version (next row) |
| `.venv` uses the wrong Python version | An environment cannot switch versions. Run `deactivate`, delete the `.venv` folder and repeat steps 3 to 5 |
| `No module named pytest` or `fastapi` | Activate the environment (step 4), then install the packages (step 5) |
| Every Claude Code stop is blocked with `No module named pytest` | Claude Code was started without the environment. Leave it with `/exit`, activate the environment and start `claude` again |
| The install tries to build `pydantic-core` or asks for Rust | No ready-made package was found. Use 64-bit Python 3.14 and update pip: `python -m pip install --upgrade pip` |
| The install cannot connect, or shows a certificate error | Ask IT for your company's package server settings. Do not switch off certificate checks |
| Python works in one terminal but not in another | Close all terminals, including the one in your IDE, and open a new one |
| Nothing works after 10 minutes | Tell the trainer. Your pair can continue on your partner's laptop |

## Optional: Start the API

The activities test the API without starting a server. To look at it in a browser:

```
python -m uvicorn repayment.api:app --app-dir src --reload
```

Open http://127.0.0.1:8000/reports/overdue?as_of=2026-11-30. An overview of all endpoints is at http://127.0.0.1:8000/docs, which needs internet access. Press Ctrl+C to stop the server. If port 8000 is in use, add `--port 8001` and change the port in the address.
