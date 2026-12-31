import os, re, json, html, shutil, sys
NOMAX = {"eRL5omztRH4", "QLBQXLFtZxA", "8ocekO6r40w", "9WSJFpZPr1Q", "pJbQ0Aa6CVE", "MMKx3nkfB44", "MLsb7vzcREU", "bckcMemWI84", "oM1-oUlTWXo", "bNGsLkzkWus", "EZNidawcNFo", "9icRIYa7V7Q"}  # maxres 썸네일 없는 영상(회색 그림으로 나옴). 새 영상은 브라우저에서 maxresdefault 폭이 120이면 여기에 추가 (2026-12-28)
def updt(d):
    # 구글 동영상 구조화 데이터: 날짜+시간+시간대(KST) 형식 필요 (12/17 Search Console 경고)
    return d if "T" in d else f"{d}T09:00:00+09:00"

def ythumb(i): return f"https://i.ytimg.com/vi/{i}/" + ("sddefault.jpg" if i in NOMAX else "maxresdefault.jpg")
sys.path.insert(0, os.path.dirname(__file__))
from notes_data import NOTES, EXTRA
from PIL import Image

SITE = 'https://notes.mymeclinic.com'
ROOT = os.path.dirname(__file__)
OUT = os.path.join(ROOT, 'build')
PREVIEW = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview.html')  # 처음 미리보기 원본(일부 본문을 여기서 읽음)
BOOK = 'https://booking.naver.com/booking/13/bizes/767835'
KAKAO = 'http://pf.kakao.com/_GSMxlxj/chat'
FOOT_NOTE = '이 노트는 일반 정보이며, 시술은 진료 후 피부 상태에 맞춰 진행해요'

# 영상 노트: 미리보기의 스킨보톡스 글을 그대로 가져옴
pv = open(PREVIEW, encoding='utf-8').read()
m = re.search(r'<article class="art" id="a-skinbotox">(.*?)</article>', pv, re.S)
SKIN = m.group(1)
VIDEOS = [{
  'slug':'skin-botox','kind':'v','tp':'보톡스','date':'2026-12-16','read':4,
  'title':'스킨보톡스, 일반 보톡스와 뭐가 다를까? 잘 맞는 사람·피해야 할 부위·효과 보는 법',
  'card_t':'스킨보톡스, 일반 보톡스와 뭐가 다를까?','card_a':'잘 맞는 사람, 피해야 할 두 부위, 효과 보는 법','meta':'영상 13:34',
  'desc':'스킨보톡스는 묽게 희석한 보톡스를 진피에 촘촘히 넣어 모공·피지·홍조·잔주름을 함께 개선하는 시술. 잘 맞는 사람, 피해야 할 두 부위, 시술 후 경과를 원장 영상으로 정리.',
  'yt':'hYDmIDvJqoU','raw':SKIN,
}]

from qa_extra3 import SKIN_NAMES as _SN, SKIN_ADD as _SA
_r = VIDEOS[0]['raw']
for _a, _b in _SN.items():
    assert _a in _r; _r = _r.replace(_a, _b)
_i = _r.rindex('</details>') + 10
_r = _r[:_i] + ''.join(f'<details><summary>{q}</summary><p>{x}</p></details>' for q, x in _SA) + _r[_i:]
VIDEOS[0]['raw'] = _r.replace('<h2 id="v6">자주 묻는 질문</h2>', '<h2 id="v6">자주 묻는 질문</h2><span id="faq"></span>')
VIDEOS[0]['faq'] = re.findall(r'<summary>(.*?)</summary><p>(.*?)</p>', _r); VIDEOS[0]['mod'] = '2026-12-24'
VIDEOS[0]['raw'] = VIDEOS[0]['raw'].replace(VIDEOS[0]['title'], '스킨보톡스와 일반 보톡스 차이: 잘 맞는 사람·피할 부위'); VIDEOS[0]['title'] = '스킨보톡스와 일반 보톡스 차이: 잘 맞는 사람·피할 부위'

def esc(s): return html.escape(s, quote=True)
def qid(q): return 'q-' + re.sub(r'[^0-9a-zA-Z가-힣]+', '-', q).strip('-')
def plain(s): return re.sub(r'<[^>]+>', '', s)

# 방문·버튼 세기 (12/23): 들어온 곳·노트 제목·버튼 종류·횟수만 홈페이지 /myme_cnt.php 로 보냄. 이름·전화·IP 저장 안 함. 결과는 오너 페이지 「AI 검색」 탭
CNT_JS = r"""<script>/* 노트 방문·버튼 세기 1223 — 이름·전화·IP 저장 안 함 */
(function(){try{if(location.hostname!=='notes.mymeclinic.com')return;
var K='mymeNt',S=function(e,v){try{navigator.sendBeacon('https://mymeclinic.com/myme_cnt.php',new Blob(['e='+e+'&v='+encodeURIComponent(v)],{type:'application/x-www-form-urlencoded'}))}catch(_){}};
var s=sessionStorage.getItem(K);
if(!s){var h='',u=new URLSearchParams(location.search).get('utm_source');try{h=document.referrer?new URL(document.referrer).hostname:''}catch(_){}
if(h===location.hostname)h='';
var L=[[/chatgpt|openai/i,'AI · ChatGPT'],[/perplexity/i,'AI · Perplexity'],[/gemini|bard\.google/i,'AI · Gemini'],[/copilot/i,'AI · Copilot'],[/claude/i,'AI · Claude'],[/grok/i,'AI · Grok'],[/deepseek/i,'AI · DeepSeek'],[/wrtn/i,'AI · 뤼튼'],[/genspark/i,'AI · Genspark'],[/^link\.mymeclinic/,'링크 페이지'],[/mymeclinic\.com$/,'병원 홈페이지'],[/blog\.naver/,'네이버 블로그'],[/naver/,'네이버 검색'],[/google/,'구글'],[/bing/,'빙'],[/youtube|youtu\.be/,'유튜브'],[/instagram/,'인스타그램'],[/kakao|daum/,'카카오·다음']],w=u||h;
s=!w?'직접 방문':(L.filter(function(x){return x[0].test(w)})[0]||[0,w])[1];s=s.replace(/\|/g,' ').slice(0,40);
sessionStorage.setItem(K,s);S('ntv',s+'|'+(location.pathname==='/'?'노트 첫 화면':document.title.split(' | 선릉 마이미의원 피부 노트')[0].slice(0,60)))}
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;var u=a.href,k=/booking\.naver/.test(u)?'네이버 예약':/pf\.kakao/.test(u)?'카톡상담':/link\.mymeclinic\.com\/nt/.test(u)?'예약·상담·이벤트':/^https:\/\/(www\.)?mymeclinic\.com/.test(u)?'병원 홈페이지':'';
if(!k||sessionStorage.getItem(K+k))return;sessionStorage.setItem(K+k,'1');S('ntc',s+'|'+k);if(k!=='병원 홈페이지'&&!sessionStorage.getItem(K+'u')){sessionStorage.setItem(K+'u','1');S('ntu',s)}},true)}catch(_){}})();</script>
"""

def head(title, desc, url, depth, extra=''):
    a = '../' * depth
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="msvalidate.01" content="C56BBC102B70E62B3B19E73103BDC487">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="피부 논문 노트 · 마이미의원">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
<link rel="icon" href="{a}mark_gold.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Noto+Serif+KR:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{a}style.css">
{extra}{CNT_JS}</head>'''

def mast(depth):
    a = '../' * depth
    return f'''<header class="mast">
  <a class="logo" href="{a or './'}"><img class="lm" src="{a}mark_gold.png" alt="">MYME<span>피부 논문 노트</span></a>
  <nav><a href="{a or './'}">전체 노트</a><a href="{a}q/">질문으로 찾기</a><a href="https://mymeclinic.com/">마이미의원</a><a href="https://link.mymeclinic.com/yt">닥터마이미 TV</a></nav>
</header>'''

def foot():
    return f'''<div class="foot2"><div><div class="wm">MYME</div><p>피부 논문 노트 · 마이미의원 정지원<br>{FOOT_NOTE}</p></div><div class="r"><p>서울 강남구 테헤란로 333(역삼동) 11층<br>선릉역 5·6번 출구 1분 · 02-563-2332</p></div></div>'''

def locline(slug):
    from boards import BOARDS, BOARD_NAMES
    k = next((b for b, L in BOARDS.items() if L and L[0] == slug), None) or next((b for b, L in BOARDS.items() if slug in L), None)
    k = {'painless-rejuran':'2_4','rejuran-hb-plus':'8_1','sylfirm-x':'7_5','laser-toning':'4_1'}.get(slug, k)
    t = f'<a href="https://mymeclinic.com/bbs/board.php?bo_table={k}">선릉역 {BOARD_NAMES[k]} 안내 보기</a>' if k else '<a href="https://mymeclinic.com/">마이미의원 홈페이지 보기</a>'
    return f'<p class="loc">마이미의원은 강남 선릉역 5·6번 출구에서 걸어서 1분 거리에 있어요. {t}</p>'

def author(depth, extra_cta=''):
    a = '../' * depth
    return f'''<div class="author"><div class="ph" aria-hidden="true"><img src="{a}mark_gold.png" alt=""></div><div><b>정지원</b><span class="role">Representative Director, MYME Clinic</span><p>서울 강남구 테헤란로 333 11층 · 선릉역 5·6번 출구 1분 · 02-563-2332</p><div class="cta"><a class="p" href="https://link.mymeclinic.com/nt">예약 · 상담 · 이달의 이벤트</a><a href="{BOOK}">네이버 예약</a><a href="{KAKAO}">카톡 상담</a>{extra_cta}</div></div></div>'''

def ldjson(n, url, faq):
    person = {"@type":"Person","name":"정지원","jobTitle":"대표원장","worksFor":{"@type":"MedicalClinic","name":"마이미의원","url":"https://mymeclinic.com/","telephone":"02-563-2332","address":{"@type":"PostalAddress","streetAddress":"테헤란로 333 11층","addressLocality":"강남구","addressRegion":"서울","addressCountry":"KR"}}}
    art = {"@context":"https://schema.org","@type":"Article","headline":n['title'],"description":n['desc'],"inLanguage":"ko","datePublished":n['date'],"dateModified":n.get('mod', n['date']),"author":person,"publisher":{"@type":"Organization","name":"마이미의원","logo":{"@type":"ImageObject","url":SITE+"/mark_gold.png"}},"mainEntityOfPage":url}
    if n.get('refs'):
        art["citation"] = [plain(r) + (f" PMID {p}" if p and not p.startswith('doi') else (f" {p}" if p else '')) for r,p in n['refs']]
    out = [art]
    if faq:
        out.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
    return ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in out)

def ref_link(p):
    if not p: return ''
    if p.startswith('doi:'): return f' <a href="https://doi.org/{p[4:]}">DOI</a>'
    return f' <a href="https://pubmed.ncbi.nlm.nih.gov/{p}/">PubMed</a>'

def card(n, depth):
    a = '../' * depth
    if n['kind'] == 'n':
        return f'<a class="card" href="{a}n/{n["slug"]}/" data-tp="{n["tp"]}" data-k="n"><div class="top"><span class="tp">{n["tp"]}</span><span>논문 노트</span></div><div class="num">{n["num"]}<small>{n["u"]}</small></div><h3>{n["title"]}</h3><p class="ans">{n["card_a"]}</p><div class="ft">{n["date"][5:].replace("-",".")} · 논문 {len(n["refs"])}편</div></a>'
    return f'<a class="card v" href="{a}v/{n["slug"]}/" data-tp="{n["tp"]}" data-k="v"><div class="top"><span class="tp">{n["tp"]}</span><span>영상 노트</span></div><div class="play" aria-hidden="true"></div><h3>{n["title"]}</h3><p class="ans">{n["card_a"]}</p><div class="ft">{n["meta"]}</div></a>'

def sec_html(i, s):
    h2, toc, body = s[0], s[1], s[2]
    out = f'<h2 id="p{i}">{h2}</h2>\n'
    if body == 'THREE':
        out += '<div class="three">' + ''.join(f'<div><b>{b}</b><span>{t}</span></div>' for b,t in s[3]) + '</div>'
    elif body == 'TL':
        out += '<div class="tl">' + ''.join(f'<div><b>{b}</b><span>{t}</span></div>' for b,t in s[3]) + '</div>'
    elif body == 'PAIR':
        out += '<div class="pair">' + ''.join(f'<div><b>{b}</b>{t}</div>' for b,t in s[3]) + '</div>' + (s[4] if len(s)>4 else '')
    elif body == 'TABLE':
        rows = s[3]
        out += '<table class="tbl"><tr>' + ''.join(f'<th>{c}</th>' for c in rows[0]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table>' + (s[4] if len(s)>4 else '')
    else:
        out += body
    return out, (toc or h2)

REL_KW = ['울쎄라','슈링크','볼뉴머','티타늄','실리프팅','써마지','리쥬란','쥬베룩','리투오','레디어스','엑소좀','물광','속건조','스킨보톡스','사각턱','턱보톡스','침샘','보톡스','필러','목주름','팔자','처짐','토닝','기미','검버섯','편평사마귀','실펌','모공','미백','피부톤','재생크림','제모','남자','결혼식','40','마사지','눈']
REL_FIX = {
'acne-comedones':['flat-warts-removal','smooth-skin-order','sylfirm-x'],
'ha-skinbooster-revive':['hydration-treatments','pn-skinbooster','painless-rejuran'],
'pdlla-juvelook':['juvelook-volume-procedure','radiesse-collagen','nasolabial-fold-3-types'],
'photoaging':['laser-toning','skin-brightening-guide','seborrheic-keratosis'],
'anti-aging-4050':['volnewmer-red-4050','ultrasound-vs-rf','facial-bone-aging'],
'botox-forehead-glabella-crowsfeet':['botox-duration','botox-mechanism','skin-botox'],
'botox-duration':['botox-mechanism','botox-forehead-glabella-crowsfeet','botox-resistance'],
'botox-mechanism':['botox-duration','botox-forehead-glabella-crowsfeet','skin-botox'],
'botox-resistance':['botox-duration','masseter-botox','skin-botox-cautions'],
'masseter-botox':['titanium-salivary-botox','botox-resistance','overdone-treatments-5'],
'skin-botox-cautions':['skin-botox','botox-forehead-glabella-crowsfeet','botox-resistance'],
'skin-botox':['skin-botox-cautions','botox-forehead-glabella-crowsfeet','botox-mechanism'],
'face-massage-myths':['facial-bone-aging','skin-brightening-guide','shurink-guide'],
'flat-warts-removal':['seborrheic-keratosis','repair-cream-4','laser-toning'],
'laser-toning':['skin-brightening-guide','sylfirm-x','seborrheic-keratosis'],
'men-treatment-tier':['smooth-skin-order','shurink-guide','value-treatments-5'],
'neck-wrinkles':['neck-wrinkle-filler','skin-botox-cautions','radiesse-collagen'],
'overdone-treatments-5':['masseter-botox','ha-filler-longevity','filler-vascular-occlusion'],
'peanut-face-lifting-volume':['juvelook-volume-procedure','ulthera-600-shots','facial-bone-aging'],
'pre-wedding-quick-treatments':['titanium-lifting','radiesse-collagen','skin-botox-cautions'],
'radiesse-collagen':['pdlla-juvelook','juvelook-volume-procedure','neck-wrinkles'],
'repair-cream-4':['skin-brightening-guide','hydration-treatments','flat-warts-removal'],
'retouo-10-questions':['retouo-where-to-inject','pn-skinbooster','pdlla-juvelook'],
'retouo-where-to-inject':['retouo-10-questions','pn-skinbooster','radiesse-collagen'],
'rejuran-hb-plus':['pn-skinbooster','painless-rejuran','hydration-treatments'],
'shurink-guide':['hifu-side-effects','ulthera-600-shots','value-treatments-5'],
'skin-brightening-guide':['laser-toning','photoaging','repair-cream-4'],
'skin-treatments-21':['value-treatments-5','anti-aging-4050','men-treatment-tier'],
'smooth-skin-order':['sylfirm-x','laser-toning','skin-botox-cautions'],
'sylfirm-x':['smooth-skin-order','laser-toning','painless-rejuran'],
'thermage-vs-volnewmer':['ultrasound-vs-rf','volnewmer-red-4050','anti-aging-4050'],
'titanium-salivary-botox':['titanium-lifting','masseter-botox','shurink-guide'],
'titanium-lifting':['titanium-salivary-botox','pre-wedding-quick-treatments','ultrasound-lifting-timeline'],
'ulthera-600-shots':['ultrasound-lifting-timeline','hifu-side-effects','ultrasound-vs-rf'],
'value-treatments-5':['skin-treatments-21','shurink-guide','rejuran-hb-plus'],
'volnewmer-red-4050':['ultrasound-vs-rf','thermage-vs-volnewmer','anti-aging-4050'],
'facial-bone-aging':['nasolabial-fold-3-types','ultrasound-vs-rf','peanut-face-lifting-volume'],
'nasolabial-fold-3-types':['facial-bone-aging','juvelook-volume-procedure','ha-filler-longevity'],
'juvelook-volume-procedure':['pdlla-juvelook','nasolabial-fold-3-types','radiesse-collagen'],
}
def others(n, allnotes, depth):
    # 사람이 고른 목록(REL_FIX) 먼저, 새 노트는 같은 시술 이름이 겹치는 순서 → 최신 순 (2026-12-24)
    def kws(x): return {k for k in REL_KW if k in x['title'] + ' ' + x['tp']}
    me = kws(n); by = {x['slug']: x for x in allnotes}
    pick = [by[s] for s in REL_FIX.get(n['slug'], []) if s in by]
    def score(x):
        o = kws(x); return len(me & o) / max(1, len(me | o)) + (0.5 if x['tp'] == n['tp'] else 0)
    pool = [x for x in allnotes if x['slug'] != n['slug'] and x not in pick]
    pick = (pick + sorted(pool, key=lambda x: -score(x)))[:3]
    return '<section class="others"><h4>함께 읽으면 좋은 노트</h4><div class="grid">' + ''.join(card(x, depth) for x in pick) + '</div></section>'

def note_page(n, allnotes):
    depth = 2
    url = f"{SITE}/n/{n['slug']}/"
    secs, toc = [], []
    ex = EXTRA.get(n['slug'], {})
    def fig(k, alt):
        return f'<figure class="fig"><img src="../../img/{n["slug"]}-{k}.jpg" alt="{esc(alt)}" loading="lazy"></figure>'
    i = 0
    for s in n['secs']:
        i += 1
        h, t = sec_html(i, s); secs.append(h); toc.append((i, t))
        if ex.get('fig2') == i: secs.append(fig(2, t + ' 그림'))
        if ex.get('fig3') == i: secs.append(fig(3, '다른 연구의 숫자'))
    if ex.get('talk'):
        i += 1; toc.append((i, '원장 이야기'))
        secs.append(f'<h2 id="p{i}">원장으로서 덧붙이고 싶은 이야기</h2><ol class="talk">' + ''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a,b in ex['talk']) + '</ol>')
    if ex.get('recs'):
        i += 1; toc.append((i, '고민별 추천 시술'))
        h, _ = sec_html(i, ('고민별 추천 시술', None, 'TABLE', ex['recs'], f'<p class="keyline">{ex.get("recs_note","")}</p>'))
        secs.append(h)
    if ex.get('summary'):
        secs.append(f'<div class="sum"><div class="lab">정리</div><p>{ex["summary"]}</p><p class="go">시술 전 상담에서 내 얼굴에 맞는 방향을 함께 정해 보세요.</p></div>')
    fi = i + 1
    st = n['stat']
    d = n['date'].split('-')
    body = f'''<article class="art">
  <div class="ahead">
    <div class="crumb"><a href="../../">피부 논문 노트</a> · 논문 노트 · {n['tp']}</div>
    <h1>{n['title']}</h1>
    <div class="doc"><div class="ph" aria-hidden="true"><img src="../../mark_light.png" alt=""></div><div><b>정지원 대표원장 · 마이미의원</b><small>{int(d[0])}년 {int(d[1])}월 {int(d[2])}일 · 참고 논문 {len(n['refs'])}편 · {n['read']}분 읽기</small></div></div>
  </div>
  <div class="alay">
    <div class="body">
      <div class="one"><div class="lab">한 줄 답</div><p>{n['one']}</p></div>
      <div class="stat"><div class="n">{st[0]}<small>{st[1]}</small></div><p>{st[2]}<cite>{st[3]}</cite></p></div>
      {f'<div class="quote">{n["quote"]}</div>' if n['quote'] else ''}
      {chr(10).join(secs)}
      <div class="limit"><b>이 연구의 한계</b> · {n['limit']}</div>
      <h2 id="p{fi}">자주 묻는 질문</h2>
      <div id="faq"></div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in n['faq'])}
      {locline(n['slug'])}
      {author(2)}
    </div>
    <aside class="side"><div class="stick">
      <h4>이 글의 순서</h4>
      <nav class="toc">{''.join(f'<a href="#p{i}">{t}</a>' for i,t in toc)}<a href="#p{fi}">자주 묻는 질문</a></nav>
      <h4 style="margin-top:26px">참고 논문</h4>
      <ol>{''.join(f'<li>{r}{ref_link(p)}</li>' for r,p in n['refs'])}</ol>
      {f'<p class="disc">※ {n["disc"]}</p>' if n['disc'] else ''}
    </div></aside>
  </div>
</article>'''
    return page(n['title'] + ' | 선릉 마이미의원 피부 노트', n['desc'], url, depth, ldjson(n, url, n['faq']), body + others(n, allnotes, depth))

def video_page(v, allnotes):
    depth = 2
    url = f"{SITE}/v/{v['slug']}/"
    raw = v['raw'].replace('href="#/"', 'href="../../"').replace('src="mark_light.png"', 'src="../../mark_light.png"').replace('src="mark_gold.png"', 'src="../../mark_gold.png"')
    faq = re.findall(r'<summary>(.*?)</summary><p>(.*?)</p>', raw)
    faq = [(plain(q), plain(a)) for q,a in faq]
    v2 = dict(v); v2['refs'] = []
    extra = ldjson(v2, url, faq) + f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"VideoObject","name":v["card_t"],"description":v["desc"],"thumbnailUrl":ythumb(v["yt"]),"uploadDate":updt(v.get("vdate") or v["date"]),"embedUrl":f"https://www.youtube.com/embed/{v["yt"]}","contentUrl":f"https://youtu.be/{v["yt"]}"}, ensure_ascii=False)}</script>\n'
    raw = re.sub(r'<a class="yt"[^>]*>.*?</a>', yt_embed(v['yt'], v['card_t'], 2), raw, count=1, flags=re.S)
    raw = raw.replace('<a class="p" href="https://booking.naver.com/booking/13/bizes/767835">네이버 예약</a>', '<a class="p" href="https://link.mymeclinic.com/nt">예약 · 상담 · 이달의 이벤트</a><a href="https://booking.naver.com/booking/13/bizes/767835">네이버 예약</a>')
    raw = raw.replace('<h2 id="v6">', '<figure class="fig cap"><img src="../../img/skinbotox-1.jpg" alt="스킨보톡스 핵심 요약" loading="lazy"><figcaption>영상 핵심 요약: 피부 자체를 개선하는 시술, 눈 밑·입가는 피하고, 시술자의 숙련도가 중요해요</figcaption></figure><h2 id="v6">', 1)
    raw = re.sub(r'(<div class="author">)', lambda m: locline(v['slug']) + m.group(1), raw, count=1)
    body = f'<article class="art">{raw}</article>'
    return page(v['title'] + ' | 선릉 마이미의원 피부 노트', v['desc'], url, depth, extra, body + others(v, allnotes, depth))


from videos_data import V as VNOTES
def yt_embed(yt, title, depth):
    return (f'<div class="ytl" data-id="{yt}" role="button" tabindex="0" aria-label="영상 재생: {esc(title)}">'
            f'<img src="{ythumb(yt)}" alt="{esc(title)} 영상 썸네일" loading="lazy"><span class="pb" aria-hidden="true"></span></div>')
YT_JS = """<script>
document.querySelectorAll('.ytl').forEach(function(el){function go(){var w=document.createElement('div');w.className='ytf';var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+el.dataset.id+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.title=el.getAttribute('aria-label');w.appendChild(f);el.replaceWith(w)}el.addEventListener('click',go);el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});
</script>"""

def vnote_page(v, allnotes):
    depth = 2
    url = f"{SITE}/v/{v['slug']}/"
    secs, toc = [], []
    for i, s in enumerate(v['secs'], 1):
        if s[1] == 'TABLE':
            h, _ = sec_html(i, (s[0], None, 'TABLE', s[2]))
        else:
            h = f'<h2 id="p{i}">{s[0]}</h2>' + s[1]
        for ci, cf, cc in v.get('caps', []):
            if ci == i: h += f'<figure class="fig cap"><img src="../../img/{cf}" alt="{esc(cc)}" loading="lazy"><figcaption>{cc}</figcaption></figure>'
        secs.append(h); toc.append((i, s[0]))
    n = len(secs)
    if v.get('tl'):
        n += 1; toc.append((n, '시술 후 경과'))
        secs.append(f'<h2 id="p{n}">효과가 나타나는 시기</h2><div class="tl">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in v['tl']) + '</div>')
    for gt, qs in v.get('qa', []):
        n += 1; toc.append((n, gt))
        secs.append(f'<h2 id="p{n}">{gt}</h2>' + ''.join(f'<h3 class="qh" id="{qid(q)}">{q}</h3><p>{a}</p>' for q,a in qs))
    if v.get('rel'):
        secs.append('<div class="rel"><b>같이 보면 좋은 노트</b>' + ''.join(f'<a href="../../{u}/">{x}</a>' for x,u in v['rel']) + '</div>')
    if v.get('qrefs'):
        secs.append('<div class="qref"><b>참고 논문</b><ol>' + ''.join(f'<li>{x}{ref_link(p)}</li>' for x,p in v['qrefs']) + '</ol></div>')
    fi = n + 1
    ytu = f"https://youtu.be/{v['yt']}"
    body = f'''<article class="art">
  <div class="ahead">
    <div class="crumb"><a href="../../">피부 논문 노트</a> · 영상 노트 · {v['tp']}</div>
    <h1>{v['title']}</h1>
    <div class="doc"><div class="ph" aria-hidden="true"><img src="../../mark_light.png" alt=""></div><div><b>정지원 대표원장 · 마이미의원</b><small>영상 {v['dur']}를 글로 정리</small></div></div>
  </div>
  <div class="alay">
    <div class="body">
      {yt_embed(v['yt'], v['card_t'], depth)}
      <div class="one"><div class="lab">한 줄 답</div><p>{v['one']}</p></div>
      {chr(10).join(secs)}
      <h2 id="p{fi}">{'더 궁금한 질문' if v.get('qa') else '자주 묻는 질문'}</h2>
      <div id="faq"></div>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in v['faq'])}
      <p class="vnote">이 노트는 일반 정보이며, 시술 방법과 간격은 진료 후 피부 상태에 맞춰 정해요.</p>
      {locline(v['slug'])}
      {author(2, f'<a href="{ytu}">영상 보기</a>')}
    </div>
    <aside class="side"><div class="stick">
      <h4>이 글의 순서</h4>
      <nav class="toc">{''.join(f'<a href="#p{i}">{t}</a>' for i,t in toc)}<a href="#p{fi}">자주 묻는 질문</a></nav>
      <h4 style="margin-top:26px">이 글의 출처</h4>
      <p>닥터마이미 유튜브 「{esc(v['card_t'])}」 영상에서 원장이 설명한 내용을 정리했어요. <a href="{ytu}">영상 보기</a></p>
    </div></aside>
  </div>
</article>'''
    v2 = dict(v); v2['refs'] = v.get('qrefs', []); allq = v['faq'] + [(q,a) for _,qs in v.get('qa',[]) for q,a in qs if '먼저 상담' not in q]
    vo = {"@context":"https://schema.org","@type":"VideoObject","name":v['title'],"description":v['desc'],"thumbnailUrl":ythumb(v['yt']),"uploadDate":updt(v.get('vdate') or v['date']),"embedUrl":f"https://www.youtube.com/embed/{v['yt']}","contentUrl":ytu}
    extra = ldjson(v2, url, allq) + f'<script type="application/ld+json">{json.dumps(vo, ensure_ascii=False)}</script>\n'
    return page(v['title'] + ' | 선릉 마이미의원 피부 노트', v['desc'], url, depth, extra, body + others(v, allnotes, depth)).replace('</body>', YT_JS + '\n</body>')

def page(title, desc, url, depth, extra, inner):
    return head(title, desc, url, depth, extra) + f'''
<body class="read">
<div class="prog" id="prog"></div>
{mast(depth)}
{inner}
{foot()}
<script>
window.addEventListener('scroll',function(){{var h=document.documentElement;var p=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);document.getElementById('prog').style.width=(p*100)+'%'}},{{passive:true}});
</script>
</body>
</html>
'''

def home(notes, videos):
    feat = notes[0]
    allc = notes + videos
    tps_n = []; [tps_n.append(x['tp']) for x in notes if x['tp'] not in tps_n]
    nref = sum(len(x['refs']) for x in notes)
    desc = '선릉 마이미의원 정지원 원장이 피부·시술 질문에 논문 속 숫자와 직접 설명한 영상으로 답하는 노트. 리프팅·보톡스·스킨부스터·노화.'
    site_ld = {"@context":"https://schema.org","@type":"WebSite","name":"피부 논문 노트","url":SITE+"/","inLanguage":"ko","publisher":{"@type":"MedicalClinic","name":"마이미의원","url":"https://mymeclinic.com/"}}
    extra = f'<script type="application/ld+json">{json.dumps(site_ld, ensure_ascii=False)}</script>\n'
    inner = f'''<main class="home">
  <div class="wrap">
    <section class="hero">
      <div>
        <div class="orn">Evidence-based skin notes</div>
        <h1>진료실에서 자주 듣는 질문,<br><span>숫자와 근거로</span> 답합니다</h1>
        <p>광고 문구 대신 논문 초록 속 숫자, 그리고 원장이 직접 설명하는 영상으로 피부와 시술을 정리해 둔 노트예요. 모든 글에 출처가 달려 있어요.</p>
        <div class="doc"><div class="ph" aria-hidden="true"><img src="mark_light.png" alt=""></div><div><b>정지원 대표원장</b><small>마이미의원 · 선릉역 5·6번 출구 1분</small></div></div>
        <div class="stats"><div><b>{len(notes)}</b>논문 노트</div><div><b>{nref}</b>참고 논문</div><div><b>{len(videos)}</b>영상 노트</div></div>
      </div>
      <a class="feat" href="n/{feat['slug']}/">
        <div class="lab">최신 노트 · {feat['tp']}</div>
        <div class="big">{feat['num']}<small>{feat['u']}</small></div>
        <h2>{feat['card_a']}</h2>
        <div class="meta">{feat['date'].replace('-','.')} · 논문 {len(feat['refs'])}편 · {feat['read']}분 읽기</div>
      </a>
    </section>
    <div class="bar">
      <div class="seg" role="group" aria-label="노트 종류">
        <button type="button" data-k="n" aria-pressed="true">논문 노트<em>{len(notes)}</em></button>
        <button type="button" data-k="v" aria-pressed="false">영상 노트<em>{len(videos)}</em></button>
        <a class="qtab" href="q/">질문으로 찾기</a>
      </div>
      <div class="chips" id="chips" role="group" aria-label="주제"></div>
    </div>
    <div class="grid" id="grid">{''.join(card(x, 0) for x in allc)}</div>
  </div>
</main>'''
    js = '''<script>
(function(){
var kind='n',topic='전체',grid=document.getElementById('grid'),chips=document.getElementById('chips');
var cards=[].slice.call(grid.querySelectorAll('.card'));
function render(){
  var tps=['전체'];cards.forEach(function(c){if(c.dataset.k===kind&&tps.indexOf(c.dataset.tp)<0)tps.push(c.dataset.tp)});
  if(tps.indexOf(topic)<0)topic='전체';
  chips.innerHTML=tps.map(function(t){return '<button type="button" aria-pressed="'+(t===topic)+'">'+t+'</button>'}).join('');
  cards.forEach(function(c){c.hidden=!(c.dataset.k===kind&&(topic==='전체'||c.dataset.tp===topic))});
}
document.querySelector('.seg').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;kind=b.dataset.k;topic='전체';[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x===b)});render()});
chips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;topic=b.textContent;render()});
render();
})();
</script>'''
    return head('피부 논문 노트 | 선릉역 마이미의원 정지원 원장', desc, SITE+'/', 0, extra).replace('content="article"','content="website"') + f'''
<body>
{mast(0)}
{inner}
{foot()}
{js}
</body>
</html>
'''

GROUPS = [('보톡스', ('보톡스',)), ('리프팅', ('리프팅','울쎄라','볼뉴머','슈링크','티타늄','써마지','초음파','턱라인')), ('리쥬란·물광·스킨부스터', ('리쥬란','스킨부스터','물광','속건조','보습','쥬베룩','리투오','엑소좀')), ('기미·잡티·모공', ('토닝','기미','색소','실펌','모공','광노화','검버섯','사마귀','피부결','밝아')), ('필러·볼륨·주름', ('필러','볼륨','레디어스','주름','얼굴뼈'))]
def qpage(notes, vids):
    B = {g: [] for g, _ in GROUPS}; B['그 밖의 질문'] = []
    seen, nq = set(), 0
    for x in notes + vids:
        src = x['tp'] + ' ' + x['title']
        g = next((g for g, ks in GROUPS if any(k in x['tp'] for k in ks)), None) or next((g for g, ks in GROUPS if any(k in src for k in ks)), '그 밖의 질문')
        u = f"../{x['kind']}/{x['slug']}/"
        L = [(q, u + '#' + qid(q)) for _, qs in x.get('qa', []) for q, _a in qs if '먼저 상담' not in q] + [(q, u + '#faq') for q, _a in x.get('faq', [])]
        L = [(q, h) for q, h in L if not (q in seen or seen.add(q))]
        nq += len(L)
        if L: B[g].append((x, L))
    title = '피부 시술 질문 모음: 보톡스·리프팅·리쥬란·토닝'
    desc = f'보톡스, 울쎄라, 리쥬란, 물광주사, 레이저 토닝, 실펌X까지 진료실과 검색에서 많이 나오는 질문 {nq}개. 질문을 누르면 원장이 정리한 답으로 바로 가요.'
    from loc_qa import LOC
    B['선릉역에서 받기'] = []
    for x in notes + vids:
        if x['slug'] in LOC:
            q = LOC[x['slug']][0]
            for g in B:
                B[g] = [(y, [p for p in L if p[0] != q]) for y, L in B[g]]
            B['선릉역에서 받기'].append((x, [(q, f"../{x['kind']}/{x['slug']}/#faq")]))
    sec = ''
    for gi, (g, xs) in enumerate(B.items()):
        if not xs: continue
        sec += f'<section class="qg" id="g{gi}"><h2>{g}</h2>' + ''.join(f'<div class="qn"><h3><a href="../{x["kind"]}/{x["slug"]}/">{x["title"]}</a></h3><ul>' + ''.join(f'<li><a href="{h}">{q}</a></li>' for q, h in L) + '</ul></div>' for x, L in xs) + '</section>'
    jump = ''.join(f'<a href="#g{gi}">{g}</a>' for gi, (g, xs) in enumerate(B.items()) if xs)
    inner = f'''<main class="home"><div class="wrap qwrap"><h1 class="qt">질문으로 찾기</h1><p class="qd">많이 검색하시는 질문 {nq}개를 시술별로 모았어요. 누르면 답이 있는 곳으로 바로 가요.</p>
<label class="qs"><span>질문 검색</span><input id="qi" type="search" placeholder="예: 엠보싱, 화장, 몇 번" autocomplete="off"></label><nav class="qj" aria-label="시술별로 가기">{jump}</nav><p id="q0" hidden>맞는 질문이 없어요. 카톡으로 물어보시면 답해 드려요.</p>{sec}</div></main>'''
    js = '''<script>
document.getElementById('qi').addEventListener('input',function(){var k=this.value.replace(/\\s/g,'').toLowerCase(),any=0;
document.querySelectorAll('.qg').forEach(function(g){var s=0;g.querySelectorAll('.qn').forEach(function(n){var t=n.querySelector('h3').textContent.replace(/\\s/g,'').toLowerCase(),c=0;n.querySelectorAll('li').forEach(function(l){var ok=!k||(t+l.textContent.replace(/\\s/g,'').toLowerCase()).indexOf(k)>=0;l.hidden=!ok;if(ok)c++});n.hidden=!c;s+=c});g.hidden=!s;any+=s});document.getElementById('q0').hidden=!!any});
</script>'''
    return head(title + ' | 선릉 마이미의원 피부 노트', desc, SITE + '/q/', 1).replace('content="article"', 'content="website"') + f'''
<body>
{mast(1)}
{inner}
{foot()}
{js}
</body>
</html>
'''

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    # 새 노트가 README 의 제목·질문 규칙을 지키는지 알려 줌 (올리기는 막지 않음)
    for x in NOTES + VNOTES:
        nq = len(x.get('faq', [])) + sum(len(q) for _, q in x.get('qa', []))
        warn = []
        if nq < 8: warn.append(f'질문 {nq}개 → 8개 이상으로')
        if len(x['title']) > 40: warn.append(f"제목 {len(x['title'])}자 → 40자 안으로")
        if x.get('kind') == 'n' and re.search(r'\d+(\.\d+)?\s*(%|일|명|mm|cc|배|개)', x['title']): warn.append('제목의 연구 숫자는 빼고, 검색하는 말(효과 언제부터·유지기간·주기·부작용·차이)을 앞에')
        if warn: print('★ 규칙 확인', x['slug'], '|', ' / '.join(warn), '| README.md 「제목 쓰는 규칙」 참고')
    os.makedirs(OUT)
    notes = sorted(NOTES, key=lambda x: x['date'], reverse=True)
    for x in VNOTES:
        x['kind']='v'; x['meta']='영상 '+x['dur']
    vids = VIDEOS + VNOTES
    allnotes = notes + vids
    def w(rel, s):
        p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(s)
    w('index.html', home(notes, vids))
    for n in notes: w(f'n/{n["slug"]}/index.html', note_page(n, allnotes))
    for v in VIDEOS: w(f'v/{v["slug"]}/index.html', video_page(v, allnotes))
    for v in VNOTES: w(f'v/{v["slug"]}/index.html', vnote_page(v, allnotes))
    w('q/index.html', qpage(notes, vids))
    os.makedirs(os.path.join(OUT,'img'), exist_ok=True)
    for cf in os.listdir(os.path.join(ROOT,'caps')):
        if cf.endswith('.jpg'): shutil.copy(os.path.join(ROOT,'caps',cf), os.path.join(OUT,'img',cf))
    for slug, ex in EXTRA.items():
        for k in (2,3):
            if ex.get(f'fig{k}') or (k==5 and ex.get('fig5')):
                src = os.path.join(ex['src'], {2:'사진2_원리.png',3:'사진3_연구결과.png',5:'사진5_시술추천.png'}[k])
                if os.path.exists(src):
                    im = Image.open(src).convert('RGB'); im.thumbnail((900, 4000)); im.save(os.path.join(OUT,'img',f'{slug}-{k}.jpg'), quality=80, optimize=True)
                else: print('MISSING', src)
    # 블로그 원본 폴더가 없을 때(다른 대화·다른 컴퓨터) figs/ 저장본 사용
    for fp in sorted(os.listdir(os.path.join(ROOT,'figs'))) if os.path.isdir(os.path.join(ROOT,'figs')) else []:
        if not os.path.exists(os.path.join(OUT,'img',fp)): shutil.copy(os.path.join(ROOT,'figs',fp), os.path.join(OUT,'img',fp))
    for f in ('style.css', 'mark_gold.png', 'mark_light.png'):
        shutil.copy(os.path.join(ROOT, f), OUT)
    urls = [(SITE+'/', notes[0]['date']), (SITE+'/q/', max(x.get('mod', x['date']) for x in allnotes))] + [(f"{SITE}/n/{n['slug']}/", n.get('mod', n['date'])) for n in notes] + [(f"{SITE}/v/{v['slug']}/", v.get('mod', v['date'])) for v in vids]
    w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in urls) + '</urlset>\n')
    w('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    w('CNAME', 'notes.mymeclinic.com\n')
    # AI 안내 파일(llms.txt): 병원 기본 정보 + 노트 목록 (2026-12-17)
    from boards import BOARD_NAMES
    L = ['# 마이미의원 선릉 · 피부 논문 노트', '',
         '> 마이미의원 대표원장 정지원이 피부·시술 논문과 원장 유튜브(닥터마이미) 영상 내용을 정리한 노트입니다. 논문 숫자와 원장이 실제로 말한 내용만 담았습니다.', '',
         '병원 공식 정보(진료 방식, 원장 약력, 시술 설명, 자주 묻는 질문)는 홈페이지 안내 파일을 기준으로 봐 주세요: https://mymeclinic.com/llms.txt', '',
         '## 병원 기본 정보',
         '- 이름: 마이미의원 선릉 (진료과목 피부과)',
         '- 주소: 서울 강남구 테헤란로 333 신도벤처타워 11층 (선릉역 5·6번 출구 도보 1분)',
         '- 진료시간: 평일 10:30–20:00 (점심 14:00–15:00), 토요일 10:00–15:00 (점심시간 없음), 일요일·공휴일 휴진',
         '- 전화: 02-563-2332',
         '- 홈페이지: https://mymeclinic.com/', '',
         '## 시술 설명 페이지 (홈페이지)']
    L += [f'- {v}: https://mymeclinic.com/bbs/board.php?bo_table={k}' for k, v in BOARD_NAMES.items()]
    L += ['', '## 논문 노트']
    L += [f"- [{n['title']}]({SITE}/n/{n['slug']}/)" for n in notes]
    L += ['', '## 영상 노트 (원장 유튜브 정리)']
    L += [f"- [{v['title']}]({SITE}/v/{v['slug']}/)" for v in vids]
    w('llms.txt', '\n'.join(L) + '\n')
    # 공유 미리보기 그림(og:image): 논문 노트 = 사진2, 영상 노트 = 유튜브 썸네일, 그 외 = 병원 대표 그림
    ytmap = {x['slug']: x['yt'] for x in vids if x.get('yt')}
    for dp, _, fs in os.walk(OUT):
        for fn in fs:
            if not fn.endswith('.html'): continue
            fpth = os.path.join(dp, fn); rel = os.path.relpath(fpth, OUT).replace(os.sep, '/')
            m = re.match(r'([nv])/([a-z0-9-]+)/index\.html$', rel)
            img = 'https://mymeclinic.com/img/og_image.jpg'
            if m and m.group(1) == 'n' and os.path.exists(os.path.join(OUT, 'img', m.group(2) + '-2.jpg')):
                img = f"{SITE}/img/{m.group(2)}-2.jpg"
            elif m and m.group(1) == 'v' and m.group(2) in ytmap:
                img = ythumb(ytmap[m.group(2)])
            h = open(fpth, encoding='utf-8').read()
            if 'og:image' not in h:
                h = h.replace('<meta property="og:locale" content="ko_KR">', f'<meta property="og:locale" content="ko_KR">\n<meta property="og:image" content="{img}">\n<meta name="twitter:card" content="summary_large_image">', 1)
                open(fpth, 'w', encoding='utf-8').write(h)
    from boards import BOARDS
    idx = {}
    for x in NOTES: idx[x['slug']] = ('n', x['title'])
    for x in vids: idx[x['slug']] = ('v', x['title'])
    bj = {b: [{'u': f"{idx[s][0]}/{s}/", 't': idx[s][1], 'k': idx[s][0]} for s in sl if s in idx] for b, sl in BOARDS.items()}
    # 홈페이지 상자는 앞 4개만 보이므로, 제목이 그 페이지 시술로 시작하는 노트 → 시술 이름이 든 노트 → 나머지 순서로 (2026-12-24)
    KW = {'3_1':['울쎄라'],'3_3':['볼뉴머'],'3_6':['티타늄'],'3_2':['슈링크'],'3_4':['실리프팅'],'3_7':['레디어스'],'2_5':['스킨보톡스'],'6_2':['보톡스'],'2_4':['무통','리쥬란'],'8_1':['리쥬란'],'8_2':['엑소좀'],'8_3':['쥬베룩'],'8_5':['리투오'],'8_7':['물광','리바이브'],'6_1':['필러'],'2_1':['필러'],'2_2':['목주름'],'4_1':['토닝','기미'],'4_2':['편평사마귀','검버섯'],'7_1':['모공'],'7_5':['실펌'],'7_4':['피부'],'12_2':['남자'],'5_1':['여드름'],'5_2':['여드름'],'7_3':['여드름']}
    def rank(b, t):
        ps = [t.find(k) for k in KW.get(b, []) if k in t]
        r = 2 if not ps else (0 if min(ps) <= 10 else 1)
        q = 0 if ('효과 언제부터' in t or '효과와 유지기간' in t or '효과와 지속기간' in t) else 1 if '차이' in t else 4 if '부작용:' in t else 2 if ('효과' in t or '유지기간' in t) else 3
        return (r, (q + (0.5 if '써마지' in t else 0)) if r < 2 else 0, len(t) if r < 2 else 0)
    bj = {b: sorted(L, key=lambda x: rank(b, x['t'])) for b, L in bj.items()}
    missing = [s for sl in BOARDS.values() for s in sl if s not in idx]
    if missing: print('boards.py: 없는 slug', missing)
    w('boards.json', json.dumps({'v': 1, 'boards': bj}, ensure_ascii=False, separators=(',', ':')))
    w('naver7efe7121800b933ea2f3817a3e1eab4e.html', 'naver-site-verification: naver7efe7121800b933ea2f3817a3e1eab4e.html')
    w('404.html', page('찾는 노트가 없어요 · 피부 논문 노트', '', SITE+'/', 0, '', '<main class="home"><div class="wrap"><section class="hero"><div><h1>찾는 노트가 없어요</h1><p><a href="/">전체 노트로 가기</a></p></div></section></div></main>').replace('<body class="read">','<body>'))
    print(sorted(os.path.relpath(os.path.join(d,f), OUT) for d,_,fs in os.walk(OUT) for f in fs))

main()
