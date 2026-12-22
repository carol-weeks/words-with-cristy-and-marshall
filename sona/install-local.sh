#!/usr/bin/env bash
# Install Words with Cristy & Marshall for just you on Sona.
# Run: sona/install-local.sh        It appears in the menu under Games.
# To remove it: sona/install-local.sh remove
# Your players, grades and scores stay in ~/.local/share/SonaGroop/WordFun.
set -euo pipefail
cd "$(dirname "$0")/.."
SHARE=${XDG_DATA_HOME:-$HOME/.local/share}
LINK=$SHARE/word-fun/app
if [ "${1:-}" = remove ]; then
  rm -f "$LINK" "$SHARE/applications/word-fun.desktop"
  echo "Words with Cristy & Marshall removed from the menu. Your progress is kept."
  exit 0
fi
mkdir -p "$SHARE/word-fun" "$SHARE/applications"
echo "Building Words with Cristy & Marshall..."
nix-build default.nix -o "$LINK" >/dev/null
sed "s|^Exec=.*|Exec=$LINK/bin/word-fun|" sona/word-fun.desktop > "$SHARE/applications/word-fun.desktop"
command -v update-desktop-database >/dev/null && update-desktop-database "$SHARE/applications" 2>/dev/null || true
echo "Words with Cristy & Marshall installed. Find it in the menu under Games."
