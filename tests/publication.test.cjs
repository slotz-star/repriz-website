const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const {spawnSync}=require('node:child_process');

test('Les URL non reprises empêchent une publication de production',()=>{
  const routes=JSON.parse(fs.readFileSync('contenu/migration/routes.json','utf8'));
  const missing=routes.filter(r=>r.status==='a-migrer');
  const result=spawnSync(process.execPath,['scripts/preparer-publication.mjs','--production'],{encoding:'utf8'});
  assert.equal(result.status,missing.length?1:0);
  if(missing.length)assert.match(result.stderr,/URL historiques restent à migrer/);
});

test('Aucune redirection de page ne pointe vers une destination locale inexistante',()=>{
  const routes=JSON.parse(fs.readFileSync('contenu/migration/routes.json','utf8'));
  for(const row of routes.filter(r=>r.status!=='a-migrer'))assert.equal(fs.existsSync(row.file),true,row.source);
  const config=JSON.parse(fs.readFileSync('vercel.json','utf8'));
  assert.equal(config.headers.some(r=>r.missing?.some(c=>c.type==='host'&&c.value==='repriz.net')&&r.headers.some(h=>h.key==='X-Robots-Tag'&&h.value.includes('noindex'))),true);
});

test('Les livrets et le flash diagnostic retirés ont des redirections explicites',()=>{
 const routes=JSON.parse(fs.readFileSync('contenu/migration/routes.json','utf8'));
 const config=JSON.parse(fs.readFileSync('vercel.json','utf8'));
 const removed=routes.filter(r=>r.path.includes('/ressources/livret/')||r.path==='/flash-diagnostic');
 assert.equal(removed.length,5);
 for(const row of removed){
  assert.equal(row.status,'redirection-equivalente');
  const redirect=config.redirects.find(r=>r.source===row.path);
  assert.equal(redirect.permanent,true);
  assert.equal(redirect.destination,row.path==='/flash-diagnostic'?'/diagnostics':'/blog');
  assert.equal(fs.existsSync('site'+row.path+'/index.html'),false);
 }
});

 test('La page À propos est retirée et son URL rejoint la section associés',()=>{
 const config=JSON.parse(fs.readFileSync('vercel.json','utf8'));
 assert.equal(config.redirects.find(r=>r.source==='/a-propos').destination,'/#equipe');
 assert.equal(fs.existsSync('site/a-propos/index.html'),false);
 });
