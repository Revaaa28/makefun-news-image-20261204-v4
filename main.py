#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into the grader output directory.

Stdlib only — the grader runtime has no PIL. The image itself is drawn
by draw.py at build time and committed as entry.png next to this file.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))
print("copied", SRC, "->", os.path.join(OUT_DIR, "entry.png"))
