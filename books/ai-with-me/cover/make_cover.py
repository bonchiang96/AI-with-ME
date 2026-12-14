#!/usr/bin/env python3
"""Render a Book cover from its text-free art and its cover.json settings.

Usage: python3 make_cover.py [path/to/cover.json]

cover.json holds every editable part of the cover. To change or add text, edit
cover.json and run this script again. Needs ffmpeg and macOS system fonts.

Settings:
  art, output       Art file (no text) and the PNG to write, relative to cover.json.
  width, height     Output size in pixels.
  color             Text and line colour.
  title             Book title, centred.
  rule              Thin line under the title. show: true or false.
  edition           Level label under the line, such as "ADVANCED · MEDIA".
                    An empty text leaves the slot empty (the Base Book).
  language          Language label, such as "中英", "EN" or "中文".
                    position: "corner" (framed tag, bottom right),
                    "second-line" (small line under the edition label),
                    "top-edge" (small line above the title) or "none".
  author            Author name, centred.
"""
import json
import os
import subprocess
import sys
import tempfile

LATIN_FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
CJK_FONT = "/System/Library/Fonts/Supplemental/Songti.ttc"


def font_for(text):
    return CJK_FONT if any("⺀" <= ch <= "鿿" for ch in text) else LATIN_FONT


def main():
    cfg_path = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "cover.json")
    base = os.path.dirname(cfg_path)
    with open(cfg_path, encoding="utf-8") as f:
        c = json.load(f)

    w, h, color = c["width"], c["height"], c.get("color", "white")
    tmp = tempfile.mkdtemp()
    filters = [f"scale={w}:{h}"]

    def text(value, size, y, x="(w-text_w)/2"):
        path = os.path.join(tmp, f"t{len(filters)}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(value)
        filters.append(
            f"drawtext=fontfile={font_for(value)}:textfile={path}:"
            f"fontsize={size}:fontcolor={color}:x={x}:y={y}"
        )

    t = c["title"]
    text(t["text"], t["size"], t["y"])

    r = c.get("rule", {})
    if r.get("show"):
        rx = (w - r["width"]) // 2
        filters.append(
            f"drawbox=x={rx}:y={r['y']}:w={r['width']}:h={r['thickness']}:color={color}:t=fill"
        )

    e = c.get("edition", {})
    if e.get("text"):
        text(e["text"], e["size"], e["y"])

    lang = c.get("language", {})
    pos = lang.get("position", "none")
    if lang.get("text") and pos != "none":
        size = lang["size"]
        if pos == "corner":
            bw, bh = 180, 80
            bx, by = w - bw - 90, c["author"]["y"] - 25
            filters.append(f"drawbox=x={bx}:y={by}:w={bw}:h={bh}:color={color}:t=2")
            text(lang["text"], size, f"{by}+({bh}-text_h)/2", f"{bx}+({bw}-text_w)/2")
        elif pos == "second-line":
            text(lang["text"], round(size * 0.9), e["y"] + e["size"] + 20)
        elif pos == "top-edge":
            text(lang["text"], round(size * 0.8), t["y"] - 130)
        else:
            sys.exit(f"Unknown language position: {pos}")

    a = c["author"]
    text(a["text"], a["size"], a["y"])

    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y",
         "-i", os.path.join(base, c["art"]),
         "-vf", ",".join(filters),
         os.path.join(base, c["output"])],
        check=True,
    )
    print(os.path.join(base, c["output"]))


if __name__ == "__main__":
    main()
