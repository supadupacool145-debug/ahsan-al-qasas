import re
R='/home/claude/qasas/'
SITE='Followers of Ali'
import json,subprocess
CAT=json.loads(subprocess.run(['node','-e',"const f=require('fs').readFileSync('"+R+"js/people.js','utf8');console.log(new Function(f+';return JSON.stringify(Object.fromEntries(Object.entries(PEOPLE).map(([i,o])=>[i,o.c])))')())"],capture_output=True,text=True,check=True).stdout)
# The whole website in reading order. The menu, the home page, "you are here" and the next/previous links all come from this list.
GRP={'prophet':'prophets.html','infallible':'imams.html','family':'families.html','karbala':'karbala.html','companion':'companions.html','quran':'quran-people.html'}
SEC=[('start.html','The basics','What a Shia is, who the twelve Imams are, and why there was a split.',[]),
('beliefs.html','What Shias believe','One God, His justice, the prophets, the Imams and the Day of Judgement. Also how the 12th Imam can be alive and hidden.',[]),
('living.html','Living as a Shia','Prayer, fasting, khums, hijab, Muharram, the shrines, and where the majlis comes from.',[]),
('stories.html','The stories: Adam to Mahdi','The life and history of the prophets, the Imams, their families and their companions.',[
  ('prophets.html','The prophets','From Prophet Adam to Prophet Isa, in the order they lived as far as it is known.'),
  ('imams.html','The Fourteen Infallibles','Prophet Muhammad, his daughter Fatima and the twelve Imams, in order.'),
  ('families.html','Their families','The parents, wives, children and relatives of the prophets and Imams.'),
  ('karbala.html','People of Karbala','The people who stood with Imam Husayn.'),
  ('companions.html','Companions','Loyal friends of the Prophet and the Imams, such as Salman, Bilal and Ammar.'),
  ('quran-people.html','Others in the Quran','People in the Quran who are not prophets, such as Luqman and the people of the cave.'),
  ('women.html','The women','Every woman on this website in one place.')]),
('family-tree.html','The family tree','See how everyone is related. Click a name to read about that person.',[]),
('events.html','Important days','Great moments, battles and the days Shias remember every year.',[
  ('days-prophet.html','Life of the Prophet','From the year he was born to the day he named Imam Ali.'),
  ('battles.html','Battles and treaties','The battles of the Prophet, then those of Imam Ali.'),
  ('days-year.html','Days of the year','The Eids, the nights of prayer and the days of mourning.'),
  ('calendar.html','The Shia calendar','Every date in the year, month by month.')]),
('shia-sunni.html','Shia and Sunni','How one community became two, and what each side believes.',[
  ('shia-sunni.html','How the split happened',''),('shia-sunni-beliefs.html','Beliefs side by side',''),('shia-sunni-questions.html','Questions about the split','')]),
('questions.html','Questions about being Shia','Do Shias worship Ali? Why the clay, the chest-beating and the mourning? What is taqiyya?',[]),
('fun-facts.html','Fun facts','Small, surprising things about the people in the stories.',[]),
('sources.html','Sources','Where the facts, stories, dates and photos come from.',[])]
LIN=[]
for u,t,d,c in SEC:
    for x in [(u,t)]*(not c or c[0][0]!=u)+[(y[0],y[1]) for y in c]: LIN.append(x)
def trail(f):
    if f.startswith('story-'): f=GRP[CAT[f[6:-5]]]; own=False
    elif f.startswith('event-'): f=dict(life='days-prophet.html',battle='battles.html',day='days-year.html')[EVENTS[f[6:-5]]['g']]; own=False
    elif f=='person.html': f='stories.html'; own=False
    else: own=True
    for u,t,d,c in SEC:
        for y in c:
            if y[0]==f: return [(u,t),(y[0],y[1])],own
        if u==f: return [(u,t)],own
    return [],True
def drawer(f):
    T,_=trail(f); cur=T[-1][0] if T else 'index.html'; o=f'<a href="index.html"{" aria-current=page" if f=="index.html" else ""}><i></i>Home</a>'
    for n,(u,t,d,c) in enumerate(SEC,1):
        if c:
            ch=([(u,'Find a person' if u=='stories.html' else 'Overview')] if c[0][0]!=u else [])+[(y[0],y[1]) for y in c]
            o+=f'<details name="m"{" open" if T and T[0][0]==u else ""}><summary><i>{n}</i>{t}</summary>'+''.join(f'<a href="{x}"{" aria-current=page" if x==cur else ""}>{y}</a>' for x,y in ch)+'</details>'
        else: o+=f'<a href="{u}"{" aria-current=page" if u==cur else ""}><i>{n}</i>{t}</a>'
    return f'<div class="shade" hidden></div><nav class="drawer" id="menu" aria-label="Menu" inert><div class="dtop"><b>Menu</b><button class="dclose" aria-label="Close menu">×</button></div>{o}</nav>'
BURG='<button class="burger" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span>Menu</span></button>'
def crumbs(f,title):
    T,own=trail(f)
    if f=='index.html': return ''
    L=[('index.html','Home')]+T; links=[x for x in (L[:-1] if own else L) if x[0]!=f]; here=L[-1][1] if own else title
    if len(links)>1 and links[-1][1]==here: links=links[:-1]
    return '<nav class="crumbs" aria-label="You are here"><div class="wrap">'+''.join(f'<a href="{u}">{t}</a><span aria-hidden="true">›</span>' for u,t in links)+f'<b id="here">{here}</b></div></nav>'
def np(f):
    k=[u for u,_ in LIN]
    if f not in k: return ''
    n=k.index(f); P=[('index.html','Home')]+LIN; n+=1
    return '<nav class="nextprev wrap" aria-label="Next section">'+f'<a href="{P[n-1][0]}"><span>← Before this</span>{P[n-1][1]}</a>'+(f'<a href="{P[n+1][0]}"><span>Next →</span>{P[n+1][1]}</a>' if n+1<len(P) else '<a href="index.html"><span>The end →</span>Back to Home</a>')+'</nav>'
def lst(items): return '<ol class="toclist">'+''.join(f'<li><a class="tl" href="{u}">{t}</a><p>{d}</p>'+(('<p class="subs">'+''.join(f'<a href="{y[0]}">{y[1]}</a>' for y in c)+'</p>') if c else '')+'</li>' for u,t,d,c in items)+'</ol>'
def page(f,title,desc,body,js=''):
    T,own=trail(f); up=(T[-2][0] if len(T)>1 else 'index.html') if own else T[-1][0]
    if up==f: up='index.html'
    back='' if f=='index.html' else f'<a class="back" href="{up}">← Back</a>'
    open(R+f,'w').write(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230b0b0b'/%3E%3Cpath d='M16 4l3.5 8.5L28 16l-8.5 3.5L16 28l-3.5-8.5L4 16l8.5-3.5z' fill='%23c9a24a'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri&family=Marcellus&family=Source+Sans+3:wght@400;600&display=swap">
<script>try{{if(localStorage.theme==="dark")document.documentElement.dataset.theme="dark"}}catch(e){{}}</script>
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="top"><div class="wrap">{BURG}<a class="logo" href="index.html">{SITE}</a>{back}</div></header>
{crumbs(f,title.split(' | ')[0])}
{body}
{np(f)}
<footer><div class="wrap"><div><a class="logo" href="index.html">{SITE}</a><p>Shia Islam, explained in plain English from the Quran and Shia sources.</p><p class="key">(s) peace and blessings be upon him and his family. (a) peace be upon them. (aj) may Allah hasten his return. AH counts years from the Prophet's move to Medina in 622 CE, and BH counts the years before it.</p></div></div></footer>
{drawer(f)}
<script src="js/photos.js"></script>
<script src="js/people.js"></script>
<script src="js/more.js"></script>
<script src="js/site.js"></script>
{js}
</body>
</html>
""")
# ---------- stories
import sys; sys.path.insert(0,'/home/claude/tales')
from build import TALES,NAMES,IDS,EVENTS,PE,SPLIT,LEARN
SPY="""<script>{const l=[...document.querySelectorAll('.toc a')],o=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&l.forEach(a=>a.classList.toggle('on',a.hash==='#'+x.target.id))),{rootMargin:'-20% 0px -70%'});document.querySelectorAll('.text article').forEach(a=>o.observe(a))}</script>"""
PRO='adam idris nuh hud salih ibrahim lut yusuf ayyub shuayb musa harun dawud sulayman ilyas yunus zakariyya isa'.split()
IMA='muhammad fatima ali hasan husayn sajjad baqir sadiq kazim rida jawad hadi askari mahdi'.split()
OTH='maryam khadija abutalib hamza jafart zaynab abbas ummbanin masuma'.split()
QUR='luqman dhulqarnayn cave uzayr'.split()
COM='salman abudharr bilal ammar uways maytham muslim hurr mukhtar zaydh mabibakr hujr'.split()
assert set(PRO+IMA+OTH+QUR+COM)==set(TALES),set(PRO+IMA+OTH+QUR+COM)^set(TALES)
SEQ=PRO[:-1]+['maryam','isa']+QUR+['abutalib','muhammad','khadija','zaydh','hamza','bilal','salman','abudharr','jafart','ammar','fatima','ali','uways','mabibakr','hasan','hujr','maytham','muslim','husayn','hurr','abbas','ummbanin','zaynab','mukhtar','sajjad','baqir','sadiq','kazim','rida','masuma','jawad','hadi','askari','mahdi']
def ecard(k):
    e=EVENTS[k]; face=f'<span data-img="{e["pic"]}"></span>' if e['pic'] else f'<span class="nopic" lang="ar" dir="rtl">{EAR[k]}</span>'
    return f'<a class="card" href="{e["file"]}">{face}<div><h3>{e["t"]}</h3><p>{e["sub"]}</p></div></a>'
def evs(k): return f'<section class="pale"><div class="wrap"><h2>Important events they were part of</h2><p class="evl">'+''.join(f'<a href="{EVENTS[x]["file"]}">{EVENTS[x]["t"]}</a>' for x in PE[k])+'</p></div></section>' if k in PE else ''
EAR=dict(mabath='المبعث',hijra='الهجرة',kisa='حديث الكساء',mubahala='المباهلة',badr='بدر',hudaybiyya='الحديبية',khaybar='خيبر',jamal='الجمل',siffin='صفين',eidfitr='عيد الفطر')
for n,k in enumerate(SEQ):
    t=TALES[k]; nm=NAMES[k]
    side=f'<figure data-pic="{t["pic"]}"></figure>' if t['pic'] else f'<div class="bigname" lang="ar" dir="rtl" data-ar="{k}"></div>'
    nav=''.join(f'<a href="{TALES[SEQ[m]]["file"]}"><span>{lab}</span>{NAMES[SEQ[m]]}</a>' if 0<=m<len(SEQ) else ('<i></i>' if m<0 else '<a href="family-tree.html"><span>Next</span>The family tree</a>') for m,lab in ((n-1,'Previous story'),(n+1,'Next story')))
    page(t['file'],nm+' | Followers of Ali',f'The story of {nm} from the Quran and Shia sources.',f'''<section class="dark shead"><div class="wrap feature"><div><h1>{nm}</h1><p class="lead">{t["sub"]}</p></div>{side}</div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{t["toc"]}</nav><div class="text"><div class="glance" data-facts="{k}"></div><div class="cast"><h2>Who is in this story</h2><dl>{t["who"]}</dl></div>{t["arts"]}</div></div></section>
<section class="dark"><div class="wrap"><h2>Read about them</h2><div class="cards" data-cards="{t["cards"]}"></div></div></section>
{evs(k)}<nav class="nextprev wrap" aria-label="More stories">{nav}</nav>''',SPY)
open(R+'prophet-yusuf.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Prophet Yusuf</title><meta http-equiv="refresh" content="0;url=story-yusuf.html"><a href="story-yusuf.html">Prophet Yusuf</a></html>')
RANK='adam idris nuh hud salih ibrahim lut ismail ishaq yaqub yusuf ayyub shuayb musa harun dawud sulayman ilyas alyasa yunus dhulkifl daniyal zakariyya yahya isa'.split()+IMA+OTH+COM+QUR
def head(h,l,x=''): return f'<section class="dark head"><div class="wrap"><h1>{h}</h1><p class="lead">{l}</p>{x}</div></section>'
KIDS={u:c for u,_,_,c in SEC}
page('stories.html','The stories: Adam to Mahdi | Followers of Ali','The stories of the prophets, the Fourteen Infallibles, their families and companions.',head('The stories: Adam to Mahdi','The life of the prophets and Imams, and of the women and men who stood with them. Pick a group, or type a name.','<div class="tools"><input type="search" id="s" placeholder="Search any name or spelling" aria-label="Search any name or spelling"></div><p id="n" role="status"></p>')+'<main id="lib" hidden><section><div class="wrap"><div class="cards" id="res"></div></div></section></main><section id="groups"><div class="wrap">'+lst([(*y,[]) for y in KIDS['stories.html']])+'</div></section>',"""<script>{const all=Object.keys(PEOPLE);$('#s').oninput=()=>{const v=$('#s').value.trim().toLowerCase(),k=v?all.filter(i=>{const o=PEOPLE[i];return(o.n+o.t+(ALSO[i]||'')+(o.r||'')+(o.bp||'')).toLowerCase().includes(v)}):[];$('#lib').hidden=!k.length;$('#groups').hidden=!!v;$('#res').innerHTML=k.map(card).join('');$('#n').textContent=!v?'':k.length?k.length+(k.length===1?' person':' people'):'No one matches that. Try another spelling.'};$('#s').oninput()}</script>""")
for u,t,d in KIDS['stories.html']:
    c={v:k for k,v in GRP.items()}.get(u); test="PEOPLE[i].g==='f'" if u=='women.html' else f"PEOPLE[i].c==='{c}'||PEOPLE[i].alt==='{c}'"
    page(u,t+' | Followers of Ali',d,head(t,d+' Click a person to read their story.')+'<section><div class="wrap"><div class="cards" id="g" style="margin-top:0"></div></div></section>',f"""<script>{{const O={RANK!r},r=i=>{{const n=O.indexOf(i);return n<0?999:n}};$('#g').innerHTML=Object.keys(PEOPLE).filter(i=>{test}).sort((a,b)=>r(a)-r(b)).map(card).join('')}}</script>""")
def ev_sec(h,l,g,c): return f'<section class="{c}"><div class="wrap"><h2>{h}</h2><p class="lead">{l}</p><div class="cards">'+''.join(ecard(k) for k,e in EVENTS.items() if e['g']==g)+'</div></div></section>'
CAL=[l.strip().split(' | ') for l in open('/home/claude/tales/calendar.txt') if l.strip()]
cal='';
for x in CAL:
    if len(x)==1: cal+=('</dl></div>' if cal else '')+f'<div class="month"><h3>{x[0]}</h3><dl>'
    else:
        d,t,l,m=x; u='event-'+l[1:]+'.html' if l[0]=='~' else (TALES[l]['file'] if l in TALES else 'person.html?id='+l); assert l[1:] in EVENTS or l in IDS,l
        cal+=f'<div class="{dict(j="joy",s="sad",n="")[m]}"><dt>{d}</dt><dd><a href="{u}">{t}</a></dd></div>'
cal+='</dl></div>'
page('events.html','Important days | Followers of Ali','The Night Journey, Ghadir, Badr, Khaybar, the Eids, Ashura and other important days for Shias.',head('Important days','What happened, who was there, and why Shias still remember it.')+'<section><div class="wrap">'+lst([(*y,[]) for y in KIDS['events.html']])+'</div></section>')
for (u,t,d),g in zip(KIDS['events.html'],('life','battle','day')):
    page(u,t+' | Followers of Ali',d,head(t,d)+'<section><div class="wrap"><div class="cards" style="margin-top:0">'+''.join(ecard(k) for k,e in EVENTS.items() if e['g']==g)+'</div></div></section>')
page('calendar.html','The Shia calendar | Followers of Ali','Every important Shia date, month by month.',head('The Shia calendar','The Islamic year follows the moon, so these dates move about 11 days earlier each year on a normal calendar. Gold is a day of joy. Grey is a day of sadness. Some dates have more than one report.')+f'<section class="dark" style="padding-top:0"><div class="wrap"><div class="cal" style="margin-top:0">{cal}</div></div></section>')
EK=list(EVENTS)
for k in EVENTS:
    e=EVENTS[k]; EK=[x for x in EVENTS if EVENTS[x]['g']==e['g']]; n=EK.index(k); side=f'<figure data-pic="{e["pic"]}"></figure>' if e['pic'] else f'<div class="bigname" lang="ar" dir="rtl">{EAR[k]}</div>'
    nav=''.join(f'<a href="{EVENTS[EK[m]]["file"]}"><span>{lab}</span>{EVENTS[EK[m]]["t"]}</a>' if 0<=m<len(EK) else ('<i></i>' if m<0 else dict(life='<a href="battles.html"><span>Next</span>Battles and treaties</a>',battle='<a href="days-year.html"><span>Next</span>Days of the year</a>',day='<a href="calendar.html"><span>Next</span>The Shia calendar</a>')[e['g']]) for m,lab in ((n-1,'Previous'),(n+1,'Next')))
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    page(e['file'],e['t']+' | Followers of Ali',e['sub'].replace('"',''),f"""<section class="dark shead"><div class="wrap feature"><div><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div>{side}</div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div><div class="cast"><h2>Who is in this story</h2><dl>{e["who"]}</dl></div>{e["arts"]}</div></div></section>
<section class="dark"><div class="wrap"><h2>Read about them</h2><div class="cards" data-cards="{" ".join(e["cards"])}"></div></div></section>
<nav class="nextprev wrap" aria-label="More events">{nav}</nav>""",SPY)
SK=list(SPLIT)
for n,k in enumerate(SK):
    e=SPLIT[k]; sub=''.join(f'<a href="{SPLIT[x]["file"]}"{" aria-current=page" if x==k else ""}>{SPLIT[x]["t"]}</a>' for x in SK)
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    who=f'<div class="cast"><h2>Who is in this story</h2><dl>{e["who"]}</dl></div>' if e['who'] else ''
    page(e['file'],e['t']+' | Shia and Sunni | Followers of Ali',e['sub'],f"""<section class="dark shead"><div class="wrap"><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p><p class="evl">{sub}</p></div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div>{who}{e["arts"]}</div></div></section>""",SPY)
for k,e in LEARN.items():
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    top=f'<div class="wrap feature"><div><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div><figure data-pic="{e["pic"]}"></figure></div>' if e['pic'] else f'<div class="wrap"><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div>'
    page(e['file'],e['t']+' | Followers of Ali',e['sub'].replace('"',''),f"""<section class="dark shead">{top}</section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div>{e["arts"]}</div></div></section>""",SPY)
page('index.html','Followers of Ali: Shia Islam, explained','What Shias believe, how they live, how they differ from Sunnis, and the life stories of the prophets and Imams.',"""<div class="hero" data-pic="samarra"><div class="wrap"><h1>Followers of Ali</h1><p>Shia Islam, explained. Who Shias are, what they believe and how they live, and the stories of the prophets and Imams they follow.</p><div class="row"><a class="btn" href="start.html">Begin with the basics</a><a class="btn line" href="#about">What is on this website</a></div></div></div>
<section id="about"><div class="wrap"><h2>What this website is about</h2><p class="lead">“Shia” comes from “Shiat Ali”, the followers of Ali. Many people grow up Shia. They go to the majlis, wear black in Muharram and hear the names of the Imams, but nobody explains what it all means or where it comes from. This website explains it.</p><p class="lead">It is told from the Twelver Shia view, with a source beside the facts so you can check them. Where Sunnis see something differently, their view is given fairly.</p></div></section>
<section class="pale"><div class="wrap"><h2>What it covers</h2><p class="lead">It goes in order, but any part can be read by itself. The same list is always in the menu at the top left.</p>"""+lst(SEC)+"""</div></section>""")
open(R+'people.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Stories</title><meta http-equiv="refresh" content="0;url=stories.html"><a href="stories.html">Stories</a></html>')
page('person.html','Profile | Followers of Ali','Life, family, dates and burial place.','<main id="p"></main>','''<script>{const id=new URLSearchParams(location.search).get('id'),o=PEOPLE[id];if(!o){$('#p').innerHTML='<section><div class="wrap"><h1>Person not found</h1><p><a href="stories.html">See everyone</a></p></div></section>'}else{document.title=o.n+' | Followers of Ali';$('#here').textContent=o.n;{const G=__G__[o.c],a=document.querySelector('.crumbs a:last-of-type');a.nextElementSibling.insertAdjacentHTML('afterend','<a href="'+G[0]+'">'+G[1]+'</a><span aria-hidden="true">›</span>');$('.back').href=G[0]}
const fam=[...new Set([o.f,o.m,...(o.s||[]),...kids(id)].filter(Boolean))];
const src=[...(SRC[id]||[]),...(o.w||[])].filter((x,i,y)=>!/wikipedia/i.test(x[1])&&y.findIndex(z=>z[0]===x[0])===i);
$('#p').innerHTML=`<section class="dark"><div class="wrap"><h1>${o.n}</h1><p class="lead">${o.t}</p></div></section><section><div class="wrap prof"><div class="text"><div class="glance"><h2>At a glance</h2>${facts(id)}</div>${LIFE[id]||`<p>${o.x}</p>`}${STORY[id]?`<p><a class="btn" href="${STORY[id][0]}">${STORY[id][1]}</a></p>`:''}${inTree(id)?`<p><a href="family-tree.html#${id}">See ${o.n} on the family tree</a></p>`:''}<h3 style="margin:34px 0 8px">Sources</h3><ul>${src.map(([a,b])=>`<li>${b?`<a href="${b}">${a}</a>`:a}</li>`).join('')}</ul></div><figure>${o.p?pic(o.p)+`<figcaption>${why(id)}: ${credit(o.p)}</figcaption>`:face(id)}</figure></div></section>${PEV[id]?`<section class="pale"><div class="wrap"><h2>Important events they were part of</h2><p class="evl">${PEV[id].map(e=>`<a href="${EV[e][1]}">${EV[e][0]}</a>`).join('')}</p></div></section>`:''}${fam.length?`<section><div class="wrap"><h2>Family</h2><div class="cards">${fam.map(card).join('')}</div></div></section>`:''}`}}</script>''')
TREE='''<div class="tfull"><div class="tbar"><button class="tback" id="back">← Back</button><span class="tabs"><button class="chip" data-tree="ahlulbayt">Family of the Prophet (s)</button><button class="chip" data-tree="prophets">The prophets</button></span><input type="search" id="find" placeholder="Find a name" aria-label="Find a name in the tree"><span class="tz"><button class="chip" id="out" aria-label="Smaller">−</button><button class="chip" id="in" aria-label="Bigger">+</button></span></div>
<div class="stage" tabindex="0" aria-label="Family tree. Scroll or drag to move around."><div class="tree"></div></div><p class="thint" id="hint" role="status">Drag to move around. Click a name to read their story.</p></div>'''
_p=open(R+'person.html').read(); open(R+'person.html','w').write(_p.replace('__G__',json.dumps({k:[v,dict(LIN)[v]] for k,v in GRP.items()})))
page('family-tree.html','Family tree | Followers of Ali','Clickable family tree of the prophets and the Ahl al-Bayt.',TREE,'<script src="js/tree.js"></script>')
t=open(R+'family-tree.html').read(); t=re.sub(r'<header class="top">.*?</header>','<h1 class="sr">Family tree</h1>',t,flags=re.S); t=re.sub(r'<footer>.*?</footer>|<nav class="(?:crumbs|nextprev).*?</nav>','',t,flags=re.S).replace('<div class="tbar">','<div class="tbar">'+BURG).replace('<body>','<body class="treepage">'); open(R+'family-tree.html','w').write(t)
page('fun-facts.html','Fun facts | Followers of Ali','Small, surprising facts about the prophets, the Imams and the people around them.','''<section class="dark"><div class="wrap"><h1>Fun facts</h1><p class="lead">Small things that will make you want to read the whole story.</p></div></section><section><div class="wrap"><div class="factgrid" id="ff"></div></div></section>''','''<script>$('#ff').innerHTML=FACTS.map(fact).join('')</script>''')
S=[('Al-Islam.org','https://al-islam.org','A large library of Shia books, including Hayat al-Qulub, Nahj al-Balagha, books about the women who narrated hadith, and lives of the Imams.'),('WikiShia','https://en.wikishia.net','A Shia encyclopedia with footnotes to the original books. Used for dates, families and burial places.'),('Thaqalayn','https://thaqalayn.net','Al-Kafi and other main Shia hadith books, in Arabic and English.'),('Al-Mizan','https://almizan.org','The tafsir of Allamah Tabatabai in English.'),('Sibtayn','https://www.sibtayn.com/en/','Articles on the prophets and the Imams.')]
page('sources.html','Sources | Followers of Ali','Where the stories, dates and photos come from.',f'''<section class="dark"><div class="wrap"><h1>Sources</h1><p class="lead">Where the facts, stories, dates and photos come from.</p></div></section>
<section><div class="wrap text" style="max-width:820px"><h2>Quran</h2><p>Arabic text from the Noble Quran Encyclopedia through the quran-json project (CC BY 4.0). The English is a plain rewording for study, not an official translation. Verse numbers open Quran.com.</p><h2 style="margin-top:48px">Shia libraries</h2>{''.join(f'<p><a href="{u}"><b>{t}</b></a><br>{d}</p>' for t,u,d in S)}<h2 style="margin-top:48px">Books used so far</h2><p>Hayat al-Qulub, vol. 1, Allamah Muhammad Baqir al-Majlisi.<br>An Enlightening Commentary into the Light of the Holy Quran, vol. 7.<br>Nahj al-Balagha: sermons 3 and 40, letters 6, 47 and 53.<br>Kitab al-Irshad, Shaykh al-Mufid.<br>Al-Kafi, Shaykh al-Kulayni, Book 4, chapter 15.<br>The Fourteen Infallibles, a short history on Al-Islam.org.</p><h2 style="margin-top:48px">Sunni sources</h2><p>Used where the Sunni view is described, or to show that both sides report something: Sahih al-Bukhari, Sahih Muslim, Jami al-Tirmidhi and Sunan Abi Dawud on <a href="https://sunnah.com">Sunnah.com</a>, and answers by Sunni scholars on IslamOnline, IslamWeb, IslamQA.org and SeekersGuidance.</p><h2 style="margin-top:48px">Rulings and life today</h2><p>Rules of worship come from the <a href="https://www.sistani.org/english/">official website of Ayatollah al-Sistani</a>, and answers by Shia scholars on Al-Islam.org. Other scholars differ on some points. The numbers of Shias come from the Pew Research Center and PBS. The scholars' views on tatbir come from Shafaq News.</p><h2 style="margin-top:48px">Photos</h2><ul class="credits" id="cr"></ul></div></section>''','''<script>$('#cr').innerHTML=Object.keys(PHOTOS).map(i=>`<li>${credit(i)}</li>`).join('')</script>''')
print('ok',len(TALES))
import hashlib,glob
def stamp(m):
    f=m[2].split('?')[0]; return f'{m[1]}="{f}?v={hashlib.md5(open(R+f,"rb").read()).hexdigest()[:8]}"'
for h in glob.glob(R+'*.html'):
    s=open(h).read(); open(h,'w').write(re.sub(r'(src|href)="((?:js|css)/[^"]+)"',stamp,s))
