"""12/22~1/4 블로그 2주 치(/154~/185) 생성. 실행: cd blog/src && python3 gen_1222.py"""
import json,sys
sys.path.insert(0,'.')
from build import card_html,pick_html
import render_pil as R, render_guide as RG
from cards_h import CARDS
from picks_h import PICKS
from guides_a import GUIDES as GA
from guides_b import GUIDES as GB
from guides_c import GUIDES as GC
HUB=76
RAW='https://raw.githubusercontent.com/or-taro/ortarot-marketing/main/blog/img/'
IMG='../img/'; POSTS='../posts/'
MAJ=["바보","마법사","여사제","여황제","황제","교황","연인","전차","힘","은둔자","운명의 수레바퀴","정의","매달린 사람","죽음","절제","악마","탑","별","달","태양","심판","세계"]
SUITS=["완드","컵","소드","펜타클"]; RK=["에이스","2","3","4","5","6","7","8","9","10","페이지","기사","여왕","왕"]
def cname(i): return MAJ[i] if i<22 else f"{SUITS[(i-22)//14]} {RK[(i-22)%14]}"
G=GA+GB+GC; assert len(G)==25
days=["2026-12-%02d"%d for d in range(22,32)]+["2027-01-%02d"%d for d in range(1,5)]
pickat={"2026-12-24":"p1224","2026-12-27":"p1227","2026-12-31":"p1231","2027-01-03":"p0103"}
slots=[]
for d in days:
    slots.append((d+" 07:00",None))
    if d in pickat: slots.append((d+" 12:00",pickat[d]))
    slots.append((d+" 19:00",None))
assert len(slots)==32
cards=iter([61,62,63]); gi=iter(G); manifest=[]; n=0
for at,pid in slots:
    if pid:
        c=PICKS[pid]; assert c["at"]==at,(pid,at,c["at"])
        R.backs(IMG+f"{pid}_backs.jpg")
        for i,p in enumerate(c["picks"]): R.pickimg(i+1,p["id"],p["rev"],cname(p["id"]),p["title"],IMG+f"{pid}_{i+1}.jpg")
        base=c["title"].split("｜")[0]
        post={"title":c["title"],"tags":c["tags"][:10],"html":pick_html(c,HUB),"images":[RAW+f"{pid}_backs.jpg"]+[RAW+f"{pid}_{i+1}.jpg" for i in range(3)],
              "alts":[base+" 세 장 중 고르기"]+[f"{base} {i+1}번" for i in range(3)],"at":at}
        name=pid
    elif n<3:
        cid=next(cards); c=CARDS[cid]; nm=c["title"].split("｜")[0].replace("타로 ","").replace("카드 의미",""); n+=1
        R.pair(cid,nm,c["up"],c["rev"],IMG+f"c{cid:02d}_pair.jpg"); R.table(nm,c["rows"],IMG+f"c{cid:02d}_table.jpg")
        post={"title":c["title"],"tags":c["tags"][:10],"html":card_html(c,HUB),"images":[RAW+f"c{cid:02d}_pair.jpg",RAW+f"c{cid:02d}_table.jpg"],
              "alts":[f"{nm}카드 의미 정방향 역방향",f"{nm}카드 의미 한눈에 보기"],"at":at,"card":cid}
        name=f"c{cid:02d}"
    else:
        g=next(gi); gid=len(manifest)-sum(1 for m in manifest if m[0][0]=="p")-3+1; name=f"g{gid:02d}"
        RG.cover(g["cover"],g["ctitle"],g["csub"],IMG+f"{name}_cover.jpg"); RG.table2(g["ttitle"],g["rows"],IMG+f"{name}_table.jpg")
        post={"title":g["title"],"tags":g["tags"][:10],"html":card_html(g,HUB),"images":[RAW+f"{name}_cover.jpg",RAW+f"{name}_table.jpg"],
              "alts":[g["ctitle"],g["ttitle"]],"at":at}
    json.dump(post,open(POSTS+name+".json","w",encoding="utf-8"),ensure_ascii=False,indent=1); manifest.append([name,at,post["title"]])
print(len(manifest),"posts"); json.dump(manifest,open("/tmp/new_manifest.json","w",encoding="utf-8"),ensure_ascii=False)
for i,m in enumerate(manifest): print(154+i,*m)
