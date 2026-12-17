"""Import reproductible des contenus publics REPRIZ ; aucune date inventée.

Sans --actualiser, les captures HTML existantes sont utilisées. Les seuls
téléchargements sont les sources absentes et les images absentes.
"""
from pathlib import Path
from lxml import html, etree
from urllib.parse import urljoin, urlsplit
import argparse, concurrent.futures, copy, hashlib, json, re, urllib.request

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'contenu'
SOURCES = DATA / 'sources'
ASSETS = ROOT / 'contenu/medias-originaux/editorial'
BASE = 'https://repriz.net'
MONTHS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet',
          'août', 'septembre', 'octobre', 'novembre', 'décembre']


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=60).read()


def capture(path, refresh=False):
    name = 'sitemap.xml' if path == '/sitemap.xml' else path.strip('/').replace('/', '__') + '.html'
    file = SOURCES / name
    if refresh or not file.exists():
        file.write_bytes(get(BASE + path))
    return file


def fragment(el):
    return html.tostring(el, encoding='unicode', with_tail=False)


def inner(el):
    return (el.text or '') + ''.join(html.tostring(c, encoding='unicode') for c in el)


def clean(el):
    el = copy.deepcopy(el)
    for bad in el.xpath('.//script|.//style|.//button|.//iframe'):
        bad.drop_tree()
    for item in el.iter():
        for key in list(item.attrib):
            if key not in ['href', 'src', 'alt', 'title', 'colspan', 'rowspan', 'id']:
                del item.attrib[key]
        for key in ['href', 'src']:
            if item.get(key) and not item.get(key).startswith('#'):
                item.set(key, urljoin(BASE, item.get(key)))
    return el


def meta(doc, name):
    values = doc.xpath('//meta[@name=$n or @property=$n]/@content', n=name)
    return values[0] if values else ''


def iso_fr(text):
    match = re.search(r'(\d{1,2}) (' + '|'.join(MONTHS) + r') (\d{4})', text)
    if not match:
        return None
    day, month, year = match.groups()
    return f'{year}-{MONTHS.index(month)+1:02d}-{int(day):02d}'


def topic(tags, title):
    text = title.lower()
    if 'intelligence artificielle' in text or re.search(r'\bia\b', text):
        return 'Intelligence artificielle'
    if 'sport' in text:
        return 'Actualités REPRIZ'
    if any(w in text for w in ['transmission', 'transmettre', 'héritiers']):
        return 'Transmettre'
    if re.search(r'\b(reprise|reprendre|repreneur)\b', text):
        return 'Reprendre'
    if 'familiale' in text:
        return 'Transmettre'
    return 'Diriger et structurer'


def run(refresh=False):
    SOURCES.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    sm = etree.parse(str(capture('/sitemap.xml', refresh)))
    sitemap = {}
    for item in sm.getroot():
        fields = {etree.QName(c).localname: c.text for c in item}
        sitemap[urlsplit(fields['loc']).path] = fields.get('lastmod')
    article_paths = [p for p in sitemap if p.startswith('/blog/')]
    case_paths = [p for p in sitemap if '/ressources/cas-client/' in p]
    profile_paths = ['/fondateur_herve', '/fondateur_stephane', '/fondateur_damien', '/fondateur_radu']
    paths = article_paths + case_paths + profile_paths + ['/ressources']
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(lambda p: capture(p, refresh), paths))
    resources = html.parse(str(capture('/ressources')))
    cards = {}
    for a in resources.xpath('//a[contains(@href,"/blog/") or contains(@href,"/cas-client/")]'):
        if not a.xpath('.//h3'):
            continue
        cards[a.get('href')] = {
            'excerpt': ' '.join(a.xpath('.//p')[0].text_content().split()) if a.xpath('.//p') else '',
            'published': iso_fr(a.text_content())}
    articles, cases, profiles = [], [], []
    image_urls = set()
    for path in article_paths + case_paths + profile_paths:
        doc = html.parse(str(capture(path)))
        h1 = doc.xpath('//h1')[0]
        item = {'source': BASE + path, 'path': path, 'title': h1.text_content().strip(),
                'seo_title': doc.xpath('//title/text()')[0], 'description': meta(doc, 'description'),
                'og_title': meta(doc, 'og:title'), 'og_description': meta(doc, 'og:description'),
                'og_image': meta(doc, 'og:image'), 'twitter_title': meta(doc, 'twitter:title'),
                'twitter_description': meta(doc, 'twitter:description'),
                'sitemap_modified': sitemap.get(path), 'source_file': capture(path).name}
        if path in article_paths:
            schemas = [json.loads(e.text) for e in doc.xpath('//script[@type="application/ld+json"]')]
            ld = next(s for s in schemas if s.get('@type') == 'BlogPosting')
            article = next(h1.iterancestors('article'))
            tags = article.xpath('.//div[contains(@class,"rounded-full") and contains(@class,"bg-secondary")]')
            body = doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," markdown-content ")]')[0]
            cover = doc.xpath('//main/div//img')[0]
            item.update(kind='article', body=inner(clean(body)), source_body_text=body.text_content(),
                        tags=[t.text_content() for t in tags], schema=ld,
                        published=ld['datePublished'], modified=ld.get('dateModified'),
                        author=ld.get('author', {}).get('name', 'REPRIZ'),
                        image=urljoin(BASE, cover.get('src')), image_alt=cover.get('alt', item['title']))
            item['excerpt'] = cards.get(path, {}).get('excerpt') or ld.get('description') or item['description']
            item['topic'] = topic(item['tags'], item['title'])
            articles.append(item)
        elif path in case_paths:
            col = h1.getparent()
            intro = h1.getnext()
            body = intro.getnext()
            cover = col.xpath('.//img')[0]
            tags = col.xpath('.//div[contains(@class,"rounded-full") and contains(@class,"bg-secondary")]')
            item.update(kind='case', intro=intro.text_content(), body=inner(clean(body)),
                        source_body_text=body.text_content(), tags=[t.text_content() for t in tags],
                        image=urljoin(BASE, cover.get('src')), image_alt=cover.get('alt', item['title']),
                        published=cards.get(path, {}).get('published'), modified=sitemap.get(path),
                        author='REPRIZ', listing_excerpt=cards.get(path, {}).get('excerpt'),
                        excerpt=item['description'] or cards.get(path, {}).get('excerpt'))
            cases.append(item)
        else:
            hero = next(h1.iterancestors('section'))
            story = hero.getnext()
            cover = hero.xpath('.//img')[0]
            facts = [{'label': dt.text_content(), 'value': dt.getnext().text_content()}
                     for dt in hero.xpath('.//dt') if dt.text_content() != 'Position']
            # L'histoire publiée est reprise intégralement, sans recréer un bloc d'associés.
            item.update(kind='profile', body=inner(clean(story[0])), source_body_text=story[0].text_content(),
                        image=urljoin(BASE, cover.get('src')), image_alt=cover.get('alt', item['title']),
                        facts=facts, published=None, modified=None, author=None, tags=['Parcours d’entrepreneur'])
            info = {
                '/fondateur_herve': ('Hervé Lambert', 'NEXUS–REPRIZ', 'De la banque au conseil stratégique des dirigeants',
                  'Conseil, stratégie et transmission', 'De la banque au conseil indépendant depuis 1995 : accompagner les dirigeants et concevoir la Méthode NEXUS.'),
                '/fondateur_stephane': ('Stéphane Lotz', 'SOC Informatique', 'Reprendre, transformer, puis céder',
                  'Logiciels pour le bâtiment', 'Reprendre l’entreprise familiale, faire évoluer son organisation et son modèle économique, puis la transmettre en 2025.'),
                '/fondateur_damien': ('Damien Feller', 'AEF', 'Préparer et développer la reprise familiale',
                  'Accessibilité et équipements techniques', 'Se préparer à reprendre AEF, prendre progressivement la direction et développer des activités complémentaires.'),
                '/fondateur_radu': ('Radu Gajos', 'LEADEO', 'Du terrain à la direction de l’entreprise',
                  'Génération de leads et logiciels de gestion', 'Rejoindre LEADEO en 2012, progresser dans les métiers de l’entreprise et en devenir directeur général en 2021.')}
            item['name'], item['company'], item['angle'], item['activity'], item['excerpt'] = info[path]
            profiles.append(item)
        image_urls.add(item['image'])
        if item['og_image']:
            item['og_image'] = urljoin(BASE, item['og_image'])
            image_urls.add(item['og_image'])
        fragment_doc = html.fragment_fromstring(item['body'], create_parent=True)
        image_urls.update(fragment_doc.xpath('.//img/@src'))
    assets = {}

    def download(url):
        ext = Path(urlsplit(url).path).suffix.lower()
        if ext not in ['.jpg', '.jpeg', '.png', '.webp', '.avif', '.svg', '.gif']:
            ext = '.jpg'
        stem = re.sub(r'[^a-zA-Z0-9-]', '-', Path(urlsplit(url).path).stem)[:65]
        filename = stem + '-' + hashlib.sha256(url.encode()).hexdigest()[:8] + ext
        dest = ASSETS / filename
        if not dest.exists():
            dest.write_bytes(get(url))
        return url, 'assets/editorial/' + filename

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for url, file in pool.map(download, sorted(image_urls)):
            assets[url] = file
    data = {'origin': BASE, 'articles': articles, 'cases': cases, 'profiles': profiles, 'assets': assets}
    (DATA / 'editorial.json').write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f'{len(articles)} articles, {len(cases)} cas clients, {len(profiles)} parcours et {len(assets)} images importés.')
    for item in cases:
        assert item['published'], 'Date du cas client absente dans les ressources : ' + item['path']
    for item in articles:
        print(item['published'][:10], item['topic'], item['path'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--actualiser', action='store_true')
    run(parser.parse_args().actualiser)
