"""블로그 이미지 PIL 렌더러 (발행실 브라우저 렌더 없이 같은 모양으로). 900x470 카드 쌍/표, 900x520 뒷면 3장, 900x470 선택 카드."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np
FB="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; FR="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
CARDS="/home/claude/ortarot-app/mobile/cards-original/"
GOLD=(243,200,107); WHITE=(245,242,255); LAV=(200,185,240)
F=lambda p,s:ImageFont.truetype(p,s)
def bg(w,h):
    x=np.linspace(0,1,w)[None,:]; y=np.linspace(0,1,h)[:,None]; t=(x*w+y*h)/(w+h)
    a=np.array([29,18,52]);b=np.array([44,26,74])
    arr=(a[None,None,:]+(b-a)[None,None,:]*t[:,:,None]).astype('uint8')
    return Image.fromarray(arr).convert('RGB')
def card(i,rev,h=330):
    im=Image.open(f"{CARDS}{i:02d}.webp").convert('RGB'); w=int(h*2/3); im=im.resize((w,h),Image.LANCZOS)
    if rev: im=im.rotate(180)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),10,fill=255); im.putalpha(m); return im
def back(h=330):
    im=Image.open(f"{CARDS}card-back.webp").convert('RGB'); w=int(h*2/3); im=im.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),10,fill=255); im.putalpha(m); return im
def ct(d,xy,t,f,fill): d.text(xy,t,font=f,fill=fill,anchor="mm")
def pair(cid,name,up,rev,out):
    im=bg(900,470); d=ImageDraw.Draw(im); ct(d,(450,34),f"타로 {name}카드 의미",F(FB,30),GOLD)
    for x,r,lab,kw in ((190,False,"정방향",up),(490,True,"역방향",rev)):
        c=card(cid,r); im.paste(c,(x+0,62),c) if False else im.paste(c,(x,62),c)
        ct(d,(x+110,412),lab,F(FB,26),GOLD); ct(d,(x+110,446),kw,F(FB,19),WHITE)
    im.save(out,quality=90)
def table(name,rows,out):
    im=bg(900,470); d=ImageDraw.Draw(im); ct(d,(450,45),f"{name}카드 의미 한눈에 보기",F(FB,28),GOLD)
    cols=[150,450,720]; y0=125
    for j,t in enumerate(rows[0]):
        if t: ct(d,(cols[j],y0),t,F(FB,22),GOLD)
    for i,r in enumerate(rows[1:]):
        y=y0+58+i*56; d.line((60,y-28,840,y-28),fill=(98,76,82),width=1)
        for j,t in enumerate(r): ct(d,(cols[j],y),t,F(FB,21),GOLD if j==0 else WHITE)
    im.save(out,quality=90)
def backs(out,title="마음이 가는 번호를 골라 보세요"):
    im=bg(900,520); d=ImageDraw.Draw(im); ct(d,(450,38),title,F(FB,30),GOLD)
    for k,x in enumerate((60,340,620)):
        c=back(330); im.paste(c,(x,80),c); ct(d,(x+110,450),f"{k+1}번",F(FB,28),WHITE)
    im.save(out,quality=90)
def pickimg(n,cid,rev,cardname,title,out):
    im=bg(900,470); d=ImageDraw.Draw(im); c=card(cid,rev,330); im.paste(c,(80,70),c)
    d.text((360,128),f"{n}번",font=F(FB,34),fill=GOLD,anchor="lm")
    d.text((360,185),f"{cardname} {'역방향' if rev else '정방향'}",font=F(FB,30),fill=WHITE,anchor="lm")
    d.text((360,248),title,font=F(FB,22),fill=LAV,anchor="lm"); im.save(out,quality=90)
