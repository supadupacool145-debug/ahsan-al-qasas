// The clickable family tree.
{const stage=$('.stage'),box=$('.tree'),dlg=$('dialog');let cur='ahlulbayt',zoom=1;
const node=i=>`<button class="pn${PEOPLE[i].c==='infallible'||PEOPLE[i].c==='prophet'?' inf':''}" data-id="${i}">${PEOPLE[i].n.replace('Prophet ','').replace('Sayyidah ','')}</button>`;
const branch=([raw,s=[],c=[]])=>{const gap=raw[0]==='~',i=raw.replace('~','');return `<li class="${gap?'gap':''}">${gap?'<span class="gapn">many generations</span>':''}<div class="couple">${node(i)}${s.map(node).join('')}</div>${c.length?`<button class="fold" aria-expanded="true" aria-label="Hide or show the children of ${PEOPLE[i].n}">−</button><ul>${c.map(branch).join('')}</ul>`:''}</li>`};
const setZoom=z=>{zoom=Math.min(1.5,Math.max(.2,z));box.style.zoom=zoom};
const centre=el=>{const a=el.getBoundingClientRect(),b=stage.getBoundingClientRect();stage.scrollLeft+=a.left-b.left-b.width/2+a.width/2;stage.scrollTop+=a.top-b.top-b.height/3};
const draw=k=>{cur=k;box.innerHTML='<ul>'+branch(TREES[k])+'</ul>';document.querySelectorAll('[data-tree]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tree===k));$('#unplaced').hidden=k!=='prophets';stage.scrollTop=0;centre(box.querySelector('.pn'));stage.scrollTop=0};
const open=id=>{const o=PEOPLE[id];$('.in',dlg).innerHTML=`<h2>${o.n}</h2><p class="t">${o.t}</p>${o.x?`<p>${o.x}</p>`:''}${facts(id,1)}<p style="margin-top:22px"><a class="btn" href="${LIFE[id]?url(id):STORY[id][0]}">${LIFE[id]?'Read their story':'Read the full story'}</a></p>`;$('.ph',dlg).innerHTML=face(id);if(!dlg.open)dlg.showModal();dlg.scrollTop=0};
document.addEventListener('click',e=>{const p=e.target.closest('.pn'),l=e.target.closest('dialog [data-id]'),f=e.target.closest('.fold');
 if(l){e.preventDefault();open(l.dataset.id)}else if(p){if(!moved)open(p.dataset.id)}else if(f){const u=f.nextElementSibling;u.hidden=!u.hidden;u.style.display=u.hidden?'none':'';f.textContent=u.hidden?'+':'−';f.setAttribute('aria-expanded',!u.hidden)}else if(e.target===dlg||e.target.closest('.x'))dlg.close()});
document.querySelectorAll('[data-tree]').forEach(b=>b.onclick=()=>draw(b.dataset.tree));
$('#in').onclick=()=>setZoom(zoom+.15);$('#out').onclick=()=>setZoom(zoom-.15);$('#fit').onclick=()=>{setZoom(1);setZoom(stage.clientWidth/box.scrollWidth);stage.scrollTop=0};
$('#find').oninput=e=>{const v=e.target.value.trim().toLowerCase();box.querySelectorAll('.hit').forEach(x=>x.classList.remove('hit'));if(v.length<2)return;
 const look=()=>[...box.querySelectorAll('.pn')].filter(x=>(PEOPLE[x.dataset.id].n+' '+ALSO[x.dataset.id]).toLowerCase().includes(v));let h=look();if(!h.length){const other=cur==='prophets'?'ahlulbayt':'prophets',was=cur;draw(other);h=look();if(!h.length)draw(was)}
 h.forEach(x=>{x.classList.add('hit');for(let u=x.closest('ul');u;u=u.parentElement.closest('ul'))if(u.hidden)u.previousElementSibling.click()});if(h[0])centre(h[0])};
let down=null,moved=false;stage.onpointerdown=e=>{if(e.pointerType!=='mouse')return;moved=false;down=[e.clientX,e.clientY,stage.scrollLeft,stage.scrollTop]};
addEventListener('pointermove',e=>{if(!down)return;const x=e.clientX-down[0],y=e.clientY-down[1];if(Math.hypot(x,y)>5){moved=true;stage.classList.add('drag');stage.scrollLeft=down[2]-x;stage.scrollTop=down[3]-y}});
addEventListener('pointerup',()=>{down=null;stage.classList.remove('drag');setTimeout(()=>moved=false)});
$('#unplaced .un').innerHTML=UNPLACED.map(node).join('');
draw(location.hash==='#prophets'?'prophets':'ahlulbayt')}
