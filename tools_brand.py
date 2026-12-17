#!/usr/bin/env python3
"""Derives MMG brand assets from the preserved original logo. Deterministic."""
import glob, hashlib, os
from PIL import Image
SRC='branding/original/mmg-logo-original.jpg'
im=Image.open(SRC).convert('RGB')
def key_white(img, lo=235):
    # white -> transparent with soft edge (best effort; original untouched)
    rgba=img.convert('RGBA'); px=rgba.load()
    for y in range(rgba.height):
        for x in range(rgba.width):
            r,g,b,a=px[x,y]; m=min(r,g,b)
            if m>=250: px[x,y]=(r,g,b,0)
            elif m>lo:
                al=int(255*(250-m)/(250-lo)); px[x,y]=(r,g,b,al)
    return rgba
os.makedirs('assets/brand',exist_ok=True); os.makedirs('branding/derived',exist_ok=True)
full=im.resize((1024,683),Image.LANCZOS); full.save('assets/brand/mmg_logo.png',optimize=True)
mark=im.crop((30,180,612,720)); mark_s=mark.resize((512,int(512*mark.height/mark.width)),Image.LANCZOS)
mark_s.save('assets/brand/mmg_mark.png',optimize=True)
key_white(mark).resize((512,int(512*mark.height/mark.width)),Image.LANCZOS).save('branding/derived/mmg_mark_transparent.png',optimize=True)
key_white(im).resize((1024,683),Image.LANCZOS).save('branding/derived/mmg_logo_transparent.png',optimize=True)
full.save('branding/derived/mmg_logo_light_bg.png')
# dark-background variant: unaltered logo on a white plate over MMG Navy (no recolouring of brand art)
canvas=Image.new('RGB',(1280,900),(0x14,0x28,0x3B)); plate=Image.new('RGB',(1088,747),'white'); plate.paste(full,(32,32)); canvas.paste(plate,(96,76)); canvas.save('branding/derived/mmg_logo_dark_bg.png')
hi=im.resize((3072,2048),Image.LANCZOS); hi.save('branding/derived/mmg_logo_highres_3072.png')
def icon(size, pad=0.14, bg=(255,255,255)):
    c=Image.new('RGB',(size,size),bg); inner=int(size*(1-2*pad)); m=mark.copy(); m.thumbnail((inner,inner),Image.LANCZOS)
    c.paste(m,((size-m.width)//2,(size-m.height)//2)); return c
icon(1024).save('branding/derived/app_icon_1024.png')
n=0
for pat in ['android/app/src/main/res/mipmap-*/ic_launcher.png','ios/Runner/Assets.xcassets/AppIcon.appiconset/*.png','macos/Runner/Assets.xcassets/AppIcon.appiconset/*.png','web/icons/*.png','web/favicon.png']:
    for f in glob.glob(pat):
        w,h=Image.open(f).size; pad=0.2 if 'maskable' in f else 0.14
        icon(w,pad).save(f); n+=1
ico='windows/runner/resources/app_icon.ico'
if os.path.exists(ico): icon(256).save(ico,sizes=[(16,16),(32,32),(48,48),(64,64),(128,128),(256,256)]); n+=1
print('icons written',n)
with open('branding/BRAND-HASHES.txt','w') as o:
    for f in sorted(glob.glob('branding/**/*.*',recursive=True)+glob.glob('assets/brand/*')):
        o.write(hashlib.sha256(open(f,'rb').read()).hexdigest()+'  '+f+'\n')
