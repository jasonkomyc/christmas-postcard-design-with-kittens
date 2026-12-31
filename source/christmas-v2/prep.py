"""Christmas card v2 (snowy street) backgrounds.  Usage: python3 prep.py land|45|916"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys
from PIL import Image, ImageFilter, ImageDraw
import numpy as np
fmt=sys.argv[1]; G=f'{HERE}/scenes/'
CREAM=np.array([246,241,231],np.float32)
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def haze(im,m):
    a=np.asarray(im).astype(np.float32); m=m[...,None].astype(np.float32)
    n=np.random.default_rng(3).normal(0,1.2,a.shape[:2]+(1,)).astype(np.float32)
    return Image.fromarray(np.clip(a*(1-m)+(CREAM+n)*m,0,255).round().astype('uint8'))
def snow(im,n,seed,box,keep):
    """soft flakes only in the background; keep(x,y)=True protects the kittens"""
    W,H=im.size; r=np.random.default_rng(seed); u=W/2160 if W<H else W/3000
    for lo,hi,bl,al,cnt in((2,4,1.2,.75,n),(4,8,2.6,.6,n//2),(9,15,6,.42,n//5)):
        L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
        k=0
        while k<cnt:
            x=r.uniform(box[0],box[2]); y=r.uniform(box[1],box[3])
            if keep(x,y): continue
            k+=1; q=r.uniform(lo,hi)*u; X,Y=x*W,y*H; d.ellipse((X-q,Y-q*1.15,X+q,Y+q*1.15),fill=int(255*al*r.uniform(.6,1)))
        L=L.filter(ImageFilter.GaussianBlur(bl*u)); im.paste((255,255,255),(0,0),L)
    return im
def grid(w,h): 
    y,x=np.mgrid[0:h,0:w].astype(np.float32); return x/w,y/h
if fmt=='land':
    a=np.asarray(Image.open(G+'land.png').convert('RGB')); a=np.pad(a,((0,0),(400,0),(0,0)),mode='reflect')
    row=np.asarray(Image.fromarray(a[:60]).resize((a.shape[1],1),Image.BOX).filter(ImageFilter.GaussianBlur(0)))
    row=np.asarray(Image.fromarray(np.repeat(row,160,0)).filter(ImageFilter.GaussianBlur(30)))[80:81]
    up=np.repeat(row,342+160,0).astype(np.float32); k=np.linspace(1,0,160)[:,None,None]
    b=a[:160].astype(np.float32); up[342:]=up[342:]*(k*k*(3-2*k))+b*(1-k*k*(3-2*k))
    a=np.concatenate([np.clip(up,0,255).astype('uint8'),a[160:]],0)
    im=Image.fromarray(a).resize((3750,2550),Image.LANCZOS)
    X,Y=grid(3750,2550)
    left=1-ss(X,.20,.40)
    top=(1-ss(X,.44,.68))*(1-ss(Y,.20,.36))
    m=1-(1-.80*left)*(1-.74*top)
    im=haze(im,m)
    im=snow(im,150,11,(.36,.02,.995,.60),lambda x,y:(.50<x<.90 and y>.24))
elif fmt=='45':
    a=np.asarray(Image.open(G+'p45.png').convert('RGB')); p=144
    a=np.concatenate([np.repeat(a[:1],p,0),a[:-p]],0)
    w=round(a.shape[0]*.8); o=(a.shape[1]-w)//2; im=Image.fromarray(a[:,max(o,0):max(o,0)+w]).resize((2160,2700),Image.LANCZOS)
    X,Y=grid(2160,2700); im=haze(im,1-ss(Y,.41,.53)); im=snow(im,120,5,(.02,.30,.99,.72),lambda x,y:(.34<x<.88 and y>.49))
else:
    a=np.asarray(Image.open(G+'p916.png').convert('RGB')); p=480
    a=np.concatenate([np.repeat(a[:1],p,0),a[:-p]],0)
    im=Image.fromarray(a).resize((2160,3840),Image.LANCZOS)
    X,Y=grid(2160,3840); im=haze(im,1-ss(Y,.45,.565)); im=snow(im,130,8,(.02,.34,.99,.74),lambda x,y:(.27<x<.87 and y>.53))
im.save(f'{HERE}/bg_{fmt}.jpg',quality=95,subsampling=0)
