#!/usr/bin/env bash
# NexusNet Sub — one-line or offline installer
#   Online : bash <(curl -fsSL https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/Themes/install.sh)
#   Offline: unzip NexusNet-Sub.zip && cd NexusNet-Sub && sudo bash install.sh
# Installs the `nxt-sub` command, keeps a local copy of the themes for offline use
# and opens the menu. Extra args are passed through:
#   sudo bash install.sh install both
set -euo pipefail
[[ ${EUID} -eq 0 ]] || { echo "run as root:  sudo bash install.sh"; exit 1; }

LIB_DIR="${NXT_LIB:-/usr/local/share/nxt-sub}"
# Folder of this script (when it is a real file next to nxt-sub)
SRC_DIR=""
_self="${BASH_SOURCE[0]:-}"
if [[ -n "$_self" && "$_self" != /dev/fd/* && "$_self" != /proc/self/fd/* && -f "$_self" ]]; then
  SRC_DIR="$(cd "$(dirname "$_self")" 2>/dev/null && pwd || true)"
fi

tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
valid_nxt(){ [[ -s "$1" ]] && head -1 "$1" | grep -q '^#!/usr/bin/env bash' && bash -n "$1"; }

have_curl=0; have_wget=0
command -v curl >/dev/null 2>&1 && have_curl=1
command -v wget >/dev/null 2>&1 && have_wget=1
download(){ # download <url> <dest>
  if (( have_curl )); then curl -fsSL --retry 3 --connect-timeout 15 --max-time 90 "$1" -o "$2"
  elif (( have_wget )); then wget -q -T 90 -O "$2" "$1"
  else return 2; fi
}

if [[ -n "$SRC_DIR" && -f "$SRC_DIR/nxt-sub" ]] && valid_nxt "$SRC_DIR/nxt-sub"; then
  cp -f "$SRC_DIR/nxt-sub" "$tmp"
  echo "using bundled nxt-sub from $SRC_DIR"
else
  (( have_curl || have_wget )) || { echo "need curl or wget"; exit 1; }
  REFS=()
  if [[ -n "${NXT_BASE:-}" ]]; then REFS=("${NXT_BASE%/}")
  elif [[ -n "${NXT_REF:-}" ]]; then REFS=("https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/${NXT_REF}")
  else REFS=("https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/Themes" "https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/Template" "https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/main" "https://raw.githubusercontent.com/SiNaKeEn/NexusNet-Sub/master"); fi
  got=0
  for b in "${REFS[@]}"; do
    echo "downloading nxt-sub from $b"
    if download "$b/nxt-sub" "$tmp" && valid_nxt "$tmp"; then got=1; break; fi
    : > "$tmp"
  done
  (( got )) || { echo "download failed — check your network or run install.sh from the extracted zip folder"; exit 1; }
fi

install -m 755 "$tmp" /usr/local/bin/nxt-sub
cp -f /usr/local/bin/nxt-sub /usr/bin/nxt-sub 2>/dev/null || true

# Keep the themes that ship with the zip so `nxt-sub install` also works offline later.
if [[ -n "$SRC_DIR" && -d "$SRC_DIR" ]]; then
  mkdir -p "$LIB_DIR"
  for f in nxt-sub xui-nexusnet.html pasarguard-nexusnet.html SHA256SUMS; do
    if [[ -f "$SRC_DIR/$f" ]]; then install -m 644 "$SRC_DIR/$f" "$LIB_DIR/$f"; fi
  done
  if [[ -f "$LIB_DIR/nxt-sub" ]]; then chmod 755 "$LIB_DIR/nxt-sub"; fi
fi

echo "nxt-sub $(/usr/local/bin/nxt-sub version) installed"
exec /usr/local/bin/nxt-sub "$@"
