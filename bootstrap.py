#!/usr/bin/env python3
"""Universal installer — kisi bhi OS par bas `python3 bootstrap.py` chalaayein.

Termux / Android, Windows (cmd / PowerShell), Linux (Kali, Ubuntu, Fedora, Arch, Alpine),
macOS aur WSL sab par yahi file kaam karti hai. Koi extra dependency nahi chahiye.
"""

import argparse
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))


def say(msg):
    print(msg, flush=True)


def run(cmd, check=False):
    say(f"\n$ {' '.join(cmd)}")
    try:
        return subprocess.call(cmd)
    except OSError as e:
        say(f"  ! {e}")
        return 127 if check else 1


def pip_prefix():
    """pip install --user tab aa raha hai ya nahi."""
    if "com.termux" in os.environ.get("PREFIX", ""):
        return []          # Termux mein --user ki zaroorat nahi
    if sys.prefix != sys.base_prefix:
        return []          # virtualenv / venv
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        return []          # root
    return ["--user"]


def scripts_dir():
    """pip ke scripts/bin folder ka andaza (PATH add karne ke liye)."""
    if "com.termux" in os.environ.get("PREFIX", ""):
        return os.path.join(os.environ["PREFIX"], "bin")
    if os.name == "nt":
        ver = f"Python{sys.version_info.major}{sys.version_info.minor}"
        return os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "Python", ver, "Scripts")
    return os.path.join(os.path.expanduser("~"), ".local", "bin")


def add_to_path(folder):
    """Agar pip ka bin folder PATH mein nahi hai to user PATH mein add karo."""
    if not folder or folder in os.environ.get("PATH", "").split(os.pathsep):
        return False
    if os.name == "nt":
        ps = (
            "$p=[Environment]::GetEnvironmentVariable('Path','User');"
            f"if($p -notlike '*{folder}*'){{"
            f"[Environment]::SetEnvironmentVariable('Path',($p + ';{folder}').Trim(';'),'User')}}"
        )
        code = run(["powershell", "-NoProfile", "-Command", ps])
        if code == 0:
            say(f"  ✅ PATH mein add kiya: {folder} (naya terminal kholein)")
            return True
        say(f"  ⚠️ PATH manually add karein: {folder}")
        return False

    # Unix: ~/.profile (login shells) mein ek line
    rc = os.path.join(os.path.expanduser("~"), ".profile")
    line = 'export PATH="$HOME/.local/bin:$PATH"'
    try:
        existing = open(rc, encoding="utf-8").read() if os.path.isfile(rc) else ""
        if line not in existing:
            with open(rc, "a", encoding="utf-8") as f:
                f.write("\n# anamol-downloader\n" + line + "\n")
            say(f"  ✅ {rc} mein PATH add kiya (naya terminal ya `source ~/.profile`)")
            return True
    except OSError as e:
        say(f"  ⚠️ PATH update nahi ho saka: {e}")
    return False


def check_pip():
    if run([sys.executable, "-m", "pip", "--version"], check=True) == 0:
        return True
    say("\n⚠️ pip nahi mila. `python -m ensurepip --upgrade` try kar rahe hain...")
    if run([sys.executable, "-m", "ensurepip", "--upgrade"]) == 0:
        return run([sys.executable, "-m", "pip", "--version"], check=True) == 0
    say("❌ pip install nahi ho saka. Apne OS ka python-pip package install karein.")
    return False


def install():
    say("=" * 64)
    say("💎 ANAMOL DOWNLOADER — Universal Installer v2.0.0")
    say("=" * 64)
    say(f"OS     : {sys.platform} ({sys.version.split()[0]})")
    say(f"Source : {ROOT}")
    if "com.termux" in os.environ.get("PREFIX", ""):
        say("Mode   : Termux (Android)")
        shared = os.path.expanduser("~/storage/downloads")
        if not os.path.isdir(shared):
            run(["termux-setup-storage"])

    if sys.version_info < (3, 9):
        say("❌ Python 3.9+ chahiye. Upgrade karein: https://www.python.org/downloads/")
        return 1
    if not check_pip():
        return 1

    cmd = [sys.executable, "-m", "pip", "install", "--upgrade", *pip_prefix(), ROOT]
    code = run(cmd, check=True)
    if code != 0:
        say("\n❌ Install fail ho gaya. Upar diya gaya error check karein.")
        return code

    folder = scripts_dir()
    os.makedirs(folder, exist_ok=True)
    if shutil.which("download") is None:
        add_to_path(folder)
        if folder not in os.environ.get("PATH", "").split(os.pathsep):
            os.environ["PATH"] = folder + os.pathsep + os.environ.get("PATH", "")

    exe = shutil.which("download") or os.path.join(folder, "download.exe" if os.name == "nt" else "download")
    say("\n" + "=" * 64)
    say("✅ INSTALL COMPLETE!")
    say(f"Command : {exe}")
    say(" Chalaiye : download")
    say("   Help   : download --help")
    say("   Update : download update")
    say("   Path   : download --path")
    say("=" * 64)
    if subprocess.call([sys.executable, "-m", "anamol_dl", "--version"]) == 0:
        say("\n🎉 Sab ready hai! Ab koi bhi link paste karein: download")
    return 0


def uninstall():
    code = run([sys.executable, "-m", "pip", "uninstall", "-y", "anamol-downloader"])
    say("✅ Uninstall ho gaya." if code == 0 else "❌ Uninstall fail ho gaya.")
    return code


def main():
    p = argparse.ArgumentParser(description="ANAMOL DOWNLOADER universal installer")
    p.add_argument("--uninstall", action="store_true", help="package hataayein")
    p.add_argument("--no-path", action="store_true", help="PATH modify na karein")
    a = p.parse_args()
    if a.uninstall:
        return uninstall()
    if a.no_path:
        global add_to_path
        add_to_path = lambda folder: False
    return install()


if __name__ == "__main__":
    sys.exit(main())
