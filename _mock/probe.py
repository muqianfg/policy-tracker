
import sys
try:
    from PIL import Image, ImageDraw, ImageFont
    print("PIL ok", Image.__version__ if hasattr(Image,'__version__') else "")
except Exception as e:
    print("PIL fail", e)
import os
for f in ["msyh.ttc","msyhbd.ttc","simhei.ttf","simsun.ttc","SourceHanSansSC-Bold.otf","NotoSerifSC-Bold.otf"]:
    p = os.path.join(r"C:\Windows\Fonts", f)
    print(f, os.path.exists(p))
