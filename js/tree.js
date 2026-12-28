// Family tree: one person at a time. Parents above, children below. Click anyone to move to them.
{const UP={},SPINE=[];
const walk=([raw,s=[],c=[]],up)=>{const gap=raw[0]==='~',i=raw.replace('~','');if(up&&!UP[i])UP[i]=[up,gap];c.forEach(x=>walk(x,i))};
walk(TREES.prophets);walk(TREES.ahlulbayt);delete UP.muhammad;UP.hashim=['ismail',true];
const first=n=>PEOPLE[n].n.replace('Prophet ','').replace('Sayyidah ','');
const gold=i=>['prophet','infallible'].includes(PEOPLE[i].c)?' gold':'';
const node=(i,note)=>`<button class="tn${gold(i)}" data-id="${i}"><b>${first(i)}</b><span>${note||PEOPLE[i].t}</span></button>`;
const linked=i=>{const o=PEOPLE[i];return !!(UP[i]||o.f||o.m||(o.s||[]).length||kids(i).length||i==='adam')};
// children by blood, plus later descendants reached through a gap
const under=i=>{const k=kids(i),l=Object.keys(UP).filter(x=>UP[x][0]===i&&UP[x][1]&&!k.includes(x));return[k,l]};
const lineOf=i=>{const L=[i];let g=[];for(let n=0;n<80;n++){const o=PEOPLE[L[0]],u=o.f?[o.f,false]:UP[L[0]]||(o.m?[o.m,false]:null);if(!u||L.includes(u[0]))break;g.unshift(u[1]);L.unshift(u[0])}return[L,g]};
const row=(t,h)=>h?`<div class="trow"><h3>${t}</h3><div class="tset">${h}</div></div>`:'';
const show=(id,push)=>{const o=PEOPLE[id],[k,later]=under(id),u=UP[id],sib=[...new Set([...(o.f?kids(o.f):[]),...(o.m?kids(o.m):[])])].filter(x=>x!==id);
 const [L,g]=lineOf(id);
 $('#line').innerHTML=L.length>1?`<h3>The line that leads to ${first(id)}</h3><p>`+L.map((x,n)=>(n?`<i>${g[n-1]?'… many generations …':'›'}</i>`:'')+(x===id?`<b>${first(x)}</b>`:`<button data-id="${x}">${first(x)}</button>`)).join(' ')+'</p>':'';
 const par=[o.f&&node(o.f,'Father'),o.m&&node(o.m,'Mother')].filter(Boolean).join('')||(u?node(u[0],u[1]?'Ancestor, many generations earlier':'Parent'):'');
 $('#focus').innerHTML=row('Parents',par).replace('<h3>Parents</h3>',par&&!o.f&&!o.m&&u&&u[1]?'<h3>Ancestor</h3>':'<h3>Parents</h3>')+
 `<div class="tmid"><article class="tmain"><div class="tface">${face(id)}</div><div><h2>${o.n}</h2><p>${o.t}</p>${facts(id,1,1)}<a class="btn" href="${STORY[id]&&STORY[id][0]==='story-'+id+'.html'?STORY[id][0]:url(id)}">Read their story</a></div></article></div>`+
 row(o.g==='f'?'Husband':'Married to',(o.s||[]).map(x=>node(x)).join(''))+row('Children',k.map(x=>node(x)).join(''))+row('Later descendants, many generations on',later.map(x=>node(x)).join(''))+(sib.length?`<div class="tsib">${row('Brothers and sisters',sib.map(x=>node(x)).join(''))}</div>`:'');
 document.querySelectorAll('[data-start]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.start===id));
 if(push){history.pushState(null,'','#'+id);const y=$('#focus').getBoundingClientRect().top+scrollY-90;if(scrollY>y)scrollTo({top:y})}};
document.addEventListener('click',e=>{const b=e.target.closest('main [data-id]')||e.target.closest('[data-start]');if(!b)return;e.preventDefault();show(b.dataset.id||b.dataset.start,true)});
const fromHash=()=>{const h=location.hash.slice(1);show(PEOPLE[h]?h:'muhammad')};addEventListener('popstate',fromHash);
const all=Object.keys(PEOPLE).filter(linked);
$('#find').oninput=e=>{const v=e.target.value.trim().toLowerCase(),h=v.length<2?[]:all.filter(i=>(PEOPLE[i].n+' '+ALSO[i]).toLowerCase().includes(v)).slice(0,8);
 $('#hits').innerHTML=v.length<2?'':h.length?h.map(i=>node(i)).join(''):'<p>No one in the family tree has that name. Try the People page.</p>'};
$('#hits').onclick=()=>{$('#find').value='';setTimeout(()=>$('#hits').innerHTML='')};
// the whole family as an indented list
const branch=([raw,s=[],c=[]],d)=>{const gap=raw[0]==='~',i=raw.replace('~',''),h=`${gap?'<em>many generations later</em> ':''}<button class="ln${gold(i)}" data-id="${i}">${first(i)}</button>${s.length?` <span>with ${s.map(x=>`<button class="ln" data-id="${x}">${first(x)}</button>`).join(', ')}</span>`:''}`;
 return c.length?`<li><details open><summary>${h}</summary><ul>${c.map(x=>branch(x)).join('')}</ul></details></li>`:`<li class="leaf">${h}</li>`};
$('#all1').innerHTML='<ul>'+branch(TREES.prophets)+'</ul>';$('#all2').innerHTML='<ul>'+branch(TREES.ahlulbayt)+'</ul>';
$('#un').innerHTML=UNPLACED.map(i=>node(i)).join('');
fromHash()}
