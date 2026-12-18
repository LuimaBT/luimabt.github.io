"""Builds es/index.html from the generated English index.html.
Run from the repo root, after i18n/build_index_en.py:  python3 i18n/build_es.py
Strings come from i18n/es.json (older copy) and i18n/es_run.json (run-sheet copy)."""
import json,re,html
src=open('index.html',encoding='utf-8').read()
norm=lambda x:re.sub(r'\s+',' ',x).strip()
D={}
for f in ('i18n/es.json','i18n/es_run.json'):
    for k,v in json.load(open(f,encoding='utf-8')).items(): D[norm(html.unescape(k))]=v
KEEP_EN={'LB','ES','Valencia','LMBSL','EVA','Foundation','Madrid Gran Vía','Futbolmanía Madrid'}
miss=[]
def tr(raw):
    n=norm(html.unescape(raw))
    if n in D:
        lead=raw[:len(raw)-len(raw.lstrip())]; trail=raw[len(raw.rstrip()):]
        return lead+html.escape(D[n],quote=False)+trail
    if re.search(r'[A-Za-zÀ-ÿ]{3}',n): miss.append(n)
    return raw
# text nodes (outside script/style)
parts=re.split(r'(<script[^>]*>.*?</script>|<style[^>]*>.*?</style>)',src,flags=re.S)
for i,pt in enumerate(parts):
    if i%2==0: parts[i]=re.sub(r'>([^<>]+)<',lambda m:'>'+tr(m.group(1))+'<',pt)
out=''.join(parts)
def attr(m):
    name,val=m.group(1),m.group(2); n=norm(html.unescape(val))
    return '%s="%s"'%(name,html.escape(D[n],quote=True)) if n in D else m.group(0)
out=re.sub(r'\b(alt|aria-label|title)="([^"]*)"',attr,out)
# language toggle: ES page links back to EN
out=re.sub(r'<a class="lang" href="es/" hreflang="es" lang="es" aria-label="[^"]*">[^<]*</a>','<a class="lang" href="../" hreflang="en" lang="en" aria-label="View in English">EN</a>',out)
# head
out=out.replace('<html lang="en">','<html lang="es">')
HEAD=[('<title>Luis Báez — Project and product lead, building with AI</title>','<title>Luis Báez — Líder de proyectos y producto, construyendo con IA</title>'),
('content="Luis Báez is a project and product lead with 13+ years of client leadership and multi-market delivery (adidas, ŠKODA, IIHF) who now builds AI-enabled products and runs his own food and content brands. Based in Valencia, Spain."','content="Luis Báez es líder de proyectos y producto con más de 13 años de liderazgo con clientes y entrega en múltiples mercados (adidas, ŠKODA, IIHF) que ahora crea productos con IA y dirige sus propias marcas de alimentación y contenido. Con base en Valencia, España."'),
('content="Luis Báez — Project and product lead"','content="Luis Báez — Líder de proyectos y producto"'),
('content="Every project is a row you can open: retail roll-outs across 12 markets, AI products in build, and brands I run myself."','content="Cada proyecto es una fila que puedes abrir: despliegues retail en 12 mercados, productos de IA en construcción y marcas que dirijo yo mismo."'),
('<link rel="canonical" href="https://luimabt.github.io/">','<link rel="canonical" href="https://luimabt.github.io/es/">'),
('<meta property="og:url" content="https://luimabt.github.io/">','<meta property="og:url" content="https://luimabt.github.io/es/">'),
('<meta property="og:locale" content="en_GB">','<meta property="og:locale" content="es_ES">'),
('Skip to the work','Saltar al contenido')]
for a,b in HEAD: out=out.replace(a,b)
# decimal and thousands formats
out=re.sub(r'(€\d+)\.(\d)M',r'\1,\2M',out); out=out.replace('5,000','5.000')
# relative paths
out=re.sub(r'(src|href|srcset)="(assets/|favicon\.svg)',lambda m:'%s="../%s'%(m.group(1),m.group(2)),out)
out=re.sub(r'url\((["\']?)assets/',r'url(\1../assets/',out)
open('es/index.html','w',encoding='utf-8').write(out)
print('written es/index.html',len(out)); 
seen=[]
for m in miss:
    if m not in seen and m not in KEEP_EN: seen.append(m)
print(len(seen),'untranslated text nodes'); 
for m in seen: print(' ·',m[:110])
