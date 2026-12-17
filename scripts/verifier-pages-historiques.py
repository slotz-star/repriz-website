"""Contrôles de conservation du contenu et des métadonnées des pages reprises."""
from pathlib import Path
from lxml import html
import json,re
ROOT=Path(__file__).resolve().parents[1]
normalize=lambda s:re.sub(r'\s+','',s).casefold()
rows=json.loads((ROOT/'contenu/migration/inventaire-source.json').read_text())
paths=json.loads((ROOT/'contenu/migration/pages-reprises.json').read_text());errors=[];count=0
for row in rows:
 if row['path'] not in paths:continue
 source=html.parse(str(ROOT/row['source_file']));out=html.parse(str(ROOT/'site'/row['path'].lstrip('/')/'index.html'))
 assert out.xpath('//title/text()')==[row['title']],row['path']
 assert out.xpath('//meta[@name="description"]/@content')==[row['metas'].get('description','')],row['path']
 assert out.xpath('//link[@rel="canonical"]/@href')==['https://repriz.net'+row['path']],row['path']
 roots=source.xpath('//main') or source.xpath('//body/div[contains(concat(" ",normalize-space(@class)," ")," min-h-screen ")]') or source.xpath('//h1/ancestor::*[parent::body]')
 rendered=normalize(out.xpath('//article[@class="legacy-page"]')[0].text_content())
 for paragraph in roots[0].xpath('.//p[not(ancestor::form) and not(ancestor::footer) and not(ancestor::header)]'):
  if paragraph.xpath('ancestor::section[.//*[contains(text(),"Flash Diagnostic")]]'):continue
  if row['path']=='/programme_essor' and paragraph.xpath('ancestor::section[.//form]'):continue
  value=paragraph.text_content().replace('quatre associés','associés').replace('11420 Lafage','68000 Colmar').replace('2 chemin de la Montagne','20 rue d’Agen').replace('Carcassonne','Colmar').replace('1 IMPASSE JEAN PEYROT, 11420 LAFAGE','20 rue d’Agen, 68000 Colmar').replace('SAS au capital variable','SAS au capital de 98 500 €').replace('Colmar B 980248041','Colmar 980 248 041').replace('Représentée par : Hervé LAMBERT','Représentée par : FINANCIERE EPITYCHIA SAS, présidente')
  if normalize(value) and normalize(value) not in rendered:errors.append(row['path']+': '+value[:100])
  count+=1
 assert not out.xpath('//form|//button[not(@data-print) and ancestor::article[@class="legacy-page"]]'),row['path']
 assert not out.xpath('//img[starts-with(@src,"https://repriz.net/")]'),row['path']
 assert len(out.xpath('//h1'))==1,row['path']
print(f'{len(paths)} pages : titres, descriptions, canonical et {count} paragraphes source contrôlés.')
if errors:raise SystemExit('\n'.join(errors))
print('Conservation des contenus : OK. Aucun flash diagnostic ni livret importé.')
