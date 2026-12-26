#!/usr/bin/env python3
"""ANAMOL downloader. Install once: python anamol.py --install"""
import collections, os, re, shutil, signal, socket, subprocess, sys, threading, time

HOME = os.path.expanduser("~")
TERMUX = "com.termux" in os.environ.get("PREFIX", "")
WIN, MAC = os.name == "nt", sys.platform == "darwin"
APP = os.path.join(HOME, ".anamol")
PKGS = "yt-dlp[default]"


def c(n):
    return f"\033[38;5;{n}m"


PINK, YELLOW, GREEN, RED, GREY, WHITE = c(205), c(221), c(84), c(196), c(245), c(255)
B, X = "\033[1m", "\033[0m"


def install():
    os.makedirs(APP, exist_ok=True)
    target = os.path.join(APP, "anamol.py")
    if os.path.abspath(__file__) != target:
        shutil.copy(os.path.abspath(__file__), target)
    python = sys.executable
    if TERMUX:
        subprocess.check_call("pkg update -y && pkg install -y python-pip ffmpeg nodejs "
                              "python-pycryptodomex python-brotli", shell=True)
        if not os.path.isdir(os.path.join(HOME, "storage", "downloads")):
            print("Tap ALLOW for storage access")
            subprocess.call("termux-setup-storage; sleep 5", shell=True)
    else:  # private environment, so system Python stays untouched
        venv = os.path.join(APP, "venv")
        subprocess.check_call([sys.executable, "-m", "venv", venv])
        python = os.path.join(venv, "Scripts" if WIN else "bin", "python.exe" if WIN else "python")
    subprocess.check_call([python, "-m", "pip", "install", "-U", PKGS])
    if WIN:
        with open(os.path.join(APP, "download.cmd"), "w") as f:
            f.write(f'@echo off\r\n"{python}" "{target}" %*\r\n')
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0, winreg.KEY_ALL_ACCESS) as k:
            try:
                path, kind = winreg.QueryValueEx(k, "Path")
            except FileNotFoundError:
                path, kind = "", winreg.REG_EXPAND_SZ
            if APP not in path.split(";"):
                winreg.SetValueEx(k, "Path", 0, kind, (path.rstrip(";") + ";" + APP).lstrip(";"))
    else:
        bindir = os.path.join(os.environ["PREFIX"], "bin") if TERMUX else os.path.join(HOME, ".local", "bin")
        os.makedirs(bindir, exist_ok=True)
        launcher = os.path.join(bindir, "download")
        with open(launcher, "w") as f:
            f.write(f'#!/bin/sh\nexec "{python}" "{target}" "$@"\n')
        os.chmod(launcher, 0o755)
        if not TERMUX:
            line = 'export PATH="$HOME/.local/bin:$PATH"'
            for name in (".profile", ".bashrc", ".zshrc"):
                rc = os.path.join(HOME, name)
                old = open(rc, errors="ignore").read() if os.path.exists(rc) else ""
                if line not in old:
                    with open(rc, "a") as f:
                        f.write("\n" + line + "\n")
    if not shutil.which("ffmpeg"):
        print("\nInstall ffmpeg too (needed for MP3 and HD):\n"
              "  Windows: winget install Gyan.FFmpeg\n  macOS:   brew install ffmpeg\n"
              "  Linux:   sudo apt install ffmpeg\n  iSH:     apk add ffmpeg")
    print("\nDone! Close this terminal, open it again and type: download")


if "--install" in sys.argv:
    install()
    sys.exit()
try:
    import yt_dlp
except ImportError:
    sys.exit("First run: python anamol.py --install")


def cols():
    return max(30, min(56, shutil.get_terminal_size().columns - 1))


def clear():
    print("\033[H\033[2J\033[3J", end="", flush=True)


def cut(text, width):
    text = "".join(ch for ch in str(text) if ch.isprintable())
    out, used = "", 0
    for ch in text:
        used += 2 if ord(ch) > 0x2E80 else 1
        if used > width - 1:
            return out + "…"
        out += ch
    return out


def head(name):
    print(f"\n{PINK}▌{B}{WHITE} {name}{X}")


def row(label, value):
    return f"{PINK}▌{X} {GREY}{label:<9}{X}{cut(value, cols() - 12)}"


def banner():
    clear()
    art = ("╔═╗ ╔╗╔ ╔═╗ ╔╦╗ ╔═╗ ╦  ", "╠═╣ ║║║ ╠═╣ ║║║ ║ ║ ║  ", "╩ ╩ ╝╚╝ ╩ ╩ ╩ ╩ ╚═╝ ╩═╝")
    pad = " " * ((cols() - 25) // 2)
    for n, line in enumerate(art):
        print(pad + B + c((199, 208, 220)[n]) + line + X)
    print(GREY + "· INSTALLER SCRIPT ·".center(cols()) + X)


def valid(url):
    return bool(re.fullmatch(r"https?://(([\w-]+\.)+[^\W\d_][\w-]+|(\d{1,3}\.){3}\d{1,3}|localhost)(:\d+)?([/?#]\S*)?", url))


def read_link():
    """Line input that turns green or red while you type or paste."""
    prompt = f"{PINK}▌{X} {B}❯{X} "
    try:
        if not sys.stdin.isatty():
            raise ImportError
        if WIN:
            import msvcrt
        else:
            import termios, tty
            fd = sys.stdin.fileno()
            old = termios.tcgetattr(fd)
    except Exception:
        return input(prompt).strip()
    text = ""

    def draw():
        parts = text.split()
        color = GREEN if parts and all(map(valid, parts)) else RED
        tail = text[-(cols() - 8):]
        mark = (" ✔" if color == GREEN else " ✘") if text else ""
        sys.stdout.write(f"\r\033[2K{prompt}{color}{tail}{mark}{X}")
        sys.stdout.flush()

    try:
        if not WIN:
            tty.setcbreak(fd)
        draw()
        while True:
            if WIN:
                chunk = msvcrt.getwch()
                if chunk in ("\x00", "\xe0"):
                    msvcrt.getwch()
                    continue
                if chunk == "\x03":
                    raise KeyboardInterrupt
            else:
                data = os.read(fd, 4096)
                if not data:
                    raise EOFError
                chunk = re.sub(r"\x1b\[[0-9;]*[~A-Za-z]", "", data.decode("utf-8", "ignore"))
            for ch in chunk:
                if ch in "\r\n":
                    print()
                    return text.strip()
                if ch in "\x7f\x08":
                    text = text[:-1]
                elif ch == "\x15":
                    text = ""
                elif ch.isprintable():
                    text += ch
            draw()
    finally:
        if not WIN:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


def clipboard():
    for cmd in (["termux-clipboard-get"], ["pbpaste"], ["wl-paste", "-n"], ["xclip", "-o", "-sel", "c"],
                ["powershell", "-NoProfile", "-Command", "Get-Clipboard"]):
        if shutil.which(cmd[0]):
            try:
                return subprocess.run(cmd, capture_output=True, text=True, timeout=5).stdout.strip()
            except (OSError, subprocess.TimeoutExpired):
                pass
    return ""


def ask(question):
    return input(f"{PINK}▌{X} {question} {GREY}(y/n){X} ").strip().lower() == "y"


def menu(title, items):
    head(title)
    for n, item in enumerate(items, 1):
        print(f"{PINK}▌{X}  {YELLOW}{n}{X}  {item}")
    while True:
        p = input(f"{PINK}▌{X} {B}❯{X} ").strip()
        if p.isdigit() and 1 <= int(p) <= len(items):
            return int(p) - 1


def base_dir():
    down = os.path.join(HOME, "storage", "downloads") if TERMUX else ""
    if not os.path.isdir(down):
        down = os.path.join(HOME, "Downloads")
    base = os.path.join(down, "install")
    for name in ("MP4", "MP3", "FILES"):
        os.makedirs(os.path.join(base, name), exist_ok=True)
    return base


def history():
    try:
        with open(os.path.join(base_dir(), "history.txt"), encoding="utf-8") as f:
            return f.read().splitlines()
    except OSError:
        return []


class Quiet:
    def debug(self, m): pass
    def info(self, m): pass
    def warning(self, m): pass
    def error(self, m): pass


def common():
    return {"quiet": True, "no_warnings": True, "noprogress": True, "logger": Quiet(),
            "socket_timeout": 15, "js_runtimes": {"node": {}, "deno": {}}}


def online():
    try:
        socket.create_connection(("1.1.1.1", 443), timeout=4).close()
        return True
    except OSError:
        return False


st = {}


def clock(s):
    if s is None:
        return "--:--"
    m, s = divmod(int(s), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02}:{s:02}" if h else f"{m:02}:{s:02}"


def mb(n):
    return f"{n / 1048576:.1f} MB"


def hook(d):
    done = d.get("downloaded_bytes") or 0
    total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
    st["title"] = d.get("info_dict", {}).get("title") or st["title"]
    if d["status"] == "downloading":
        st.update(mode="down", done=done, total=total, speed=d.get("speed") or 0,
                  eta=d.get("eta"), pct=min(done / total, 1) if total else 0)
    else:
        st["mode"] = "work"


def panel(tick):
    sp = "⣾⣽⣻⢿⡿⣟⣯⣷"[tick % 8]
    width = cols() - 12
    fill = int(width * st["pct"])
    bar = "".join(c((199, 205, 209, 215, 221)[k * 5 // width]) + "▰" if k < fill else c(238) + "▱"
                  for k in range(width))
    status = {"down": "Downloading", "work": "Processing", "pause": "Paused, waiting for internet"}[st["mode"]]
    if tick % 4 == 0 and st["mode"] == "down":
        st["graph"].append(st["speed"])
    top = max(st["graph"], default=0) or 1
    graph = "".join("▁▂▃▄▅▆▇█"[int(v / top * 7)] for v in list(st["graph"])[-(cols() - 14):])
    return [f"{PINK}▌{X} {YELLOW}{sp} {status}{X}",
            row("Title", st["title"]),
            f"{PINK}▌{X} {bar}{X} {B}{st['pct'] * 100:5.1f}%{X}",
            row("Data", f"{mb(st['done'])} / {mb(st['total'])}"),
            row("Speed", f"{mb(st['speed'])}/s"),
            f"{PINK}▌{X} {GREY}{'Graph':<9}{X}{GREEN}{graph}{X}",
            row("Time", f"left {clock(st['eta'])}  used {clock(time.time() - st['start'])}")]


def animate(stop, beat):
    tick, up = 0, ""
    while not stop.is_set():
        lines = panel(tick)
        sys.stdout.write(up + "\r\033[J" + "\n".join(lines))
        sys.stdout.flush()
        up = f"\033[{len(lines) - 1}A"
        if tick % 20 == 0:
            try:
                with open(beat, "w"):
                    pass
            except OSError:
                pass
        tick += 1
        time.sleep(0.12)
    sys.stdout.write("\n")


def clean_stale(root):
    """Delete cache left by a session that was killed."""
    if not os.path.isdir(root):
        return
    for name in os.listdir(root):
        path = os.path.join(root, name)
        beat = os.path.join(path, ".beat")
        try:
            if time.time() - os.path.getmtime(beat if os.path.exists(beat) else path) > 90:
                shutil.rmtree(path, ignore_errors=True)
        except OSError:
            pass


def files_of(info):
    found = [r["filepath"] for r in info.get("requested_downloads") or []]
    for entry in info.get("entries") or []:
        if entry:
            found += files_of(entry)
    return found


def fetch(url, opts):
    """Download with auto pause and resume. Returns (info, error)."""
    fails, last = 0, 0
    while True:
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                return ydl.extract_info(url), None
        except yt_dlp.utils.DownloadError as e:
            if not online():
                st["mode"] = "pause"
                while not online():
                    time.sleep(3)
                st["mode"], fails = "work", 0
                continue
            if st["done"] > last:
                fails, last = 0, st["done"]
            fails += 1
            if fails >= 4:
                return None, re.sub(r"\x1b\[[0-9;]*m", "", str(e))
            time.sleep(2)


def one(url):
    head("CHECKING LINK")
    try:
        with yt_dlp.YoutubeDL({**common(), "extract_flat": "in_playlist", "noplaylist": True}) as ydl:
            info = ydl.extract_info(url, download=False)
    except yt_dlp.utils.DownloadError as e:
        why = "No internet" if not online() else re.sub(r"\x1b\[[0-9;]*m", "", str(e))[:200]
        print(f"{RED}▌ ✘ Link not working: {why}{X}")
        return
    playlist = info.get("_type") == "playlist"
    print(f"{GREEN}▌ ✔ Link is working{X}")
    print(row("Title", info.get("title") or "-"))
    print(row("Channel", info.get("uploader") or info.get("channel") or "-"))
    print(row("Length", f"{len(list(info['entries']))} videos" if playlist
              else clock(info.get("duration"))))
    if playlist and not ask("Download the whole playlist?"):
        return
    kind = ("MP4", "MP3", "FILE")[menu("FORMAT", ["MP4  video", "MP3  audio", "FILE original"])]
    ident = f"{info.get('extractor_key')}:{info.get('id')}"
    if any(line.endswith(f"| {kind} | {ident}") for line in history()):
        if not ask("Already downloaded once. Download again?"):
            return
    ff = bool(shutil.which("ffmpeg"))
    quality, subs = "", False
    if kind == "MP4":
        levels = ["best", "1080p", "720p", "480p", "360p"]
        quality = levels[menu("QUALITY", levels)]
        subs = ask("Save subtitles (English/Hindi)?")
    elif kind == "MP3" and ff:
        levels = ["320k", "192k", "128k"]
        quality = levels[menu("QUALITY", levels)]
    if not ff:
        print(f"{YELLOW}▌ ffmpeg missing: single-file quality, audio is not converted{X}")

    base = base_dir()
    folder = os.path.join(base, "FILES" if kind == "FILE" else kind)
    cache = os.path.join(base, ".cache", f"{os.getpid()}")
    os.makedirs(cache, exist_ok=True)
    tag = f" {quality}" if quality else ""
    opts = {**common(), "outtmpl": f"%(title).80B [%(id).40B]{tag}.%(ext)s",
            "paths": {"home": folder, "temp": cache}, "noplaylist": not playlist,
            "continuedl": True, "retries": 3, "fragment_retries": 3,
            "skip_unavailable_fragments": False, "progress_hooks": [hook],
            "format": "bv*+ba/b" if ff else "b"}
    if kind == "MP4":
        res = "res" if quality == "best" else f"res:{quality[:-1]}"
        opts["format_sort"] = [res, "vcodec:h264", "acodec:m4a"]
        if ff:
            opts.update(merge_output_format="mp4", postprocessors=[
                {"key": "FFmpegVideoRemuxer", "preferedformat": "mp4"}])
    elif kind == "MP3":
        opts["format"] = "ba/b"
        if ff:
            opts.update(writethumbnail=True, postprocessors=[
                {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": quality[:-1]},
                {"key": "FFmpegMetadata"}, {"key": "EmbedThumbnail"}])

    st.update(mode="work", title=info.get("title") or "-", pct=0, done=0, total=0, speed=0,
              eta=None, start=time.time(), graph=collections.deque(maxlen=60))
    if TERMUX:
        subprocess.call("termux-wake-lock", shell=True)
    head("DOWNLOAD")
    stop = threading.Event()
    anim = threading.Thread(target=animate, args=(stop, os.path.join(cache, ".beat")), daemon=True)
    print("\033[?25l", end="")
    anim.start()
    try:
        result, error = fetch(url, opts)
        if result and subs:
            try:
                extra = {**opts, "skip_download": True, "writesubtitles": True, "writeautomaticsub": True,
                         "subtitleslangs": ["en", "hi"], "postprocessors": [], "progress_hooks": []}
                with yt_dlp.YoutubeDL(extra) as ydl:
                    ydl.extract_info(url)
            except yt_dlp.utils.DownloadError:
                pass  # subtitles are optional
    finally:
        stop.set()
        anim.join()
        shutil.rmtree(cache, ignore_errors=True)  # done, failed or stopped
        print("\033[?25h", end="", flush=True)
        if TERMUX:
            subprocess.call("termux-wake-unlock", shell=True)
    if error:
        print(f"{RED}▌ ✘ Failed: {error}{X}\n▌ Try: download update")
        return
    head("✔ COMPLETE\a")
    with open(os.path.join(base, "history.txt"), "a", encoding="utf-8") as log:
        for path in files_of(result):
            print(row("File", os.path.basename(path)))
            print(row("Size", mb(os.path.getsize(path))))
            log.write(f"{time.strftime('%d-%m %H:%M')} | {cut(os.path.basename(path), 40)} | {kind} | {ident}\n")
            if TERMUX and shutil.which("termux-media-scan"):
                subprocess.call(["termux-media-scan", path], stdout=subprocess.DEVNULL)
    print(row("Folder", folder))


def stats():
    head("MY STATS")
    for name in ("MP4", "MP3", "FILES"):
        folder = os.path.join(base_dir(), name)
        files = [os.path.join(folder, f) for f in os.listdir(folder)]
        files = [f for f in files if os.path.isfile(f)]
        print(row(name, f"{len(files)} files, {mb(sum(map(os.path.getsize, files)))}"))
    print(row("Free", mb(shutil.disk_usage(base_dir()).free)))


def open_folder():
    path = base_dir()
    if TERMUX:
        return
    if WIN:
        if ask("Open the folder?"):
            os.startfile(path)
        return
    opener = "open" if MAC else "xdg-open"
    if shutil.which(opener) and ask("Open the folder?"):
        subprocess.call([opener, path], stderr=subprocess.DEVNULL)


def stop_signal(*_):
    raise KeyboardInterrupt


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else ""
    if cmd == "update":
        sys.exit(subprocess.call([sys.executable, "-m", "pip", "install", "-U", PKGS]))
    if cmd == "stats":
        return stats()
    if cmd == "history":
        head("HISTORY")
        return print("\n".join(history()[-15:]) or "Nothing yet")
    if cmd and not cmd.startswith("http"):
        return print("download [links] | stats | history | update")
    for name in ("SIGTERM", "SIGHUP"):
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), stop_signal)
    clean_stale(os.path.join(base_dir(), ".cache"))
    banner()
    links = args
    while True:
        if not links:
            head("PASTE LINK(S)")
            print(f"{PINK}▌{GREY} Space between links. Empty Enter = clipboard{X}")
            text = read_link() or clipboard()
            links = text.split()
        if not links or not all(map(valid, links)):
            print(f"{RED}▌ ✘ Invalid link{X}")
        else:
            for n, url in enumerate(links, 1):
                if len(links) > 1:
                    head(f"LINK {n} OF {len(links)}")
                one(url)
            open_folder()
        links = []
        if not ask("Download another?"):
            return print(f"{PINK}▌ Bye!{X}")
        banner()


if __name__ == "__main__":
    if WIN:
        os.system("")  # enable colors
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit(f"\033[?25h{X}\nStopped. Unfinished files were deleted.")
