#!/usr/bin/env bash
# Liễu installer — https://github.com/DoTruong1/lieu
#
#   ./install.sh                 cài cho mọi công cụ tìm thấy trên máy
#   ./install.sh nvim vscode     chỉ cài các mục được nêu
#   ./install.sh --dry-run       xem sẽ làm gì, không thay đổi gì
#   ./install.sh --uninstall     gỡ những gì script đã cài
#
# Mục hỗ trợ: nvim vim vscode wezterm ghostty rex t3 chrome starship
# File được symlink từ repo, nên `git pull` là cập nhật theme.

set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG="${XDG_CONFIG_HOME:-$HOME/.config}"
ALL_TARGETS="nvim vim vscode wezterm ghostty rex t3 chrome starship"
DRY=0
UNINSTALL=0
TARGETS=""

# Màu ANSI (không dùng mã hex) để tự theo theme của terminal, sáng hay tối đều đọc rõ.
if [ -t 1 ] && [ -z "${NO_COLOR:-}" ]; then
  G=$'\033[32m'; B=$'\033[1;34m'; Y=$'\033[33m'; R=$'\033[31m'; D=$'\033[90m'; N=$'\033[0m'
else
  G=""; B=""; Y=""; R=""; D=""; N=""
fi

ok()   { printf '  %s✓%s %s\n' "$G" "$N" "$*"; }
skip() { printf '  %s·%s %s\n' "$D" "$N" "$*"; }
warn() { printf '  %s!%s %s\n' "$Y" "$N" "$*"; }
err()  { printf '  %s✗%s %s\n' "$R" "$N" "$*" >&2; }
section() { printf '\n%s%s%s\n' "$B" "$*" "$N"; }
has()  { command -v "$1" >/dev/null 2>&1; }
TILDE="~"
pretty() { printf '%s' "${1/#$HOME/$TILDE}"; }
run()  { if [ "$DRY" = 1 ]; then printf '    %s$ %s%s\n' "$D" "$*" "$N" >&2; else "$@"; fi; }

usage() { sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

# link SRC DEST: symlink, sao lưu file thật đang có ở DEST
link() {
  local src="$1" dest="$2"
  if [ "$UNINSTALL" = 1 ]; then
    if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$src" ]; then
      run rm "$dest"; ok "gỡ $(pretty "$dest")"
    else
      skip "$(pretty "$dest") không phải do Liễu cài"
    fi
    return
  fi
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$src" ]; then
    ok "$(pretty "$dest") (đã có)"; return
  fi
  run mkdir -p "$(dirname "$dest")"
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    local bak; bak="$dest.bak.$(date +%Y%m%d%H%M%S)"
    run mv "$dest" "$bak"; warn "sao lưu file cũ → $(pretty "$bak")"
  fi
  run ln -sfn "$src" "$dest"
  ok "$(pretty "$dest") → ${src#$REPO/}"
}

# Gỡ symlink tên cũ (Lieu.toml, Lieu-Sang…) do bản cài trước tạo ra
legacy() {
  local f
  for f in "$@"; do
    if [ -L "$f" ]; then
      case "$(readlink "$f")" in
        "$REPO"/*) run rm "$f"; ok "dọn tên cũ $(pretty "$f")" ;;
      esac
    fi
  done
}

detected() {
  case "$1" in
    nvim)     has nvim ;;
    vim)      has vim ;;
    vscode)   has code ;;
    wezterm)  has wezterm || [ -d /Applications/WezTerm.app ] ;;
    ghostty)  has ghostty || [ -d /Applications/Ghostty.app ] ;;
    rex)      has rex ;;
    t3)       has t3 ;;
    chrome)   [ -d "/Applications/Google Chrome.app" ] || has google-chrome || has chromium ;;
    starship) has starship ;;
  esac
}

do_nvim() {
  local f
  for f in lieu lieu-dark lieu-light; do link "$REPO/colors/$f.lua" "$CONFIG/nvim/colors/$f.lua"; done
  [ "$UNINSTALL" = 1 ] || skip "bật bằng: vim.cmd.colorscheme('lieu')  — tự theo nền; hoặc 'lieu-dark' / 'lieu-light'"
}

do_vim() {
  local f
  for f in lieu lieu-dark lieu-light; do link "$REPO/colors/$f.vim" "$HOME/.vim/colors/$f.vim"; done
  [ "$UNINSTALL" = 1 ] || skip "bật bằng: colorscheme lieu  (hoặc lieu-dark / lieu-light) trong ~/.vimrc"
}

do_vscode() {
  if [ "$UNINSTALL" = 1 ]; then
    run code --uninstall-extension personal.lieu-theme >/dev/null 2>&1 && ok "gỡ extension" || skip "extension chưa cài"
    return
  fi
  run "$REPO/tools/build-vsix.sh" >/dev/null
  run code --install-extension "$REPO/vscode/build/lieu-theme.vsix" --force >/dev/null 2>&1
  ok "extension: lieu-dark + lieu-light"
  skip "tự đổi theo hệ thống — thêm vào settings.json:"
  skip '  "window.autoDetectColorScheme": true,'
  skip '  "workbench.preferredDarkColorTheme": "lieu-dark",'
  skip '  "workbench.preferredLightColorTheme": "lieu-light"'
}

do_wezterm() {
  legacy "$CONFIG/wezterm/colors/Lieu.toml" "$CONFIG/wezterm/colors/Lieu-Sang.toml"
  link "$REPO/wezterm/colors/lieu-dark.toml" "$CONFIG/wezterm/colors/lieu-dark.toml"
  link "$REPO/wezterm/colors/lieu-light.toml" "$CONFIG/wezterm/colors/lieu-light.toml"
  [ "$UNINSTALL" = 1 ] || skip "config.color_scheme = 'lieu-dark'  (tự đổi sáng/tối: wezterm/wezterm.lua)"
}

do_ghostty() {
  legacy "$CONFIG/ghostty/themes/Lieu" "$CONFIG/ghostty/themes/Lieu-Sang"
  link "$REPO/ghostty/lieu-dark" "$CONFIG/ghostty/themes/lieu-dark"
  link "$REPO/ghostty/lieu-light" "$CONFIG/ghostty/themes/lieu-light"
  [ "$UNINSTALL" = 1 ] || skip "thêm vào config: theme = light:lieu-light,dark:lieu-dark"
}

do_rex() {
  if [ "$UNINSTALL" = 1 ]; then skip "Rex: gỡ theme trong Settings › Themes"; return; fi
  local f fail=0
  for f in lieu-dark lieu-light; do
    run rex do client.theme.import path="$REPO/ghostty/$f" >/dev/null 2>&1 || fail=1
  done
  if [ "$fail" = 0 ]; then
    run rex do client.setting.themes.dark.palette value=lieu-dark >/dev/null 2>&1 || true
    run rex do client.setting.themes.light.palette value=lieu-light >/dev/null 2>&1 || true
    ok "Rex: nhập lieu-dark + lieu-light"
  else
    warn "Rex chưa nhận lệnh (cần app đang mở và bật Remote Control)."
    skip "tự nhập: Settings › Themes › Import Theme → ghostty/lieu-dark, ghostty/lieu-light"
  fi
}

do_t3() {
  if [ "$UNINSTALL" = 1 ]; then
    run t3 theme clear >/dev/null 2>&1 || true
    run rm -f "${T3CODE_HOME:-$HOME/.t3}/userdata/themes/lieu.json"
    ok "T3 Code: gỡ theme lieu"
    return
  fi
  if run t3 theme set "$REPO/t3/lieu.json" >/dev/null 2>&1; then
    ok "T3 Code: theme Liễu (tự đổi sáng/tối)"
    skip "T3 chép file chứ không symlink: sau git pull, chạy lại ./install.sh t3"
  else
    warn "t3 theme set lỗi — tự nhập: Settings › Appearance › Import → t3/lieu.json"
  fi
}

do_chrome() {
  if [ "$UNINSTALL" = 1 ]; then skip "Chrome: Settings › Appearance › Theme › Reset to default"; return; fi
  ok "Chrome không cho script cài theme. Làm một lần:"
  skip "chrome://extensions → bật Developer mode → Load unpacked"
  skip "  tối:  $REPO/chrome"
  skip "  sáng: $REPO/chrome-light"
}

do_starship() {
  [ "$UNINSTALL" = 1 ] && return
  ok "Starship tự theo màu terminal — gợi ý style: starship/README.md"
}

# ---- main -------------------------------------------------------------------
for a in "$@"; do
  case "$a" in
    -n|--dry-run) DRY=1 ;;
    -u|--uninstall) UNINSTALL=1 ;;
    -h|--help) usage 0 ;;
    all) TARGETS="$ALL_TARGETS" ;;
    nvim|vim|vscode|wezterm|ghostty|rex|t3|chrome|starship) TARGETS="$TARGETS $a" ;;
    *) err "không biết mục: $a"; usage 1 ;;
  esac
done

AUTO=0
if [ -z "$TARGETS" ]; then TARGETS="$ALL_TARGETS"; AUTO=1; fi

printf '%sLiễu%s %s— %s%s\n' "$G" "$N" "$D" "$([ "$UNINSTALL" = 1 ] && echo gỡ cài đặt || echo cài đặt)" "$N"
[ "$DRY" = 1 ] && printf '%s(dry run: không thay đổi gì)%s\n' "$Y" "$N"

for t in $TARGETS; do
  section "$t"
  if [ "$UNINSTALL" = 0 ] && ! detected "$t"; then
    if [ "$AUTO" = 1 ]; then skip "không thấy trên máy, bỏ qua"; continue; fi
    warn "không thấy $t trên máy, vẫn cài file"
  fi
  "do_$t" || err "$t lỗi"
done
printf '\n%sXong.%s\n' "$G" "$N"
