import re,json,pathlib
P=pathlib.Path
raw=P('brief.txt').read_text('utf8')
lines=re.findall(r'^\d:\d\d - "(.+)"',raw,re.M)
times=[1,8,10.7,12.85,16,20.45,22.8,26.05,28.95,31.5,35.95,38.35,41.15,48,52.85,65.6,69,77.95,81,86.85,88.45,90]
assert len(lines)==21
def stamp(t):
 ms=round(t*1000)
 return f'00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}'
srt=''
beats=[]
for i,line in enumerate(lines):
 t=times[i]; end=min(times[i+1]-.045,t+min(5.9,.245*len(line.split())+.42))
 srt+=f'{i+1}\n{stamp(t)} --> {stamp(end)}\n{line}\n\n'
 say=line.replace('843','tám bốn ba').replace('390','ba chín không').replace('1975','một nghìn chín trăm bảy mươi lăm').replace('30 tháng 4','ba mươi tháng tư')
 beats.append(dict(line=say,first=round(24*t),frames=round(24*(end-t))))
P('VietNam.srt').write_text(srt,encoding='utf-8-sig')
P('voice.json').write_text(json.dumps(dict(fps=24,scenes=[dict(start=0,beats=beats)]),ensure_ascii=False,indent=2),'utf8')
