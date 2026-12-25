"""Terminal theme: rose-gold -> amethyst gradient, ASCII banner, live progress panel.

Windows Terminal / PowerShell / cmd / Termux / Linux / macOS sab par kaam karta hai.
NO_COLOR ya non-TTY par automatically safe plain mode mein chala jata hai.
"""

import os
import shutil
import sys
import time
import unicodedata

PLAIN = False
UNICODE = True

SPIN = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
ROSE, GOLD, VIOLET = (255, 143, 163), (255, 209, 148), (157, 111, 255)
OK, BAD, B, X = "", "", "", ""  # init_console() mein set hote hain
EDGE, TEXT, DIM = "", "", ""

FONT = {
    "A": "010 101 111 101 101", "N": "101 111 111 111 101",
    "M": "101 111 111 101 101", "O": "111 101 101 101 111",
    "L": "100 100 100 100 111", "I": "111 010 010 010 111",
    "S": "111 100 111 001 111", "T": "111 010 010 010 010",
    "E": "111 100 111 100 111", "R": "110 101 110 101 101",
    "C": "111 100 100 100 111", "P": "111 101 111 100 100",
    "D": "110 101 101 101 110", "W": "101 101 111 111 101",
    " ": "000 000 000 000 000",
}

_ASCII = {
    "─": "-", "━": "-", "│": "|", "╭": "+", "╰": "+", "├": "+",
    "█": "#", "░": ".", "◆": "*", "…": "...",
}


def init_console():
    """UTF-8 aur Windows ANSI virtual terminal enable karo."""
    global PLAIN, UNICODE, EDGE, TEXT, DIM, OK, BAD, B, X, SPIN

    if os.environ.get("NO_COLOR") or os.environ.get("TERM") == "dumb":
        PLAIN = True

    # Windows 10+ par ANSI color codes enable karna
    if os.name == "nt":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            handle = k.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
            mode = ctypes.c_uint32()
            if k.GetConsoleMode(handle, ctypes.byref(mode)):
                k.SetConsoleMode(handle, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        except Exception:
            PLAIN = True

    # Har platform par UTF-8 force (Windows legacy cp1252 se bachne ke liye)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    encoding = (getattr(sys.stdout, "encoding", None) or "utf-8").lower()
    if "utf" not in encoding and "65001" not in encoding:
        UNICODE = False
        PLAIN = True

    if not sys.stdout.isatty() and os.environ.get("FORCE_COLOR") != "1":
        PLAIN = True

    if PLAIN:
        EDGE, TEXT, DIM, OK, BAD, B, X = "", "", "", "", "", "", ""
    else:
        EDGE, TEXT, DIM = rgb(*VIOLET), rgb(255, 233, 222), rgb(70, 55, 90)
        OK, BAD, B, X = rgb(120, 230, 190), rgb(255, 90, 110), "\033[1m", "\033[0m"

    if not UNICODE:
        SPIN = "|/-\\"
    if PLAIN and not UNICODE:
        # Pure ASCII fallback (purane Windows consoles ke liye)
        for k, v in _ASCII.items():
            globals()[k] = v
    if PLAIN:
        SPIN = "|/-\\"


def rgb(r, g, b):
    return "" if PLAIN else f"\033[38;2;{r};{g};{b}m"


def blend(t):
    stops = (GOLD, ROSE, VIOLET, ROSE, GOLD)
    t = (t % 1) * (len(stops) - 1)
    a, f = int(t), t - int(t)
    return rgb(*(int(x + (y - x) * f) for x, y in zip(stops[a], stops[a + 1])))


def shade(text, shift=0.0):
    if PLAIN:
        return text
    n = max(1, len(text))
    return "".join(B + blend(i / n / 2 + shift) + c for i, c in enumerate(text)) + X


def cols():
    return max(24, min(48, shutil.get_terminal_size().columns - 1))


def _safe(ch):
    if UNICODE:
        return ch
    return _ASCII.get(ch, ch if ord(ch) < 128 else "?")


def safe_text(text):
    return "".join(_safe(ch) if not UNICODE or ch in _ASCII else ch for ch in str(text))


def fit(text, width):
    """Emoji / wide char aware truncation (original logic + ASCII fallback)."""
    out, used = "", 0
    for ch in str(text):
        kind = unicodedata.category(ch)
        if kind[0] == "C":
            continue
        w = 0 if kind in ("Mn", "Me") else 2 if unicodedata.east_asian_width(ch) in "WF" else 1
        if used + w > width - 1:
            return out + _safe("…")
        out, used = out + ch, used + w
    return out


def bar_line(left, name=""):
    dash = _safe("─")
    text = f"{left}{dash} {name} " if name else left
    used = len(text) + (1 if name else 0)
    return f"{EDGE}{text}{(dash * max(0, cols() - used))}{X}"


def row(icon, label, value):
    sep = _safe("│")
    return (f"{EDGE}{sep}{X} {_safe(icon)} {rgb(*ROSE)}{label:<8}{X}: "
            f"{TEXT}{fit(value, cols() - 16)}{X}")


def size(n):
    n = n or 0
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.1f} {u}"
        n /= 1024


def clock(s):
    if s is None:
        return "--:--"
    m, s = divmod(int(s), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02}:{s:02}" if h else f"{m:02}:{s:02}"


def banner(words=("ANAMOL", "DOWNLOADER")):
    if PLAIN or os.environ.get("NO_BANNER") == "1":
        return
    screen = shutil.get_terminal_size().columns
    print("\033[H\033[2J", end="")
    print(shade(_safe("━") * cols()))
    for n, word in enumerate(words):
        scale = 2 if len(word) * 7 - 1 <= screen - 2 else 1
        wide = len(word) * (3 * scale + 1) - 1
        if wide > screen - 1:
            print(shade(word, n / 6))
            continue
        pad = " " * max(0, (cols() - wide) // 2)
        for y in range(5):
            line = " ".join("".join(((_safe("█") if p == "1" else " ") * scale)
                                    for p in FONT.get(ch, FONT[" "]).split()[y]) for ch in word)
            print(pad + shade(line, n / 6 + y / 20))
            time.sleep(0.03)
        print()
    print(shade(_safe("━") * cols(), 0.5))


def menu(title, items):
    """Numbered menu; Ctrl+C / EOF cleanly raises KeyboardInterrupt."""
    print("\n" + bar_line("╭", title))
    for n, (icon, name, note) in enumerate(items, 1):
        print(f"{EDGE}{_safe('│')}{X}  {rgb(*GOLD)}[{n}]{X} {icon} {B}{TEXT}{name:<8}{X} {note}")
    print(bar_line("╰"))
    while True:
        pick = input(f"{rgb(*ROSE)}👉 Number [1-{len(items)}]: {X}").strip()
        if pick.isdigit() and 1 <= int(pick) <= len(items):
            return str(int(pick))
