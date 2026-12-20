"""가이드 글용 이미지: 표지(카드 나란히)·표(가변 열·행). render_pil의 배경·폰트·카드 함수를 그대로 쓴다."""
from PIL import Image, ImageDraw
import render_pil as R
F, FB, GOLD, WHITE, LAV = R.F, R.FB, R.GOLD, R.WHITE, R.LAV
def cover(items, title, sub, out):
    """items: [(card_id, rev)] 또는 'back'. 최대 4장."""
    im = R.bg(900, 470); d = ImageDraw.Draw(im); R.ct(d, (450, 40), title, F(FB, 30), GOLD)
    h = 290; w = int(h * 2 / 3); n = len(items); gap = 36; total = n * w + (n - 1) * gap; x0 = (900 - total) // 2
    for k, it in enumerate(items):
        c = R.back(h) if it == "back" else R.card(it[0], it[1], h)
        im.paste(c, (x0 + k * (w + gap), 76), c)
    if sub: R.ct(d, (450, 438), sub, F(FB, 21), WHITE)
    im.save(out, quality=90)
def table2(title, rows, out, label_w=170):
    """rows[0]=머리글(첫 칸은 빈 칸 가능), 나머지 행. 열 수 가변, 행 수에 따라 높이 가변."""
    n = len(rows); ncol = len(rows[0]); H = max(470, 150 + (n - 1) * 52)
    im = R.bg(900, H); d = ImageDraw.Draw(im); R.ct(d, (450, 45), title, F(FB, 28), GOLD)
    rest = (900 - 60 - label_w - 40) / (ncol - 1)
    cols = [60 + label_w / 2] + [60 + label_w + 20 + rest * (j + 0.5) for j in range(ncol - 1)]
    y0 = 112
    for j, t in enumerate(rows[0]):
        if t: R.ct(d, (cols[j], y0), t, F(FB, 22), GOLD)
    for i, r in enumerate(rows[1:]):
        y = y0 + 52 + i * 52; d.line((50, y - 26, 850, y - 26), fill=(98, 76, 82), width=1)
        for j, t in enumerate(r):
            fs = 21 if len(t) <= 12 else (19 if len(t) <= 16 else 17)
            R.ct(d, (cols[j], y), t, F(FB, fs), GOLD if j == 0 else WHITE)
    im.save(out, quality=90)
