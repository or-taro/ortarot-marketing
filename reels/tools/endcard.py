"""릴스 마지막 장면 공통: 검색창 그림 (2026-11-29 주인님 B안 승인).
spec["search"] = {"lead": "...", "store": "...", "word": "..."} 일 때 사용."""
GOLD = (243, 200, 107); DIM = (190, 180, 220)
KO = {"lead": "내 질문으로 직접 뽑아 보고 싶다면", "store": "플레이스토어에서 검색", "word": "오르타로"}
JA = {"lead": "自分の質問で引いてみたいなら", "store": "Google Playで検索", "word": "オルタロ"}


def draw_search(d, y, S, F, FB, FD, ctext, W, a):
    s = S["search"]
    y = ctext(d, y, s["lead"], F(FD, 46), DIM, a)
    y = ctext(d, y + 10, s["store"], F(FB, 56), GOLD, a)
    y += 30; x0, x1, h = 170, W - 170, 120
    d.rounded_rectangle((x0, y, x1, y + h), 60, fill=(250, 247, 255, a), outline=GOLD + (a,), width=4)
    cx, cy = x0 + 70, y + h // 2; ink = (90, 70, 140, a)
    d.ellipse((cx - 24, cy - 24, cx + 16, cy + 16), outline=ink, width=7)
    d.line((cx + 12, cy + 12, cx + 34, cy + 34), fill=ink, width=9)
    d.text((x0 + 130, cy), s["word"], font=F(FB, 58), fill=(40, 25, 70, a), anchor="lm")
    return y + h
