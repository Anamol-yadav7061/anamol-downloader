# 💎 ANAMOL DOWNLOADER

> **One `download` command — on every operating system.**
>
> The original `install.sh` was built only for Termux (`$PREFIX`, `pkg`, `termux-*`).
> It has now been rebuilt as a **fully cross-platform** tool: **Android (Termux), Windows,
> Linux (Kali / Ubuntu / Fedora / Arch / Alpine), macOS, and WSL** — the same command
> works everywhere.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Platforms](https://img.shields.io/badge/platform-Android%20%7C%20Windows%20%7C%20Linux%20%7C%20macOS-purple)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🌍 **Cross-platform** | Termux, Windows, Linux (Kali/Ubuntu/Fedora/Arch/Alpine), macOS, WSL — one Python codebase |
| 🎥 **MP4** | best / 1080p / 720p / 480p / 360p, H.264 + M4A, MP4 remux |
| 🎵 **MP3** | 320k / 192k / 128k audio extraction |
| 📁 **FILE** | Download the original format untouched |
| 📊 **Live UI** | Rose-gold → amethyst gradient ASCII banner, progress bar, speed, ETA, live info panel |
| 🔁 **Auto-resume** | Pauses when the network drops, resumes automatically when it returns; retries + fragment retries |
| 🗂️ **History** | Last 15 downloads (`download history`) |
| 📱 **Termux extras** | Wake lock, storage permission setup, gallery/media scan (Termux only) |
| 🪟 **Windows ready** | ANSI colors + UTF-8 console, `install.bat` / `install.ps1`, user PATH setup |
| 🛡️ **Safe fallbacks** | `NO_COLOR`, ASCII-only console, still works if `ffmpeg` is missing |

---

## 📋 Supported Operating Systems

| OS | Install command | Notes |
|---|---|---|
| **Android (Termux)** | `bash install.sh` | `pkg install python ffmpeg nodejs`, `termux-setup-storage` handled automatically |
| **Kali / Ubuntu / Debian** | `bash install.sh` | `apt-get install python3 python3-pip ffmpeg` |
| **Fedora / RHEL** | `bash install.sh` | `dnf` |
| **Arch / Manjaro** | `bash install.sh` | `pacman` |
| **Alpine** | `bash install.sh` | `apk` |
| **macOS** | `bash install.sh` | Homebrew (if available) |
| **WSL** | `bash install.sh` | Uses the Linux path |
| **Windows 10/11** | `install.bat` or `install.ps1` | Python + pip, adds `download` to user PATH |
| **Any OS (Python 3.9+)** | `python3 bootstrap.py` | Pure-Python installer, no shell script needed |

> You can also run `install.sh` directly from the URL:
> ```bash
> curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
> ```

---

## 🚀 Installation

### 1️⃣ Termux (Android)
```bash
pkg update -y && pkg install -y curl
curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
```
Or clone the repository:
```bash
git clone https://github.com/Anamol-yadav7061/anamol-downloader.git
cd anamol-downloader
bash install.sh
```
When storage permission is requested the first time, tap **Allow** (`termux-setup-storage`).

### 2️⃣ Kali Linux / Ubuntu / Debian / Other Linux
```bash
sudo apt update && sudo apt install -y git curl
curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
```
`ffmpeg` is required for MP3 conversion and MP4 remuxing — the installer installs it for you.

### 3️⃣ Windows (CMD / PowerShell)
PowerShell (recommended):
```powershell
irm https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.ps1 | iex
```
Or download the repository and run:
```bat
install.bat
```
If Python is not installed, run `winget install -e --id Python.Python.3.12`, or download it from
[python.org](https://www.python.org/downloads/) and make sure to tick **"Add Python to PATH"**.
Open a new terminal to use the `download` command.

### 4️⃣ macOS
```bash
curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
```

### 5️⃣ Universal (any OS, Python only)
```bash
python3 bootstrap.py
```
It runs `pip install`, creates the `download` command, and adds the bin directory to your PATH if needed.

### 6️⃣ Manual / Developer install
```bash
python3 -m pip install --upgrade .
# or editable:
python3 -m pip install -e .
```

---

## 🎯 Usage

```bash
download                    # interactive menu (paste a link)
download https://...        # download directly from a link
download history            # show recent downloads
download update             # update the yt-dlp engine
download --path             # print the downloads folder path
download --about            # show OS / Python / ffmpeg / engine status
download --help             # show help
```

In the menu, choose:
```
[1] MP4   → best / 1080p / 720p / 480p / 360p
[2] MP3   → 320k / 192k / 128k
[3] FILE  → original file
```

Additional options:
| Option | Description |
|---|---|
| `--dir FOLDER` | Download into a custom folder |
| `--open` | Open the download folder after completion |
| `--no-color` | Plain text mode |
| `--no-anim` | Disable progress animation |
| `--version` | Print version |

### Environment variables
| Variable | Purpose |
|---|---|
| `DOWNLOAD_DIR` | Override the root downloads folder |
| `NO_COLOR=1` | Disable colors |
| `NO_ANIM=1` | Disable animation |
| `NO_BANNER=1` | Disable the ASCII banner |
| `FORCE_COLOR=1` | Enable colors even on non-TTY output |
| `ANAMOL_BASE_URL` | Custom mirror for the one-line installer |

### Where are files saved?
```
Android Termux : ~/storage/downloads/install/{MP4,MP3,FILES}
Windows        : C:\Users\<You>\Downloads\install\{MP4,MP3,FILES}
Linux / Kali   : ~/Downloads/install/{MP4,MP3,FILES}   (respects XDG_DOWNLOAD_DIR)
macOS          : ~/Downloads/install/{MP4,MP3,FILES}
```
A `history.txt` log is kept in the same `install/` folder.

---

## 🧩 Project Structure

```
anamol-downloader/
├── bootstrap.py              # Universal Python installer (all OS)
├── install.sh                # POSIX installer (Termux / Linux / macOS / WSL)
├── install.bat               # Windows CMD installer
├── install.ps1               # Windows PowerShell installer
├── pyproject.toml            # Python package + `download` console script
├── requirements.txt
├── anamol_dl/
│   ├── __init__.py           # version & metadata
│   ├── __main__.py           # python -m anamol_dl
│   ├── cli.py                # download command, progress, retry, history, update
│   ├── platform_utils.py     # OS detection, folders, Termux-only hooks
│   └── theme.py              # gradient theme, banner, menus, ANSI/ASCII fallback
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE                   # MIT
└── README.md
```

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `download: command not found` | Open a new terminal, or run `python3 -m anamol_dl`; make sure `~/.local/bin` (Unix) or `%APPDATA%\Python\Python3xx\Scripts` (Windows) is on PATH |
| `yt-dlp not found` | Run `download update` or `python3 -m pip install -U 'yt-dlp[default]'` |
| MP3 / HD merge fails | Install `ffmpeg`: Termux `pkg install ffmpeg`, Kali/Ubuntu `sudo apt install ffmpeg`, Windows `winget install Gyan.FFmpeg`, macOS `brew install ffmpeg` |
| Files don't appear in the Termux gallery | Grant storage permission: `termux-setup-storage` |
| Colors / box characters look wrong on Windows | Use Windows Terminal or PowerShell 7; for older consoles run `download --no-color` |
| Download stops midway | It automatically resumes when the internet returns; if stopped manually, use the same link and quality to resume |

### Uninstall
```bash
python3 bootstrap.py --uninstall
# or
python3 -m pip uninstall -y anamol-downloader
```

---

## 📝 Credits

- Based on the original Termux `install.sh` (ANAMOL INSTALLER SCRIPT)
- Download engine: [yt-dlp](https://github.com/yt-dlp/yt-dlp) (MIT)
- Media processing: [FFmpeg](https://ffmpeg.org/)

## 📄 License

[MIT](LICENSE) — free to use, modify, and share.

---

<div align="center">Made with 💎 for Termux, Windows, Linux & macOS</div>
