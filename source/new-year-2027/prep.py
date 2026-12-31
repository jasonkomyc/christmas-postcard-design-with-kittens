"""New Year 2027 card backgrounds, made from the scenes with the photos already placed (scenes/*_f.png, see frames.py).
Usage: python3 prep.py land|45|916 [haze 0..1]   (the card used 0)"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
import sys
from PIL import Image
import numpy as np
G=HERE+'/scenes/'; B=HERE+'/'
CREAM=np.array([250,244,234],np.float32)
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def haze(im,m):
    a=np.asarray(im).astype(np.float32); m=m[...,None].astype(np.float32)
    return Image.fromarray(np.clip(a*(1-m)+CREAM*m,0,255).round().astype('uint8'))
def grid(w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float32); return x/w,y/h
def load(n,size):
    a=np.asarray(Image.open(G+n).convert('RGB')).copy()
    a[:28,:28]=a[:28,28:56][:,::-1]   # cover a tiny stray mark in the top-left corner with the sky next to it
    return Image.fromarray(a).resize(size,Image.LANCZOS)
def land(k):
    im=load('Y2_f.png',(3600,2400))
    X,Y=grid(3600,2400); im=haze(im,k*(1-ss(X,.50,.66))*(1-ss(Y,.36,.50)))
    a=np.pad(np.asarray(im),((75,75),(75,75),(0,0)),mode='reflect')   # print bleed outside the trim
    Image.fromarray(a).save(B+'bg_land.jpg',quality=95,subsampling=0)
def p45(k):
    im=load('P45a_f.png',(2160,2700))
    X,Y=grid(2160,2700); im=haze(im,k*(1-ss(Y,.30,.42))); im.save(B+'bg_45.jpg',quality=95,subsampling=0)
def p916(k):
    im=load('P916a_f.png',(2160,3840))
    X,Y=grid(2160,3840); im=haze(im,k*(1-ss(Y,.30,.40))); im.save(B+'bg_916.jpg',quality=95,subsampling=0)
k=float(sys.argv[2]) if len(sys.argv)>2 else .0
{'land':land,'45':p45,'916':p916}[sys.argv[1]](k)
