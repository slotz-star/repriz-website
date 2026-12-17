"""Construit les pages éditoriales et relie les pages principales sans réseau."""
from pathlib import Path
from lxml import html, etree
from urllib.parse import urlsplit, urljoin, quote, urlencode
from html import escape
import copy, csv, json, math, posixpath, re, unicodedata

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'site'
DATA = json.loads((ROOT / 'contenu/editorial.json').read_text())
COMPANY = json.loads((ROOT / 'contenu/societe.json').read_text())
LEGAL = {'/mentions-legales':'Mentions légales','/politique-confidentialite':'Politique de Confidentialité'}
BASE = DATA['origin']
ARTICLES = sorted(DATA['articles'], key=lambda x: (x['published'], x['modified'] or ''), reverse=True)
CASES, PROFILES = DATA['cases'], DATA['profiles']
ITEMS = ARTICLES + CASES + PROFILES
FILES = {i['path']: i['path'].lstrip('/') + '/index.html' for i in ITEMS}
FILES.update({path:path.lstrip('/')+'/index.html' for path in LEGAL})
FILES.update({p:p.lstrip('/')+'/index.html' for p in json.loads((ROOT/'contenu/migration/pages-reprises.json').read_text())}) if (ROOT/'contenu/migration/pages-reprises.json').exists() else None
FILES['/a-propos']='index.html#equipe'
FILES.update({'/': 'index.html', '/blog': 'blog/index.html', '/ressources': 'blog/index.html', '/contact':'contact/index.html',
              '/cas-clients': 'cas-clients/index.html', '/equipe': 'index.html#equipe',
              '/rendez-vous': 'contact/index.html', '/vendre-mon-entreprise': 'transmettre.html',
              '/transmettre': 'transmettre.html', '/reprendre': 'reprendre.html',
              '/transmission-entreprise-familiale': 'famille.html', '/reprendre-entreprise-familiale': 'famille.html',
              '/racheter-une-entreprise': 'repreneur.html', '/famille': 'famille.html',
              '/salarie': 'salarie.html', '/repreneur': 'repreneur.html', '/devenir-repreneur': 'devenir-repreneur.html'})
MONTHS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
          'août', 'septembre', 'octobre', 'novembre', 'décembre']
TEMPLATE = html.parse(str(OUT / 'index.html'))
HEADER = TEMPLATE.xpath('//header')[0]
FOOTER = TEMPLATE.xpath('//footer')[0]
DIALOG = TEMPLATE.xpath('//dialog')[0]


def fragment(s):
    return html.fragment_fromstring(s)


def date_label(value):
    y, m, d = value[:10].split('-')
    return f'{int(d)} {MONTHS[int(m)-1]} {y}'


def date_html(value):
    return f'<time datetime="{escape(value)}">{date_label(value)}</time>'


def slug(value):
    text = unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', text).strip('-') or 'section'


def image(item, eager=False, cl=''):
    src='assets/stephane-studio.webp' if item.get('name')=='Stéphane Lotz' else DATA['assets'][item['image']]
    return f'<img class="{cl}" src="{src}" alt="{escape(item["image_alt"])}" loading="{"eager" if eager else "lazy"}" decoding="async">'


def tags(item):
    return '<ul class="editorial-tags">' + ''.join(f'<li>{escape(t)}</li>' for t in item['tags']) + '</ul>'


def page_link(path):
    return FILES[path]


def rel_url(value, file):
    if not value or value.startswith(('#', 'mailto:', 'tel:', 'data:')):
        return value
    original = value
    if value in DATA['assets']:
        value = DATA['assets'][value]
    parts = urlsplit(value)
    if parts.scheme or parts.netloc:
        if parts.netloc not in ['repriz.net', 'www.repriz.net']:
            return original
        key = parts.path.rstrip('/') or '/'
        if key not in FILES:
            return original
        value = FILES[key]
        if parts.fragment and '#' not in value:
            value += '#' + parts.fragment
        if parts.query:
            a, sep, b = value.partition('#')
            value = a + '?' + parts.query + (sep + b if sep else '')
    elif value.startswith('/'):
        return rel_url(BASE + value, file)
    if value == 'blog.html':
        value = FILES['/blog']
    if value == 'cas-clients.html':
        value = FILES['/cas-clients']
    path, sep, anchor = value.partition('#')
    local = posixpath.relpath(path or 'index.html', posixpath.dirname(file) or '.')
    # Les chemins historiques sont servis comme répertoires statiques.
    if local.endswith('/index.html'):
        local = local[:-10]
    return local + (sep + anchor if sep else '')


def rebase(doc, file):
    for el in doc.xpath('//*[@href or @src]'):
        if el.get('data-original-source') is not None:
            continue
        if el.tag == 'link' and el.get('rel') == 'canonical':
            continue
        for attr in ['href', 'src']:
            if el.get(attr):
                el.set(attr, rel_url(el.get(attr), file))


def centraliser_contact(doc, situation=''):
    for a in doc.xpath('//a[@href]'):
        href=a.get('href');text=a.text_content().casefold()
        form='/widget/form/' in href and 'Z6d0l4V8atijlWPnYeAB' not in href
        if a.get('data-original-source') is not None or a.get('data-central-form') is not None:continue
        if form or href.startswith('contact/') or '30 min' in text or 'trente minutes' in text or (href=='#contact' and a.xpath('ancestor::*[@id="structurer"]')):
            intent='structurer' if a.xpath('ancestor::*[@id="structurer"]') else situation
            query={'situation':intent} if intent else {}
            a.set('href','contact/index.html'+('?' + urlencode(query) if query else ''));a.attrib.pop('data-contact',None)
            a.attrib.pop('data-associe',None);a.attrib.pop('data-person',None)


def contact():
    return '''<section class="editorial-contact reveal"><h2>Et dans votre entreprise ?</h2><p>Votre situation mérite une conversation. Parlez-en 30 minutes avec un associé de REPRIZ, gratuitement et en toute confidentialité.</p><a class="button" data-contact="Échanger avec REPRIZ" href="https://go.repriz.pro/widget/form/Xo99djP1Uxv21fApvRMa?origine=site-editorial">Parler de mon projet <span aria-hidden="true">→</span></a></section>'''


def card(item, heading='h2'):
    profile = item['kind'] == 'profile'
    label = 'Parcours d’entrepreneur' if profile else item.get('topic', 'Cas client')
    title = item['name'] + ' · ' + item['company'] if profile else item['title']
    stamp = date_html(item['published']) if item.get('published') else escape(item['activity'])
    return f'''<article class="editorial-card motion-card" data-category="{escape(item.get('topic', label))}" data-search="{escape(' '.join([title, item['excerpt'], *item['tags']]))}"><a class="editorial-card-image" href="{page_link(item['path'])}" tabindex="-1" aria-hidden="true">{image(item)}</a><div class="editorial-card-copy"><p class="article-category">{escape(label)}</p><{heading}><a href="{page_link(item['path'])}">{escape(title)}</a></{heading}><p>{escape(item['excerpt'])}</p><div class="article-card-meta">{stamp}</div><a class="read-link" href="{page_link(item['path'])}">{"Voir le parcours" if profile else "Lire le cas client" if item['kind']=='case' else "Lire l’article"}<span aria-hidden="true">↗</span><span class="sr-only"> : {escape(title)}</span></a></div></article>'''


def write_page(path, title, description, main, schemas, item=None):
    file = FILES[path]
    canonical = BASE + path
    og_image = item.get('og_image') or item['image'] if item else BASE + '/og-image.jpg'
    doc = html.document_fromstring(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,follow"><title>{escape(title)}</title><meta name="description" content="{escape(description)}"><meta name="theme-color" content="#f0f0f0"><link rel="canonical" href="{canonical}"><link rel="icon" href="assets/logo.png" type="image/png"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="editorial.css"><meta property="og:type" content="{'article' if item and item['kind']!='profile' else 'website'}"><meta property="og:title" content="{escape(item.get('og_title') or title if item else title)}"><meta property="og:description" content="{escape(item.get('og_description') or description if item else description)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{escape(og_image)}"><meta property="og:locale" content="fr_FR"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(item.get('twitter_title') or title if item else title)}"><meta name="twitter:description" content="{escape(item.get('twitter_description') or description if item else description)}"><meta name="twitter:image" content="{escape(og_image)}"></head><body><a class="skip-link" href="#contenu">Aller au contenu</a></body></html>''')
    head, body = doc.find('head'), doc.find('body')
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': BASE + '/'}]
    group = path if path in LEGAL else '/contact' if path=='/contact' else '/blog' if path.startswith('/blog') else '/cas-clients'
    group_name=LEGAL[path] if path in LEGAL else 'Contact' if group=='/contact' else 'Blog' if group=='/blog' else 'Cas clients'
    crumbs.append({'@type': 'ListItem', 'position': 2, 'name': group_name, 'item': BASE + group})
    if item:
        crumbs.append({'@type': 'ListItem', 'position': 3, 'name': item['title'], 'item': canonical})
    schemas += [{'@context':'https://schema.org', '@type':'BreadcrumbList', 'itemListElement':crumbs}]
    for schema in schemas:
        el = etree.SubElement(head, 'script', type='application/ld+json')
        el.text = json.dumps(schema, ensure_ascii=False).replace('</', '<\\/')
    if item and item.get('published'):
        etree.SubElement(head, 'meta', property='article:published_time', content=item['published'])
        if item.get('modified'):
            etree.SubElement(head, 'meta', property='article:modified_time', content=item['modified'])
    header = copy.deepcopy(HEADER)
    for a in header.xpath('.//nav/a'):
        a.attrib.pop('aria-current', None)
        if a.text_content() == group_name:
            a.set('aria-current', 'page' if path == group else 'true')
    header.xpath('.//a[contains(@class,"header-contact")]')[0].set('href','index.html#equipe')
    body.append(header)
    body.append(fragment('<main id="contenu" class="editorial-main">' + main + '</main>'))
    body.append(copy.deepcopy(FOOTER));body.append(copy.deepcopy(DIALOG))
    etree.SubElement(body, 'script', src='site.js', defer='')
    etree.SubElement(body, 'script', src='editorial.js', defer='')
    if path=='/contact':
        etree.SubElement(body, 'script', src='contact.js', defer='')
    centraliser_contact(doc);rebase(doc, file)
    target = OUT / file; target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('<!doctype html>\n' + html.tostring(doc, encoding='unicode'))


def body_and_toc(item):
    body = html.fragment_fromstring(item['body'], create_parent='div')
    for h in list(body.xpath('.//h1')):
        if ' '.join(h.text_content().split()) == ' '.join(item['title'].split()):
            h.drop_tree()
        else:
            h.tag = 'h2'
    toc, used = [], set()
    for h in body.xpath('.//h2'):
        key = slug(h.text_content()); n = 2
        while key in used:
            key = slug(h.text_content()) + '-' + str(n); n += 1
        h.set('id', key);used.add(key);toc.append((key, h.text_content()))
    content = (body.text or '') + ''.join(html.tostring(c, encoding='unicode') for c in body)
    aside = '<aside class="article-toc" aria-label="Sommaire"><details open><summary>Dans cet article</summary><ul>' + ''.join(f'<li><a href="#{key}">{escape(t)}</a></li>' for key,t in toc) + '</ul></details></aside>' if len(toc)>2 else ''
    return content, aside


def detail(item):
    content, toc = body_and_toc(item)
    blog = item['kind'] == 'article'; profile = item['kind'] == 'profile'
    back = 'blog/index.html' if blog else 'cas-clients/index.html'
    label = 'Blog' if blog else 'Cas clients'
    dates = ''
    if item.get('published'):
        dates = 'Publié le ' + date_html(item['published'])
        if item.get('modified') and item['published'][:10] != item['modified'][:10]:
            dates += '<span>Mis à jour le ' + date_html(item['modified']) + '</span>'
    author = '<span>Par ' + escape(item['author']) + '</span>' if item.get('author') else ''
    reading = f'<span>{max(1,math.ceil(len(item["source_body_text"].split())/200))} min de lecture</span>' if blog else ''
    meta = '<div class="article-meta">' + author + ('<span>' + dates + '</span>' if dates else '') + reading + '</div>'
    heading = item['name'] if profile else item['title']
    intro = item['excerpt']
    lead = f'<p class="article-lead">{escape(intro)}</p>'
    if not blog and not profile and item['intro'] != item['excerpt']:
        content = '<div class="case-summary preserve-lines">'+escape(item['intro'])+'</div>'+content
    tag_html = f'<p class="article-category">Parcours d’entrepreneur · {escape(item["company"])}</p>' if profile else tags(item)
    hero = f'''<header class="story-heading"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><a href="{back}">{label}</a></nav>{tag_html}<h1>{escape(heading)}</h1>{meta}{lead}</header>'''
    picture = f'<figure class="story-cover {"profile-cover" if profile else ""}">{image(item,True)}' + (f'<figcaption>{escape(item["name"])} · {escape(item["activity"])}</figcaption>' if profile else '') + '</figure>'
    facts = ''
    if profile:
        facts = '<dl class="profile-facts">' + ''.join(f'<div><dt>{escape(f["label"])}</dt><dd>{escape(f["value"])}</dd></div>' for f in item['facts']) + '</dl>'
    source = f'<p class="article-provenance">Source : <a href="{item["source"]}" data-original-source="">contenu publié par REPRIZ</a>.</p>'
    article = f'<article class="story {"profile-story" if profile else ""}">{hero}{picture}<div class="article-layout">{toc}<div class="article-body">{facts}{content}{source}</div></div></article>'
    similar = [x for x in (ARTICLES if blog else CASES+PROFILES) if x['path'] != item['path']]
    if blog:
        similar.sort(key=lambda x: x.get('topic') != item['topic'])
    related = '<section class="editorial-related reveal"><h2>Pour continuer la réflexion</h2><div class="editorial-grid">' + ''.join(card(x,'h3') for x in similar[:2]) + '</div></section>'
    if blog:
        schema = copy.deepcopy(item['schema']); schema['inLanguage']='fr-FR'
    elif profile:
        schema = {'@context':'https://schema.org','@type':'ProfilePage','url':item['source'],
                  'mainEntity':{'@type':'Person','name':item['name'],'image':item['image'], 'description':item['excerpt']}}
    else:
        schema = {'@context':'https://schema.org','@type':'Article','headline':item['title'],
                  'description':item['description'],'url':item['source'],'image':item['image'],
                  'datePublished':item['published'],'dateModified':item['modified'],
                  'author':{'@type':'Organization','name':'REPRIZ'},'inLanguage':'fr-FR',
                  'mainEntityOfPage':{'@type':'WebPage','@id':item['source']}}
    write_page(item['path'],item['seo_title'],item['description'],article+related+contact(),[schema],item)


def listings():
    filters = ['Tous les articles','Transmettre','Reprendre','Diriger et structurer','Intelligence artificielle','Actualités REPRIZ']
    tools = '''<div class="editorial-tools"><label class="editorial-search">Rechercher dans le blog<input type="search" id="article-search" placeholder="Un sujet, une question…" autocomplete="off"></label><div class="editorial-filters" aria-label="Filtrer les articles">''' + ''.join(f'<button type="button" data-filter="{escape(f if i else "all")}" aria-pressed="{str(i==0).lower()}">{escape(f)}</button>' for i,f in enumerate(filters)) + '</div></div>'
    header = '''<section class="editorial-intro"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><span>Blog</span></nav><h1>Des repères pour<br><span class="accent">préparer la suite.</span></h1><p>Transmission, reprise, organisation et intelligence artificielle : les articles de REPRIZ pour avancer dans vos décisions de dirigeant.</p></section>'''
    collection = header + '<section class="article-collection">'+tools+f'<p class="results-count" role="status" aria-live="polite" id="article-count">{len(ARTICLES)} articles</p><div class="editorial-grid" id="article-list">' + ''.join(card(i) for i in ARTICLES) + '</div><p class="empty-results" id="article-empty" hidden>Aucun article ne correspond à cette recherche. Essayez un autre mot ou revenez à tous les articles.</p><button class="clear-search" type="button" id="article-reset" hidden>Effacer la recherche et les filtres</button></section>' + contact()
    schema = {'@context':'https://schema.org','@type':'Blog','name':'Le blog REPRIZ','url':BASE+'/blog',
              'inLanguage':'fr-FR','blogPost':[{'@type':'BlogPosting','headline':i['title'],'url':i['source'],'datePublished':i['published']} for i in ARTICLES]}
    write_page('/blog','Blog REPRIZ — Transmission, reprise et conseil aux dirigeants','Les articles REPRIZ sur la transmission, la reprise, la structuration des PME et les usages de l’intelligence artificielle.',collection,[schema])
    case_header = '''<section class="editorial-intro"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><span>Cas clients</span></nav><h1>Ils ont fait<br><span class="accent">le chemin.</span></h1><p>Des métiers différents, des décisions concrètes. Découvrez les accompagnements de dirigeants et les parcours des entrepreneurs de REPRIZ.</p><div class="collection-jump"><a class="text-link" href="#accompagnements">Les cas clients</a><a class="text-link" href="#parcours">Les parcours d’entrepreneurs</a></div></section>'''
    case_grid = '<section class="case-collection reveal" id="accompagnements"><h2>Des dirigeants accompagnés.</h2><p class="collection-lead">Le contexte, les chantiers et les résultats rapportés par ceux qui les ont vécus.</p><div class="editorial-grid">' + ''.join(card(i,'h3') for i in CASES) + '</div></section>'
    profiles = '<section class="profile-collection reveal" id="parcours"><h2>Leur expérience d’entrepreneur.</h2><p class="collection-lead">Hervé Lambert, Stéphane Lotz, Damien Feller et Radu Gajos : des parcours qui nourrissent leur regard sur l’entreprise.</p><div class="editorial-grid profile-grid">' + ''.join(card(i,'h3') for i in PROFILES) + '</div></section>'
    schema = {'@context':'https://schema.org','@type':'CollectionPage','name':'Cas clients et parcours d’entrepreneurs REPRIZ','url':BASE+'/cas-clients',
              'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':j+1,'url':i['source'],'name':i['title']} for j,i in enumerate(CASES+PROFILES)]}}
    write_page('/cas-clients','Cas clients et parcours d’entrepreneurs | REPRIZ','KOKOL, LIPS, Armelle Mona et les parcours d’Hervé Lambert, Stéphane Lotz, Damien Feller et Radu Gajos : des expériences concrètes de reprise, de transmission et de structuration.',case_header+case_grid+profiles+contact(),[schema])


def contact_page():
    form='https://go.repriz.pro/widget/form/Xo99djP1Uxv21fApvRMa?origine=site-contact'
    main=f'''<section class="editorial-intro contact-page-intro"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><span>Contact</span></nav><h1>Parlons de<br><span class="accent">votre situation.</span></h1><p>Transmettre, reprendre ou structurer votre entreprise : commencez par un échange de 30 minutes, gratuit et confidentiel.</p></section>
<section class="contact-layout"><div class="contact-explanation"><h2>Un premier échange, simplement.</h2><p>Laissez vos coordonnées et indiquez votre situation. Un associé de REPRIZ vous rappelle pour convenir d’un moment, au téléphone ou en visio.</p><ul><li>30 minutes pour faire le point.</li><li>Gratuit et sans engagement.</li><li>En toute confidentialité.</li></ul><p>Pas encore de projet formalisé ? Vous pouvez nous contacter dès maintenant.</p><p>Vous préférez écrire directement ?<br><a class="contact-email" href="mailto:contact@repriz.net">contact@repriz.net</a></p></div>
<div id="formulaire" class="contact-form"><h2>Être rappelé par REPRIZ</h2>
<div id="contact-preparation" hidden><p>Avant de laisser vos coordonnées, vous pouvez préciser ces deux éléments.</p>
<div class="contact-choice"><label for="contact-situation">Votre projet</label><select id="contact-situation" aria-describedby="contact-choice-help"><option value="indecis">Je ne sais pas encore</option><option value="transmettre">Transmettre mon entreprise</option><option value="reprendre">Reprendre une entreprise</option><option value="structurer">Structurer mon entreprise</option></select></div>
<div class="contact-choice"><label for="contact-associe">Votre interlocuteur <span>(facultatif)</span></label><select id="contact-associe" aria-describedby="contact-choice-help"><option value="">Sans préférence</option><option value="herve">Hervé Lambert</option><option value="damien">Damien Feller</option><option value="stephane">Stéphane Lotz</option></select></div>
<p id="contact-choice-help" class="contact-form-help">Ces choix accompagnent votre demande. Vous pouvez laisser REPRIZ vous orienter.</p><button id="contact-show" class="button" type="button" aria-controls="contact-embed">Continuer vers le formulaire <span aria-hidden="true">→</span></button></div>
<div id="contact-recap" hidden><p id="contact-choice-summary"></p><button id="contact-change" type="button" class="text-link">Modifier mes choix</button><div id="contact-change-confirm" hidden><p>Revenir aux choix effacera les coordonnées éventuellement saisies dans le formulaire.</p><button id="contact-change-yes" type="button">Modifier et recommencer</button><button id="contact-change-no" type="button">Garder le formulaire</button></div></div>
<p class="contact-form-help contact-fallback">Le formulaire ne s’affiche pas ? <a id="contact-form-link" href="{form}" data-central-form="" target="_blank" rel="noopener">Ouvrir le formulaire dans un nouvel onglet</a> ou <a class="contact-email" href="mailto:contact@repriz.net">écrire à REPRIZ</a>.</p>
<p class="contact-form-help contact-profile-help">Votre situation n’apparaît pas dans les profils proposés par le formulaire ? <a class="contact-email" href="mailto:contact@repriz.net">Écrivez-nous directement</a>, sans choisir un profil qui ne vous correspond pas.</p>
<div id="contact-embed" hidden><p id="contact-frame-status" class="contact-frame-status" role="status" aria-live="polite"></p><iframe class="contact-frame" data-src="{form}" title="Formulaire central de contact REPRIZ" loading="eager"></iframe></div>
<noscript><p>Pour laisser vos coordonnées, <a href="{form}" data-central-form="" target="_blank" rel="noopener">ouvrez le formulaire central</a>. Vous pouvez aussi écrire à contact@repriz.net.</p></noscript></div></section>'''
    schema={'@context':'https://schema.org','@type':'ContactPage','name':'Contact REPRIZ','url':BASE+'/contact','inLanguage':'fr-FR'}
    main=main.replace('Parlons de<br>','Parlons de<br> ')
    main=main.replace('Laissez vos coordonnées et quelques mots sur votre situation.','Laissez vos coordonnées et indiquez votre situation.')
    write_page('/contact','Contact REPRIZ — Échanger 30 minutes sur votre entreprise','Contactez REPRIZ pour préparer une transmission, une reprise ou la structuration de votre PME. Premier échange de 30 minutes, gratuit et confidentiel.',main,[schema])


def legal_pages():
    records={r['path']:r for r in json.loads((ROOT/'contenu/migration/inventaire-source.json').read_text())}
    for path,label in LEGAL.items():
        record=records[path];source=html.parse(str(ROOT/record['source_file']))
        h1=source.xpath('//h1')[0];mains=source.xpath('//main')
        core=copy.deepcopy(mains[0] if mains else next(a for a in h1.iterancestors() if a.getparent() is not None and a.getparent().tag=='body'))
        if core.tag=='main':core.tag='div'
        for bad in core.xpath('.//script|.//style|.//h1|.//iframe|.//svg'):bad.drop_tree()
        for el in core.iter():
            for attr in list(el.attrib):
                if attr not in ['href','src','alt','title','id','colspan','rowspan']:del el.attrib[attr]
        content=html.tostring(core,encoding='unicode')
        replacements={
            '1 IMPASSE JEAN PEYROT, 11420 LAFAGE':COMPANY['street']+', '+COMPANY['postal_code']+' '+COMPANY['city'],
            'Carcassonne B 980248041':'Colmar 980 248 041',
            'SAS au capital variable':'SAS au capital de '+COMPANY['capital'],
            'Représentée par : Hervé LAMBERT':'Représentée par : '+COMPANY['president']+', présidente',
        }
        for old,new in replacements.items():
            if old not in content:raise ValueError(f'{path} : identité source à revérifier ({old})')
            content=content.replace(old,escape(new))
        body,toc=body_and_toc({'title':label,'body':content})
        heading=f'<header class="story-heading"><nav class="breadcrumbs" aria-label="Fil d’Ariane"><a href="index.html">Accueil</a><span aria-hidden="true">/</span><span>{escape(label)}</span></nav><h1>{escape(label)}</h1></header>'
        main=f'<article class="story legal-story">{heading}<div class="article-layout">{toc}<div class="article-body">{body}</div></div></article>'
        write_page(path,record['title'],record['metas'].get('description',''),main,copy.deepcopy(record['schemas']))
        # Conserver les métadonnées sociales originales de ces pages.
        file=OUT/FILES[path];doc=html.parse(str(file))
        for key,value in record['metas'].items():
            if not key.startswith(('og:','twitter:')):continue
            nodes=doc.xpath('//meta[@name=$k or @property=$k]',k=key)
            if nodes:nodes[0].set('content',value)
        file.write_text('<!doctype html>\n'+html.tostring(doc,encoding='unicode'))


def patch_main_pages():
    for file in ['index.html','transmettre.html','reprendre.html','famille.html','salarie.html','repreneur.html','devenir-repreneur.html']:
        doc=html.parse(str(OUT/file))
        for a in doc.xpath('//footer//a[normalize-space(.)="Rencontrer les associés"]'):
            parent=a.getparent()
            parent.append(fragment('<a href="contact/index.html">Contact</a>'))
            resources=fragment('<nav class="footer-resources" aria-label="Ressources"><h3>Ressources</h3></nav>')
            for path,label in [('cas-clients','Cas clients'),('blog','Blog'),('offres','Nos offres'),('catalogue-formations','Formations'),('diagnostics','Diagnostics'),('soiree-repriz','Soirée REPRIZ')]:
                resources.append(fragment(f'<a href="{path}/index.html">{label}</a>'))
            parent.getparent().append(resources)
        if file=='index.html':
            track=doc.xpath('//*[@id="case-track"]')[0]
            radu=next(i for i in PROFILES if i['name']=='Radu Gajos')
            track.append(fragment(f'''<article class="case"><img class="case-photo" src="{DATA['assets'][radu['image']]}" alt="Radu Gajos — LEADEO" loading="lazy" decoding="async"><div class="case-inner"><p class="eyebrow">Parcours d’entrepreneur · De salarié à dirigeant</p><h3>Génération de leads et logiciels de gestion</h3><p class="case-person">Radu Gajos · LEADEO</p><p class="case-role">Un parcours construit dans l’entreprise</p><p>{escape(radu['excerpt'])}</p><a class="button" href="{radu['source']}">Découvrir son parcours <span aria-hidden="true">→</span></a></div></article>'''))
            herve=next(i for i in PROFILES if i['name']=='Hervé Lambert')
            track.append(fragment(f'''<article class="case"><img class="case-photo" src="{DATA['assets'][herve['image']]}" alt="Hervé Lambert — NEXUS–REPRIZ" loading="lazy" decoding="async"><div class="case-inner"><p class="eyebrow">Parcours d’entrepreneur · Conseil aux dirigeants</p><h3>{escape(herve['activity'])}</h3><p class="case-person">Hervé Lambert · NEXUS–REPRIZ</p><p class="case-role">De la banque au conseil stratégique des dirigeants</p><p>{escape(herve['excerpt'])}</p><a class="button" href="{herve['source']}">Voir le parcours <span aria-hidden="true">→</span></a></div></article>'''))
            for link in track.xpath('.//a[contains(@href,"fondateur_")]'):
                href=link.get('href');link.clear();link.set('class','button');link.set('href',href)
                link.text='Voir le parcours ';link.append(fragment('<span aria-hidden="true">→</span>'))
            for strong in doc.xpath('//section[contains(@class,"before-sale")]//*[@class="stat"]/strong'):
                value=re.search(r'\d+',strong.text_content()).group()
                strong.set('data-stat-count',value);strong.set('aria-label',value+' %')
                strong.text='';strong.append(fragment(f'<span aria-hidden="true">{value} %</span>'))
                paragraph=strong.getnext()
                reference=fragment(f'<span class="stat-reference">{value} % </span>')
                reference.tail=paragraph.text;paragraph.text=None;paragraph.insert(0,reference)
            for label in doc.xpath('//*[@id="case-status"]'):
                label.text=f'Parcours 1 à 3 sur {len(CASES)+len(PROFILES)}'
            sides=doc.xpath('//*[@id="deux-cotes"]')[0]
            cases=track.getparent()
            while cases.tag!='section':cases=cases.getparent()
            sides.addprevious(cases)
            cases.set('id','cas-clients')
        intent='transmettre' if file in ['transmettre.html','famille.html'] else 'reprendre' if file!='index.html' else ''
        centraliser_contact(doc,intent);rebase(doc,file)
        (OUT/file).write_text('<!doctype html>\n'+html.tostring(doc,encoding='unicode'))


if __name__=='__main__':
    patch_main_pages()
    # Les gabarits éditoriaux héritent du pied de page mis à jour.
    FOOTER=html.parse(str(OUT/'index.html')).xpath('//footer')[0]
    for item in ITEMS:
        detail(item)
    listings()
    contact_page()
    legal_pages()
    with (ROOT/'contenu/correspondance-urls.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator="\n");writer.writerow(['url_historique','fichier_local','canonical'])
        for item in ITEMS:
            writer.writerow([item['source'],FILES[item['path']],item['source']])
        writer.writerow([BASE+'/rendez-vous',FILES['/contact'],BASE+'/contact'])
    print(f'{len(ARTICLES)} articles, {len(CASES)} cas clients, {len(PROFILES)} parcours et 2 index construits.')
