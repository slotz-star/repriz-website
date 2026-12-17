"""Correspondances explicites et garde de publication pour les URL historiques."""
from pathlib import Path
from urllib.parse import urlsplit
from lxml import html
import csv,json

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'contenu/migration'
BASE='https://repriz.net'

def canonical_path(file):
    value='/'+file.relative_to(ROOT/'site').as_posix()
    if value=='/index.html':return '/'
    if value.endswith('/index.html'):return value[:-11]
    return value[:-5] if value.endswith('.html') else value

def run():
    sources=json.loads((DATA/'inventaire-source.json').read_text())
    pages={canonical_path(p):p.relative_to(ROOT).as_posix() for p in (ROOT/'site').rglob('*.html')}
    aliases={'/a-propos':'/#equipe',**{p:'/blog' for p in ['/ressources/livret/les-7-pieges-avant-de-reprendre-une-entreprise','/ressources/livret/dutreil-transmettre-sans-se-ruiner-nouveautes-2026','/ressources/livret/checklist-des-100-premiers-jours','/ressources/livret/les-5-conversations-indispensables-avant-toute-transmission-familiale']},'/flash-diagnostic':'/diagnostics','/rendez-vous':'/contact','/equipe':'/#equipe','/ressources':'/blog',
        '/vendre-mon-entreprise':'/transmettre','/transmission-entreprise-familiale':'/famille',
        '/reprendre-entreprise-familiale':'/famille','/racheter-une-entreprise':'/repreneur'}
    rows=[]
    for source in sources:
        path=source['path']
        target=path if path in pages else aliases.get(path)
        file=pages.get((target or '').split('#')[0])
        rows.append({'source':source['source'],'path':path,'sitemap':source['sitemap'],
            'destination':BASE+target if file else None,'file':file,
            'status':'conservee' if file and target==path else 'redirection-equivalente' if file else 'a-migrer',
            'title':source['title'],'description':source['metas'].get('description',''),
            'source_file':source['source_file']})
    (DATA/'routes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    with (DATA/'correspondance-urls.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(['URL historique','Destination','État','Fichier','Titre SEO original'])
        for r in rows:w.writerow([r['source'],r['destination'] or '',r['status'],r['file'] or '',r['title']])
    redirects=[{'source':r['path'],'destination':r['destination'].replace(BASE,''),'permanent':True}
        for r in rows if r['status']=='redirection-equivalente']
    media=json.loads((ROOT/'contenu/medias-optimises.json').read_text())['images']
    assets=json.loads((ROOT/'contenu/editorial.json').read_text())['assets']
    assets.update({r['url']:'assets/'+r['file'] for r in json.loads((ROOT/'site/assets/sources.json').read_text())})
    assets.update(json.loads((DATA/'medias-repris.json').read_text()))
    assets[BASE+'/favicon.png']='assets/logo.png'
    for url,key in assets.items():
        parts=urlsplit(url)
        if parts.netloc not in ['repriz.net','www.repriz.net']:continue
        dest='/'+media[key]['variants'][-1]['src'] if key in media else '/'+key
        if parts.path!=dest:redirects.append({'source':parts.path,'destination':dest,'permanent':True})
    redirects=list({r['source']:r for r in redirects}.values())
    config={'$schema':'https://openapi.vercel.sh/vercel.json','framework':None,
        'buildCommand':'npm run build','outputDirectory':'dist','cleanUrls':True,'trailingSlash':False,
        'redirects':redirects,
        'headers':[{'source':'/(.*)','missing':[{'type':'host','value':'repriz.net'}],
                    'headers':[{'key':'X-Robots-Tag','value':'noindex, nofollow'}]},
                   {'source':'/(.*)','headers':[{'key':'Cache-Control','value':'public, max-age=0, must-revalidate'}]}]}
    (ROOT/'vercel.json').write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n')
    missing=[r for r in rows if r['status']=='a-migrer']
    print(f'{len(rows)} URL recensées : {len(rows)-len(missing)} couvertes, {len(missing)} à migrer avant production.')
    print(f'{len(redirects)} redirections de pages et médias préparées ; aucune redirection globale vers l’accueil.')

if __name__=='__main__':run()
