import { cp, mkdir, readFile, readdir, rm, writeFile } from 'node:fs/promises';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { existsSync } from 'node:fs';

const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const out=join(root,'dist');
const production=process.env.VERCEL_ENV==='production'||process.argv.includes('--production');
const origin='https://repriz.net';
const routes=JSON.parse(await readFile(join(root,'contenu/migration/routes.json'),'utf8'));
const missing=routes.filter(r=>r.status==='a-migrer'||!r.file||!existsSync(join(root,r.file)));
// Ne jamais remplacer repriz.net par un site qui supprimerait ses pages connues.
if(production&&missing.length){
  console.error(`Publication interrompue : ${missing.length} URL historiques restent à migrer.`);
  console.error('Voir contenu/migration/correspondance-urls.csv. Le site existant doit rester en ligne.');
  process.exitCode=1;
}else{
  await rm(out,{recursive:true,force:true});
  await mkdir(out,{recursive:true});
  await cp(join(root,'site'),out,{recursive:true});
  const pages=[];
  async function walk(dir){for(const e of await readdir(dir,{withFileTypes:true})){const p=join(dir,e.name);if(e.isDirectory())await walk(p);else if(e.name.endsWith('.html'))pages.push(p);}}
  await walk(out);
  const urls=[];
  for(const file of pages){
    let text=await readFile(file,'utf8');
    const path='/'+relative(out,file).replaceAll('\\','/');
    const route=path==='/index.html'?'/':path.endsWith('/index.html')?path.slice(0,-11):path.slice(0,-5);
    const canonical=origin+route;
    if(!/rel=["']canonical["']/i.test(text))text=text.replace('</head>',`<link rel="canonical" href="${canonical}"></head>`);
    const robots=production?'index,follow':'noindex,follow';
    if(/<meta\b[^>]*name=["']robots["'][^>]*>/i.test(text))text=text.replace(/<meta\b[^>]*name=["']robots["'][^>]*>/gi,`<meta name="robots" content="${robots}">`);
    else text=text.replace('</head>',`<meta name="robots" content="${robots}"></head>`);
    await writeFile(file,text);
    if(production)urls.push((text.match(/<link\b[^>]*rel=["']canonical["'][^>]*href=["']([^"']+)/i)||[])[1]||canonical);
  }
  const robots=production?await readFile(join(root,'contenu/migration/robots-source.txt'),'utf8'):'User-agent: *\nDisallow: /\n';
  await writeFile(join(out,'robots.txt'),robots);
  const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
  const sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+[...new Set(urls)].map(url=>`<url><loc>${escape(url)}</loc></url>`).join('')+'</urlset>\n';
  await writeFile(join(out,'sitemap.xml'),sitemap);
  const notFound='<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Page introuvable | REPRIZ</title><body><main><h1>Cette page est introuvable.</h1><p><a href="/">Revenir à l’accueil REPRIZ</a> ou <a href="/contact">nous contacter</a>.</p></main></body></html>';
  await writeFile(join(out,'404.html'),notFound);
  console.log(`${pages.length} pages préparées en mode ${production?'production':'prévisualisation non indexable'}.`);
  if(missing.length)console.log(`${missing.length} anciennes URL restent protégées par le contrôle de publication.`);
}
