// The family tree, full screen. Click a name to open their article. '~' in people.js means many generations are skipped.
{const stage=$('.stage'),box=$('.tree');let cur='',zoom=innerWidth<700?.8:1;
const short=i=>PEOPLE[i].n.replace('Prophet ','').replace('Sayyidah ','');
const big=i=>['prophet','infallible'].includes(PEOPLE[i].c)&&i!=='khidr';
const node=(i,rel)=>`<a class="pn${big(i)?' inf':''}" data-id="${i}" href="${art(i)}">${rel?`<i>${rel}</i>`:''}<b>${short(i)}</b><span>${PEOPLE[i].t}</span></a>`;
const branch=([raw,s=[],c=[]])=>{const gap=raw[0]==='~',i=raw.replace('~','');return `<li class="${gap?'gap':''}">${gap?'<span class="gapn">many generations later</span>':''}<div class="couple">${node(i)}${s.map(x=>node(x,PEOPLE[x].g==='f'?'Wife':'Husband')).join('')}</div>${c.length?`<ul>${group(c)}</ul>`:''}</li>`};
// Children with no family of their own on the tree share one column, so the tree stays narrow.
const group=c=>{const leaf=x=>x.length===1&&x[0][0]!=='~',l=c.filter(leaf);if(l.length<2)return c.map(branch).join('');const r=c.filter(x=>!leaf(x)).map(branch);r.splice(Math.ceil(r.length/2),0,`<li><div class="couple stack">${l.map(x=>node(x[0])).join('')}</div></li>`);return r.join('')};
const centre=el=>{const a=el.getBoundingClientRect(),b=stage.getBoundingClientRect();stage.scrollLeft+=a.left-b.left-b.width/2+a.width/2;stage.scrollTop+=a.top-b.top-b.height/2+a.height/2};
const setZoom=z=>{const cx=(stage.scrollLeft+stage.clientWidth/2)/zoom,cy=(stage.scrollTop+stage.clientHeight/2)/zoom;zoom=Math.min(1.6,Math.max(.4,z));box.style.zoom=zoom;stage.scrollLeft=cx*zoom-stage.clientWidth/2;stage.scrollTop=cy*zoom-stage.clientHeight/2};
const draw=k=>{if(cur===k)return;cur=k;box.innerHTML='<ul>'+branch(TREES[k])+'</ul>'+(k==='prophets'?`<div class="un"><h2>Not placed on the line</h2><p>The sources used here do not settle exactly where these people join the family.</p><div>${UNPLACED.map(i=>node(i)).join('')}</div></div>`:'');document.querySelectorAll('[data-tree]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tree===k))};
const go=id=>{for(const k of [cur||'ahlulbayt','ahlulbayt','prophets']){draw(k);const e=box.querySelector(`[data-id="${id}"]`);if(e){box.querySelectorAll('.hit').forEach(x=>x.classList.remove('hit'));e.classList.add('hit');centre(e);return true}}return false};
box.style.zoom=zoom;
const start=k=>{draw(k);box.querySelectorAll('.hit').forEach(x=>x.classList.remove('hit'));const e=box.querySelector(`[data-id="${k==='prophets'?'adam':'muhammad'}"]`);centre(e);if(k==='prophets')stage.scrollTop=0};
document.querySelectorAll('[data-tree]').forEach(b=>b.onclick=()=>start(b.dataset.tree));
$('#in').onclick=()=>setZoom(zoom+.2);$('#out').onclick=()=>setZoom(zoom-.2);
const all=Object.keys(PEOPLE).filter(inTree);let found=[],at=0;
const HINT=$('#hint').textContent,say=()=>{const v=$('#find').value.trim();$('#hint').textContent=v.length<2?HINT:!found.length?'No one in the tree has that name.':PEOPLE[found[at]].n+(found.length>1?` (${at+1} of ${found.length}). Press Enter for the next one.`:'')};
$('#find').oninput=e=>{const v=e.target.value.trim().toLowerCase();at=0;const f=i=>(PEOPLE[i].n+' '+(ALSO[i]||'')).toLowerCase();found=v.length<2?[]:all.filter(i=>f(i).includes(v)).sort((a,b)=>big(b)-big(a));if(found[0])go(found[0]);say()};
$('#find').onkeydown=e=>{if(e.key==='Enter'&&found.length){at=(at+1)%found.length;go(found[at]);say()}};
// drag with the mouse; touch scrolls by itself
let down=null,moved=false;stage.onpointerdown=e=>{moved=false;if(e.pointerType==='mouse'&&e.button===0)down=[e.clientX,e.clientY,stage.scrollLeft,stage.scrollTop]};
stage.ondragstart=e=>e.preventDefault();
addEventListener('pointermove',e=>{if(!down)return;const x=e.clientX-down[0],y=e.clientY-down[1];if(moved||Math.hypot(x,y)>5){moved=true;stage.classList.add('drag');stage.scrollLeft=down[2]-x;stage.scrollTop=down[3]-y}});
addEventListener('pointerup',()=>{down=null;stage.classList.remove('drag')});
stage.addEventListener('click',e=>{if(moved){e.preventDefault();moved=false;return}const p=e.target.closest('.pn');if(p)history.replaceState(null,'','#'+p.dataset.id)},true);
const leave=()=>{let same=false;try{same=document.referrer&&new URL(document.referrer).origin===location.origin}catch(e){}if(same&&history.length>1)history.back();else location.href='index.html'};
$('#back').onclick=leave;addEventListener('keydown',e=>{if(e.key==='Escape')leave()});
const open=()=>{const h=location.hash.slice(1);if(TREES[h])start(h);else if(!PEOPLE[h]||!go(h))start('ahlulbayt')};addEventListener('hashchange',open);
open();if(document.fonts)document.fonts.ready.then(open)}
