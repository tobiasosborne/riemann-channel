#!/usr/bin/env bash
# Debian fonts-ebgaramond-extra and fonts-inter. Retain the accompanying notices.
set -eu
cd "$(dirname "$0")"
subset() {
    uv run --quiet --no-project --python /usr/bin/python3 --with fonttools --with brotli pyftsubset "$1" --output-file="$2.woff2" --flavor=woff2 --layout-features='*' --no-hinting --unicodes='U+0000-017F,U+0300-036F,U+0370-03FF,U+2000-206F,U+2070-209F,U+2100-22FF,U+25A0-25FF'
}
subset /usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf roman
subset /usr/share/fonts/truetype/ebgaramond/EBGaramond12-Italic.ttf italic
subset /usr/share/fonts/opentype/inter/Inter-Medium.otf labels
uv run --quiet --no-project --python /usr/bin/python3 --with fonttools --with brotli python - <<'PY'
from fontTools.ttLib import TTFont
f = TTFont('/usr/share/texlive/texmf-dist/fonts/opentype/public/garamond-math/Garamond-Math.otf')
print(f['name'].getDebugName(0))
f.flavor='woff2'
f.save('math.woff2')
PY
