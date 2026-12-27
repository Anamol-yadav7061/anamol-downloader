<p align="center">
  <img src="assets/banner.svg" alt="ANAMOL DOWNLOADER" width="800" />
</p>

<p align="center">
  🌐 <a href="README.md">Read in English</a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="ANAMOL DOWNLOADER terminal demo" width="720" />
</p>

---

यह yt-dlp पर बना एक टर्मिनल डाउनलोडर है।

## यह क्या करता है

- वीडियो **MP4** में, ऑडियो **MP3** में, या **original file** जैसा है वैसा डाउनलोड करता है
- इंटरनेट कटने पर **अपने-आप resume** करता है
- **Playlist** सपोर्ट करता है
- **Subtitles** (English/Hindi) सेव कर सकता है
- टर्मिनल में डाउनलोड progress, speed, stats और history दिखाता है

## ज़रूरी चीज़ें

- Python 3.10 या उससे नया
- ffmpeg
- Node.js या Deno

## Install कैसे करें

```bash
python anamol.py --install
```

फिर terminal बंद करके दोबारा खोलें और टाइप करें:

```bash
download
```

## Commands

| Command | क्या करता है |
| --- | --- |
| `download` | डाउनलोडर शुरू करें और एक या ज़्यादा लिंक पेस्ट करें |
| `download <links>` | एक या ज़्यादा लिंक सीधे डाउनलोड करें |
| `download stats` | कितनी files डाउनलोड हुईं और free space दिखाता है |
| `download history` | हाल की downloads दिखाता है |
| `download update` | yt-dlp अपडेट करता है |

## कैसे इस्तेमाल करें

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

## Files कहाँ सेव होती हैं

Files आपके home folder के अंदर `Downloads/install` में सेव होती हैं, इस तरह:

- `MP4/` — वीडियो
- `MP3/` — ऑडियो
- `FILES/` — original files

## Testing status

Downloads सिर्फ Linux पर एक local test link के साथ test हुई हैं। Windows, macOS, Android (Termux) और iPhone (iSH) untested हैं।

## Note

सिर्फ वही content डाउनलोड करें जिसे डाउनलोड करने का आपको अधिकार है।

## License

MIT — देखें [LICENSE](LICENSE)।
