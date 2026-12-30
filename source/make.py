import re
R='/home/claude/qasas/'
SITE='Followers of Ali'
NAV=[('start.html','Start here'),('beliefs.html','Beliefs'),('living.html','Living as a Shia'),('shia-sunni.html','Shia and Sunni'),('questions.html','Questions'),('stories.html','Stories')]
HUB=[('stories.html','Everyone'),('family-tree.html','Family tree'),('events.html','Important days'),('fun-facts.html','Fun facts')]
FOOT=NAV+HUB[1:]+[('sources.html','Sources')]
def home(f): return 'shia-sunni.html' if f.startswith('shia-sunni') else 'stories.html' if re.match('story-|event|person|family|fun',f) else f
def hub(f): return '<p class="evl">'+''.join(f'<a href="{u}"{" aria-current=page" if u==f else ""}>{t}</a>' for u,t in HUB)+'</p>'
def page(f,title,desc,body,js=''):
    m=''.join(f'<a href="{u}"{" aria-current=page" if u==home(f) else ""}>{t}</a>' for u,t in NAV)
    open(R+f,'w').write(f'''<!DOCTYPE html>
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
<header class="top"><div class="wrap"><a class="logo" href="index.html">{SITE}</a><button class="burger" aria-expanded="false">Menu</button><nav class="menu" aria-label="Main">{m}</nav></div></header>
{body}
<footer><div class="wrap"><div><a class="logo" href="index.html">{SITE}</a><p>Shia Islam, explained in plain English from the Quran and Shia sources.</p><p class="key">(s) peace and blessings be upon him and his family. (a) peace be upon them. (aj) may Allah hasten his return. AH counts years from the Prophet's move to Medina in 622 CE, and BH counts the years before it.</p></div><nav aria-label="Footer">{''.join(f'<a href="{u}">{t}</a>' for u,t in FOOT)}</nav></div></footer>
<script src="js/photos.js"></script>
<script src="js/people.js"></script>
<script src="js/more.js"></script>
<script src="js/site.js"></script>
{js}
</body>
</html>
''')
# ---------- stories
import sys; sys.path.insert(0,'/home/claude/tales')
from build import TALES,NAMES,IDS,EVENTS,PE,SPLIT,LEARN
SPY="""<script>{const l=[...document.querySelectorAll('.toc a')],o=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&l.forEach(a=>a.classList.toggle('on',a.hash==='#'+x.target.id))),{rootMargin:'-20% 0px -70%'});document.querySelectorAll('.text article').forEach(a=>o.observe(a))}</script>"""
PRO='adam idris nuh hud salih ibrahim lut yusuf ayyub shuayb musa harun ilyas dawud sulayman yunus zakariyya isa'.split()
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
    nav=''.join(f'<a href="{TALES[SEQ[m]]["file"]}"><span>{lab}</span>{NAMES[SEQ[m]]}</a>' if 0<=m<len(SEQ) else '<i></i>' for m,lab in ((n-1,'Previous story'),(n+1,'Next story')))
    page(t['file'],nm+' | Followers of Ali',f'The story of {nm} from the Quran and Shia sources.',f'''<section class="dark shead"><div class="wrap feature"><div><h1>{nm}</h1><p class="lead">{t["sub"]}</p></div>{side}</div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{t["toc"]}</nav><div class="text"><div class="glance" data-facts="{k}"></div><div class="cast"><h2>Who is in this story</h2><dl>{t["who"]}</dl></div>{t["arts"]}</div></div></section>
<section class="dark"><div class="wrap"><h2>Read about them</h2><div class="cards" data-cards="{t["cards"]}"></div></div></section>
{evs(k)}<nav class="nextprev wrap" aria-label="More stories">{nav}</nav>''',SPY)
open(R+'prophet-yusuf.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Prophet Yusuf</title><meta http-equiv="refresh" content="0;url=story-yusuf.html"><a href="story-yusuf.html">Prophet Yusuf</a></html>')
page('stories.html','Stories | Followers of Ali','The stories of the prophets, the Fourteen Infallibles, their families and companions.',"""<section class="dark" style="padding-block:44px 34px"><div class="wrap"><p class="kick">The stories</p><h1>Adam to Mahdi</h1><p class="lead">The life of every prophet and Imam on this website, and of the women and men who stood with them. Click a person to read their story.</p>__HUB1__<div class="tools"><input type="search" id="s" placeholder="Search any name or spelling" aria-label="Search any name or spelling"><span class="row" id="g"></span></div><p id="n" role="status" style="margin:18px 0 0;color:#cfc9bb"></p></div></section>
<main id="lib"></main>""","""<script>{let g='all';const ORDER=__SEQ__,rank=i=>{const n=ORDER.indexOf(i);return n<0?999:n},all=Object.keys(PEOPLE).sort((a,b)=>rank(a)-rank(b));
const H={prophet:'The prophets',infallible:'The Fourteen Infallibles',family:'Families of the prophets and Imams',karbala:'People of Karbala',companion:'Companions',quran:'Others in the Quran'};
const show=()=>{const v=$('#s').value.trim().toLowerCase(),k=all.filter(i=>{const o=PEOPLE[i];return(g==='all'||(g==='women'?o.g==='f':o.c===g||o.alt===g))&&(o.n+o.t+(ALSO[i]||'')+(o.r||'')+(o.bp||'')).toLowerCase().includes(v)});
$('#n').textContent=k.length+(k.length===1?' person':' people');const sec=(t,l,n)=>l.length?`<section class="${n%2?'pale':''}"><div class="wrap">${t?`<h2>${t}</h2>`:''}<div class="cards">${l.map(card).join('')}</div></div></section>`:'';
$('#lib').innerHTML=!k.length?'<section><div class="wrap"><p>No one matches that. Try another spelling.</p></div></section>':g==='all'&&!v?Object.keys(H).map((c,n)=>sec(H[c],k.filter(i=>PEOPLE[i].c===c),n)).join(''):sec('',k,0)};
$('#g').innerHTML=[['all','Everyone'],...Object.entries(GROUPS),['women','Women']].map(([i,t])=>`<button class="chip" data-g="${i}" aria-pressed="${i==='all'}">${t}</button>`).join('');
$('#g').onclick=e=>{const b=e.target.closest('.chip');if(!b)return;g=b.dataset.g;document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c===b));show()};$('#s').oninput=show;show()}</script>""".replace('__SEQ__',repr(PRO+IMA+OTH+COM+QUR)))
_t=open(R+'stories.html').read(); open(R+'stories.html','w').write(_t.replace('__HUB1__',hub('stories.html')))
def ev_sec(h,l,g,c): return f'<section class="{c}"><div class="wrap"><h2>{h}</h2><p class="lead">{l}</p><div class="cards">'+''.join(ecard(k) for k,e in EVENTS.items() if e['g']==g)+'</div></div></section>'
CAL=[l.strip().split(' | ') for l in open('/home/claude/tales/calendar.txt') if l.strip()]
cal='';
for x in CAL:
    if len(x)==1: cal+=('</dl></div>' if cal else '')+f'<div class="month"><h3>{x[0]}</h3><dl>'
    else:
        d,t,l,m=x; u='event-'+l[1:]+'.html' if l[0]=='~' else (TALES[l]['file'] if l in TALES else 'person.html?id='+l); assert l[1:] in EVENTS or l in IDS,l
        cal+=f'<div class="{dict(j="joy",s="sad",n="")[m]}"><dt>{d}</dt><dd><a href="{u}">{t}</a></dd></div>'
cal+='</dl></div>'
page('events.html','Important days | Followers of Ali','The Night Journey, Ghadir, Badr, Khaybar, the Eids, Ashura and other important days for Shias.','<section class="dark" style="padding-block:44px 34px"><div class="wrap">'+hub('events.html')+'<h1 style="margin-top:34px">Important days</h1><p class="lead">What happened, who was there, and why Shias still remember it.</p><p class="evl"><a href="#e1">Life of the Prophet</a><a href="#e2">Battles and treaties</a><a href="#e3">Days we remember</a><a href="#e4">The Shia calendar</a></p></div></section>'+ev_sec('Great moments in the life of the Prophet (s)','From the year he was born to the day he named Imam Ali (a).','life','').replace('<section','<section id="e1"',1)+ev_sec('Battles and treaties','The battles of the Prophet (s), then those of Imam Ali (a).','battle','pale').replace('<section','<section id="e2"',1)+ev_sec('Days Shias remember every year','The Eids, the nights of prayer and the days of mourning.','day','').replace('<section','<section id="e3"',1)+f'<section class="dark" id="e4"><div class="wrap"><h2>The Shia calendar</h2><p class="lead">The Islamic year follows the moon, so these dates move about 11 days earlier each year on a normal calendar. Gold is a day of joy. Grey is a day of sadness. Some dates have more than one report.</p><div class="cal">{cal}</div></div></section>')
EK=list(EVENTS)
for n,k in enumerate(EK):
    e=EVENTS[k]; side=f'<figure data-pic="{e["pic"]}"></figure>' if e['pic'] else f'<div class="bigname" lang="ar" dir="rtl">{EAR[k]}</div>'
    nav=''.join(f'<a href="{EVENTS[EK[m]]["file"]}"><span>{lab}</span>{EVENTS[EK[m]]["t"]}</a>' if 0<=m<len(EK) else '<i></i>' for m,lab in ((n-1,'Previous'),(n+1,'Next')))
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    page(e['file'],e['t']+' | Followers of Ali',e['sub'].replace('"',''),f"""<section class="dark shead"><div class="wrap feature"><div><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div>{side}</div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div><div class="cast"><h2>Who is in this story</h2><dl>{e["who"]}</dl></div>{e["arts"]}</div></div></section>
<section class="dark"><div class="wrap"><h2>Read about them</h2><div class="cards" data-cards="{" ".join(e["cards"])}"></div></div></section>
<nav class="nextprev wrap" aria-label="More events">{nav}</nav>""",SPY)
SK=list(SPLIT)
for n,k in enumerate(SK):
    e=SPLIT[k]; sub=''.join(f'<a href="{SPLIT[x]["file"]}"{" aria-current=page" if x==k else ""}>{SPLIT[x]["t"]}</a>' for x in SK)
    nav=''.join(f'<a href="{SPLIT[SK[m]]["file"]}"><span>{lab}</span>{SPLIT[SK[m]]["t"]}</a>' if 0<=m<len(SK) else '<i></i>' for m,lab in ((n-1,'Previous'),(n+1,'Next')))
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    who=f'<div class="cast"><h2>Who is in this story</h2><dl>{e["who"]}</dl></div>' if e['who'] else ''
    page(e['file'],e['t']+' | Shia and Sunni | Followers of Ali',e['sub'],f"""<section class="dark shead"><div class="wrap"><p class="kick">Shia and Sunni: what is the difference?</p><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p><p class="evl">{sub}</p></div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div>{who}{e["arts"]}</div></div></section>
<nav class="nextprev wrap" aria-label="More pages">{nav}</nav>""",SPY)
LK=['start','beliefs','living','shia-sunni','questions']
LT={k:(LEARN[k]['file'],LEARN[k]['t']) for k in LEARN}; LT['shia-sunni']=('shia-sunni.html','Shia and Sunni')
for k,e in LEARN.items():
    n=LK.index(k); seq=[LT[x] for x in LK]+[('stories.html','The stories: Adam to Mahdi')]
    nav=''.join(f'<a href="{seq[z][0]}"><span>{lab}</span>{seq[z][1]}</a>' if 0<=z<len(seq) else '<i></i>' for z,lab in ((n-1,'Previous'),(n+1,'Next')))
    info=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in e['info'])
    top=f'<div class="wrap feature"><div><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div><figure data-pic="{e["pic"]}"></figure></div>' if e['pic'] else f'<div class="wrap"><h1>{e["t"]}</h1><p class="lead">{e["sub"]}</p></div>'
    page(e['file'],e['t']+' | Followers of Ali',e['sub'].replace('"',''),f"""<section class="dark shead">{top}</section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{e["toc"]}</nav><div class="text"><div class="glance"><h2>At a glance</h2><dl class="facts">{info}</dl></div>{e["arts"]}</div></div></section>
<nav class="nextprev wrap" aria-label="More pages">{nav}</nav>""",SPY)
COVER=[('start.html','Start here','What a Shia is, who the twelve Imams are, and why there was a split. Five minutes.'),
('beliefs.html','What Shias believe','One God, His justice, the prophets, the Imams and the Day of Judgement. Also how the 12th Imam can be alive and hidden.'),
('living.html','Living as a Shia','Prayer, fasting, khums, hijab, Muharram, the shrines, and what happens at your first majlis.'),
('shia-sunni.html','Shia and Sunni','How one community became two, step by step, and what each side believes.'),
('questions.html',"Questions you'll get asked",'“Do you worship Ali?” “Do you pray to a rock?” Short answers you could say out loud.'),
('stories.html','The stories: Adam to Mahdi','The life and history of the prophets, the Imams, their families and companions, with a family tree.')]
page('index.html','Followers of Ali: Shia Islam, explained','What Shias believe, how they live, how they differ from Sunnis, and the life stories of the prophets and Imams.',"""<div class="hero" data-pic="samarra"><div class="wrap"><h1>Followers of Ali</h1><p>Shia Islam, explained. Who Shias are, what they believe and how they live, and the stories of the prophets and Imams they follow.</p><div class="row"><a class="btn" href="start.html">Start here</a><a class="btn line" href="stories.html">Read the stories</a></div></div></div>
<section><div class="wrap"><h2>What this website covers</h2><p class="lead">“Shia” comes from “Shiat Ali”, the followers of Ali. This website is for anyone who wants to understand them, whether you grew up Shia or have never met one. You do not need to know anything before you start.</p><div class="cover">"""+''.join(f'<a href="{u}"><h3>{t}</h3><p>{d}</p></a>' for u,t,d in COVER)+"""</div><p class="lead" style="margin-top:34px">It is told from the Twelver Shia view, with a source beside the facts so you can check them. Where Sunnis see something differently, their view is given fairly.</p></div></section>
<section class="dark"><div class="wrap"><h2>Adam to Mahdi</h2><p class="lead">The stories, from the first prophet to the 12th Imam.</p><div class="cards" data-cards="ibrahim musa isa muhammad ali fatima husayn mahdi"></div><p class="row" style="margin-top:34px"><a class="btn" href="stories.html">See all the stories</a><a class="btn line" href="family-tree.html">Open the family tree</a></p></div></section>
<section><div class="wrap"><h2>Important days</h2><p class="lead">The days Shias remember every year, and what happened on them.</p><div class="cards">"""+''.join(ecard(k) for k in ("ashura","ghadir","arbaeen","qadr"))+"""</div><p style="margin-top:34px"><a class="btn" href="events.html">See all important days</a></p></div></section>
<section class="pale"><div class="wrap"><h2>Did you know?</h2><div id="dyk"></div><p class="row" style="margin-top:26px"><button class="btn" id="nextfact">Show me another</button><a class="btn alt" href="fun-facts.html">All fun facts</a></p></div></section>""","""<script>{let n=Math.floor(Math.random()*FACTS.length);const go=()=>{$('#dyk').innerHTML=fact(FACTS[n]);n=(n+1)%FACTS.length};go();$('#nextfact').onclick=go}</script>""")
open(R+'people.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Stories</title><meta http-equiv="refresh" content="0;url=stories.html"><a href="stories.html">Stories</a></html>')
page('person.html','Profile | Followers of Ali','Life, family, dates and burial place.','<main id="p"></main>','''<script>{const id=new URLSearchParams(location.search).get('id'),o=PEOPLE[id];if(!o){$('#p').innerHTML='<section><div class="wrap"><h1>Person not found</h1><p><a href="stories.html">See everyone</a></p></div></section>'}else{document.title=o.n+' | Followers of Ali';
const fam=[...new Set([o.f,o.m,...(o.s||[]),...kids(id)].filter(Boolean))];
const src=[...(SRC[id]||[]),...(o.w||[])].filter((x,i,y)=>!/wikipedia/i.test(x[1])&&y.findIndex(z=>z[0]===x[0])===i);
$('#p').innerHTML=`<section class="dark"><div class="wrap"><h1>${o.n}</h1><p class="lead">${o.t}</p></div></section><section><div class="wrap prof"><div class="text"><div class="glance"><h2>At a glance</h2>${facts(id)}</div>${LIFE[id]||`<p>${o.x}</p>`}${STORY[id]?`<p><a class="btn" href="${STORY[id][0]}">${STORY[id][1]}</a></p>`:''}${inTree(id)?`<p><a href="family-tree.html#${id}">See ${o.n} on the family tree</a></p>`:''}<h3 style="margin:34px 0 8px">Sources</h3><ul>${src.map(([a,b])=>`<li>${b?`<a href="${b}">${a}</a>`:a}</li>`).join('')}</ul></div><figure>${o.p?pic(o.p)+`<figcaption>${why(id)}: ${credit(o.p)}</figcaption>`:face(id)}</figure></div></section>${PEV[id]?`<section class="pale"><div class="wrap"><h2>Important events they were part of</h2><p class="evl">${PEV[id].map(e=>`<a href="${EV[e][1]}">${EV[e][0]}</a>`).join('')}</p></div></section>`:''}${fam.length?`<section><div class="wrap"><h2>Family</h2><div class="cards">${fam.map(card).join('')}</div></div></section>`:''}`}}</script>''')
TREE='''<div class="tfull"><div class="tbar"><button class="tback" id="back">← Back</button><span class="tabs"><button class="chip" data-tree="ahlulbayt">Family of the Prophet (s)</button><button class="chip" data-tree="prophets">The prophets</button></span><input type="search" id="find" placeholder="Find a name" aria-label="Find a name in the tree"><span class="tz"><button class="chip" id="out" aria-label="Smaller">−</button><button class="chip" id="in" aria-label="Bigger">+</button></span></div>
<div class="stage" tabindex="0" aria-label="Family tree. Scroll or drag to move around."><div class="tree"></div></div><p class="thint" id="hint" role="status">Drag to move around. Click a name to read their story.</p></div>'''
page('family-tree.html','Family tree | Followers of Ali','Clickable family tree of the prophets and the Ahl al-Bayt.',TREE,'<script src="js/tree.js"></script>')
t=open(R+'family-tree.html').read(); t=re.sub(r'<header class="top">.*?</header>','<h1 class="sr">Family tree</h1>',t,flags=re.S); t=re.sub(r'<footer>.*?</footer>','',t,flags=re.S).replace('<body>','<body class="treepage">'); open(R+'family-tree.html','w').write(t)
page('fun-facts.html','Fun facts | Followers of Ali','Small, surprising facts about the prophets, the Imams and the people around them.','''<section class="dark"><div class="wrap">'''+hub('fun-facts.html')+'''<h1 style="margin-top:34px">Fun facts</h1><p class="lead">Small things that will make you want to read the whole story.</p></div></section><section><div class="wrap"><div class="factgrid" id="ff"></div></div></section>''','''<script>$('#ff').innerHTML=FACTS.map(fact).join('')</script>''')
S=[('Al-Islam.org','https://al-islam.org','A large library of Shia books, including Hayat al-Qulub, Nahj al-Balagha, books about the women who narrated hadith, and lives of the Imams.'),('WikiShia','https://en.wikishia.net','A Shia encyclopedia with footnotes to the original books. Used for dates, families and burial places.'),('Thaqalayn','https://thaqalayn.net','Al-Kafi and other main Shia hadith books, in Arabic and English.'),('Al-Mizan','https://almizan.org','The tafsir of Allamah Tabatabai in English.'),('Sibtayn','https://www.sibtayn.com/en/','Articles on the prophets and the Imams.')]
page('sources.html','Sources | Followers of Ali','Where the stories, dates and photos come from.',f'''<section class="dark"><div class="wrap"><h1>Sources</h1><p class="lead">Where the facts, stories, dates and photos come from.</p></div></section>
<section><div class="wrap text" style="max-width:820px"><h2>Quran</h2><p>Arabic text from the Noble Quran Encyclopedia through the quran-json project (CC BY 4.0). The English is a plain rewording for study, not an official translation. Verse numbers open Quran.com.</p><h2 style="margin-top:48px">Shia libraries</h2>{''.join(f'<p><a href="{u}"><b>{t}</b></a><br>{d}</p>' for t,u,d in S)}<h2 style="margin-top:48px">Books used so far</h2><p>Hayat al-Qulub, vol. 1, Allamah Muhammad Baqir al-Majlisi.<br>An Enlightening Commentary into the Light of the Holy Quran, vol. 7.<br>Nahj al-Balagha: sermons 3 and 40, letters 6, 47 and 53.<br>Kitab al-Irshad, Shaykh al-Mufid.<br>Al-Kafi, Shaykh al-Kulayni, Book 4, chapter 15.<br>The Fourteen Infallibles, a short history on Al-Islam.org.</p><h2 style="margin-top:48px">Sunni sources</h2><p>Used where the Sunni view is described, or to show that both sides report something: Sahih al-Bukhari, Sahih Muslim, Jami al-Tirmidhi and Sunan Abi Dawud on <a href="https://sunnah.com">Sunnah.com</a>, and answers by Sunni scholars on IslamOnline, IslamWeb, IslamQA.org and SeekersGuidance.</p><h2 style="margin-top:48px">Rulings and life today</h2><p>Rules of worship come from the <a href="https://www.sistani.org/english/">official website of Ayatollah al-Sistani</a>, and answers by Shia scholars on Al-Islam.org. Other scholars differ on some points. The numbers of Shias come from the Pew Research Center and PBS. The scholars' views on tatbir come from Shafaq News.</p><h2 style="margin-top:48px">Photos</h2><ul class="credits" id="cr"></ul></div></section>''','''<script>$('#cr').innerHTML=Object.keys(PHOTOS).map(i=>`<li>${credit(i)}</li>`).join('')</script>''')
print('ok',len(TALES))
import hashlib,glob
def stamp(m):
    f=m[2].split('?')[0]; return f'{m[1]}="{f}?v={hashlib.md5(open(R+f,"rb").read()).hexdigest()[:8]}"'
for h in glob.glob(R+'*.html'):
    s=open(h).read(); open(h,'w').write(re.sub(r'(src|href)="((?:js|css)/[^"]+)"',stamp,s))
