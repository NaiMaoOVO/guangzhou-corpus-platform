from pathlib import Path
import shutil

repo_root = Path(__file__).resolve().parents[1]
site_root = repo_root / "site"
html_path = site_root / "index.html"
asset_dir = site_root / "网页文件"
overrides_dir = Path(__file__).resolve().parent

for filename in ("directory-scroll.css", "directory-scroll.js"):
    shutil.copy2(overrides_dir / filename, asset_dir / filename)

html = html_path.read_text(encoding="utf-8")
style_link = '<link rel="stylesheet" href="网页文件/styles.css">'
style_override = (
    style_link
    + '\n  <link rel="stylesheet" href="网页文件/directory-scroll.css">'
)
script = '<script defer src="网页文件/app.js"></script>'
script_override = (
    script
    + '\n  <script defer src="网页文件/directory-scroll.js"></script>'
)

if "directory-scroll.css" not in html:
    html = html.replace(style_link, style_override, 1)
if "directory-scroll.js" not in html:
    html = html.replace(script, script_override, 1)

html_path.write_text(html, encoding="utf-8")
