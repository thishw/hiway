#!/bin/sh
# Render static/og/hiway-kit-{en,ko}.png from scripts/og-card.html with headless Chrome.
# Usage: CHROME=/path/to/chrome scripts/og-card.sh
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
chrome=${CHROME:-google-chrome}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp "$root/scripts/og-card.html" "$work/card.html"
ln -s "$root/static/fonts" "$work/fonts"
# Korean glyphs come from the self-hosted Pretendard subsets, declared as on the site.
sed 's#url(/fonts/#url(fonts/#' "$root/assets/css/pretendard.css" > "$work/pretendard.css"
sed -i.bak 's#<style>#<link rel="stylesheet" href="pretendard.css"><style>#' "$work/card.html"
for lang in en ko; do
  out="$root/static/og/hiway-kit-$lang.png"
  rm -f "$out"
  # Chrome sometimes exits non-zero on teardown after writing the file; the file is the check.
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --user-data-dir="$work/profile-$lang" --window-size=1200,630 --virtual-time-budget=3000 \
    --screenshot="$out" "file://$work/card.html#$lang" 2>/dev/null || true
  test -s "$out" || { echo "og-card: $out was not written" >&2; exit 1; }
done
