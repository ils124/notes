# 사용: imp.py 출력폴더 조각파일...
import json,sys,re,os,glob
out=sys.argv[1];s=''
for f in sys.argv[2:]:
    t=json.load(open(f))[0]['text'];t=t[:t.rindex('"')+1];d=json.JSONDecoder().raw_decode(t)[0];n,d=d.split(' ',1);s+=d
print('total',n,len(s.encode('utf-16-le'))//2)
os.makedirs(out,exist_ok=True)
FIX=[(r'편평\s?(사막이|사막귀|사막|사가|삼일|산하기는|3막이만)','편평사마귀'),(r'평평사가','편평사마귀'),(r'(현관종|한강종|상관종|한간종)','한관종'),(r'피지(음|잼|샘)\s?증식\s?증','피지샘증식증'),(r'주베룩','쥬베룩'),(r'닥터 ?마(인|임|마|마이)?입니다','닥터마이미입니다')]
c=0
for b in re.split(r'(?:^|\n)(?=@@[LS]\t)',s):
    if not b.strip(): continue
    h,*L=b.split('\n');k,i,ti=h[2:].split('\t');c+=1
    o=[f'# {ti}',f'https://youtu.be/{i} · {"롱폼" if k=="L" else "숏폼"}','']
    cur=None
    for l in L:
        a,x=l.split('|',1);a=float(a)
        if re.fullmatch(r'\[[^\]]*\]',x.strip()): continue
        if cur is None: cur=[a,x]
        elif len(cur[1])+len(x)<70 and a-cur[0]<9 and not re.search(r'[.?!]$',cur[1]): cur[1]+=' '+x
        else: o.append(f'{int(cur[0])}\t{cur[1]}');cur=[a,x]
    if cur:o.append(f'{int(cur[0])}\t{cur[1]}')
    t='\n'.join(o)
    for p,q in FIX:t=re.sub(p,q,t)
    open(f'{out}/{i}.txt','w').write(t+'\n')
print('videos',c)
