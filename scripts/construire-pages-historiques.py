"""Reprend les pages historiques dans le gabarit commun, sans scripts Lovable."""
from pathlib import Path
from lxml import html, etree
from urllib.parse import urljoin, urlsplit
from html import escape
import copy,json,re,runpy
ROOT=Path(__file__).resolve().parents[1]
BASE='https://repriz.net'
manifest=ROOT/'contenu/migration/pages-reprises.json'
if not manifest.exists():
 rows=json.loads((ROOT/'contenu/migration/routes.json').read_text())
 manifest.write_text(json.dumps([r['path'] for r in rows if r['status']=='a-migrer' and r['path']!='/flash-diagnostic'],ensure_ascii=False,indent=2))
paths=json.loads(manifest.read_text())
env=runpy.run_path(str(ROOT/'scripts/construire-contenus.py'))
FILES=env['FILES'];FILES.update({p:p.lstrip('/')+'/index.html' for p in paths})
FILES['/flash-diagnostic']='diagnostics/index.html'
# Localiser également les liens entre les 35 pages et le reste du site.
rows=json.loads((ROOT/'contenu/migration/inventaire-source.json').read_text())
report=[]
for row in rows:
 path=row['path']
 if path not in paths:continue
 source=(ROOT/row['source_file']).read_text();doc=html.fromstring(source)
 roots=doc.xpath('//main') or doc.xpath('//body/div[contains(concat(" ",normalize-space(@class)," ")," min-h-screen ")]')
 if not roots:roots=doc.xpath('//h1/ancestor::*[parent::body]')
 if not roots:raise ValueError('Contenu principal introuvable : '+path)
 core=copy.deepcopy(roots[0]);core.tag='div'
 # Exclure les éléments de navigation et les scripts de l'application source.
 for el in list(core.xpath('.//script|.//style|.//svg|.//noscript|.//footer|.//header[not(ancestor::article)]')):
  el.drop_tree()
 assetmap=ROOT/'contenu/migration/medias-repris.json'
 if assetmap.exists():env['DATA']['assets'].update(json.loads(assetmap.read_text()))
 for el in list(core.xpath('.//*[contains(text(),"Flash Diagnostic")]/ancestor::section[1]')):el.drop_tree()
 for select in list(core.xpath('.//select')):
  if select.getparent() is not None and select.getparent().getparent() is not None:select.getparent().drop_tree()
 if path=='/programme_essor':
  for section in list(core.xpath('.//form/ancestor::section[1]')):section.drop_tree()
 schemas=[]
 for script in doc.xpath('//script[@type="application/ld+json"]'):
  try:schemas.append(json.loads(script.text))
  except (ValueError,TypeError):pass
 # Les demandes commerciales aboutissent au seul formulaire Contact.
 # Les livrets publics sont accessibles directement : aucune nouvelle collecte de prospects.
 downloads=re.findall(r'resource_url:"(https?[^"<>]+)"',source)
 for form in list(core.xpath('.//form')):
  replacement=html.fragment_fromstring('<p class="legacy-action"><a class="button" href="'+escape(downloads[0] if downloads else 'https://diag.repriz.net/questionnaires' if path=='/diagnostics' else '/contact',quote=True)+'">'+('Accéder au livret' if downloads else 'Accéder aux questionnaires' if path=='/diagnostics' else 'Parler de mon projet')+' →</a></p>')
  form.getparent().replace(form,replacement)
 for button in list(core.xpath('.//button')):
  if button.xpath('ancestor::a'):button.drop_tag();continue
  text=button.text_content().strip()
  if not text or button.get('role')=='combobox':button.drop_tree();continue
  button.tag='a';button.attrib.clear();button.set('class','button')
  if 'PDF' in text:button.tag='button';button.set('type','button');button.set('data-print','')
  else:button.set('href','https://diag.repriz.net/questionnaires' if 'catalogue des diagnostics' in text or text=='Commencer' else '/contact')
 for el in core.iter():
  if not isinstance(el.tag,str):continue
  classes=el.get('class','') or '';cl=[]
  if 'grid' in classes.split():cl.append('legacy-grid')
  if 'border' in classes.split() or 'bg-card' in classes.split():cl.append('legacy-panel')
  if el.tag=='section':cl.append('legacy-section')
  if el.tag=='img':cl.append('legacy-image')
  if el.tag=='iframe':cl.append('legacy-embed')
  if el.tag=='a' and (el.get('class')=='button' or 'shadow-flat' in classes or 'inline-flex' in classes):cl.append('button')
  if el.tag=='a' and '/ressources/livret/' in el.get('href',''):el.set('href','/blog')
  if el.tag=='a' and 'flash-diagnostic' in el.get('href',''):el.set('href','/diagnostics')
  for attr in list(el.attrib):
   if attr not in ['href','src','alt','id','title','type','class','data-print','target','rel','colspan','rowspan','datetime']:del el.attrib[attr]
  if cl:el.set('class',' '.join(dict.fromkeys(cl)))
  elif el.get('class'):del el.attrib['class']
  if el.tag=='iframe':el.set('loading','lazy');el.set('title','Questionnaires REPRIZ' if 'diag.' in el.get('src','') else 'Vidéo ou inscription REPRIZ')
  if el.tag=='img':el.set('loading','lazy');el.set('decoding','async')
  if el.tag=='a' and el.get('href','').startswith('https://go.repriz.pro/widget/form/'):
   # Seule la réunion ESSOR conserve son inscription spécifique.
   if path!='/reunion-transmission-familiale':el.set('href','/contact')
  for attr in ['href','src']:
   val=el.get(attr)
   if val and val.startswith('/'):el.set(attr,BASE+val)
 # Actualiser l'adresse et les informations légales connues, sans réécrire les offres.
 text=html.tostring(core,encoding='unicode')
 text=text.replace('2 chemin de la Montagne, 11420 Lafage, France','20 rue d’Agen, 68000 Colmar, France').replace('Carcassonne B 980248041','Colmar 980 248 041')
 for h in core.xpath('.//h1')[1:]:h.tag='h2'
 text=html.tostring(core,encoding='unicode').replace('quatre associés','associés').replace('11420 Lafage','68000 Colmar').replace('2 chemin de la Montagne','20 rue d’Agen').replace('Carcassonne','Colmar').replace('1 IMPASSE JEAN PEYROT, 11420 LAFAGE','20 rue d’Agen, 68000 Colmar').replace('SAS au capital variable','SAS au capital de 98 500 €').replace('Colmar B 980248041','Colmar 980 248 041').replace('Représentée par : Hervé LAMBERT','Représentée par : FINANCIERE EPITYCHIA SAS, présidente')
 headings=core.xpath('.//h1')
 if not headings:text='<h1>'+escape(row['title'].split(' | ')[0])+'</h1>'+text
 if path=='/offres':
  text+='<section class="legacy-section"><h2>Explorer nos accompagnements et ressources</h2><ul>'+''.join('<li><a href="'+BASE+r['path']+'">'+escape(r['title'].split(' | ')[0])+'</a></li>' for r in rows if r['path'] in paths and not r['path'].startswith('/formations/') and r['path']!=path)+'</ul></section>'
 if path=='/catalogue-formations':
  formations=[r for r in rows if r['path'].startswith('/formations/')]
  text+='<section class="legacy-section"><h2>Choisir votre formation</h2><label for="formation-search">Rechercher dans les formations</label><input id="formation-search" type="search" placeholder="Management, reprise, IA…" aria-controls="formation-list"><p id="formation-status" role="status">12 formations disponibles</p><div id="formation-list" class="legacy-grid">'+''.join('<article class="legacy-panel" data-formation="'+escape(r['title']+' '+r['metas'].get('description',''),quote=True)+'"><h3><a href="'+BASE+r['path']+'">'+escape(r['title'].split(' — Formation')[0])+'</a></h3><p>'+escape(r['metas'].get('description',''))+'</p></article>' for r in formations)+'</div></section>'
 main='<article class="legacy-page"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a> / '+escape(row['title'])+'</nav>'+text+'</article>'+env['contact']()
 env['write_page'](path,row['title'],row['metas'].get('description',''),main,schemas)
 file=ROOT/'site'/FILES[path];out=html.parse(str(file));head=out.find('head')
 for img in out.xpath('//img[@srcset]'):
  img.attrib.pop('srcset',None);img.attrib.pop('sizes',None)
 for schema in out.xpath('//script[@type="application/ld+json"]'):
  data=json.loads(schema.text)
  if data.get('@type')=='BreadcrumbList':
   data['itemListElement']=[{'@type':'ListItem','position':1,'name':'Accueil','item':BASE+'/'},{'@type':'ListItem','position':2,'name':row['title'],'item':BASE+path}]
   schema.text=json.dumps(data,ensure_ascii=False)
 # Métadonnées sociales originales ; le canonical garde l'adresse historique.
 for name,value in row['metas'].items():
  if name.startswith(('og:','twitter:','article:')) or name=='author':
   if value in env['DATA']['assets']:value=BASE+'/'+env['DATA']['assets'][value]
   found=head.xpath('./meta[@name=$n or @property=$n]',n=name)
   if found:found[0].set('content',value)
   else:etree.SubElement(head,'meta',{'property' if name.startswith('og:') else 'name':name,'content':value})
 etree.SubElement(head,'link',rel='stylesheet',href=env['rel_url']('historique.css',FILES[path]))
 etree.SubElement(out.find('body'),'script',src=env['rel_url']('historique.js',FILES[path]),defer='')
 file.write_text('<!doctype html>\n'+html.tostring(out,encoding='unicode'))
 report.append({'path':path,'source_file':row['source_file'],'file':str(file.relative_to(ROOT)),'downloads':list(set(downloads)),'source_words':len(core.text_content().split())})
(ROOT/'contenu/migration/pages-reprises-controles.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(f'{len(report)} pages historiques reprises ; flash diagnostic retiré et redirigé vers diagnostics.')
