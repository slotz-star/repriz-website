"""Archive les pages publiques nécessaires au maintien des URL de repriz.net."""
from pathlib import Path
from urllib.parse import urlsplit
from lxml import html, etree
import concurrent.futures, json, urllib.request

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'contenu/migration'
SOURCES=ROOT/'contenu/sources'
BASE='https://repriz.net'

def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=45).read()

def capture(path):
    name=(path.strip('/').replace('/','__') or 'accueil')+'.html'
    dest=SOURCES/name
    if not dest.exists():dest.write_bytes(get(BASE+path))
    return path,dest

def run():
    OUT.mkdir(parents=True,exist_ok=True)
    sitemap=get(BASE+'/sitemap.xml')
    (OUT/'sitemap-source.xml').write_bytes(sitemap)
    root=etree.fromstring(sitemap)
    urls=[e.text for e in root.findall('.//{*}loc')]
    paths=[urlsplit(url).path for url in urls]
    # Pages légales déjà liées dans le pied de page public.
    paths+=['/mentions-legales','/politique-confidentialite','/cgu']
    rows=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        captures=list(pool.map(capture,dict.fromkeys(paths)))
    for path,file in captures:
        doc=html.parse(str(file))
        metas={e.get('name') or e.get('property'):e.get('content') for e in doc.xpath('//meta[@content]')}
        main=doc.xpath('//main')
        schemas=[]
        for el in doc.xpath('//script[@type="application/ld+json"]'):
            try:schemas.append(json.loads(el.text))
            except (ValueError,TypeError):pass
        rows.append({'path':path,'source':BASE+path,'source_file':file.relative_to(ROOT).as_posix(),
            'sitemap':BASE+path in urls,'title':doc.xpath('//title/text()')[0] if doc.xpath('//title/text()') else '',
            'metas':metas,'canonical':doc.xpath('//link[@rel="canonical"]/@href'),
            'h1':doc.xpath('//h1/text()'),'main_count':len(main),
            'main_chars':len(main[0].text_content()) if main else 0,'schemas':schemas})
    (OUT/'inventaire-source.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    try:(OUT/'robots-source.txt').write_bytes(get(BASE+'/robots.txt'))
    except Exception as exc:print('robots.txt non récupéré :',type(exc).__name__)
    print(f'{len(urls)} URL de sitemap et {len(rows)-len(urls)} pages légales archivées.')
    for row in rows:
        print(row['path'],row['main_count'],row['main_chars'],row['title'])

if __name__=='__main__':run()
