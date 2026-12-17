from pathlib import Path
import urllib.request,concurrent.futures,json,re
out=Path('site/assets');out.mkdir(parents=True,exist_ok=True)
assets={'logo.png':'https://files.leadconnectorhq.com/file/6af188db3f4edcbb005c7a72/repriz-logo.png','herve.jpg':'https://files.leadconnectorhq.com/file/6af40fbdbd36322ae225f65e/repriz-associe-herve-lambert.jpg','damien.jpg':'https://files.leadconnectorhq.com/file/6af40fbafbdd54a827b02450/repriz-associe-damien-feller.jpg','stephane.jpg':'https://files.leadconnectorhq.com/file/6af40fbbbd36322ae225f646/repriz-associe-stephane-lotz.jpg','hero.mp4':'https://repriz.net/__l5e/assets-v1/b93076a6-c9dc-4c76-91b4-f290fa95741e/hero-video.mp4'}
cache=Path('/tmp/repriz-audit')
x=json.loads((cache/'repriz.net.json').read_text())
for i in x['images']:
 src=i['src']
 if any(w in src for w in ['agroalimentaire','chaudronnerie','maintenance','informatique','paysagiste','vigneron','menuiserie','travaux-publics']):assets[src.split('/')[-1].split('-')[0]+'.jpg']='https://repriz.net'+src
for name in ['repriz.pro_famille.json','repriz.pro.json']:
 x=json.loads((cache/name).read_text())
 for i in x['images']:
  src=i['src']
  if any(k in src for k in ['metier-','devenir-']):assets[src.split('/')[-1]]=src
assets['outfit.css']='https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap'
assets['satoshi.css']='https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700,900&display=swap'
def fetch(item):
 name,url=item
 try:
  if not (out/name).exists():
   r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45);data=r.read(80000000);(out/name).write_bytes(data)
  return {'file':name,'url':url,'bytes':(out/name).stat().st_size}
 except Exception as e:return {'file':name,'url':url,'error':str(e)}
results=list(concurrent.futures.ThreadPoolExecutor(max_workers=8).map(fetch,assets.items()))
for css in ['outfit.css','satoshi.css']:
 p=out/css
 if p.exists():
  s=p.read_text();urls=list(dict.fromkeys(re.findall(r'url\([\'"]?(https:[^\)\'\"]+)',s)))
  for i,url in enumerate(urls):
   name=css.replace('.css','')+'-'+str(i)+'.'+url.split('?')[0].split('.')[-1];r=fetch((name,url));results.append(r)
   if 'error' not in r:s=s.replace(url,name)
  p.write_text(s)
Path('site/assets/sources.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
for r in results:print(r)
