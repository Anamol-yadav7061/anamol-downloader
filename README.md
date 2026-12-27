<p align="center">
  <img src="assets/banner.svg" alt="ANAMOL DOWNLOADER" width="800" />
</p>

<p align="center">
  🌐 <a href="README.hi.md">हिंदी में पढ़ें</a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="ANAMOL DOWNLOADER terminal demo" width="720" />
</p>

---

A terminal downloader built on yt-dlp.

## What it does

- Downloads videos as **MP4**, audio as **MP3**, or the **original file**
- **Auto-resume** when the connection drops
- Supports **playlists**
- Can save **subtitles** (English/Hindi)
- Shows download progress, speed, stats and history in the terminal

## Requirements

- Python 3.10 or newer
- ffmpeg
- Node.js or Deno

## Install

```bash
python anamol.py --install
```

Then reopen the terminal and type:

```bash
download
```

## Commands

| Command | What it does |
| --- | --- |
| `download` | Start the downloader and paste one or more links |
| `download <links>` | Download one or more links directly |
| `download stats` | Show how many files you downloaded and free space |
| `download history` | Show recent downloads |
| `download update` | Update yt-dlp |

## How to use

1. Run `download`.
2. Paste one or more links (separate multiple links with a space). If you press Enter with nothing typed, it tries the clipboard link.
3. Pick a format:
   - **MP4** — video (best / 1080p / 720p / 480p / 360p)
   - **MP3** — audio (320k / 192k / 128k)
   - **FILE** — original file as-is
4. For a playlist, it asks if you want the whole playlist. For MP4/MP3 it can also save subtitles (English/Hindi).
5. Wait for the download to finish. If the internet drops, it waits and resumes automatically.

```text
$ download https://example.com/video

▌ PASTE LINK(S)
▌ Space between links. Empty Enter = clipboard
> https://example.com/video

▌ TITLE     My Video
▌ CHANNEL   Creator

▌ CHOOSE:
  [1] MP4   [2] MP3   [3] FILE

▌ PROGRESS  [##########..........] 52%  104 MB / 200 MB  3.2 MB/s  ETA 00:30

▌ ✔ COMPLETE
▌ File      My Video.mp4
▌ Size      200.0 MB
▌ Folder    ~/Downloads/install/MP4
```

## Where files are saved

Files are saved in `Downloads/install` (inside your home folder), sorted into folders:

- `MP4/` — videos
- `MP3/` — audio
- `FILES/` — original files

## Testing status

Downloads were tested on Linux with a local test link only. Windows, macOS, Android (Termux) and iPhone (iSH) are untested.

## Note

Download only content you have the right to download.

## License

MIT — see [LICENSE](LICENSE).
