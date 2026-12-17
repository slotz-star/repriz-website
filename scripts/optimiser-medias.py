"""Déclinaisons WebP reproductibles ; les originaux restent hors du site publié."""
from pathlib import Path
from PIL import Image
import hashlib, json, shutil, subprocess

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'
ASSETS=SITE/'assets'
ARCHIVE=ROOT/'contenu/medias-originaux'
OUTPUT=ASSETS/'images'
MANIFEST=ROOT/'contenu/medias-optimises.json'
EXTS={'.jpg','.jpeg','.png','.webp','.avif'}


def build():
    OUTPUT.mkdir(parents=True,exist_ok=True)
    ARCHIVE.mkdir(parents=True,exist_ok=True)
    for folder in [ASSETS,ASSETS/'editorial']:
        if not folder.exists():continue
        for path in folder.iterdir():
            if not path.is_file() or path.suffix.lower() not in EXTS:continue
            rel=path.relative_to(ASSETS)
            backup=ARCHIVE/rel;backup.parent.mkdir(parents=True,exist_ok=True)
            if not backup.exists() or path.read_bytes()!=backup.read_bytes():shutil.copyfile(path,backup)
    items={}
    for path in sorted(ARCHIVE.rglob('*')):
        if not path.is_file() or path.suffix.lower() not in EXTS:continue
        with Image.open(path) as im:width,height=im.size
        key='assets/'+path.relative_to(ARCHIVE).as_posix()
        digest=hashlib.sha256(path.read_bytes()).hexdigest()[:10]
        stem=path.stem[:55]+'-'+digest
        widths=sorted(set([w for w in [400,800,1280] if w<width]+[min(width,1280)]))
        variants=[]
        for w in widths:
            dest=OUTPUT/f'{stem}-{w}.webp'
            if not dest.exists():
                subprocess.run(['cwebp','-quiet','-mt','-m','6','-q','82','-metadata','none','-resize',str(w),'0',str(path),'-o',str(dest)],check=True)
            variants.append({'src':dest.relative_to(SITE).as_posix(),'width':w,'height':round(height*w/width),'bytes':dest.stat().st_size})
        items[key]={'source':path.relative_to(ROOT).as_posix(),'sha256':digest,'width':width,'height':height,'original_bytes':path.stat().st_size,'variants':variants}
    result={'quality':82,'format':'webp','images':items,
            'original_bytes':sum(x['original_bytes'] for x in items.values()),
            'largest_variants_bytes':sum(x['variants'][-1]['bytes'] for x in items.values()),
            'all_variants_bytes':sum(v['bytes'] for x in items.values() for v in x['variants'])}
    MANIFEST.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    # Le PNG du logo sert aussi de favicon. Tous les autres originaux sont archivés.
    for key in items:
        original=SITE/key
        if original.exists() and key!='assets/logo.png':original.unlink()
    print(f"{len(items)} images optimisées : {result['original_bytes']:,} → {result['largest_variants_bytes']:,} octets pour les grandes tailles.")
    return result


def apply():
    from lxml import html
    import posixpath
    manifest=json.loads(MANIFEST.read_text())['images']
    references=0
    for file in SITE.rglob('*.html'):
        doc=html.parse(str(file));rel=file.relative_to(SITE).as_posix();base=posixpath.dirname(rel)
        for el in doc.xpath('//img[@src]|//video[@poster]'):
            attr='poster' if el.tag=='video' else 'src'
            key=posixpath.normpath(posixpath.join(base,el.get(attr)))
            info=manifest.get(key)
            if not info:continue
            variants=info['variants'];largest=variants[-1]
            el.set(attr,posixpath.relpath(largest['src'],base or '.'))
            if el.tag=='img':
                el.set('srcset',', '.join(posixpath.relpath(v['src'],base or '.')+' '+str(v['width'])+'w' for v in variants))
                classes=el.get('class','');parent=el.getparent();parent_class=parent.get('class','') if parent is not None else ''
                if key=='assets/logo.png':sizes='142px'
                elif 'story-cover' in parent_class:sizes='(max-width:760px) calc(100vw - 44px), 1152px'
                elif 'portrait-img' in classes:sizes='(max-width:760px) calc(100vw - 44px), (max-width:1280px) calc((100vw - 128px)/3), 384px'
                elif 'case-photo' in classes:sizes='(max-width:760px) 85vw, 360px'
                elif 'hero-video' in parent_class:sizes='100vw'
                else:sizes='(max-width:760px) calc(100vw - 44px), (max-width:1280px) calc((100vw - 100px)/2), 590px'
                el.set('sizes',sizes);el.set('width',str(largest['width']));el.set('height',str(largest['height']))
            references+=1
        file.write_text('<!doctype html>\n'+html.tostring(doc,encoding='unicode'))
    print(f'{references} images/posters reliés à leurs déclinaisons, avec dimensions et tailles adaptées.')


if __name__=='__main__':build()
