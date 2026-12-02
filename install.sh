#!/bin/sh
# Install (or update) wsldu: a single file in ~/.local/bin, only python3 needed.
#   curl -fsSL https://raw.githubusercontent.com/koffijoel/wsldu/main/install.sh | sh
set -eu
REPO="${WSLDU_REPO:-koffijoel/wsldu}"
DEST="${WSLDU_DEST:-$HOME/.local/bin}"
URL="https://github.com/$REPO/releases/latest/download"

command -v python3 >/dev/null 2>&1 || { echo "wsldu needs python3: sudo apt install python3" >&2; exit 1; }
fetch() { if command -v curl >/dev/null 2>&1; then curl -fsSL "$1" -o "$2"; else wget -qO "$2" "$1"; fi; }

# Ask the API for the exact tag: the releases/latest/download redirect can lag behind a new release.
tag=$(fetch "https://api.github.com/repos/$REPO/releases/latest" - 2>/dev/null \
  | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p' | head -n 1) || tag=""
[ -n "$tag" ] && URL="https://github.com/$REPO/releases/download/$tag"

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
echo "Downloading wsldu from github.com/$REPO ..."
fetch "$URL/wsldu.pyz" "$tmp/wsldu.pyz"
fetch "$URL/wsldu.pyz.sha256" "$tmp/wsldu.pyz.sha256"
(cd "$tmp" && sha256sum -c wsldu.pyz.sha256 >/dev/null) || { echo "Checksum mismatch, aborting." >&2; exit 1; }
python3 "$tmp/wsldu.pyz" --version >/dev/null

mkdir -p "$DEST"
install -m 755 "$tmp/wsldu.pyz" "$DEST/wsldu"
echo "Installed: $DEST/wsldu ($("$DEST/wsldu" --version))"
case ":$PATH:" in
  *":$DEST:"*) ;;
  *) echo "Add it to your PATH:  echo 'export PATH=\"$DEST:\$PATH\"' >> ~/.bashrc && . ~/.bashrc" ;;
esac
echo "Run:  wsldu        (terminal UI)"
echo "      wsldu --web  (web UI)"
