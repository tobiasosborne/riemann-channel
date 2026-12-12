"""GitHub serves raw HTML as text. Offer a deterministic, directly downloadable ZIP."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
files = ('index.html', 'summary/summary.html', 'paper/paper.html')
with ZipFile(root / 'design/riemann-channel-html.zip', 'w') as archive:
    for source in files:
        info = ZipInfo(Path(source).name, (2026, 12, 12, 0, 0, 0))
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        archive.writestr(info, (root / source).read_bytes(), ZIP_DEFLATED, 9)
