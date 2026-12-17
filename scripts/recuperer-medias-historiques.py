"""Archive les médias publics des pages reprises pour supprimer la dépendance à l'ancien hébergement."""
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlsplit
from lxml import html
from PIL import Image
from io import BytesIO
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]
urls=set()
for row in json.loads((ROOT/'contenu/migration/pages-reprises-controles.json').read_text()):
 doc=html.parse(str(ROOT/row['file']))
 for value in doc.xpath('//img/@src|//meta[@property="og:image"]/@content|//meta[@name="twitter:image"]/@content'):
  if value.startswith('https://repriz.net/'):urls.add(value)
media={};checks=[]
for url in sorted(urls):
 name=hashlib.sha256(url.encode()).hexdigest()[:16]
 suffix=Path(urlsplit(url).path).suffix
 raw=ROOT/'contenu/medias-originaux'/('historique-'+name+suffix)
 if not raw.exists():
  with urlopen(Request(url,headers={'User-Agent':'REPRIZ migration'}),timeout=30) as response:data=response.read()
  Image.open(BytesIO(data)).verify();raw.write_bytes(data)
 img=Image.open(raw);img.thumbnail((1600,1600));img=img.convert('RGB')
 dest='assets/images/historique-'+name+'.webp';img.save(ROOT/'site'/dest,'WEBP',quality=84)
 media[url]=dest;checks.append({'source':url,'file':'site/'+dest,'width':img.width,'height':img.height})
(ROOT/'contenu/migration/medias-repris.json').write_text(json.dumps(media,ensure_ascii=False,indent=2))
(ROOT/'contenu/migration/medias-repris-controles.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
print(f'{len(media)} médias publics archivés et optimisés.')
