# Contributing

Contributions welcome! 🐍

## Local setup
```bash
git clone https://github.com/Anamol-yadav7061/anamol-downloader.git
cd anamol-downloader
python3 -m pip install -e .
download --about
```

## Guidelines
- Code Python 3.9+ compatible (no 3.10-only syntax).
- Keep every OS-specific call inside `anamol_dl/platform_utils.py`.
- Never assume Termux (`$PREFIX`, `pkg`, `termux-*`) or POSIX-only paths.
- Test `--help`, `--version`, `--path`, `--about` before opening a PR.
- Update `README.md` / `CHANGELOG.md` if you change behavior.

## Quick checks
```bash
python3 -m compileall -q anamol_dl bootstrap.py
python3 -m anamol_dl --help
bash -n install.sh
```
