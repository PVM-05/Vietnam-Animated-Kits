"""Phụ đề kiểu Ricks: một đến hai từ một lần, đổi tức thì. Dấu | tách cụm; [..] vàng, {..} xanh, <..> cam."""
import re,json
from pathlib import Path
MAU={'[':'3BD4FF','{':'F7AB4D','<':'2B92FF'}
def tron(c):return re.sub(r'[\[\]{}<>|]','',c)
def cum(c):
 if '|' in c:return [x.strip() for x in c.split('|') if x.strip()]
 w=re.findall(r'[\[{<].+?[\]}>][.,!?…]*|\S+',c);r=[]
 for x in w:
  if r and len((r[-1]+' '+x).split())<=2 and not re.search(r'[.,!?…]$',r[-1]):r[-1]+=' '+x
  else:r.append(x)
 return r
def lich(loi,moc,tu=None):
 """[(khung đầu, khung cuối, cụm)]. Có loi-tu.json thì theo mốc từng từ, chưa có thì chia đều theo số tiếng."""
 ra=[]
 for i,((f,c),m) in enumerate(zip(loi,moc)):
  g=cum(c);n=[len(tron(x).split()) for x in g];dai=(m['end']-m['start'])*24;T=(tu or {}).get(str(i))
  if T and len(T)==sum(n):d=[T[sum(n[:k])]*24 for k in range(len(g))]+[dai]
  else:d=[dai*sum(n[:k])/sum(n) for k in range(len(g)+1)]
  d[0]=0
  for k,x in enumerate(g):ra.append([f+d[k],f+d[k+1]+(5 if k==len(g)-1 else 0),x])
 for a,b in zip(ra,ra[1:]):a[1]=min(a[1],b[0])
 return ra
def tg(f):s=f/24;return f'{int(s//3600)}:{int(s//60)%60:02d}:{s%60:05.2f}'
def chu(c):
 for k,e in zip('[{<',']}>'):c=re.sub(re.escape(k)+'(.+?)'+re.escape(e),lambda m:'\x01'+MAU[k]+'\x02'+m[1]+'\x03',c)
 return re.sub('\x01(.{6})\x02',r'{\\c&H00\1&}',c).replace('\x03',r'{\c&H00FFFFFF&}')
def viet(p,r):
 s='[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n'
 s+='Style: R,Be Vietnam Pro Black,92,&H00FFFFFF,&H00FFFFFF,&H00100C14,&H78000000,0,0,0,0,100,100,0,0,1,6,2,5,40,40,0,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'+''.join(f'Dialogue: 0,{tg(a)},{tg(b)},R,,0,0,0,,{{\\pos(540,1354)}}{chu(c)}\n' for a,b,c in r)
 Path(p).write_text(s,encoding='utf-8-sig')
