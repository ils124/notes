# 노트 카드 스타일 그림 (1080px) — 2026-12-26 다시 만듦
from PIL import Image, ImageDraw, ImageFont
import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
SER = '/usr/share/fonts/opentype/noto/NotoSerifCJK-%s.ttc'
BG, CARD, LINE = '#f7f4ef', '#fdfbf8', '#e3dcd1'
TAG, GOLD, INK, SUB, MUTE = '#a08a62', '#a8895a', '#2e2924', '#6b5f55', '#9a8f84'
HL = '#efe3c8'

def pf(w, s): return ImageFont.truetype(F + {'r': 'Pretendard-Regular.otf', 'm': 'Pretendard-Medium.otf', 's': 'Pretendard-SemiBold.otf', 'b': 'Pretendard-Bold.otf'}[w], s)
def sf(w, s): return ImageFont.truetype(SER % {'m': 'Medium', 'b': 'Bold', 's': 'SemiBold', 'r': 'Regular'}[w], s, index=1)  # KR
def cf(s, w='600'): return ImageFont.truetype(F + f'Cormorant-{w}.ttf', s)
def numfont(txt, s):  # Cormorant의 1이 I처럼 보이면 명조
    return sf('b', int(s * .86)) if '1' in txt else cf(s)

def wrap(d, text, font, width):
    out = []
    for para in text.split('\n'):
        line = ''
        for ch in para.split(' '):
            t = (line + ' ' + ch).strip()
            if d.textlength(t, font=font) <= width: line = t
            else:
                if line: out.append(line)
                line = ch
                while d.textlength(line, font=font) > width:  # 아주 긴 단어
                    k = len(line)
                    while d.textlength(line[:k], font=font) > width: k -= 1
                    out.append(line[:k]); line = line[k:]
        out.append(line)
    return out

class Canvas:
    def __init__(s, h=1350, w=1080):
        s.w, s.h = w, h
        s.im = Image.new('RGB', (w, h), BG); s.d = ImageDraw.Draw(s.im)
    def card(s, x0, y0, x1, y1, fill=CARD):
        s.d.rectangle([x0, y0, x1, y1], fill=fill, outline=LINE, width=2)
    def text(s, xy, t, f, c=INK, anchor='la'): s.d.text(xy, t, font=f, fill=c, anchor=anchor)
    def ctext(s, y, t, f, c=INK): s.d.text((s.w // 2, y), t, font=f, fill=c, anchor='ma')
    def hline(s, y, x0=120, x1=None, c=LINE): s.d.line([x0, y, x1 or s.w - 120, y], fill=c, width=2)
    def tag(s, y, t):
        f = pf('m', 26); tw = s.d.textlength(t, font=f)
        s.ctext(y, t, f, TAG)
        s.d.line([s.w // 2 - tw / 2 - 60, y + 15, s.w // 2 - tw / 2 - 18, y + 15], fill=TAG, width=2)
        s.d.line([s.w // 2 + tw / 2 + 18, y + 15, s.w // 2 + tw / 2 + 60, y + 15], fill=TAG, width=2)
    def fit(s, path, bottom):
        h = min(s.h, max(bottom + 70, 600))
        s.im.crop((0, 0, s.w, h)).save(path)

def thumbnail(path, tag, num, unit, top_lines, title, sub, hero=''):
    c = Canvas(1080, 1080); c.card(70, 70, 1010, 1010)
    c.tag(140, tag)
    y = 210
    if hero:
        f = pf('b', 104 if len(hero) <= 6 else 84); c.ctext(y, hero, f, INK); y += 140
    for l in top_lines:
        c.ctext(y, l, sf('m', 40), SUB); y += 60
    y += 10
    nf = numfont(num, 210); uf = sf('s', 64)
    nw = c.d.textlength(num, font=nf); uw = c.d.textlength(unit, font=uf)
    x = (1080 - nw - uw - 10) / 2
    c.text((x, y), num, nf, GOLD); c.text((x + nw + 10, y + 118), unit, uf, GOLD)
    y += 260; c.hline(y, 300, 780); y += 36
    for l in wrap(c.d, title, sf('b', 46), 800):
        c.ctext(y, l, sf('b', 46), INK); y += 64
    y += 12; c.ctext(y, sub, pf('r', 32), MUTE)
    c.im.save(path)

def quote(path, journal, title_en, section, abstract, highlight, kor_lines, source):
    c = Canvas(1700); c.card(70, 70, 1010, 1630)
    c.tag(120, '논문 원문'); y = 190
    c.ctext(y, journal, pf('m', 28), TAG); y += 60
    for l in wrap(c.d, title_en, sf('b', 40), 820):
        c.ctext(y, l, sf('b', 40), INK); y += 56
    y += 20; c.hline(y, 150, 930); y += 34
    c.text((150, y), section, pf('s', 28), TAG); y += 56
    f = sf('r', 34); lines = wrap(c.d, abstract, f, 780)
    # 강조 구간 표시
    full = ' '.join(lines); hs = full.find(highlight); he = hs + len(highlight); pos = 0
    for l in lines:
        ls, le = pos, pos + len(l)
        a, b = max(ls, hs), min(le, he)
        if hs >= 0 and a < b:
            x0 = 150 + c.d.textlength(l[:a - ls], font=f); x1 = 150 + c.d.textlength(l[:b - ls], font=f)
            c.d.rectangle([x0 - 2, y + 4, x1 + 2, y + 46], fill=HL)
            c.d.line([x0, y + 47, x1, y + 47], fill='#c0392b', width=3)
        c.text((150, y), l, f, INK); y += 54; pos = le + 1
    y += 30; c.card(130, y, 950, y + 80 + 62 * len(kor_lines), fill='#f3ece0'); y += 40
    for l in kor_lines:
        c.ctext(y, l, sf('b', 38), INK); y += 62
    y += 60; c.ctext(y, source, pf('r', 24), MUTE); y += 40
    c.d.rectangle([70, y + 20, 1010, y + 22], fill=BG)
    im = c.im.crop((0, 0, 1080, y + 90)); d = ImageDraw.Draw(im)
    d.rectangle([0, y + 21, 1080, y + 90], fill=BG)
    d.rectangle([70, 70, 1010, y + 20], outline=LINE, width=2); im.save(path)

def steps(path, tag, title, items, foot):
    c = Canvas(1800); y = 110; c.tag(y, tag); y += 70
    for l in wrap(c.d, title, sf('b', 50), 860):
        c.ctext(y, l, sf('b', 50), INK); y += 70
    y += 30
    for i, (h, dsc) in enumerate(items, 1):
        dl = wrap(c.d, dsc, pf('r', 32), 640)
        hgt = 70 + 48 + 46 * len(dl)
        c.card(90, y, 990, y + hgt)
        c.text((140, y + 32), f'0{i}', numfont(f'0{i}', 64), GOLD)
        c.text((260, y + 38), h, sf('b', 40), INK); yy = y + 38 + 62
        for l in dl: c.text((260, yy), l, pf('r', 32), SUB); yy += 46
        y += hgt + 24
        if i < len(items): c.ctext(y - 22, '', pf('r', 10))
    y += 20
    for l in wrap(c.d, foot, pf('m', 32), 860):
        c.ctext(y, l, pf('m', 32), TAG); y += 48
    c.fit(path, y)

def stats(path, tag, title, rows, foot):
    c = Canvas(1800); y = 110; c.tag(y, tag); y += 70
    for l in wrap(c.d, title, sf('b', 50), 860):
        c.ctext(y, l, sf('b', 50), INK); y += 70
    y += 30
    for num, unit, label, meta, src in rows:
        c.card(90, y, 990, y + 230)
        nf = numfont(num, 130); nw = c.d.textlength(num, font=nf)
        c.text((140, y + 40), num, nf, GOLD); c.text((140 + nw + 8, y + 118), unit, sf('s', 44), GOLD)
        x = 470
        ll = wrap(c.d, label, sf('b', 36), 480); yy = y + 50
        for l in ll: c.text((x, yy), l, sf('b', 36), INK); yy += 50
        c.text((x, yy + 6), meta, pf('r', 28), SUB); c.text((x, yy + 50), src, pf('m', 24), TAG)
        y += 254
    y += 16
    for l in wrap(c.d, foot, pf('m', 32), 860):
        c.ctext(y, l, pf('m', 32), TAG); y += 48
    c.fit(path, y)

def refs(path, items):
    c = Canvas(2000); y = 110; c.tag(y, '참고 논문'); y += 80
    for j, t, m in items:
        tl = wrap(c.d, t, sf('m', 32), 800)
        hgt = 60 + 44 * len(tl) + 90
        c.card(90, y, 990, y + hgt)
        c.text((140, y + 30), j, pf('s', 26), TAG); yy = y + 76
        for l in tl: c.text((140, yy), l, sf('m', 32), INK); yy += 44
        c.text((140, yy + 10), m, pf('r', 24), MUTE)
        y += hgt + 20
    c.fit(path, y)

def recs(path, title, items, foot):
    c = Canvas(2000); y = 110; c.tag(y, '고민별 추천'); y += 70
    for l in wrap(c.d, title, sf('b', 50), 860):
        c.ctext(y, l, sf('b', 50), INK); y += 70
    y += 30
    for i, (k, how, main, extra) in enumerate(items, 1):
        hgt = 200 if extra else 160
        c.card(90, y, 990, y + hgt)
        c.text((140, y + 36), f'0{i}', numfont(f'0{i}', 56), GOLD)
        c.text((250, y + 36), k, sf('b', 38), INK)
        c.text((250, y + 92), how, pf('r', 28), SUB)
        mw = c.d.textlength(main, font=pf('b', 34))
        c.text((950 - mw, y + 40), main, pf('b', 34), INK)
        if extra:
            ew = c.d.textlength(extra, font=pf('m', 28)); c.text((950 - ew, y + 140), extra, pf('m', 28), TAG)
        y += hgt + 20
    y += 20; c.card(90, y, 990, y + 120, fill='#f3ece0')
    fl = wrap(c.d, foot, sf('b', 34), 820); yy = y + 60 - 24 * len(fl)
    for l in fl: c.ctext(yy, l, sf('b', 34), INK); yy += 48
    c.fit(path, y + 120)
