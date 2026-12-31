"""Christmas card v1, 4:5 and 9:16 backgrounds.
Usage: python3 prep2.py 916   |   python3 prep2.py 45 <x> <y> <w> <wall_y>   (the card used: 45 0 -50 3634 1100)"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys
from PIL import Image, ImageFilter
import numpy as np
fmt=sys.argv[1]
TGT=np.array([232,225,213],np.float32)
def smooth_wall(im, y1, feather, tgt=TGT):
    """Flatten tone seams in the empty wall above y1 and bring it to the landscape card's cream."""
    W,H=im.size; a=np.asarray(im).astype(np.float32)
    small=im.crop((0,0,W,y1+feather)).resize((96,64),Image.BOX).filter(ImageFilter.GaussianBlur(7)).resize((W,y1+feather),Image.BICUBIC)
    b=a.copy(); b[:y1+feather]=np.asarray(small).astype(np.float32)
    n=np.random.default_rng(7).normal(0,1.3,(H,W,1)).astype(np.float32)
    m=np.ones((H,1,1),np.float32); m[y1+feather:]=0; m[y1:y1+feather,0,0]=np.linspace(1,0,feather)
    out=a*(1-m)+(b+n)*m
    wall=out[:y1].reshape(-1,3).mean(0); g=1+(tgt/wall-1)*0.9
    return Image.fromarray(np.clip(out*g,0,255).round().astype('uint8'))
if fmt=='916':
    s=Image.open(f'{HERE}/scenes/s1.png').convert('RGB')
    w=2700; h=round(w*16/9); x=round(0.506*3060-w/2); y=round(4624-0.922*h)
    im=s.crop((x,y,x+w,y+h)).resize((2160,3840),Image.LANCZOS)
    im=smooth_wall(im,1500,260); im.save(f'{HERE}/bg_916.jpg',quality=95,subsampling=0)
else:
    p=Image.open(f'{HERE}/scenes/p45b.png').convert('RGB'); x,y,w=map(int,sys.argv[2:5]); h=round(w*1.25)
    if y<0:
        q=Image.new('RGB',(p.width,p.height-y)); q.paste(p.crop((0,0,p.width,60)).resize((p.width,-y+4)),(0,0)); q.paste(p,(0,-y)); p=q; y=0
    im=p.crop((x,y,x+w,y+h)).resize((2160,2700),Image.LANCZOS)
    im=smooth_wall(im,int(sys.argv[5]),180); im.save(f'{HERE}/bg_45.jpg',quality=95,subsampling=0)
