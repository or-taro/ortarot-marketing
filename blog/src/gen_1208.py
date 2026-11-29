"""12/8~12/21 블로그 2주 치 생성: 원고 JSON + 이미지(PIL). 실행: cd blog/src && python3 gen_1208.py"""
import json,sys,os
sys.path.insert(0,'.')
from build import card_html,pick_html
import render_pil as R
from cards_e import CARDS as E
from cards_f import CARDS as Fc
from cards_g import CARDS as G
from picks_e import PICKS
HUB=76
RAW='https://raw.githubusercontent.com/or-taro/ortarot-marketing/main/blog/img/'
IMG='../img/'; POSTS='../posts/'
CARDS={**E,**Fc,**G}
SUITS=["완드","컵","소드","펜타클"]; RK=["에이스","2","3","4","5","6","7","8","9","10","페이지","기사","여왕","왕"]
MAJ=["바보","마법사","여사제","여황제","황제","교황","연인","전차","힘","은둔자","운명의 수레바퀴","정의","매달린 사람","죽음","절제","악마","탑","별","달","태양","심판","세계"]
def cname(i): return MAJ[i] if i<22 else f"{SUITS[(i-22)//14]} {RK[(i-22)%14]}"
order=[45,46,47,48,49]+list(range(64,78))+[50,51,53,54,55,56,57,58,60]
days=[("2026-12-%02d"%d) for d in range(8,22)]
slots=[]
for d in days:
    day=int(d[-2:]); slots.append((d+" 07:00","card"))
    if day in (10,13,17,20): slots.append((d+" 12:00","pick"))
    slots.append((d+" 19:00","card"))
picks=iter(["p1210","p1213","p1217","p1220"]); ci=iter(order); manifest=[]
for at,kind in slots:
    if kind=="pick":
        pid=next(picks); c=PICKS[pid]; assert c["at"]==at,(pid,at,c["at"])
        imgs=[RAW+f"{pid}_backs.jpg"]+[RAW+f"{pid}_{i+1}.jpg" for i in range(3)]
        R.backs(IMG+f"{pid}_backs.jpg")
        for i,p in enumerate(c["picks"]): R.pickimg(i+1,p["id"],p["rev"],cname(p["id"]),p["title"],IMG+f"{pid}_{i+1}.jpg")
        post={"title":c["title"],"tags":c["tags"][:10],"html":pick_html(c,HUB),"images":imgs,"alts":[c["title"].split("｜")[0]+" 세 장 중 고르기"]+[f"{c['title'].split('｜')[0]} {i+1}번" for i in range(3)],"at":at}
        json.dump(post,open(POSTS+pid+".json","w",encoding="utf-8"),ensure_ascii=False,indent=1); manifest.append([pid,at,c["title"]]); continue
    cid=next(ci); c=CARDS[cid]; nm=c["title"].split("｜")[0].replace("타로 ","")
    R.pair(cid,nm.replace("카드 의미",""),c["up"],c["rev"],IMG+f"c{cid:02d}_pair.jpg"); R.table(nm.replace("카드 의미",""),c["rows"],IMG+f"c{cid:02d}_table.jpg")
    post={"title":c["title"],"tags":c["tags"][:10],"html":card_html(c,HUB),"images":[RAW+f"c{cid:02d}_pair.jpg",RAW+f"c{cid:02d}_table.jpg"],"alts":[f"{nm.replace('카드 의미','')}카드 의미 정방향 역방향",f"{nm.replace('카드 의미','')}카드 의미 한눈에 보기"],"at":at,"card":cid}
    json.dump(post,open(POSTS+f"c{cid:02d}.json","w",encoding="utf-8"),ensure_ascii=False,indent=1); manifest.append([f"c{cid:02d}",at,c["title"]])
print(len(manifest),"posts")
json.dump(manifest,open("/tmp/new_manifest.json","w",encoding="utf-8"),ensure_ascii=False)
