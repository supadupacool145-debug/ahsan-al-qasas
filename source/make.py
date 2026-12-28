import re
R='/home/claude/qasas/'
NAV=[('index.html','Home'),('stories.html','Stories'),('people.html','People'),('family-tree.html','Family tree'),('sources.html','Sources')]
def page(f,title,desc,body,js=''):
    m=''.join(f'<a href="{u}"{" aria-current=page" if u==f else ""}>{t}</a>' for u,t in NAV)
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
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<header class="top"><div class="wrap"><a class="logo" href="index.html">Ahsan al-Qasas</a><button class="burger" aria-expanded="false">Menu</button><nav class="menu" aria-label="Main">{m}</nav></div></header>
{body}
<footer><div class="wrap"><div><a class="logo" href="index.html">Ahsan al-Qasas</a><p>The lives of the prophets, the Imams and their families, from Shia sources.</p><p class="key">(s) peace and blessings be upon him and his family. (a) peace be upon them. (aj) may Allah hasten his return. AH counts years from the Prophet's move to Medina in 622 CE, and BH counts the years before it.</p></div><nav aria-label="Footer">{''.join(f'<a href="{u}">{t}</a>' for u,t in NAV[1:])}</nav></div></footer>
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
from build import TALES,NAMES,IDS
SPY="""<script>{const l=[...document.querySelectorAll('.toc a')],o=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&l.forEach(a=>a.classList.toggle('on',a.hash==='#'+x.target.id))),{rootMargin:'-20% 0px -70%'});document.querySelectorAll('.text article').forEach(a=>o.observe(a))}</script>"""
PRO='adam nuh hud salih ibrahim lut yusuf ayyub shuayb musa dawud sulayman yunus zakariyya isa'.split()
IMA='muhammad fatima ali hasan husayn sajjad baqir sadiq kazim rida jawad hadi askari mahdi'.split()
OTH='maryam khadija zaynab abbas masuma'.split()
assert set(PRO+IMA+OTH)==set(TALES)
SEQ=PRO[:-1]+['maryam','isa','muhammad','khadija','fatima','ali','hasan','husayn','abbas','zaynab','sajjad','baqir','sadiq','kazim','rida','masuma','jawad','hadi','askari','mahdi']
for n,k in enumerate(SEQ):
    t=TALES[k]; nm=NAMES[k]
    side=f'<figure data-pic="{t["pic"]}"></figure>' if t['pic'] else f'<div class="bigname" lang="ar" dir="rtl" data-ar="{k}"></div>'
    nav=''.join(f'<a href="{TALES[SEQ[m]]["file"]}"><span>{lab}</span>{NAMES[SEQ[m]]}</a>' if 0<=m<len(SEQ) else '<i></i>' for m,lab in ((n-1,'Previous story'),(n+1,'Next story')))
    page(t['file'],nm+' | Ahsan al-Qasas',f'The story of {nm} from the Quran and Shia sources.',f'''<section class="dark shead"><div class="wrap feature"><div><h1>{nm}</h1><p class="lead">{t["sub"]}</p><p class="also" data-also="{k}"></p></div>{side}</div></section>
<section><div class="wrap story"><nav class="toc" aria-label="Chapters">{t["toc"]}</nav><div class="text"><div class="cast"><h2>Who is in this story</h2><dl>{t["who"]}</dl></div>{t["arts"]}</div></div></section>
<section class="dark"><div class="wrap"><h2>Read about them</h2><div class="cards" data-cards="{t["cards"]}"></div></div></section>
<nav class="nextprev wrap" aria-label="More stories">{nav}</nav>''',SPY)
open(R+'prophet-yusuf.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Prophet Yusuf</title><meta http-equiv="refresh" content="0;url=story-yusuf.html"><a href="story-yusuf.html">Prophet Yusuf</a></html>')
def sg(h,l,ks,c): return f'<section class="{c}"><div class="wrap"><h2>{h}</h2><p class="lead">{l}</p><div class="cards" data-stories="{" ".join(ks)}"></div></div></section>'
page('stories.html','Stories | Ahsan al-Qasas','Full stories of the prophets, the Fourteen Infallibles and the people beside them.','<section class="dark"><div class="wrap"><h1>Stories</h1><p class="lead">Start anywhere. Every story explains who everyone is.</p></div></section>'+sg('The prophets','From the first human to the one before Prophet Muhammad (s).',PRO,'')+sg('The Fourteen Infallibles','Prophet Muhammad (s), his daughter Fatima (a) and the twelve Imams.',IMA,'pale')+sg('Beside them','People whose lives changed the story.',OTH,'')+'<section class="dark"><div class="wrap"><h2>Everyone else</h2><p class="lead">Companions, families and the martyrs of Karbala each have a shorter story on their own page.</p><p><a class="btn" href="people.html">See all people</a></p></div></section>')
page('index.html','Ahsan al-Qasas','Stories of the prophets, the Imams and their families from Shia sources, with a clickable family tree.','''<div class="hero" data-pic="samarra"><div class="wrap"><h1>The best of stories</h1><p>The prophets, the Imams, and the women and men who stood with them. Told in plain English from the Quran and Shia sources.</p><div class="row"><a class="btn" href="stories.html">Read the stories</a><a class="btn line" href="family-tree.html">Open the family tree</a></div></div></div>
<section><div class="wrap feature"><figure data-pic="giza"></figure><div><h2>Prophet Yusuf (a)</h2><p class="lead">Thrown into a well by his brothers and sold in Egypt, he went to prison rather than commit a sin. Then he saved a nation from famine and forgave everyone.</p><p><a class="btn" href="story-yusuf.html">Read the full story</a></p></div></div></section>
<section class="dark"><div class="wrap"><h2>The Ahl al-Bayt</h2><p class="lead">Who they were, when they lived and where they rest.</p><div class="cards" data-stories="muhammad fatima ali hasan husayn mahdi"></div></div></section>
<section class="pale"><div class="wrap"><h2>Women of faith</h2><p class="lead">Queens, mothers, scholars and the voice that carried Karbala.</p><div class="cards" data-cards="khadija zaynab maryam asiya ummbanin masuma"></div></div></section>
<section><div class="wrap"><h2>The prophets</h2><div class="cards" data-stories="adam nuh ibrahim musa sulayman isa"></div><p style="margin-top:34px"><a class="btn" href="stories.html">See all stories</a></p></div></section>
<section class="dark"><div class="wrap feature"><div><h2>One family, from Adam to al-Mahdi</h2><p class="lead">Tap any name to see their dates, birthplace and burial place, and to follow the line to their parents and children.</p><p><a class="btn" href="family-tree.html">Open the family tree</a></p></div><figure data-pic="najaf"></figure></div></section>''')
page('people.html','People | Ahsan al-Qasas','Search the prophets, the Fourteen Infallibles, their families, the martyrs of Karbala and the companions.','''<section class="dark"><div class="wrap"><h1>People</h1><p class="lead">Prophets, Imams, their families, the martyrs of Karbala and the companions.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="tools"><input type="search" id="s" placeholder="Search any name or spelling" aria-label="Search any name or spelling"><span class="row" id="g"></span></div><p id="n" role="status" style="margin:20px 0 0;color:var(--soft)"></p><div class="cards" id="list" style="margin-top:16px"></div></div></section>''','''<script>{let g='all';const show=()=>{const v=$('#s').value.trim().toLowerCase(),k=Object.keys(PEOPLE).filter(i=>{const o=PEOPLE[i];return(g==='all'||(g==='women'?o.g==='f':o.c===g||o.alt===g))&&(o.n+o.t+(ALSO[i]||'')+(o.r||'')+(o.bp||'')).toLowerCase().includes(v)});$('#n').textContent=k.length+(k.length===1?' person':' people');$('#list').innerHTML=k.map(card).join('')};
$('#g').innerHTML=[['all','Everyone'],...Object.entries(GROUPS),['women','Women']].map(([i,t])=>`<button class="chip" data-g="${i}" aria-pressed="${i==='all'}">${t}</button>`).join('');
$('#g').onclick=e=>{const b=e.target.closest('.chip');if(!b)return;g=b.dataset.g;document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c===b));show()};$('#s').oninput=show;show()}</script>''')
page('person.html','Profile | Ahsan al-Qasas','Life, family, dates and burial place.','<main id="p"></main>','''<script>{const id=new URLSearchParams(location.search).get('id'),o=PEOPLE[id];if(!o){$('#p').innerHTML='<section><div class="wrap"><h1>Person not found</h1><p><a href="people.html">See everyone</a></p></div></section>'}else{document.title=o.n+' | Ahsan al-Qasas';
const fam=[...new Set([o.f,o.m,...(o.s||[]),...kids(id)].filter(Boolean))];
const src=[...(SRC[id]||[]),...(o.w||[])].filter((x,i,y)=>!/wikipedia/i.test(x[1])&&y.findIndex(z=>z[0]===x[0])===i);
$('#p').innerHTML=`<section class="dark"><div class="wrap"><h1>${o.n}</h1><p class="lead">${o.t}</p></div></section><section><div class="wrap prof"><div class="text">${LIFE[id]||`<p>${o.x}</p>`}${STORY[id]?`<p><a class="btn" href="${STORY[id][0]}">${STORY[id][1]}</a></p>`:''}${facts(id)}<h3 style="margin:34px 0 8px">Sources</h3><ul>${src.map(([a,b])=>`<li>${b?`<a href="${b}">${a}</a>`:a}</li>`).join('')}</ul></div><figure>${o.p?pic(o.p)+`<figcaption>${why(id)}: ${credit(o.p)}</figcaption>`:face(id)}</figure></div></section>${fam.length?`<section class="pale"><div class="wrap"><h2>Family</h2><div class="cards">${fam.map(card).join('')}</div></div></section>`:''}`}}</script>''')
page('family-tree.html','Family tree | Ahsan al-Qasas','Clickable family tree of the prophets and the Ahl al-Bayt with dates and burial places.','''<section class="dark" style="padding-block:40px 28px"><div class="wrap"><h1>Family tree</h1><p class="lead">Tap a name for dates, birthplace and burial place. Drag to move around. Gold marks a prophet or one of the Fourteen Infallibles.</p></div></section>
<div class="treebar"><button class="chip" data-tree="ahlulbayt">Ahl al-Bayt</button><button class="chip" data-tree="prophets">Prophets</button><input type="search" id="find" placeholder="Find a name" aria-label="Find a name in the tree"><button class="chip" id="out" aria-label="Zoom out">−</button><button class="chip" id="in" aria-label="Zoom in">+</button><button class="chip" id="fit">Fit width</button></div>
<div class="stage" tabindex="0" aria-label="Family tree, scrollable"><div class="tree"></div></div>
<section class="dark" id="unplaced" hidden style="padding-top:36px"><div class="wrap"><h2>More prophets</h2><p class="lead">Their exact place in the family line is not settled in the sources used here.</p><div class="un"></div></div></section>
<dialog aria-label="Profile"><button class="x" aria-label="Close">×</button><div class="ph"></div><div class="in"></div></dialog>''','<script src="js/tree.js"></script>')
S=[('Al-Islam.org','https://al-islam.org','A large library of Shia books, including Hayat al-Qulub, Nahj al-Balagha and lives of the Imams.'),('WikiShia','https://en.wikishia.net','A Shia encyclopedia with footnotes to the original books. Used for dates, families and burial places.'),('Thaqalayn','https://thaqalayn.net','Al-Kafi and other main Shia hadith books, in Arabic and English.'),('Al-Mizan','https://almizan.org','The tafsir of Allamah Tabatabai in English.'),('Sibtayn','https://www.sibtayn.com/en/','Articles on the prophets and the Imams.')]
page('sources.html','Sources | Ahsan al-Qasas','Where the stories, dates and photos come from.',f'''<section class="dark"><div class="wrap"><h1>Sources</h1><p class="lead">Where the stories, dates and photos come from.</p></div></section>
<section><div class="wrap text" style="max-width:820px"><h2>Quran</h2><p>Arabic text from the Noble Quran Encyclopedia through the quran-json project (CC BY 4.0). The English is a plain rewording for study, not an official translation. Verse numbers open Quran.com.</p><h2 style="margin-top:48px">Shia libraries</h2>{''.join(f'<p><a href="{u}"><b>{t}</b></a><br>{d}</p>' for t,u,d in S)}<h2 style="margin-top:48px">Books used so far</h2><p>Hayat al-Qulub, vol. 1, Allamah Muhammad Baqir al-Majlisi.<br>An Enlightening Commentary into the Light of the Holy Quran, vol. 7.<br>Nahj al-Balagha, letters 47 and 53.<br>The Fourteen Infallibles, a short history on Al-Islam.org.<br>Hussaini School student books, Grades 2 to 11.</p><h2 style="margin-top:48px">Photos</h2><ul class="credits" id="cr"></ul></div></section>''','''<script>$('#cr').innerHTML=Object.keys(PHOTOS).map(i=>`<li>${credit(i)}</li>`).join('')</script>''')
print('ok',len(TALES))
import hashlib,glob
def stamp(m):
    f=m[2].split('?')[0]; return f'{m[1]}="{f}?v={hashlib.md5(open(R+f,"rb").read()).hexdigest()[:8]}"'
for h in glob.glob(R+'*.html'):
    s=open(h).read(); open(h,'w').write(re.sub(r'(src|href)="((?:js|css)/[^"]+)"',stamp,s))
