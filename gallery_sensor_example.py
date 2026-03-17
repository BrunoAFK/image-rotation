#!/usr/bin/env python3
"""Primjer skripte za Home Assistant command_line sensor.

Vraća listu PNG slika po folderima i osnovni metadata payload.
"""

import glob
import json
import os
import re
import struct
import sys

BASE_DIR = "/config/www/photo_rotation"
CATEGORIES = ["home", "work", "shopping", "outside", "sleep"]


def png_size(path):
    try:
        with open(path, "rb") as f:
            data = f.read(24)
        if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
            return None, None
        return struct.unpack(">II", data[16:24])
    except Exception:
        return None, None


def orientation(width, height):
    if not width or not height:
        return "unknown", None
    ratio = float(width) / float(height)
    if ratio < 0.9:
        return "portrait", round(ratio, 3)
    if ratio > 1.1:
        return "landscape", round(ratio, 3)
    return "square", round(ratio, 3)


def main():
    person = (sys.argv[1] if len(sys.argv) > 1 else "person_a").strip().lower()
    if not re.fullmatch(r"[a-z0-9_]+", person):
        person = "person_a"

    base_dir_real = os.path.realpath(BASE_DIR)
    base = os.path.realpath(os.path.join(BASE_DIR, person))
    if os.path.commonpath([base_dir_real, base]) != base_dir_real:
        person = "person_a"
        base = os.path.realpath(os.path.join(BASE_DIR, person))

    payload = {}

    for category in CATEGORIES:
        paths = sorted(glob.glob(os.path.join(base, category, "*.png")))
        names = [os.path.basename(p) for p in paths]

        payload[category] = ",".join(names) + ("," if names else "")

        meta = {}
        for path, name in zip(paths, names):
            w, h = png_size(path)
            kind, ratio = orientation(w, h)
            meta[name] = {"orientation": kind, "ratio": ratio, "w": w, "h": h}
        payload[f"{category}_meta"] = meta

    print(json.dumps(payload, ensure_ascii=False))


if __name__ == "__main__":
    main()
