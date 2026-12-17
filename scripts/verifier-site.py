"""Vérifications de migration : liens, intégralité des textes, dates et SEO."""
from pathlib import Path
from urllib.parse import urlsplit, unquote, parse_qs
from lxml import html
import json, re

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'
data=json.loads((ROOT/'contenu/editorial.json').read_text())
errors=[]; references=0

def normal(s): return re.sub(r'\s+',' ',s).strip()

for path in SITE.rglob('*.html'):
    doc=html.parse(str(path)); ids=doc.xpath('//@id')
    if len(doc.xpath('//h1'))!=1: errors.append(f'{path}: H1 unique attendu')
    if len(doc.xpath('//main'))!=1: errors.append(f'{path}: un seul contenu principal attendu')
    if len(ids)!=len(set(ids)): errors.append(f'{path}: identifiants dupliqués')
    nav=doc.xpath('//nav[@id="navigation"]/a/text()')
    if nav[-2:]!=['Cas clients','Blog'] or 'Les associés' in nav:
        errors.append(f'{path}: ordre du menu incorrect')
    for el in doc.xpath('//*[@href or @src]'):
        for attr in ['href','src']:
            value=el.get(attr)
            if not value: continue
            url=urlsplit(value)
            if url.scheme or url.netloc: continue
            target=(path.parent/unquote(url.path)).resolve() if url.path else path
            if target.is_dir(): target=target/'index.html'
            references+=1
            if not target.exists(): errors.append(f'{path}: ressource absente {value}')
            elif url.fragment and target.suffix=='.html':
                dest=html.parse(str(target))
                if not dest.xpath('//*[@id=$id or @name=$id]',id=unquote(url.fragment)):
                    errors.append(f'{path}: ancre absente {value}')
    for s in doc.xpath('//script[@type="application/ld+json"]'): json.loads(s.text)
    for image in doc.xpath('//img[@srcset]'):
        if not image.get('sizes') or not image.get('width') or not image.get('height'):
            errors.append(f'{path}: dimensions ou sizes absents')
        for candidate in image.get('srcset').split(','):
            target=path.parent/candidate.strip().rsplit(' ',1)[0]
            if not target.exists():errors.append(f'{path}: variante absente {target}')
    for a in doc.xpath('//a[@href]'):
        href=a.get('href')
        if any(fid in href for fid in ['TdoxqY8KiFaVDtGVlA8b','2epbkqBCOWZ8Stb4tl9R','AAMKGhirf5uI6gr5iE4Z']):
            errors.append(f'{path}: formulaire personnel encore présent')
        if '30 min' in a.text_content().casefold():
            target=(path.parent/urlsplit(href).path).resolve()
            if target.is_dir():target=target/'index.html'
            if target!=(SITE/'contact/index.html').resolve():errors.append(f'{path}: CTA 30 minutes hors de Contact')
        if a.text_content().strip().startswith('Échanger avec '):
            errors.append(f'{path}: bouton nominatif de contact encore présent')
        if parse_qs(urlsplit(href).query).get('associe'):
            errors.append(f'{path}: lien vers un contact personnalisé encore présent')
    for card in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," bio ")] | //div[@class="team-grid"]/article'):
        name=card.xpath('.//h3')[0].text_content()
        key='herve' if 'Hervé' in name else 'damien' if 'Damien' in name else 'stephane'
        buttons=card.xpath('.//a[contains(concat(" ",normalize-space(@class)," ")," button ")]')
        if len(buttons)!=1 or not buttons[0].text_content().strip().startswith('Voir le parcours') or '/fondateur_'+key+'/' not in '/'+buttons[0].get('href'):
            errors.append(f'{path}: parcours de {name} mal relié')
    for toc in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," article-toc ")]'):
        if not toc.xpath('./details/summary') or toc.xpath('.//ol'):
            errors.append(f'{path}: sommaire repliable ou numérotation incorrects')

for item in data['articles']+data['cases']+data['profiles']:
    path=SITE/(item['path'].lstrip('/')+'/index.html');doc=html.parse(str(path))
    if doc.xpath('//title/text()')[0]!=item['seo_title']: errors.append(f'{path}: titre SEO modifié')
    if doc.xpath('//meta[@name="description"]/@content')!=[item['description']]: errors.append(f'{path}: description SEO modifiée')
    if doc.xpath('//link[@rel="canonical"]/@href')!=[item['source']]: errors.append(f'{path}: canonical incorrect')
    rendered=normal(doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," article-body ")]')[0].text_content())
    source=html.fragment_fromstring(item['body'],create_parent=True)
    for node in source.xpath('.//p|.//li|.//h2|.//h3|.//h4|.//td|.//th'):
        if normal(node.text_content()) not in rendered:
            errors.append(f'{path}: texte manquant {node.text_content()[:90]}')
    if item.get('published'):
        schemas=[json.loads(s.text) for s in doc.xpath('//script[@type="application/ld+json"]')]
        schema=next(s for s in schemas if s.get('@type') in ['BlogPosting','Article'])
        for key,field in [('datePublished','published'),('dateModified','modified')]:
            if item.get(field) and schema.get(key)!=item[field]: errors.append(f'{path}: {key} modifiée')
    if item['kind']=='article':
        schema=next(s for s in schemas if s.get('@type')=='BlogPosting')
        if schema.get('author')!=item['schema'].get('author'): errors.append(f'{path}: auteur modifié')

home=html.parse(str(SITE/'index.html'))
if home.xpath('//*[@data-stat-count]/@data-stat-count')!=['48','14','66']:
    errors.append('Compteurs du bloc Avant de vendre ou céder incorrects')
if len(home.xpath('//*[@id="case-track"]/article'))!=len(data['cases'])+len(data['profiles']): errors.append('Nombre de cas et parcours incorrect')
if home.xpath('//*[@id="equipe"]//h3[contains(.,"Radu")]'): errors.append('Radu réintroduit dans les associés')
contact=html.parse(str(SITE/'contact/index.html'))
forms=contact.xpath('//iframe/@data-src')
if len(forms)!=1 or '/widget/form/Xo99djP1Uxv21fApvRMa?' not in forms[0]:errors.append('Formulaire central de Contact absent ou incorrect')
if contact.xpath('//select[@id="contact-associe"]/@required'):errors.append('Le choix de l’associé doit rester facultatif')
if contact.xpath('//select[@id="contact-associe"]/option/@value')!=['','herve','damien','stephane']:
    errors.append('Choix des associés incorrect')
if contact.xpath('//select[@id="contact-situation"]/option/@value')!=['indecis','transmettre','reprendre','structurer']:
    errors.append('Situations proposées incorrectes')
sections=home.xpath('//main/section/@id')
if sections.index('cas-clients')>sections.index('deux-cotes'):errors.append('Preuves clients trop tardives')
if sections.index('avant-vendre')>sections.index('equipe'):errors.append('Avant de vendre doit précéder les associés')
if len(home.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," stat-reference ")]'))!=3:
    errors.append('Références fixes des compteurs absentes')
structure_link=home.xpath('//*[@id="structurer"]//a[contains(.,"Parler de mon entreprise")]/@href')
if len(structure_link)!=1 or parse_qs(urlsplit(structure_link[0]).query).get('situation')!=['structurer']:
    errors.append('Contexte du parcours Structurer perdu au contact')
if re.search(r'\dvar\(', (SITE/'styles.css').read_text()):errors.append('Déclaration typographique CSS invalide')
records={r['path']:r for r in json.loads((ROOT/'contenu/migration/inventaire-source.json').read_text())}
company=json.loads((ROOT/'contenu/societe.json').read_text())
for key in ['/mentions-legales','/politique-confidentialite']:
    page=html.parse(str(SITE/key.lstrip('/')/'index.html'))
    rendered=normal(page.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," article-body ")]')[0].text_content())
    source=html.parse(str(ROOT/records[key]['source_file']));h1=source.xpath('//h1')[0];mains=source.xpath('//main')
    core=mains[0] if mains else next(a for a in h1.iterancestors() if a.getparent() is not None and a.getparent().tag=='body')
    replacements={'1 IMPASSE JEAN PEYROT, 11420 LAFAGE':company['street']+', '+company['postal_code']+' '+company['city'],
        'Carcassonne B 980248041':'Colmar 980 248 041','SAS au capital variable':'SAS au capital de '+company['capital'],
        'Représentée par : Hervé LAMBERT':'Représentée par : '+company['president']+', présidente'}
    for node in core.xpath('.//p|.//li|.//h2|.//h3|.//td|.//th'):
        expected=normal(node.text_content())
        for old,new in replacements.items():expected=expected.replace(old,new)
        if expected not in rendered:errors.append(f'{key}: texte légal manquant {expected[:60]}')
    if 'lafage' in rendered.casefold() or 'carcassonne' in rendered.casefold():errors.append(f'{key}: ancien siège encore présent')
    if company['street'] not in rendered or company['city'] not in rendered:errors.append(f'{key}: siège de Colmar absent')
print(f'{len(list(SITE.rglob("*.html")))} pages, {references} références locales, {len(data["articles"])+len(data["cases"])+len(data["profiles"])+2} contenus source vérifiés (dont 2 pages légales actualisées).')
if errors:
    print('\n'.join(errors));raise SystemExit(1)
print('Liens, textes complets, dates, auteurs, métadonnées et structure : OK.')
