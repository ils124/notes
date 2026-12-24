#!/usr/bin/env python3
"""원장님이 영상에서 한 말 찾기.  python3 _src/transcripts/find.py 비립종 [같이 있을 말 ...]
앞뒤 한 줄까지 같이 보고, 누르면 그 말부터 나오는 주소를 보여 줌."""
import sys,glob,os
q=sys.argv[1:]; d=os.path.dirname(os.path.abspath(__file__)); R=[]
for f in glob.glob(d+'/*/*.txt'):
    L=open(f,encoding='utf-8').read().split('\n'); t=L[0][2:]; i=os.path.basename(f)[:-4]; r=L[3:]
    for n,x in enumerate(r):
        w=' '.join(y.split('\t',1)[-1] for y in r[max(0,n-1):n+2])
        if q[0] in x and all(k in w for k in q): R.append((t,i,x.split('\t')[0],w))
last=None
for t,i,s,w in sorted(R):
    if t!=last: print('\n■',t); last=t
    print(f'  https://youtu.be/{i}?t={s}  {w}')
print(f'\n{len(R)}곳')
