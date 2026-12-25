"""ANAMOL DOWNLOADER — cross-platform `download` command.

Original Termux-only installer script ka cross-platform port:
Termux, Windows, Linux (Kali/Ubuntu/Arch/...), macOS aur WSL par same command.
"""

import argparse
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time

from . import __version__, theme as T
from . import platform_utils as P

state, final = {}, []
NO_ANIM = False


def _defaults():
    return dict(mode="wait", tick=0, pct=0.0, done=0, total=0, label="File",
                title="Pata kiya ja raha hai", uploader="-", site="-",
                duration="-", res="", fmt="", speed=0, eta=None,
                text="Shuru ho raha hai", start=time.time())


def panel():
    width, i = T.cols(), state["tick"]
    sp = T.SPIN[i % len(T.SPIN)]
    bw = max(8, width - 12)
    mode = state["mode"]
    live = mode == "down"
    sep = T._safe("│")

    if live:
        fill = int(bw * state["pct"])
        bar = "".join((T.rgb(255, 255, 255) if k == i % (fill + 6)
                       else T.blend((k - i) / bw / 2)) + T._safe("█")
                      if k < fill else T.DIM + T._safe("░") for k in range(bw))
        status = T.safe_text(f"🚀 Download ho raha hai {sp}")
        line = f"{bar}{T.X} {T.B}{state['pct'] * 100:5.1f}%{T.X}"
    elif mode == "pause":
        status = T.safe_text(f"📡 Internet band, ruka hua {sp}")
        line = f"{T.rgb(*T.GOLD)}Net aate hi resume hoga{T.X}"
    else:
        status = T.safe_text(f"🔄 {state['text']} {sp}")
        k = i % (2 * bw - 2)
        k = k if k < bw else 2 * bw - 2 - k
        line = f"{T.DIM}{T._safe('─') * k}{T.rgb(*T.GOLD)}{T._safe('◆')}{T.DIM}{T._safe('─') * (bw - k - 1)}{T.X}"

    side = f"{T.EDGE}{sep}{T.X} "
    progress_rows = [
        side + T.B + T.fit(status, width - 2) + T.X,
        side + line,
        T.row(T.safe_text("📦"), state["label"], f"{T.size(state['done'])} / {T.size(state['total'])}"),
        T.row(T.safe_text("⏳"), "Baaki", T.clock(state["eta"] if live else None)),
    ]
    if shutil.get_terminal_size().lines < 18:  # chhoti screen
        return progress_rows
    return [
        T.bar_line("╭", T.safe_text("📋 JAANKARI")),
        T.row(T.safe_text("🎬"), "Naam", state["title"]),
        T.row(T.safe_text("👤"), "Channel", state["uploader"]),
        T.row(T.safe_text("🌐"), "Site", state["site"]),
        T.row(T.safe_text("📺"), "Quality", f"{state['res']} {state['fmt']}"),
        T.row(T.safe_text("🎯"), "Lambai", state["duration"]),
        T.bar_line("├", T.safe_text("📊 PROGRESS")),
        *progress_rows,
        T.row(T.safe_text("⚡"), "Speed", f"{T.size(state['speed'])}/s" if live else "--"),
        T.row(T.safe_text("⌛"), "Beeta", T.clock(time.time() - state["start"])),
        T.row(T.safe_text("🕒"), "Time", time.strftime("%I:%M:%S %p")),
        T.bar_line("╰"),
    ]


def animate(stop):
    up = ""
    while not stop.is_set():
        rows = panel()
        sys.stdout.write(up + "\r\033[J" + "\n".join(rows))
        sys.stdout.flush()
        up = f"\033[{len(rows) - 1}A"
        state["tick"] += 1
        time.sleep(0.12)
    sys.stdout.write(up + "\r\033[J")
    sys.stdout.flush()


def progress(d):
    info = d.get("info_dict", {})
    state.update(
        title=info.get("title") or state["title"],
        uploader=info.get("uploader") or info.get("channel") or state["uploader"],
        site=info.get("extractor_key") or state["site"],
        duration=T.clock(info["duration"]) if info.get("duration") else state["duration"],
        res=f"{info['height']}p" if info.get("height") else state["res"])
    if d["status"] == "downloading":
        done = d.get("downloaded_bytes") or 0
        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
        label = "File"
        if info.get("vcodec") == "none":
            label = "Audio"
        elif info.get("acodec") == "none":
            label = "Video"
        state.update(mode="down", done=done, total=total, label=label,
                     pct=min(done / total, 1) if total else 0,
                     speed=d.get("speed") or 0, eta=d.get("eta"))
    elif d["status"] == "finished":
        state.update(mode="wait", text="Agla step")


def post(d):
    if d["status"] == "started":
        state.update(mode="wait", text="File taiyaar ho rahi hai")


class Quiet:
    def debug(self, m): pass
    def info(self, m): pass
    def warning(self, m): pass
    def error(self, m): pass


def online():
    for host in ("1.1.1.1", "8.8.8.8"):
        try:
            socket.create_connection((host, 443), timeout=4).close()
            return True
        except OSError:
            pass
    return False


def options(choice, quality, folder):
    import yt_dlp

    tag = f" {quality}" if quality else ""
    opts = {
        "outtmpl": os.path.join(folder, f"%(title).80B [%(id).40B]{tag}.%(ext)s"),
        "noplaylist": True, "continuedl": True, "quiet": True,
        "noprogress": True, "no_warnings": True, "logger": Quiet(),
        "socket_timeout": 15, "retries": 3, "fragment_retries": 3,
        "skip_unavailable_fragments": False,
        "progress_hooks": [progress], "postprocessor_hooks": [post],
    }
    if P.has_node():
        opts["js_runtimes"] = {"node": {}}

    ffmpeg = P.has_ffmpeg()
    if choice == "1":  # MP4
        if ffmpeg:
            res = "res" if quality == "best" else f"res:{quality[:-1]}"
            opts.update(format="bv*+ba/b", format_sort=[res, "vcodec:h264", "acodec:m4a"],
                        merge_output_format="mp4",
                        postprocessors=[{"key": "FFmpegVideoRemuxer", "preferedformat": "mp4"}])
        else:
            opts.update(format="best[ext=mp4]/best")
    elif choice == "2":  # MP3
        if ffmpeg:
            opts.update(format="ba/b", postprocessors=[{
                "key": "FFmpegExtractAudio", "preferredcodec": "mp3",
                "preferredquality": quality[:-1]}])
        else:
            opts.update(format="bestaudio/best")
    else:  # FILE (original)
        opts["format"] = "bv*+ba/b"
    return opts


def run(url, opts):
    import yt_dlp

    fails, last = 0, 0
    while True:
        try:
            state.update(mode="wait", text="Connect ho raha hai")
            with yt_dlp.YoutubeDL(opts) as ydl:
                info = ydl.extract_info(url)
            final[:] = [r["filepath"] for r in info.get("requested_downloads", [])]
            return None
        except yt_dlp.utils.DownloadError as e:
            if not online():
                state["mode"] = "pause"
                while not online():
                    time.sleep(3)
                fails = 0
                continue
            if state["done"] > last:  # aage badha to ginti dobara
                fails, last = 0, state["done"]
            fails += 1
            if fails >= 4:
                return re.sub(r"\x1b\[[0-9;]*m", "", str(e))
            time.sleep(3)
        except Exception as e:  # unexpected network/SSL/library error
            fails += 1
            if fails >= 4:
                return re.sub(r"\x1b\[[0-9;]*m", "", str(e))
            time.sleep(3)


def log_history(base, kind):
    with open(os.path.join(base, "history.txt"), "a", encoding="utf-8") as f:
        for p in final:
            f.write(f"{time.strftime('%d-%m %I:%M %p')} | {kind} | {os.path.basename(p)}\n")


def show_history():
    try:
        with open(os.path.join(P.base_dir(), "history.txt"), encoding="utf-8") as f:
            lines = f.read().splitlines()[-15:]
    except OSError:
        lines = []
    print(T.bar_line("╭", T.safe_text("🗂️ PICHHLE DOWNLOADS")))
    for line in lines or ["Abhi kuch nahi"]:
        print(f"{T.EDGE}{T._safe('│')}{T.X} {line}")
    print(T.bar_line("╰"))


def check_engine():
    try:
        import yt_dlp  # noqa: F401
        return True
    except ImportError:
        print(f"{T.BAD}❌ yt-dlp nahi mila.{T.X}")
        print("💡 Chalaiye: download update   (ya: python -m pip install -U 'yt-dlp[default]')")
        return False


def job(url=None, custom_dir=None, open_after=False):
    if not check_engine():
        return
    base = P.base_dir(custom_dir)
    print()
    free = shutil.disk_usage(base).free
    print(f"💾 {T.os_label()} | Khaali jagah: {T.TEXT}{T.size(free)}{T.X}")
    if not P.has_ffmpeg():
        print(f"{T.BAD}⚠️ ffmpeg nahi mila:{T.X} MP3/remux ke liye {P.install_hint('ffmpeg')}")
    if P.is_termux() and not os.path.isdir(os.path.expanduser("~/storage/downloads")):
        print(f"{T.BAD}⚠️ Storage permission nahi: file Termux ke andar jayegi{T.X}")
        P.ensure_termux_storage()

    if not url:
        print("\n" + T.bar_line("╭", T.safe_text("🔗 LINK PASTE KAREIN")))
        url = input(f"{T.EDGE}╰─▶ {T.OK}").strip()
        print(T.X, end="")
    if not url.startswith(("http://", "https://")):
        print(f"{T.BAD}❌ Sahi link dein (http/https){T.X}")
        return

    choice = T.menu(T.safe_text("📥 FORMAT CHUNEIN"), [
        (T.safe_text("🎥"), "MP4", "video"),
        (T.safe_text("🎵"), "MP3", "audio"),
        (T.safe_text("📁"), "FILE", "original"),
    ])
    quality = ""
    if choice == "1":
        levels = ["best", "1080p", "720p", "480p", "360p"]
        pick = T.menu(T.safe_text("📺 VIDEO QUALITY"), [(T.safe_text("✨"), q, "") for q in levels])
        quality = levels[int(pick) - 1]
    elif choice == "2":
        levels = ["320k", "192k", "128k"]
        pick = T.menu(T.safe_text("🎧 AUDIO QUALITY"), [(T.safe_text("🎶"), q, "") for q in levels])
        quality = levels[int(pick) - 1]

    folder = os.path.join(base, P.SUB[choice])
    final.clear()
    state.update(_defaults(), fmt=P.SUB[choice], start=time.time())
    P.wake_lock()
    anim, stop = None, None
    if not T.PLAIN and not NO_ANIM:
        sys.stdout.write("\033[?25l")
        stop = threading.Event()
        anim = threading.Thread(target=animate, args=(stop,), daemon=True)
        anim.start()
    try:
        error = run(url, options(choice, quality, folder))
    finally:
        if anim is not None:
            stop.set()
            anim.join()
            print("\033[?25h", end="", flush=True)
        P.wake_unlock()
    if error:
        print(f"{T.BAD}❌ Download fail ho gaya{T.X}\n{error}")
        print("💡 Link check karein, ya chalayein: download update")
        return
    for p in final:  # Gallery / Music app mein turant dikhe (Termux)
        P.media_scan(p)
    log_history(base, P.SUB[choice])
    print(T.bar_line("╭", T.safe_text("✅ DOWNLOAD COMPLETE")))
    print(T.row(T.safe_text("🎬"), "Naam", state["title"]))
    print(T.row(T.safe_text("⌛"), "Samay", T.clock(time.time() - state["start"])))
    for p in final:
        try:
            sz = os.path.getsize(p)
        except OSError:
            sz = 0
        print(T.row(T.safe_text("📄"), "File", os.path.basename(p)))
        print(T.row(T.safe_text("📦"), "Size", T.size(sz)))
    print(T.row(T.safe_text("📂"), "Folder", P.display_folder(folder)))
    print(T.bar_line("╰") + "\a")
    if open_after:
        P.open_folder(folder)


def do_update():
    cmd = [sys.executable, "-m", "pip", "install", "-U", "yt-dlp[default]"]
    print("🔄 yt-dlp update ho raha hai...\n")
    try:
        code = subprocess.call(cmd)
    except OSError as e:
        print(f"{T.BAD}❌ {e}{T.X}")
        return 1
    if code == 0:
        print(f"\n{T.OK}✅ Engine update ho gaya!{T.X}")
    return code


HELP = """download                  naya download (interactive)
download <link>           seedha link se download
download history          pichhle 15 downloads
download update           yt-dlp engine update
download --dir <folder>   custom download folder
download --open           download ke baad folder kholo
download --path           downloads folder ka path batao
download --version        version batao
download --no-color       plain text mode
download --no-anim        animation band karo

Env vars: DOWNLOAD_DIR, NO_COLOR, NO_BANNER, NO_ANIM, FORCE_COLOR"""


def main(argv=None):
    global NO_ANIM
    raw = list(sys.argv[1:] if argv is None else argv)
    if "--no-color" in raw:
        os.environ["NO_COLOR"] = "1"
    T.init_console()
    parser = argparse.ArgumentParser(
        prog="download", description="ANAMOL DOWNLOADER — har OS ke liye download command",
        epilog=HELP, formatter_class=argparse.RawDescriptionHelpFormatter, add_help=False)
    parser.add_argument("url", nargs="?", default="")
    parser.add_argument("-h", "--help", action="store_true")
    parser.add_argument("-v", "--version", action="store_true")
    parser.add_argument("--about", action="store_true")
    parser.add_argument("--history", action="store_true")
    parser.add_argument("--update", action="store_true")
    parser.add_argument("--path", action="store_true")
    parser.add_argument("--dir", default=None, metavar="FOLDER")
    parser.add_argument("--open", action="store_true")
    parser.add_argument("--no-color", action="store_true")
    parser.add_argument("--no-anim", action="store_true")
    a = parser.parse_args(argv)

    if a.no_anim or os.environ.get("NO_ANIM") == "1":
        NO_ANIM = True

    if a.help:
        print(HELP)
        return 0
    if a.version:
        print(f"ANAMOL DOWNLOADER {__version__} | {P.os_label()}")
        return 0
    if a.about:
        print(f"ANAMOL DOWNLOADER {__version__}\nOS: {P.os_label()}\n"
              f"Python: {sys.version.split()[0]}\nDownloads: {P.base_dir(a.dir)}\n"
              f"ffmpeg: {'yes' if P.has_ffmpeg() else 'no'}\n"
              f"yt-dlp: {'yes' if check_engine() else 'no'}")
        return 0
    if a.history or (a.url and not a.url.startswith("http") and a.url == "history"):
        show_history()
        return 0
    if a.update or (a.url and not a.url.startswith("http") and a.url == "update"):
        return do_update()
    if a.path:
        print(P.base_dir(a.dir))
        return 0
    if a.url and not a.url.startswith("http"):
        print(HELP)
        return 1

    T.banner()
    arg = a.url
    try:
        while True:
            job(arg, custom_dir=a.dir, open_after=a.open)
            arg = ""
            if input(f"\n{T.rgb(*T.GOLD)}🔁 Aur download karna hai? (h/n): {T.X}").strip().lower() != "h":
                print(T.shade("✨ Dhanyavaad! Phir milenge ✨"))
                return 0
    except (KeyboardInterrupt, EOFError):
        print(f"\033[?25h{T.X}\n⏹️ Roka gaya. Wahi link aur quality dein to resume hoga.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
