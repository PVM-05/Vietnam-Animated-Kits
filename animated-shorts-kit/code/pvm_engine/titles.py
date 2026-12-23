"""Pixel-fitted, reusable two-line Vietnamese intertitles for silent visual stories."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache

@lru_cache(4)
def card(w,h,header,body):
    layer=Image.new('RGBA',(w,h))
    draw=ImageDraw.Draw(layer)
    def line(s,y,height,c,stroke):
        font=ImageFont.truetype('seguibl.ttf',height)
        while draw.textlength(s,font)>w*.91:
            height-=1
            font=ImageFont.truetype('seguibl.ttf',height)
        draw.text((w//2,y),s,font=font,fill=c,stroke_width=stroke,stroke_fill='#100f21',anchor='mm')
    line(header,int(.092*h),int(w*.045),'#ffe395',max(1,int(w*.004)))
    lines=body.split('|')
    for i,s in enumerate(lines):
        line(s.strip(),int(h*.745+(i-(len(lines)-1)*.5)*w*.092),int(w*.073),
             '#ffda52' if i==len(lines)-1 else '#fffdf5',int(w*.008))
    regions=[]
    for a,b in ((.03,.15),(.56,.92)):
        bbox=layer.crop((0,int(a*h),w,int(b*h))).getbbox()
        if not bbox:continue
        x,y,r,t=bbox
        y+=int(a*h)
        t+=int(a*h)
        pixels=np.array(layer.crop((x,y,r,t)))
        m=pixels[:,:,3:].astype('f4')/255
        regions.append((slice(y,t),slice(x,r),np.repeat(1-m,3,axis=2),(pixels[:,:,:3]*m).astype('uint8')))
    return regions

@lru_cache(4)
def grad(w,h):
    y,x=np.ogrid[-1:1:complex(h),-1:1:complex(w)]
    q=(1-.18*(x*x+y*y)**1.6-.18*np.maximum(y-.35,0)).clip(.32,1).astype('f4')
    return np.repeat(q[:,:,None],3,axis=2)

def captions(pic,s,f):
    import cv2
    h,w=pic.shape[:2]
    text=next(words for a,z,words in s['cards'] if a<=f<z)
    cv2.multiply(pic,grad(w,h),dst=pic,dtype=cv2.CV_8U)
    for y,x,m,fg in card(w,h,s['header'],text):
        roi=pic[y,x]
        cv2.multiply(roi,m,dst=roi,dtype=cv2.CV_8U)
        cv2.add(roi,fg,dst=roi)
