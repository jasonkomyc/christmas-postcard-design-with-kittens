"""Put the real team photos into the green placeholder frames of a generated scene.
usage: frames.py <scene.png> <out.png> [debug.jpg]"""
import sys, cv2, numpy as np
import os
SRC=os.path.dirname(os.path.abspath(__file__))+'/photos/'
MAT=(232,238,241)  # BGR warm paper white for the strip's mat

def green_mask(bgr):
    b,g,r=[bgr[...,i].astype(np.int32) for i in range(3)]
    m=(g>120)&(g>r*1.45)&(g>b*1.45)&((g-np.maximum(r,b))>60)
    return m.astype(np.uint8)*255

def quad(cnt):
    hull=cv2.convexHull(cnt); per=cv2.arcLength(hull,True)
    for e in np.linspace(0.01,0.12,45):
        ap=cv2.approxPolyDP(hull,e*per,True)
        if len(ap)==4: break
    else:
        ap=cv2.boxPoints(cv2.minAreaRect(hull)).reshape(-1,1,2)
    p=ap.reshape(-1,2).astype(np.float32)
    c=p.mean(0); ang=np.arctan2(p[:,1]-c[1],p[:,0]-c[0]); p=p[np.argsort(ang)]  # clockwise from -pi
    # start at top-left = smallest x+y
    i=np.argmin(p.sum(1)); p=np.roll(p,-i,0)
    return p  # TL,TR,BR,BL

def refine(q,mask):
    """fit each side as a line through the mask's edge pixels for sub-pixel accurate corners"""
    cnts,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); pts=max(cnts,key=cv2.contourArea).reshape(-1,2).astype(np.float32)
    lines=[]
    for i in range(4):
        a,b=q[i],q[(i+1)%4]; d=b-a; L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]])
        t=(pts-a)@d; s=(pts-a)@n
        sel=(t>L*.12)&(t<L*.88)&(np.abs(s)<max(6,L*.04))
        if sel.sum()<10: lines.append((a,d)); continue
        vx,vy,x0,y0=cv2.fitLine(pts[sel],cv2.DIST_HUBER,0,0.01,0.01).ravel(); lines.append((np.array([x0,y0]),np.array([vx,vy])))
    out=[]
    for i in range(4):
        (p1,d1),(p2,d2)=lines[i-1],lines[i]
        A=np.array([d1,-d2]).T
        try: t=np.linalg.solve(A,p2-p1); out.append(p1+t[0]*d1)
        except np.linalg.LinAlgError: out.append(q[i])
    return np.array(out,np.float32)

def fit(img,ar,mode,anchor=(.5,.5)):
    h,w=img.shape[:2]
    if mode=='cover':
        if w/h>ar: nw=round(h*ar); x=round((w-nw)*anchor[0]); return img[:,x:x+nw]
        nh=round(w/ar); y=round((h-nh)*anchor[1]); return img[y:y+nh]
    # contain on mat
    if w/h>ar: H=round(w/ar); W=w
    else: W=round(h*ar); H=h
    pad=round(.045*min(W,H)); W+=2*pad if w/h<=ar else 0; 
    c=np.full((max(H,h+2*pad),max(W,w+2*pad),3),MAT,np.uint8); H2,W2=c.shape[:2]
    # keep the target aspect exactly
    if W2/H2>ar: H2=round(W2/ar)
    else: W2=round(H2*ar)
    c=np.full((H2,W2,3),MAT,np.uint8); y=(H2-h)//2; x=(W2-w)//2
    # soft drop shadow under the strip
    sh=np.zeros((H2,W2),np.float32); sh[y+6:y+h+10,x+4:x+w+8]=.28; sh=cv2.GaussianBlur(sh,(0,0),7)
    c=(c*(1-sh[...,None])).astype(np.uint8); c[y:y+h,x:x+w]=img
    return c

PHOTOS={'mall':('team_mall.png','cover',(.62,.6)),'red':('team_red.png','cover',(.5,.3)),'bday':('team_bday.png','cover',(.47,.5)),'strip':('strip_trim.png','contain',(.5,.5))}

def main(scene,out,dbg=None,order=None):
    im=cv2.imread(scene); H,W=im.shape[:2]; m=green_mask(im)
    k=max(3,round(W/1200)|1); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((k,k),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((k*3,k*3),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    comps=[i for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>W*H*0.0008]
    comps.sort(key=lambda i:cen[i][0]); print('green areas:',len(comps))
    info=[]
    for i in comps:
        cm=(lab==i).astype(np.uint8)*255; cnt=max(cv2.findContours(cm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],key=cv2.contourArea)
        q=refine(quad(cnt),cm)
        w=(np.linalg.norm(q[1]-q[0])+np.linalg.norm(q[2]-q[3]))/2; h=(np.linalg.norm(q[3]-q[0])+np.linalg.norm(q[2]-q[1]))/2
        fill=st[i,cv2.CC_STAT_AREA]/max(cv2.contourArea(q.reshape(-1,1,2)),1)
        info.append(dict(q=q,w=w,h=h,mask=cm,fill=fill)); print(f'  quad w={w:.0f} h={h:.0f} ar={w/h:.2f} fill={fill:.3f} corners={q.round().astype(int).tolist()}')
    if order is None:
        order=[None]*len(info); land=[j for j,f in enumerate(info) if f['w']/f['h']>=1]
        for j,f in enumerate(info):
            r=f['h']/f['w']
            if r>2.1: order[j]='strip'
            elif r>1: order[j]='mall'
        land.sort(key=lambda j:-info[j]['w']/info[j]['h'])
        for j,kk in zip(land,['bday','red']): order[j]=kk
    print('  order:',order)
    res=im.astype(np.float32)
    for f,key in zip(info,order):
        fn,mode,anc=PHOTOS[key]; src=cv2.imread(SRC+fn); q=f['q']
        # grow the quad by 1.5px so no green rim survives
        c=q.mean(0); qg=q+(q-c)/np.linalg.norm(q-c,axis=1,keepdims=True)*2.0
        tw,th=round(f['w'])*2,round(f['h'])*2
        s=fit(src,f['w']/f['h'],mode,anc); s=cv2.resize(s,(tw,th),interpolation=cv2.INTER_AREA if s.shape[1]>tw else cv2.INTER_CUBIC)
        # photo-in-frame look: slight warm tint, softer contrast, inner shadow from the frame, faint sheen
        sf=s.astype(np.float32)
        sf=sf*np.array([.955,.975,.995],np.float32)+5
        yy,xx=np.mgrid[0:th,0:tw].astype(np.float32)
        edge=np.minimum.reduce([xx,yy*1.0,(tw-1-xx)*2.2,(th-1-yy)*2.2]); sh=np.exp(-edge/(min(tw,th)*.022))*.38
        sf*= (1-sh[...,None])
        sheen=np.clip(1-np.abs((xx/tw+yy/th)-0.62)/.22,0,1)**2*.055
        sf=sf*(1-sheen[...,None])+255*sheen[...,None]
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),qg)
        wp=cv2.warpPerspective(np.clip(sf,0,255).astype(np.uint8),M,(W,H),flags=cv2.INTER_AREA)
        a=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(a,np.round(qg*16).astype(np.int32),255,cv2.LINE_AA,4)
        # allow things in front of the frame (whiskers, tails) to stay: only replace where it was green-ish (dilated)
        gm=cv2.dilate(f['mask'],np.ones((7,7),np.uint8)); a=cv2.min(a,gm)
        a=cv2.GaussianBlur(a,(0,0),.8).astype(np.float32)[...,None]/255
        res=res*(1-a)+wp.astype(np.float32)*a
    res=np.clip(res,0,255).astype(np.uint8)
    # despill: leftover pure-green rim pixels near the frames
    left=green_mask(res); print('  leftover green px:',int((left>0).sum()))
    cv2.imwrite(out,res)
    if dbg:
        d=im.copy()
        for f,key in zip(info,order):
            cv2.polylines(d,[np.round(f['q']).astype(np.int32)],True,(0,0,255),max(2,W//800)); cv2.putText(d,key,tuple(np.round(f['q'][0]).astype(int)),cv2.FONT_HERSHEY_SIMPLEX,W/1800,(255,0,255),max(2,W//900))
        cv2.imwrite(dbg,cv2.resize(d,(1600,round(1600*H/W))),[cv2.IMWRITE_JPEG_QUALITY,85])
if __name__=='__main__':
    a=sys.argv[1:]; main(a[0],a[1],a[2] if len(a)>2 else None,a[3].split(',') if len(a)>3 else None)
