document.querySelectorAll('[data-print]').forEach(button=>button.addEventListener('click',()=>window.print()));
const formationSearch=document.querySelector('#formation-search');
if(formationSearch){
 const cards=[...document.querySelectorAll('[data-formation]')];
 const normalize=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 formationSearch.addEventListener('input',()=>{
  const query=normalize(formationSearch.value.trim());let count=0;
  cards.forEach(card=>{card.hidden=!normalize(card.dataset.formation).includes(query);if(!card.hidden)count++;});
  document.querySelector('#formation-status').textContent=count?`${count} formation${count>1?'s':''} disponible${count>1?'s':''}`:'Aucune formation trouvée. Essayez un autre terme.';
 });
}
