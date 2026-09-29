"""Genera assets/*.svg desde src/*.svg incrustando las imágenes del tribal en base64.
GitHub muestra los SVG como <img>, así que no pueden cargar archivos externos: todo va embebido.
Uso: python3 build.py
"""
import base64
from pathlib import Path

root = Path(__file__).parent

def data_uri(name):
    mime = "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode((root / "assets" / name).read_bytes()).decode()

images = {
    "{{TRIBAL_TOP}}": data_uri("tribal-top.jpg"),
    "{{TRIBAL_BOTTOM}}": data_uri("tribal-bottom.jpg"),
    "{{TUX}}": data_uri("tux.png"),
}

for src in (root / "src").glob("*.svg"):
    svg = src.read_text(encoding="utf-8")
    for key, value in images.items():
        svg = svg.replace(key, value)
    (root / "assets" / src.name).write_text(svg, encoding="utf-8")
    print("ok ->", "assets/" + src.name)
