<p align="center">
  <img src="assets/banner.svg" alt="ANAMOL DOWNLOADER" width="800" />
</p>

<p align="center">
  <b>Language / भाषा:</b>
  <a href="#english">English</a> · <a href="#hindi">हिंदी</a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="ANAMOL DOWNLOADER terminal demo" width="720" />
</p>

---

<a id="english"></a>

## English

A terminal downloader built on yt-dlp.

### What it does

- Downloads videos as **MP4**, audio as **MP3**, or the **original file**
- **Auto-resume** when the connection drops
- Supports **playlists**
- Can save **subtitles** (English/Hindi)
- Shows download progress, speed, stats and history in the terminal

### Requirements

- Python 3.10 or newer
- ffmpeg
- Node.js or Deno

### Install

```bash
python anamol.py --install
```

Then reopen the terminal and type:

```bash
download
```

### Commands

| Command | What it does |
| --- | --- |
| `download` | Start the downloader and paste one or more links |
| `download <links>` | Download one or more links directly |
| `download stats` | Show how many files you downloaded and free space |
| `download history` | Show recent downloads |
| `download update` | Update yt-dlp |

### How to use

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

### Where files are saved

Files are saved in `Downloads/install` (inside your home folder), sorted into folders:

- `MP4/` — videos
- `MP3/` — audio
- `FILES/` — original files

### Testing status

Downloads were tested on Linux with a local test link only. Windows, macOS, Android (Termux) and iPhone (iSH) are untested.

### Note

Download only content you have the right to download.

### License

MIT — see [LICENSE](LICENSE).

---

<a id="hindi"></a>

## हिंदी

[English](#english) पर वापस जाएँ

यह yt-dlp पर बना एक टर्मिनल डाउनलोडर है।

### यह क्या करता है

- वीडियो **MP4** में, ऑडियो **MP3** में, या **original file** जैसा है वैसा डाउनलोड करता है
- इंटरनेट कटने पर **अपने-आप resume** करता है
- **Playlist** सपोर्ट करता है
- **Subtitles** (English/Hindi) सेव कर सकता है
- टर्मिनल में डाउनलोड progress, speed, stats और history दिखाता है

### ज़रूरी चीज़ें

- Python 3.10 या उससे नया
- ffmpeg
- Node.js या Deno

### Install कैसे करें

```bash
python anamol.py --install
```

फिर terminal बंद करके दोबारा खोलें और टाइप करें:

```bash
download
```

### Commands

| Command | क्या करता है |
| --- | --- |
| `download` | डाउनलोडर शुरू करें और एक या ज़्यादा लिंक पेस्ट करें |
| `download <links>` | एक या ज़्यादा लिंक सीधे डाउनलोड करें |
| `download stats` | कितनी files डाउनलोड हुईं और free space दिखाता है |
| `download history` | हाल की downloads दिखाता है |
| `download update` | yt-dlp अपडेट करता है |

### कैसे इस्तेमाल करें

1. `download` चलाएँ।
2. एक या ज़्यादा लिंक पेस्ट करें (कई लिंक हों तो space से अलग करें)। अगर खाली Enter दबाएँगे तो clipboard का लिंक लेने की कोशिश होगी।
3. Format चुनें:
   - **MP4** — वीडियो (best / 1080p / 720p / 480p / 360p)
   - **MP3** — ऑडियो (320k / 192k / 128k)
   - **FILE** — original file जैसी है वैसी
4. Playlist हो तो यह पूछेगा कि पूरी playlist डाउनलोड करनी है या नहीं। MP4/MP3 में subtitles (English/Hindi) भी सेव हो सकती हैं।
5. डाउनलोड पूरा होने तक इंतज़ार करें। इंटरनेट गया तो यह रुककर अपने-आप फिर से शुरू कर देगा।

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

### Files कहाँ सेव होती हैं

Files आपके home folder के अंदर `Downloads/install` में सेव होती हैं, इस तरह:

- `MP4/` — वीडियो
- `MP3/` — ऑडियो
- `FILES/` — original files

### Testing status

Downloads सिर्फ Linux पर एक local test link के साथ test हुई हैं। Windows, macOS, Android (Termux) और iPhone (iSH) untested हैं।

### Note

सिर्फ वही content डाउनलोड करें जिसे डाउनलोड करने का आपको अधिकार है।

### License

MIT — देखें [LICENSE](LICENSE)।
