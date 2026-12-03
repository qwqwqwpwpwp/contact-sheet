<p align="right"><a href="README.md">English</a> | <b>简体中文</b></p>

# contact-sheet

把几张静帧拼成一张带编号的缩略图总览，方便一次检查脸、发色、道具、左右是否画反。

只用 Pillow，不依赖 ffmpeg。

```powershell
python -I contact_sheet.py out.jpg stills/S01.png stills/S02.png ...
python -I contact_sheet.py out.jpg --dir stills S01 S02 S03      # 只写编号，自动补 .png
python -I contact_sheet.py out.jpg --dir stills --cols 4 --width 400 "S0*.png"   # 支持通配
```

依赖：Python 3.11+、Pillow。许可：MIT。
