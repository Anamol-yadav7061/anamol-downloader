# ANAMOL Downloader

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

Run:

```
python anamol.py --install
```

Then reopen the terminal and type:

```
download
```

## Commands

| Command | What it does |
| --- | --- |
| `download <links>` | Download one or more links |
| `download stats` | Show how many files you have downloaded and free space |
| `download history` | Show recent downloads |
| `download update` | Update yt-dlp |

## Where files are saved

Files are saved in `Downloads/install` (inside your home folder), sorted into `MP4`, `MP3` and `FILES`.

## Testing status

Downloads were tested on Linux with a local test link only. Windows, macOS, Android (Termux) and iPhone (iSH) are untested.

## Note

Download only content you have the right to download.

## License

MIT — see [LICENSE](LICENSE).
