const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=fs.readFileSync('site/site.js','utf8');

function fixture(reduce){
  const doc={hidden:false,activeElement:null};
  class Element{
    constructor(){this.listeners={};this.attrs={};this.hidden=false;const values=new Set();this.classList={contains:v=>values.has(v),add:v=>values.add(v),remove:v=>values.delete(v),toggle:(v,yes)=>{if(yes??!values.has(v))values.add(v);else values.delete(v);}};}
    addEventListener(name,fn){(this.listeners[name]??=[]).push(fn);}
    emit(name,e={}){for(const fn of this.listeners[name]||[])fn(e);}
    setAttribute(k,v){this.attrs[k]=v;}
    getAttribute(k){return this.attrs[k]??null;}
    focus(){doc.activeElement=this;}
    querySelector(){return new Element();}
  }
  const menu=new Element(),nav=new Element(),video=new Element(),control=new Element(),poster=new Element();
  menu.setAttribute('aria-expanded','false');
  video.paused=true;video.play=()=>{video.paused=false;video.emit('play');return Promise.resolve();};video.pause=()=>{video.paused=true;video.emit('pause');};
  const pref=new Element();pref.matches=reduce;
  const ids={'navigation':nav,'hero-film':video,'media-dialog':new Element(),'dialog-title':new Element(),'dialog-fallback':new Element()};
  const events=new Element();doc.addEventListener=events.addEventListener.bind(events);
  doc.getElementById=id=>ids[id];doc.querySelector=selector=>({'.menu-button':menu,'.video-control':control,'.video-poster':poster}[selector]);doc.querySelectorAll=()=>[];
  vm.runInNewContext(source,{document:doc,window:{},matchMedia:()=>pref});
  return{doc,menu,nav,video,control,poster,pref,events};
}

test('Échap rend le focus au bouton Menu et respecte le focus hors menu',()=>{
  const f=fixture(false);f.menu.emit('click');assert.equal(f.nav.classList.contains('is-open'),true);
  f.doc.activeElement={kind:'lien du menu'};f.events.emit('keydown',{key:'Escape'});
  assert.equal(f.nav.classList.contains('is-open'),false);assert.equal(f.doc.activeElement,f.menu);
  const other={kind:'autre commande'};f.doc.activeElement=other;f.events.emit('keydown',{key:'Escape'});assert.equal(f.doc.activeElement,other);
});

test('Mouvement réduit : poster initial, lecture volontaire visible, pause cohérente',async()=>{
  const f=fixture(true);assert.equal(f.video.paused,true);assert.equal(f.video.hidden,true);assert.equal(f.poster.hidden,false);
  f.control.emit('click');await Promise.resolve();assert.equal(f.video.paused,false);assert.equal(f.video.hidden,false);assert.equal(f.poster.hidden,true);
  assert.equal(f.video.classList.contains('manual-playback'),true);assert.equal(f.control.textContent,'Mettre la vidéo en pause');
  f.control.emit('click');assert.equal(f.video.paused,true);assert.equal(f.video.hidden,true);assert.equal(f.poster.hidden,false);assert.equal(f.control.textContent,'Lire la vidéo de fond');
  assert.match(fs.readFileSync('site/styles.css','utf8'),/\.hero-video video:not\(\.manual-playback\)\{display:none\}/);
});

test('Passage au mouvement réduit : arrêt de la vidéo automatique',async()=>{
  const f=fixture(false);await Promise.resolve();assert.equal(f.video.paused,false);
  f.pref.matches=true;f.pref.emit('change');assert.equal(f.video.paused,true);assert.equal(f.video.hidden,true);assert.equal(f.poster.hidden,false);
});
