#!/usr/bin/env python3
"""Copy the rendered front page to MAKEFUN_OUTPUT_DIR (stdlib only)."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(DST_DIR, "entry.png"))
print("entry.png written to", DST_DIR)
