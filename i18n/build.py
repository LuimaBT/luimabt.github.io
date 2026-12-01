import json,re,sys
from html.parser import HTMLParser
src=open('index.html',encoding='utf-8').read()
src=re.sub(r'\s*<li class="lang">.*?</li>','',src)
RAW=[
('13+ years across adidas, P&amp;G, Estée Lauder, Samsung, Levi’s and FC Barcelona','Más de 13 años con adidas, P&amp;G, Estée Lauder, Samsung, Levi’s y FC Barcelona'),
('Two hero vehicles for Apple TV+’s <span class="hot blk">Foundation.</span>','Dos vehículos protagonistas para <span class="hot blk">Foundation</span>, de Apple TV+.'),
('Apple TV+, <i>Foundation</i> Season 3','Apple TV+, <i>Foundation</i>, temporada 3'),
('Get in touch','Hablemos'),
('<h3>Content &amp; channels</h3>','<h3>Contenido y canales</h3>'),
('<h3>Strategy &amp; partnerships</h3>','<h3>Estrategia y alianzas</h3>'),

]
for a,b in RAW:
    assert a in src,a
    src=src.replace(a,b)

D=json.load(open('i18n/es.json',encoding='utf-8'))
def norm(s):return re.sub(r'\s+',' ',s).strip()
D={norm(k):v for k,v in D.items()}
missing=[]
def tr(s):
    n=norm(s)
    if not n or n in D:
        if not n:return s
        lead=s[:len(s)-len(s.lstrip())];trail=s[len(s.rstrip()):]
        return lead+D[n]+trail
    missing.append(n);return s
ATTR={'alt','aria-label','title'}
out=[];pos=0
class P(HTMLParser):
    def __init__(s):super().__init__(convert_charrefs=False);s.skip=0;s.rep=[]
    def handle_starttag(s,tag,attrs):
        if tag in('script','style'):s.skip+=1
        raw=s.get_starttag_text()
        new=raw
        for k,v in attrs:
            if v and (k in ATTR or (k=='content' and ('name',"description") in attrs or k=='content' and any(a[1] in('og:title','og:description','twitter:title','twitter:description') for a in attrs))):
                if k=='content' and v.startswith('width='):continue
                t=tr(v)
                if t!=v:new=new.replace(v,t.replace('"','&quot;'),1)
        if new!=raw:
            ln,col=s.getpos();s.rep.append((ln,col,len(raw),new))
    def handle_endtag(s,tag):
        if tag in('script','style'):s.skip-=1
    def handle_data(s,d):
        if s.skip:return
        t=tr(d)
        if t!=d:
            ln,col=s.getpos();s.rep.append((ln,col,len(d),t))
p=P();p.feed(src)
lines=src.split('\n');off=[0]
for l in lines:off.append(off[-1]+len(l)+1)
reps=sorted([(off[ln-1]+col,L,new) for ln,col,L,new in p.rep],reverse=True)
html=src
for a,L,new in reps:html=html[:a]+new+html[a+L:]
open('/tmp/i18n/missing.txt','w').write('\n'.join(sorted(set(missing))))

H=html
H=H.replace('<html lang="en">','<html lang="es">')
H=re.sub(r'(src|href|poster|srcset)="(assets/|favicon\.svg)',lambda m:m.group(1)+'="../'+m.group(2),H)
H=H.replace('<meta property="og:type" content="website">','<meta property="og:type" content="website">\n<meta property="og:locale" content="es_ES">\n<meta property="og:url" content="https://luimabt.github.io/es/">')
H=H.replace('<link rel="icon"','<link rel="canonical" href="https://luimabt.github.io/es/">\n<link rel="alternate" hreflang="en" href="https://luimabt.github.io/">\n<link rel="alternate" hreflang="es" href="https://luimabt.github.io/es/">\n<link rel="alternate" hreflang="x-default" href="https://luimabt.github.io/">\n<link rel="icon"',1)
H=H.replace('<li><a class="btn" href="#contact">','<li class="lang"><a href="../" hreflang="en" lang="en" aria-label="Read in English"><b>ES</b> / EN</a></li>\n      <li><a class="btn" href="#contact">',1)
import os;os.makedirs('es',exist_ok=True)
open('es/index.html','w',encoding='utf-8').write(H)
print(len(set(missing)),'missing')
print(len(set(missing)),'missing')
