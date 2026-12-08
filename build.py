"""Inline Leaflet into src.html -> index.html (one self-contained file)."""
from pathlib import Path
here = Path(__file__).parent
src = (here / "src.html").read_text(encoding="utf-8")
css = (here / "vendor/leaflet.css").read_text(encoding="utf-8")
js = (here / "vendor/leaflet.js").read_text(encoding="utf-8")
assert "</script" not in js.lower() and "</style" not in css.lower()
assert src.count("/*LEAFLET_CSS*/") == 1 and src.count("/*LEAFLET_JS*/") == 1
out = src.replace("/*LEAFLET_CSS*/", css).replace("/*LEAFLET_JS*/", js)
(here / "index.html").write_text(out, encoding="utf-8")
print("index.html", len(out.encode()), "bytes")
