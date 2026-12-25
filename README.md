# 💎 ANAMOL DOWNLOADER

> **एक ही `download` command — हर ऑपरेटिंग सिस्टम पर।**
>
> पुराना `install.sh` सिर्फ Termux के लिए था (`$PREFIX`, `pkg`, `termux-*`)।
> अब इसे पूरी तरह **cross-platform** बना दिया गया है: **Android (Termux), Windows,
> Linux (Kali / Ubuntu / Fedora / Arch / Alpine), macOS और WSL** — सब पर एक जैसा काम।

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Platforms](https://img.shields.io/badge/platform-Android%20%7C%20Windows%20%7C%20Linux%20%7C%20macOS-purple)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)

---

## ✨ क्या-क्या है

| Feature | विवरण |
|---|---|
| 🌍 **Cross-platform** | Termux, Windows, Kali/Linux, macOS, WSL — एक ही Python codebase |
| 🎥 **MP4** | best / 1080p / 720p / 480p / 360p, H.264 + M4A, MP4 remux |
| 🎵 **MP3** | 320k / 192k / 128k audio extract |
| 📁 **FILE** | मूल (original) format बिना बदले |
| 📊 **Live UI** | Rose-gold → Amethyst gradient ASCII banner, progress bar, speed, ETA, live info panel |
| 🔁 **Auto-resume** | नेटवर्क गिरे तो रुकता है, internet आते ही resume; retries + fragmented downloads |
| 🗂️ **History** | पिछले 15 downloads की लिस्ट (`download history`) |
| 📱 **Termux extras** | wake-lock, storage permission, gallery/media scan (सिर्फ Termux में) |
| 🪟 **Windows ready** | ANSI colors + UTF-8 console, `install.bat` / `install.ps1`, PATH setup |
| 🛡️ **Safe fallbacks** | `NO_COLOR`, ASCII-only console, ffmpeg न हो तो भी काम चलता है |

---

## 📋 Supported Operating Systems

| OS | Install command | Notes |
|---|---|---|
| **Android (Termux)** | `bash install.sh` | `pkg install python ffmpeg nodejs`, `termux-setup-storage` खुद |
| **Kali / Ubuntu / Debian** | `bash install.sh` | `apt-get install python3 python3-pip ffmpeg` |
| **Fedora / RHEL** | `bash install.sh` | `dnf` |
| **Arch / Manjaro** | `bash install.sh` | `pacman` |
| **Alpine** | `bash install.sh` | `apk` |
| **macOS** | `bash install.sh` | Homebrew (अगर मौजूद हो) |
| **WSL** | `bash install.sh` | Linux वाला रास्ता |
| **Windows 10/11** | `install.bat` या `install.ps1` | Python + pip, user PATH में `download` |
| **कोई भी OS (Python 3.9+)** | `python3 bootstrap.py` | बिना shell script के सीधा Python installer |

> `bash install.sh` को URL से सीधे भी चला सकते हैं:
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
या repo क्लोन करके:
```bash
git clone https://github.com/Anamol-yadav7061/anamol-downloader.git
cd anamol-downloader
bash install.sh
```
पहली बार storage permission पूछे तो **Allow** कर दें (`termux-setup-storage`)।

### 2️⃣ Kali Linux / Ubuntu / Debian / Archives
```bash
sudo apt update && sudo apt install -y git curl
curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
```
`ffmpeg` चाहिए (MP3 conversion / MP4 remux के लिए) — installer खुद install करेगा।

### 3️⃣ Windows (CMD / PowerShell)
PowerShell (Recommended):
```powershell
irm https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.ps1 | iex
```
या repo डाउनलोड करके:
```bat
install.bat
```
अगर Python नहीं है तो `winget install -e --id Python.Python.3.12` चलाएँ (या
[python.org](https://www.python.org/downloads/) से डाउनलोड करते समय **"Add Python to PATH"** टिक करें)।
नया terminal खोलने पर `download` command काम करेगी।

### 4️⃣ macOS
```bash
curl -fsSL https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main/install.sh | bash
```

### 5️⃣ Universal (कोई भी OS, सिर्फ Python चाहिए)
```bash
python3 bootstrap.py
```
यह खुद `pip install` करेगा, `download` command बनाएगा और ज़रूरत हो तो PATH में जोड़ देगा।

### 6️⃣ Manual / Developer install
```bash
python3 -m pip install --upgrade .
# या editable:
python3 -m pip install -e .
```

---

## 🎯 Usage

```bash
download                    # interactive menu (link paste karein)
download https://...        # link seedha paste karein
download history            # pichhle downloads
download update             # yt-dlp engine update
download --path             # downloads folder ka exact path
download --about            # OS / Python / ffmpeg / engine status
download --help             # madad
```

Menu में चुनें:
```
[1] MP4   → best / 1080p / 720p / 480p / 360p
[2] MP3   → 320k / 192k / 128k
[3] FILE  → original file
```

अन्य options:
| Option | मतलब |
|---|---|
| `--dir FOLDER` | download custom folder में करें |
| `--open` | download के बाद folder खोलें |
| `--no-color` | plain text (लॉग / पुराना terminal) |
| `--no-anim` | progress animation बंद |
| `--version` | version बताएँ |

### Environment variables
| Variable | काम |
|---|---|
| `DOWNLOAD_DIR` | Downloads root folder override |
| `NO_COLOR=1` | रंग बंद |
| `NO_ANIM=1` | animation बंद |
| `NO_BANNER=1` | ASCII banner बंद |
| `FORCE_COLOR=1` | non-TTY में भी रंग |
| `ANAMOL_BASE_URL` | one-line installer के लिए custom mirror |

### downloading folder कहाँ जाएगी?
```
Android Termux : ~/storage/downloads/install/{MP4,MP3,FILES}
Windows        : C:\Users\<You>\Downloads\install\{MP4,MP3,FILES}
Linux / Kali   : ~/Downloads/install/{MP4,MP3,FILES}   (XDG_DOWNLOAD_DIR respected)
macOS          : ~/Downloads/install/{MP4,MP3,FILES}
```
हर download के साथ `history.txt` उसी `install/` folder में बनता है।

---

## 🧩 Project Structure

```
anamol-downloader/
├── bootstrap.py              # Universal Python installer (सभी OS)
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
| `download: command not found` | नया terminal खोलें; या `python3 -m anamol_dl` चलाएँ; PATH में `~/.local/bin` (Unix) / `%APPDATA%\Python\Python3xx\Scripts` (Windows) जोड़ें |
| `yt-dlp nahi mila` | `download update` या `python3 -m pip install -U 'yt-dlp[default]'` |
| MP3 / HD merge fail | `ffmpeg` install करें: Termux `pkg install ffmpeg`, Kali/Ubuntu `sudo apt install ffmpeg`, Windows `winget install Gyan.FFmpeg`, macOS `brew install ffmpeg` |
| Termux में file gallery में न दिखे | Storage permission allow करें: `termux-setup-storage` |
| Windows में रंग/बॉक्स गड़बड़ | Windows Terminal या PowerShell 7 इस्तेमाल करें; पुराने console के लिए `download --no-color` |
| Download रुक जाता है | ऐप खुद internet वapis आने पर resume करता है; बीच में रोकें तो वही link + quality दोबारा दें |

### Uninstall
```bash
python3 bootstrap.py --uninstall
# या
python3 -m pip uninstall -y anamol-downloader
```

---

## 📝 Credits

- मूल Termux `install.sh` (ANAMOL INSTALLER SCRIPT) पर आधारित
- Download engine: [yt-dlp](https://github.com/yt-dlp/yt-dlp) (MIT)
- Media processing: [FFmpeg](https://ffmpeg.org/)

## 📄 License

[MIT](LICENSE) — freely use, modify aur share kar sakte hain.

---

<div align="center">Made with 💎 for Termux, Windows, Linux & macOS</div>
