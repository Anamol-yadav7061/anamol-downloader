#!/usr/bin/env bash
# =============================================================================
# ANAMOL DOWNLOADER — Universal POSIX Installer
# Termux (Android) | Kali / Ubuntu / Debian / Fedora / Arch / Alpine | macOS | WSL
#
#   curl -fsSL <raw-url>/install.sh | bash
#   bash install.sh
# =============================================================================
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-.}")" && pwd)"

# `curl ... | bash` se chalane par saath ki files nahi hoti — repo se fetch karo
if [ ! -f "$DIR/bootstrap.py" ]; then
    BASE="${ANAMOL_BASE_URL:-https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main}"
    DIR="$(mktemp -d)"
    for f in bootstrap.py pyproject.toml README.md \
             anamol_dl/__init__.py anamol_dl/__main__.py anamol_dl/cli.py \
             anamol_dl/platform_utils.py anamol_dl/theme.py; do
        mkdir -p "$DIR/$(dirname "$f")"
        if command -v curl >/dev/null 2>&1; then
            curl -fsSL "$BASE/$f" -o "$DIR/$f"
        elif command -v wget >/dev/null 2>&1; then
            wget -qO "$DIR/$f" "$BASE/$f"
        else
            echo "❌ curl ya wget chahiye (repo clone karke bhi chala sakte hain)."
            exit 1
        fi
    done
fi

echo "💎 ANAMOL DOWNLOADER — Cross-Platform Installer"
echo "🖥️  OS: $(uname -s) $(uname -m)"

SUDO=""
if [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null 2>&1; then
    SUDO="sudo"
fi

install_sys() {
    # Termux / Android
    if [ -n "${PREFIX:-}" ] && [[ "$PREFIX" == *com.termux* ]]; then
        echo "📱 Termux detected..."
        pkg update -y || true
        pkg install -y python python-pip ffmpeg nodejs python-pycryptodomex python-brotli || true
        [ -d "$HOME/storage/shared" ] || termux-setup-storage || true
        return 0
    fi

    # macOS
    if command -v brew >/dev/null 2>&1; then
        echo "🍎 macOS / Homebrew detected..."
        brew install python ffmpeg || true
        return 0
    fi

    # Linux distros
    if command -v apt-get >/dev/null 2>&1; then
        echo "🐧 Debian/Ubuntu/Kali detected..."
        $SUDO apt-get update || true
        $SUDO apt-get install -y python3 python3-pip python3-venv ffmpeg || true
    elif command -v dnf >/dev/null 2>&1; then
        echo "🐧 Fedora/RHEL detected..."
        $SUDO dnf install -y python3 python3-pip ffmpeg || true
    elif command -v pacman >/dev/null 2>&1; then
        echo "🐧 Arch/Manjaro detected..."
        $SUDO pacman -Sy --noconfirm python python-pip ffmpeg || true
    elif command -v apk >/dev/null 2>&1; then
        echo "🐧 Alpine detected..."
        $SUDO apk add --no-cache python3 py3-pip ffmpeg || true
    elif command -v zypper >/dev/null 2>&1; then
        echo "🐧 openSUSE detected..."
        $SUDO zypper install -y python3 python3-pip ffmpeg || true
    else
        echo "⚠️  Package manager nahi mila — Python aur ffmpeg pehle se install hon to chal jayega."
    fi
}

install_sys

PYTHON="${PYTHON:-$(command -v python3 || command -v python || true)}"
if [ -z "$PYTHON" ]; then
    echo "❌ Python 3.8+ nahi mila. Install karke dobara chalayein."
    exit 1
fi

echo "🐍 Python: $($PYTHON --version)"
exec "$PYTHON" "$DIR/bootstrap.py" "$@"
