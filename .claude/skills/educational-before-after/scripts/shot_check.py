#!/usr/bin/env python3
"""Flag pairs where the after repeats the before's shot.

Usage: python3 shot_check.py before1.png after1.png [before2.png after2.png ...]
Needs Pillow, numpy and opencv-python-headless==4.10.0.84 (pip install).
Prints FAIL with the reason, or ok. Any FAIL must be regenerated.
Checks: (1) the face is the same size and in the same place (<15% size change
and <8% of the frame apart); (2) the overall layout correlates above 0.55.
It cannot see faceless shots that only changed background (e.g. a nape from
the same angle), so still look at an overlay of every pair yourself.
"""

import sys,json,numpy as np
from PIL import Image, ImageFilter
def prep(p,w=48,h=64):
    im=Image.open(p).convert('L').resize((w,h),Image.BILINEAR)
    e=np.asarray(im.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.5)),float)
    g=np.asarray(im,float)
    return g,e
def corr(a,b):
    a=a-a.mean(); b=b-b.mean(); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
def score(b,a):
    gb,eb=prep(b); ga,ea=prep(a)
    return round(0.5*corr(gb,ga)+0.5*corr(eb,ea),3)

import cv2,numpy as np,sys
C=[cv2.CascadeClassifier(cv2.data.haarcascades+n) for n in ('haarcascade_frontalface_default.xml','haarcascade_profileface.xml')]
def face(p):
    im=cv2.imread(p,0); h,w=im.shape; s=600/w; im=cv2.resize(im,(600,int(h*s)))
    best=None
    for c in C:
        for f in c.detectMultiScale(im,1.1,6,minSize=(80,80)):
            if best is None or f[2]>best[2]: best=f
    if best is None: return None
    x,y,fw,fh=best; H,W=im.shape
    return ((x+fw/2)/W,(y+fh/2)/H,fw/W)
def check(b,a):
    fb,fa=face(b),face(a); comp=score(b,a)
    why=[]
    if fb and fa:
        size=abs(fa[2]-fb[2])/max(fb[2],fa[2]); pos=((fa[0]-fb[0])**2+(fa[1]-fb[1])**2)**.5
        if size<0.15 and pos<0.08: why.append(f'face same size ({size:.2f}) and place ({pos:.2f})')
    if comp>0.55: why.append(f'layout too similar ({comp})')
    return why,fb,fa,comp
if __name__=='__main__':
    for b,a in zip(sys.argv[1::2],sys.argv[2::2]): w=check(b,a)[0]; print(('FAIL '+'; '.join(w)) if w else 'ok', b, a)
