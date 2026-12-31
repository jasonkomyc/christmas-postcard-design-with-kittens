"""Christmas card v1, landscape background.  Usage: python3 prep.py [shift_px]   (the card used 110)"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys
from PIL import Image, ImageFilter
c=Image.open(f'{HERE}/scenes/c.png').convert('RGB')
# landscape incl. bleed 1875x1275 @2x
W,H=3750,2550; h=H; w=round(c.width*h/c.height); L=c.resize((w,h),Image.LANCZOS)
shift=int(sys.argv[1]) if len(sys.argv)>1 else 0
canvas=Image.new('RGB',(W,H)); 
if shift: 
    strip=L.crop((0,0,40,h)).filter(ImageFilter.GaussianBlur(12)).resize((shift+4,h)); canvas.paste(strip,(0,0))
canvas.paste(L,(shift,0)); canvas.save(f'{HERE}/bg_land.jpg',quality=95,subsampling=0)
