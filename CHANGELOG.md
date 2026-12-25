# Changelog

## [2.0.0] - 2026-12-25

### Added
- Full cross-platform support: Termux (Android), Windows, Linux (Kali/Ubuntu/Fedora/Arch/Alpine), macOS, WSL.
- `bootstrap.py` universal Python installer (works with `python3 bootstrap.py` on any OS).
- `install.sh` rewritten with POSIX shebang, OS/package-manager detection and `curl | bash` support.
- `install.bat` and `install.ps1` for Windows (with winget Python hint and PATH setup).
- Python package (`pyproject.toml`) exposing `download` and `anamol-dl` console commands.
- `python -m anamol_dl` module entry point.
- `--dir`, `--open`, `--path`, `--about`, `--version`, `--no-color`, `--no-anim` flags.
- `DOWNLOAD_DIR`, `NO_COLOR`, `NO_ANIM`, `NO_BANNER`, `FORCE_COLOR` environment variables.
- Windows ANSI/UTF-8 console initialization and pure-ASCII fallback for legacy terminals.
- Graceful degradation when `ffmpeg` or `node` is unavailable.
- Full README, CONTRIBUTING, LICENSE and CHANGELOG.

### Changed
- All `termux-*` calls are guarded and only run inside Termux.
- `~/storage/downloads` logic is now OS-aware (`XDG_DOWNLOAD_DIR` on Linux, `~/Downloads` on Windows/macOS).
- Download engine import is lazy so `--help` / `--version` / `--path` work without `yt-dlp`.
- Retry loop also handles unexpected network/SSL exceptions.
