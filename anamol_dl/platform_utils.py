"""Platform detection and OS-specific helpers.

Termux, Windows, Linux (Kali/Ubuntu/Arch/...), macOS aur WSL sab par
same code chalane ke liye yahan sab platform differences chhupaye gaye hain.
"""

import os
import platform
import shutil
import subprocess
import sys

SUB = {"1": "MP4", "2": "MP3", "3": "FILES"}


def is_termux():
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.isdir("/data/data/com.termux")


def is_windows():
    return os.name == "nt" or platform.system() == "Windows"


def is_macos():
    return platform.system() == "Darwin"


def is_linux():
    return platform.system() == "Linux" and not is_termux()


def os_label():
    if is_termux():
        return "Android (Termux)"
    if is_windows():
        return "Windows"
    if is_macos():
        return "macOS"
    if is_linux():
        return "Linux"
    return platform.system() or "Unknown"


def _xdg_download_dir():
    """XDG user-dirs.dirs se Downloads folder padho (Linux desktop)."""
    conf = os.path.expanduser("~/.config/user-dirs.dirs")
    try:
        with open(conf, encoding="utf-8") as f:
            for line in f:
                if line.startswith("XDG_DOWNLOAD_DIR="):
                    value = line.split("=", 1)[1].strip().strip('"')
                    value = value.replace("$HOME", os.path.expanduser("~"))
                    return os.path.expandvars(value)
    except OSError:
        pass
    return None


def download_home():
    """Har OS ka natural Downloads folder."""
    custom = os.environ.get("DOWNLOAD_DIR")
    if custom:
        return os.path.abspath(os.path.expanduser(custom))

    if is_termux():
        shared = os.path.expanduser("~/storage/downloads")
        return shared if os.path.isdir(shared) else os.path.expanduser("~/Downloads")

    if is_windows():
        return os.path.join(os.path.expanduser("~"), "Downloads")

    xdg = _xdg_download_dir()
    if xdg and os.path.isdir(xdg):
        return xdg
    return os.path.expanduser("~/Downloads")


def base_dir(custom=None):
    """<Downloads>/install/{MP4,MP3,FILES} bana kar return karo."""
    down = os.path.abspath(os.path.expanduser(custom)) if custom else download_home()
    base = os.path.join(down, "install")
    for name in SUB.values():
        os.makedirs(os.path.join(base, name), exist_ok=True)
    return base


def display_folder(path):
    """Summary mein dikhane ke liye chhota sa readable path."""
    home = os.path.expanduser("~")
    if path.startswith(home + os.sep) or path.startswith(home + "/"):
        return "~" + path[len(home):]
    return path


def ensure_termux_storage():
    """Termux mein storage permission maange (sirf tab jab zaroorat ho)."""
    if not is_termux():
        return True
    if os.path.isdir(os.path.expanduser("~/storage/downloads")):
        return True
    try:
        subprocess.run(["termux-setup-storage"], check=False, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        pass
    return os.path.isdir(os.path.expanduser("~/storage/downloads"))


def has_command(name):
    return shutil.which(name) is not None


def has_ffmpeg():
    return has_command("ffmpeg")


def has_node():
    return has_command("node")


def wake_lock():
    if is_termux() and has_command("termux-wake-lock"):
        subprocess.run(["termux-wake-lock"], capture_output=True, check=False)


def wake_unlock():
    if is_termux() and has_command("termux-wake-unlock"):
        subprocess.run(["termux-wake-unlock"], capture_output=True, check=False)


def media_scan(path):
    """Gallery / Music app ko turant file dikhane ke liye (sirf Termux)."""
    if is_termux() and has_command("termux-media-scan"):
        try:
            subprocess.run(["termux-media-scan", path], capture_output=True, timeout=20, check=False)
        except (OSError, subprocess.TimeoutExpired):
            pass


def open_folder(path):
    """Download folder file manager mein kholo (optional --open flag)."""
    try:
        if is_termux() and has_command("termux-open"):
            subprocess.run(["termux-open", "--view", path], check=False)
        elif is_windows():
            os.startfile(path)  # noqa: S606 (Windows shell-open is intentional)
        elif is_macos() and has_command("open"):
            subprocess.run(["open", path], check=False)
        elif has_command("xdg-open"):
            subprocess.run(["xdg-open", path], check=False)
    except OSError:
        return False
    return True


def install_hint(command):
    """Agar missing tool ho to OS ke hisaab se install hint."""
    if command == "ffmpeg":
        return {
            "Android (Termux)": "pkg install ffmpeg",
            "Windows": "winget install Gyan.FFmpeg  (ya: choco install ffmpeg)",
            "macOS": "brew install ffmpeg",
        }.get(os_label(), "sudo apt install ffmpeg   # ya apne distro ka package manager")
    return "python -m pip install -U 'yt-dlp[default]'"
