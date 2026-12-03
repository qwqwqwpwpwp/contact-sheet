<p align="right"><b>English</b> | <a href="README.zh-CN.md">简体中文</a></p>

# contact-sheet

Tile a set of stills into one contact sheet with a label on each, so you can check faces, hair color, props and mirrored images at a glance.

Uses Pillow only; no ffmpeg needed.

```powershell
python -I contact_sheet.py out.jpg stills/S01.png stills/S02.png ...
python -I contact_sheet.py out.jpg --dir stills S01 S02 S03      # IDs only; .png is added
python -I contact_sheet.py out.jpg --dir stills --cols 4 --width 400 "S0*.png"   # wildcards work
```

Requirements: Python 3.11+, Pillow. License: MIT.
