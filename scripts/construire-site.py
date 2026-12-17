from pathlib import Path
from lxml import html,etree
import json,re,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'site';MAQ=ROOT/'maquettes'
files={'accueil-repriz-maquette.html':'index.html',**{s+'.html':s+'.html' for s in ['transmettre','reprendre','famille','salarie','repreneur','devenir-repreneur']}}
videoids={'transmettre':'vid_cmw7gdu9z005108l2aymhf2ti','reprendre':'vid_cmxoasxwg004302lc5l74gf7g','famille':'vid_cmw7gdu9z005108l2aymhf2ti','salarie':'vid_cmw7glcbc000g08ib3w2b5m7x','repreneur':'vid_cmwhg74dz000302in58j2h5ek','devenir-repreneur':'vid_cmxoatcrg007w02lcaki5655v'}
meta={'index':('REPRIZ — Préparer la transmission et la reprise de votre PME','Des entrepreneurs pour préparer votre transmission, votre reprise et la suite de votre entreprise. Cabinet de conseil en Alsace et Grand Est.'),'transmettre':('Transmettre mon entreprise | REPRIZ','Préparez votre entreprise, votre successeur et le passage de relais. Un premier échange gratuit et confidentiel avec un associé REPRIZ.'),'reprendre':('Reprendre une entreprise | REPRIZ','Validez votre projet de reprise, préparez votre financement et votre prise de fonction. Découvrez les parcours ESSOR et CAP de REPRIZ.'),'famille':('Transmettre son entreprise en famille | REPRIZ','Préparez votre fils ou votre fille à diriger et clarifiez le passage de relais. Formation ESSOR et accompagnement de la transmission familiale.'),'salarie':('Reprendre l’entreprise où vous travaillez | REPRIZ','De salarié à dirigeant : préparez votre projet, votre négociation et votre prise de fonction avec ESSOR et REPRIZ.'),'repreneur':('Racheter une entreprise : se préparer | REPRIZ','Choisir la bonne entreprise, préparer la reprise et réussir votre prise de fonction. ESSOR et CAP vous accompagnent dans les moments clés.'),'devenir-repreneur':('Devenir repreneur d’entreprise | REPRIZ','Cadre, ingénieur ou salarié en réflexion : explorez la reprise d’entreprise et construisez votre projet avec REPRIZ, même sans cible identifiée.')}
def node(s):return html.fragment_fromstring(s)
def replace(old,new):old.getparent().replace(old,new)
def img(src,alt,cl='',eager=False):return node(f'<img src="assets/{src}" alt="{alt}" class="{cl}" loading="{"eager" if eager else "lazy"}" decoding="async">')
footer='''<footer class="site-footer"><div class="footer-top"><div class="footer-brand"><a href="index.html"><img src="assets/logo.png" alt="REPRIZ — Accueil" width="142" height="44" loading="lazy"></a><p>Cabinet de conseil pour dirigeants et repreneurs de PME.<br>Des entrepreneurs pour des entrepreneurs.</p><p>Alsace et Grand Est<br><a href="mailto:contact@repriz.net">contact@repriz.net</a></p></div><div><h3>Préparer la suite</h3><a href="transmettre.html">Transmettre mon entreprise</a><a href="reprendre.html">Reprendre une entreprise</a><a href="index.html#structurer">Structurer mon entreprise</a><a href="index.html#equipe">Rencontrer les associés</a></div><div><h3>Votre parcours</h3><a href="famille.html">Transmettre en famille</a><a href="salarie.html">Reprendre comme salarié</a><a href="repreneur.html">Racheter une entreprise</a><a href="devenir-repreneur.html">Devenir repreneur</a></div></div><div class="footer-bottom"><span>© 2026 REPRIZ · Marque de NEXUS SAS · SIREN 980 248 041</span><span><a href="https://repriz.net/mentions-legales">Mentions légales</a><a href="politique-confidentialite/index.html">Confidentialité</a></span></div></footer>'''
dialog='''<dialog id="media-dialog" aria-labelledby="dialog-title"><div class="dialog-head"><h2 id="dialog-title">Échanger avec REPRIZ</h2><button class="dialog-close" type="button" aria-label="Fermer la fenêtre">×</button></div><div class="dialog-body"></div><p class="dialog-note"><a id="dialog-fallback" target="_blank" rel="noopener">Ouvrir dans un nouvel onglet</a> · <a href="politique-confidentialite/index.html">Confidentialité</a></p></dialog>'''
for src,dest in files.items():
 slug=dest[:-5];doc=html.fromstring((MAQ/src).read_text());head=doc.find('head');body=doc.find('body')
 for old in doc.xpath('//style|//script|//*[@class="draft"]'):
  old.getparent().remove(old)
 for title in head.findall('title'):head.remove(title)
 t=etree.SubElement(head,'title');t.text=meta[slug][0]
 for name,value in [('description',meta[slug][1]),('theme-color','#f0f0f0')]:etree.SubElement(head,'meta',name=name,content=value)
 etree.SubElement(head,'link',rel='stylesheet',href='styles.css')
 etree.SubElement(head,'link',rel='icon',href='assets/logo.png',type='image/png')
 org={'@context':'https://schema.org','@type':'Organization','name':'REPRIZ','legalName':'NEXUS SAS','url':'https://repriz.net/','email':'contact@repriz.net','identifier':'980248041','areaServed':{'@type':'AdministrativeArea','name':'Grand Est'}}
 script=etree.SubElement(head,'script',type='application/ld+json');script.text=json.dumps(org,ensure_ascii=False)
 body.insert(0,node('<a class="skip-link" href="#contenu">Aller au contenu</a>'))
 main=doc.find('body/main');main.set('id','contenu')
 oldheader=body.find('header');is_home=slug=='index';active='transmettre' if slug in ['transmettre','famille'] else 'reprendre'
 nav=f'''<header class="site-header"><div class="header-inner"><a class="logo" href="index.html" aria-label="REPRIZ — Accueil"><img src="assets/logo.png" alt="REPRIZ" width="142" height="44" fetchpriority="high"></a><button type="button" class="menu-button" aria-expanded="false" aria-controls="navigation"><span>Menu</span><span class="menu-lines" aria-hidden="true"></span></button><nav id="navigation" class="site-nav" aria-label="Navigation principale"><a href="transmettre.html" {'aria-current="page"' if not is_home and active=='transmettre' else ''}>Transmettre</a><a href="reprendre.html" {'aria-current="page"' if not is_home and active=='reprendre' else ''}>Reprendre</a><a class="minor-nav" href="index.html#structurer">Conseil aux dirigeants</a><a href="cas-clients.html">Cas clients</a><a href="blog.html">Blog</a></nav><a class="button header-contact" href="#equipe">Échanger 30 minutes <span aria-hidden="true">↗</span></a></div></header>'''
 nav=nav.replace('<a href="cas-clients.html">','<a class="mobile-nav-contact" href="index.html#equipe">Échanger 30 minutes</a><a href="cas-clients.html">')
 replace(oldheader,node(nav))
 # Enlever les annotations de conception et relier les véritables demandes de contact.
 for el in list(doc.xpath('//p')):
  txt=el.text_content()
  if any(k in txt for k in ['illustratif dans','Votre choix pour cette maquette','choix de l’associé est illustratif','choix d’un associé est illustratif']):el.getparent().remove(el)
  elif el.get('id') in ['chosen','chosen-person']:el.getparent().remove(el)
  else:
   for e in el.iter():
    if e.text:e.text=e.text.replace('Le site source indique qu’ESSOR','ESSOR').replace(' à ce jour.',' actuellement.').replace(' Le formulaire s’ouvre sur le site actuel.','').replace(' Le bouton ouvre le formulaire du site actuel.','').replace('Les vidéos restent accessibles sur repriz.pro ; les parcours détaillés sont reliés aux maquettes locales.','')
 for a in doc.xpath('//a[@href]'):
  href=a.get('href');a.set('href',href.replace('accueil-repriz-maquette.html','index.html'))
  if 'https://repriz.net/rendez-vous' in href:
   a.set('href','https://go.repriz.pro/widget/form/Xo99djP1Uxv21fApvRMa?origine=site-'+slug);a.set('data-contact','Échanger avec REPRIZ')
  first=a.get('data-associe') or a.get('data-person')
  if first:
   a.attrib.pop('data-associe',None);a.attrib.pop('data-person',None)
  if a.get('href')=='#equipe' and 'button' in (a.get('class') or ''):
   a.set('href','contact/index.html')
  # Réunions : ouvrir le formulaire officiel, sans navigation hors du parcours.
  if a.text_content().startswith('Recevoir les dates') and href.startswith('https://repriz.pro/'):
   a.set('href','https://go.repriz.pro/widget/form/Z6d0l4V8atijlWPnYeAB?origine=site-'+slug);a.set('data-contact','Les prochaines réunions ESSOR')
 for el in doc.cssselect('.bio') if False else doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," bio ")] | //div[@class="team-grid"]/article'):
  name=el.xpath('.//h3')[0].text_content();key='herve' if 'Hervé' in name else 'damien' if 'Damien' in name else 'stephane'
  old=el.xpath('.//div[@class="portrait"] | .//div[@class="sketch"]')
  if old:replace(old[0],img('stephane-studio.webp' if key=='stephane' else key+'.jpg',name+' — Associé REPRIZ','portrait-img'))
  for link in el.xpath('.//a[contains(concat(" ",normalize-space(@class)," ")," button ")]'):
   link.clear();link.set('class','button');link.set('href','fondateur_'+key+'/index.html')
   link.set('aria-label','Voir le parcours '+('d’' if key=='herve' else 'de ')+name)
   link.text='Voir le parcours ';link.append(node('<span aria-hidden="true">→</span>'))
 for section in doc.xpath('//*[@id="equipe"]'):
  for paragraph in section.xpath('./p'):
   if 'Choisissez' in paragraph.text_content():
    paragraph.text='Découvrez leur expérience et ce qui nourrit leur accompagnement des dirigeants et des repreneurs.'
   for link in paragraph.xpath('.//a[contains(@class,"choose")]'):
    link.text='Parler de ma situation avec REPRIZ.'
    link.set('href','contact/index.html')
 # Cas sectoriels : conserver le métier réel et le lien vers chaque personne.
 pics=['chaudronnerie.jpg','agroalimentaire.jpg','paysagiste.jpg','maintenance.jpg','informatique.jpg']
 for i,el in enumerate(doc.xpath('//article[@class="case"]')):
  old=el.xpath('.//div[@class="sketch"]')
  if old:replace(old[0],img(pics[i],el.xpath('.//h3')[0].text_content(),'case-photo'))
 for el in doc.xpath('//article[@class="journey-card"]'):
  titles=el.xpath('.//h3');title=titles[0].text_content() if titles else ''
  photo=next((v for k,v in {'Viticulture':'repriz-metier-viticulture-800.webp','Bâtiment et rénovation':'repriz-metier-batiment-renovation-800.webp','Métiers de bouche':'repriz-metier-boulangerie-800.webp','Industrie':'repriz-metier-industrie-800.webp'}.items() if title==k),None)
  if slug=='famille' and photo:el.insert(0,img(photo,title+' — préparation de la relève','feature-photo'))
  if el.xpath('.//div[contains(@class,"figure")]'):
   image='repriz-devenir-cles.webp' if any(k in title.lower() for k in ['famille','fille','familial']) else 'informatique.jpg' if any(k in title.lower() for k in ['salarié','interne non']) else 'repriz-devenir-experimente.webp' if 'jamais' not in title.lower() and 'primo' not in title.lower() else 'maintenance.jpg'
   el.insert(0,img(image,'Préparer '+title.lower(),'feature-photo'))
 # Hero vidéo décoratif avec photo de repli et commande de pause.
 for bg in doc.xpath('//div[@class="hero-video"]'):
  bg.clear();bg.set('class','hero-video');bg.set('aria-hidden','true')
  bg.append(node('<video id="hero-film" src="assets/hero.mp4" poster="assets/informatique.jpg" autoplay="" muted="" loop="" playsinline="" preload="metadata"></video>'))
  bg.append(node('<img class="video-poster" src="assets/informatique.jpg" alt="" hidden="">'))
  bg.getparent().append(node('<button type="button" class="video-control" aria-controls="hero-film">Mettre la vidéo en pause</button>'))
 # Les vidéos explicatives ne se chargent que sur demande.
 for block in doc.xpath('//div[@class="video-placeholder"]'):
  for child in list(block):block.remove(child)
  block.append(img('herve.jpg','Hervé Lambert présente le parcours','',True))
  title='La transmission en famille' if slug=='famille' else 'De salarié à dirigeant' if slug=='salarie' else 'Préparer votre projet de reprise' if slug not in ['transmettre'] else 'Transmettre, c’est un relais'
  block.append(node('<span class="play" aria-hidden="true">▷</span>'))
  block.append(node('<p>'+title+'<br>avec Hervé Lambert</p>'))
  vid=videoids[slug];block.append(node(f'<button class="watch-link" type="button" data-video="https://www.tella.tv/video/{vid}/embed?b=0&amp;title=0&amp;a=1&amp;loop=0&amp;muted=0" data-title="{title}">Regarder la vidéo ↗</button>'))
  block.set('data-video-card','')
 # Identifier visuellement les blocs et préserver un seul H1.
 for grid in doc.xpath('//div[@class="block-grid"]'):
  if len(grid.xpath('./article/p[@class="question"]'))==4:
   grid.set('class','block-grid journey-steps')
   grid.getparent().set('class',(grid.getparent().get('class') or '')+' preparation-section '+('preparation-reprise' if slug=='reprendre' else 'preparation-transmission'))
   for card in grid.findall('article'):
    card.set('class','journey-card journey-step')
    card.xpath('./span')[0].set('class','step-number')
 if slug=='reprendre':
  for heading in doc.xpath('//h2'):
   if heading.text_content()=='Entre le salariat et la création, il y a la reprise.':
    section=heading.getparent();section.set('class',(section.get('class') or '')+' reprise-comparison')
    heading.clear();heading.text='Entre le salariat et la création, ';span=etree.SubElement(heading,'span',{'class':'reprise-emphasis'});span.text='il y a la reprise.'
    intro=heading.getnext();intro.text='Créer, c’est partir d’une page blanche. Reprendre, c’est partir d’une entreprise qui existe déjà.'
    grid=section.xpath('.//div[@class="block-grid"]')[0];grid.set('class','block-grid comparison-panels')
    grid.append(node('<div class="comparison-relay" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none"><path d="M25 16H7m8-8-8 8 8 8" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"></path></svg></div>'))
 for details in doc.xpath('//details')[:1]:details.set('open','')
 for section in main.findall('section'):
  if section.xpath('./details'):section.set('class',(section.get('class') or '')+' faq-section')
 for h1 in doc.xpath('//h1'):
  txt=h1.text_content()
  if is_home:
   h1.clear();h1.text='Préparer les dirigeants à';etree.SubElement(h1,'br')
   for word,color,path,tail in [('transmettre','transmettre','M4 14 C 80 4, 200 4, 296 12',' et à '),('reprendre','reprendre','M4 12 C 90 18, 210 2, 296 10',' une entreprise.')]:
    span=node(f'<span class="hero-word hero-word--{color}">{word}<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="{path}"></path></svg></span>')
    span.tail=tail;h1.append(span)
  else:
   for text_node in h1.iter():
    if text_node.text:text_node.text=text_node.text.replace(' ?', '\u00a0?')
    if text_node.tail:text_node.tail=text_node.tail.replace(' ?', '\u00a0?')
 # Les situations priment sur les statistiques dans le choix d'un profil.
 for tab in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," stage-tab ")]'):
  figure=tab.find('strong')
  if figure is not None:
   label=(figure.tail or '').strip();figure.tail=None
   tab.insert(0,node('<span class="stage-situation">'+label+'</span>'))
   tab.append(figure)
   figure.set('class','stage-share')
   figure.text=(figure.text or '')+' des dirigeants interrogés'
 # Footer commun.
 oldfoot=body.find('footer');replace(oldfoot,node(footer));body.append(node(dialog))
 for section in main.findall('section'):
  if 'hero' not in (section.get('class') or ''):section.set('class',(section.get('class') or '')+' reveal')
 script=etree.SubElement(body,'script',src='site.js',defer='')
 if is_home:
  etree.SubElement(body,'script',src='carrousel-parcours.js',defer='');etree.SubElement(body,'script',src='animation-deux-cotes.js',defer='')
 (OUT/dest).write_text('<!doctype html>\n'+html.tostring(doc,encoding='unicode',method='html'))
for script in ['carrousel-parcours.js','animation-deux-cotes.js']:shutil.copyfile(MAQ/script,OUT/script)
import runpy
runpy.run_path(str(ROOT/'scripts/construire-contenus.py'),run_name='__main__')
runpy.run_path(str(ROOT/'scripts/construire-pages-historiques.py'),run_name='__main__')
media=runpy.run_path(str(ROOT/'scripts/optimiser-medias.py'))
media['build']();media['apply']()
# Invalidation ciblée du cache : l'aperçu et les déploiements relisent les actifs modifiés.
css=OUT/'styles.css'
css.write_text(re.sub(r"url\('tokens\.css(?:\?v=[a-f0-9]+)?'\)","url('tokens.css?v="+hashlib.sha256((OUT/'tokens.css').read_bytes()).hexdigest()[:12]+"')",css.read_text()))
for path in OUT.rglob('*.html'):
 doc=html.parse(str(path))
 for el in doc.xpath('//script[@src] | //link[@rel="stylesheet"]'):
  attr='src' if el.tag=='script' else 'href'
  url=el.get(attr);clean=url.split('?',1)[0]
  asset=path.parent/clean
  if asset.is_file():el.set(attr,clean+'?v='+hashlib.sha256(asset.read_bytes()).hexdigest()[:12])
 path.write_text('<!doctype html>\n'+html.tostring(doc,encoding='unicode',method='html'))
print('Site et contenus éditoriaux construits dans site/.')
