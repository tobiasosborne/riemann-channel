#!/usr/bin/env bash
# Render a plate (an HTML fragment written to the published-page contract) to a PNG.
# usage: tools/shoot.sh <plate.html> <out.png> [width=1400] [height=2400] [light|dark]
set -euo pipefail
src=$(realpath "$1"); out=$(realpath -m "$2"); w=${3:-1400}; h=${4:-2400}; theme=${5:-light}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
{
  printf '<!doctype html><html data-theme="%s"><head><meta charset="utf-8">' "$theme"
  printf '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
  printf '<style>:root{color-scheme:light}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%%}[hidden]{display:none!important}</style>'
  printf '</head><body>'
  cat "$src"
  printf '</body></html>'
} > "$tmp/page.html"
google-chrome --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader --hide-scrollbars --no-first-run \
  --user-data-dir="$tmp/profile" --window-size="$w,$h" --virtual-time-budget=${SHOOT_BUDGET_MS:-6000} \
  --screenshot="$out" "file://$tmp/page.html" >/dev/null 2>&1
echo "$out"
