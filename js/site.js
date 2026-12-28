// Shared code: photos, menu, cards, profile facts.
const $=(s,r=document)=>r.querySelector(s);
const pic=(id,big)=>{const p=PHOTOS[id];if(!p)return'';const src=big&&!LOCAL&&BIG.includes(id)?p[0].replace('/960px-','/1920px-'):p[0];return `<img src="${src}" alt="${p[1]}" loading="${big?'eager':'lazy'}" decoding="async">`};
const credit=id=>{const p=PHOTOS[id];return p?`${p[1]}. Photo: <a href="${p[5]}">${p[2]}</a>, <a href="${p[4]}">${p[3]}</a>`:''};
const url=id=>'person.html?id='+id;
const face=id=>MAIN[PEOPLE[id].p]===id?pic(PEOPLE[id].p):`<span class="nopic" lang="ar" dir="rtl">${AR[id]}</span>`;
const card=id=>`<a class="card" href="${url(id)}">${face(id)}<div><h3>${PEOPLE[id].n}</h3><p>${PEOPLE[id].t}</p></div></a>`;
const why=id=>WHY[id]||'Resting place';
const kids=id=>Object.keys(PEOPLE).filter(k=>PEOPLE[k].f===id||PEOPLE[k].m===id);
const links=(ids,tree)=>ids.filter(Boolean).map(i=>`<a href="${url(i)}"${tree?` data-id="${i}"`:''}>${PEOPLE[i].n}</a>`).join(', ');
const facts=(id,tree)=>{const o=PEOPLE[id],r=[['Born',o.b],['Birthplace',o.bp],['Died',o.d],['Place',o.dp],['Buried',o.r],['Father',links([o.f],tree)],['Mother',links([o.m],tree)],[o.g==='f'?'Husband':'Married',links(o.s||[],tree)],['Children',links(kids(id),tree)]].filter(x=>x[1]);
 return `<dl class="facts">${r.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`};
document.querySelectorAll('[data-pic]').forEach(e=>{const id=e.dataset.pic;e.insertAdjacentHTML('afterbegin',pic(id,e.classList.contains('hero')));if(e.tagName==='FIGURE')e.insertAdjacentHTML('beforeend',`<figcaption>${credit(id)}</figcaption>`)});
document.querySelectorAll('[data-cards]').forEach(e=>e.innerHTML=e.dataset.cards.split(' ').map(card).join(''));
document.addEventListener('error',e=>{if(e.target.tagName==='IMG'){const d=document.createElement('span');d.className='nopic';d.style.fontSize='18px';d.textContent=e.target.alt;if(e.target.parentNode.classList.contains('hero'))e.target.remove();else e.target.replaceWith(d)}},true);
$('.burger').onclick=e=>{const o=$('.menu').classList.toggle('open');e.target.setAttribute('aria-expanded',o)};
