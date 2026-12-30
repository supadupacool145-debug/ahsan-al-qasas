// Shared code: photos, menu, cards, profile facts.
const $=(s,r=document)=>r.querySelector(s);
const pic=(id,big)=>{const p=PHOTOS[id];if(!p)return'';const src=big&&!LOCAL&&BIG.includes(id)?p[0].replace('/960px-','/1920px-'):p[0];return `<img src="${src}" alt="${p[1]}" loading="${big?'eager':'lazy'}" decoding="async">`};
const credit=id=>{const p=PHOTOS[id];return p?`${p[1]}. Photo: <a href="${p[5]}">${p[2]}</a>, <a href="${p[4]}">${p[3]}</a>`:''};
const url=id=>'person.html?id='+id;
// The article of a person: their full story if there is one, otherwise their own page.
const art=id=>STORY[id]&&STORY[id][0]==='story-'+id+'.html'?STORY[id][0]:url(id);
const face=id=>MAIN[PEOPLE[id].p]===id?pic(PEOPLE[id].p):`<span class="nopic" lang="ar" dir="rtl">${AR[id]}</span>`;
const card=id=>`<a class="card" href="${art(id)}">${face(id)}<div><h3>${PEOPLE[id].n}</h3><p>${PEOPLE[id].t}</p></div></a>`;
const why=id=>WHY[id]||'Resting place';
const kids=id=>Object.keys(PEOPLE).filter(k=>PEOPLE[k].f===id||PEOPLE[k].m===id);
const inTree=id=>JSON.stringify(TREES).replace(/~/g,'').includes('"'+id+'"')||UNPLACED.includes(id);
const links=(ids,tree)=>ids.filter(Boolean).map(i=>`<a href="${url(i)}"${tree?` data-id="${i}"`:''}>${PEOPLE[i].n}</a>`).join(', ');
const scard=id=>`<a class="card" href="${art(id)}">${face(id)}<div><h3>${PEOPLE[id].n}</h3><p>${PEOPLE[id].t}</p></div></a>`;
// Facts note. The first rows are always shown, so every page starts the same way.
const facts=(id,tree,short)=>{const o=PEOPLE[id],nk='Not known',alive=/^(Alive|He did not die)/.test(o.d||'');let r=[['Also known as',ALSO[id]],['Born',o.b||nk],['Birthplace',o.bp||nk],['Died',o.d||nk],['Place of death',alive?'':o.dp||nk],['Age',AGE[id]||nk],['Buried',alive?'':o.r||nk]];
 if(short)r=r.filter(x=>x[1]!==nk);else r.push(['Father',links([o.f],tree)],['Mother',links([o.m],tree)],[o.g==='f'?'Husband':'Married to',links(o.s||[],tree)],['Children',links(kids(id),tree)]);
 return `<dl class="facts">${r.filter(x=>x[1]).map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`};
const fact=([i,h,t])=>`<article class="fact"><h3>${h}</h3><p>${t}</p><p><a class="more" href="${art(i)}">Read about ${PEOPLE[i].n}</a></p></article>`;
document.querySelectorAll('[data-facts]').forEach(e=>e.innerHTML='<h2>At a glance</h2>'+facts(e.dataset.facts)+(inTree(e.dataset.facts)?`<p class="seetree"><a href="family-tree.html#${e.dataset.facts}">See on the family tree</a></p>`:''));
document.querySelectorAll('[data-pic]').forEach(e=>{const id=e.dataset.pic;e.insertAdjacentHTML('afterbegin',pic(id,e.classList.contains('hero')));if(e.tagName==='FIGURE')e.insertAdjacentHTML('beforeend',`<figcaption>${credit(id)}</figcaption>`)});
document.querySelectorAll('[data-stories]').forEach(e=>e.innerHTML=e.dataset.stories.split(' ').map(scard).join(''));
document.querySelectorAll('[data-ar]').forEach(e=>e.textContent=AR[e.dataset.ar]);
document.querySelectorAll('[data-cards]').forEach(e=>e.innerHTML=e.dataset.cards.split(' ').map(card).join(''));
document.addEventListener('error',e=>{if(e.target.tagName==='IMG'){const d=document.createElement('span');d.className='nopic';d.style.fontSize='18px';d.textContent=e.target.alt;if(e.target.parentNode.classList.contains('hero'))e.target.remove();else e.target.replaceWith(d)}},true);
document.querySelectorAll('[data-img]').forEach(e=>{e.outerHTML=pic(e.dataset.img)});
// The menu behind the three lines, and the Back button.
{const b=$('.burger'),d=$('.drawer'),h=$('.shade');if(b){const set=o=>{d.classList.toggle('open',o);d.inert=!o;h.hidden=!o;b.setAttribute('aria-expanded',o);document.documentElement.classList.toggle('lock',o);if(o){const c=d.querySelector('[aria-current]');if(c)c.scrollIntoView({block:'nearest'});$('.dclose').focus({preventScroll:true})}else b.focus({preventScroll:true})};
b.onclick=()=>set(true);h.onclick=$('.dclose').onclick=()=>set(false);addEventListener('keydown',e=>{if(e.key==='Escape'&&d.classList.contains('open')){e.stopImmediatePropagation();set(false)}});addEventListener('pageshow',e=>{if(e.persisted&&d.classList.contains('open'))set(false)})}
const k=$('.back');if(k)k.onclick=e=>{let same=false;try{same=document.referrer&&new URL(document.referrer).origin===location.origin}catch(x){}if(same&&history.length>1){e.preventDefault();history.back()}}}

// Dark mode: a round button on every page. The choice is remembered in this browser.
{const root=document.documentElement,b=document.createElement('button');b.className='theme';b.type='button';
const MOON='<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/>',SUN='<circle cx="12" cy="12" r="4.5"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>';
const set=d=>{if(d)root.dataset.theme='dark';else delete root.dataset.theme;const t=d?'Switch to light mode':'Switch to dark mode';b.title=t;b.setAttribute('aria-label',t);b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true">'+(d?SUN:MOON)+'</svg>'};
const saved=()=>{try{return localStorage.theme==='dark'}catch(e){return root.dataset.theme==='dark'}};
b.onclick=()=>{const d=root.dataset.theme!=='dark';set(d);try{localStorage.theme=d?'dark':'light'}catch(e){}};
set(saved());document.body.append(b);
addEventListener('storage',()=>set(saved()));addEventListener('pageshow',e=>{if(e.persisted)set(saved())})}
