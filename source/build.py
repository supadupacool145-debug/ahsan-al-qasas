import re,json,sys
from urllib.parse import quote
D='/home/claude/tales/'; R='/home/claude/qasas/'
QJ=json.load(open('/home/claude/q/node_modules/quran-json/dist/quran.json'))
QV={(s['id'],v['id']):v['text'] for s in QJ for v in s['verses']} if isinstance(QJ,list) else {(int(k),v.get('verse',v.get('id'))):v['text'] for k,s in QJ.items() for v in s}
pj=open(R+'js/people.js').read()
IDS=set(re.findall(r'^(\w+):[PIF]\(',pj,re.M))
NAMES=dict(re.findall(r"^(\w+):[PIF]\('((?:[^'\\]|\\.)*)'",pj,re.M)); TIT=dict(re.findall(r"^(\w+):[PIF]\('(?:[^'\\]|\\.)*','((?:[^'\\]|\\.)*)'",pj,re.M))
NAMES={k:v.replace("\\'","'") for k,v in NAMES.items()}; TIT={k:v.replace("\\'","'") for k,v in TIT.items()}
HB='https://al-islam.org/hayat-al-qulub-vol-1-stories-prophets-muhammad-baqir-majlisi/'
HS=dict(adam='merits-adam-and-hawwa-eve-reasons',idris='account-idris',nuh='account-nuh',hud='circumstances-hud-and-his-people',salih='salih-his-she-camel-and-his-people',ibrahim='account-ibrahim-and-his-righteous-sons',lut='account-lut',yaqub='account-yaqub-and-yusuf',ayyub='account-ayyub',luqman='account-luqman-and-his-words-wisdom',dhulqarnayn='account-dhul-qarnayn',cave='account-people-cave-and-inscription',uzayr='account-irmiya-jeremiah-daniel-and',shuayb='prophet-shuayb',musa='account-musa-and-harun',ilyas='brief-sketch-ilyas-and-yusha',dhulkifl='account-dhulkifl',talut='account-ishmaeil-talut-and-jalut',dawud='account-dawud',sulayman='account-sulayman',zakariyya='account-zakariyya-and-yahya',maryam='account-maryam-mother-isa',isa='account-isa-ibn-maryam',yunus='account-yunus-ibn-matta-and-his')
FU='https://al-islam.org/print/book/export/html/14867'
USED={}
def wu(p): return 'https://en.wikishia.net/view/'+quote(p.replace(' ','_'),safe="%:/_().,-")
def a(u,t): USED[u]=t; return f'<a class="src" href="{u}">{t}</a>'
def cite(t):
    def f(m):
        k,v=m[1],m[2] or ''
        v=v.strip()
        if k=='Q':
            s,b=v.split(':'); n=int(b.split('-')[0]); assert (int(s),n) in QV,v
            return a(f'https://quran.com/{s}/{b}',f'Quran {v}')
        if k=='H': return a(HB+HS[v],'Hayat al-Qulub 1')
        if k=='C': return a('https://al-islam.org/enlightening-commentary-light-holy-quran-vol-7/section-2-yusuf-suffers-treatment-his-brothers','Enlightening Commentary 7')
        if k=='F': return a(FU,'Al-Islam.org: The Fourteen Infallibles')
        p,l=v.rsplit('|',1)
        if k=='W': return a(wu(p),l)
        if k=='A': return a('https://al-islam.org/'+p,l)
        if k=='X': return a(p,l)
    t=re.sub(r'\[(Q|H|C|F|W|A|X)(?: ((?:[^\[\]])*))?\]',f,t)
    assert not re.search(r'\[[A-Z] ',t),t
    return t
MIN={}
for l in open(D+'minor.txt'):
    if l.strip(): i,n,t=l.strip().split('|'); MIN[i]=(n,t)
MISS=set()
def ppl(t,me=''):
    def f(m):
        i,n=m[1],m[2]
        if i in IDS: return n if i==me else f'<a class="who" href="person.html?id={i}">{n}</a>'
        if i not in MIN: MISS.add(i)
        return n
    return re.sub(r'\{(\w+)\|([^}]+)\}',f,t)
PL=[l.rstrip('\n').split('|') for l in open(D+'places.txt') if l.strip()]; SEEN=set()
PR=re.compile(r"(?<![\w-])("+'|'.join(sorted((re.escape(x[0]) for x in PL),key=len,reverse=True))+r")(?![\w]|'s|-)"); PG={x[0]:x[1:] for x in PL}
SAME={'Ghadir Khumm':'Ghadir','al-Baqi cemetery':'al-Baqi','Mount Tur':'Mount Sinai'}
def where(t):
    # leaves names, sources and quotes alone; skips a place that the text explains itself
    if len(t)<130 and t[-1:]!='.' and 'today' in t:
        for n in PR.findall(t): SEEN.add(SAME.get(n,n))
        return t
    out='';pos=0
    parts=re.split(r'(\{[^}]*\}|\[[^\]]*\]|“[^”]*”)',t)
    full=t
    for part in parts:
        if part[:1] in '{[“' and part: out+=part; pos+=len(part); continue
        def f(m):
            n=m[1]; k=SAME.get(n,n)
            if k in SEEN: return n
            e=pos+m.end(); after=re.sub(r'\{\w+\||\}|\[[^\]]*\]','',full[e:e+90])[:55]; before=full[max(0,pos+m.start()-22):pos+m.start()]
            if before.endswith('(') or re.search(r'(Battle|Treaty|Conquest|Eid|Sermon) (of |al-)?(the )?$',before) : return n
            two=re.match(r' and (Mecca|Medina)\b',after)
            if n in('Mecca','Medina') and two:
                SEEN.update(('Mecca','Medina')); return n
            if before.endswith('~'): SEEN.add(k); return n
            SEEN.add(k)
            if re.search(r"today|Saudi|Iraq|Iran\b|Syria\b|Egypt|Turkey|Palestine|^,? in Medina|^ cemetery, in|^, (a|an|the) (city|town|village|place|pond|plain|nearby)\b.*(near|between|km)",re.split(r'[.!?] ',after)[0]): return n
            g=PG[n]; txt=g[1] if len(g)>1 and ({'Mecca':'Medina','Medina':'Mecca'}[n] in SEEN) else g[0]
            return f'{n} ({txt})'
        new=PR.sub(f,part); new=re.sub(r'(Mecca and Medina|Medina and Mecca)(?! \()',lambda m:m[1],new); out+=new; pos+=len(part)
    return out.replace('~','')
def block(l,me):
    if l.startswith('>> '):
        p=[x.strip() for x in l[3:].split(' | ')]
        if p[0]=='-': return f'<blockquote class="q"><p>{p[1]}</p><p class="by">{ppl(cite(p[2]),me)}</p></blockquote>'
        s,v=map(int,p[0].split(':')); en=p[1] if p[1][0] in '“…' else p[1]
        ar=f'<p class="ar" lang="ar" dir="rtl">{QV[s,v]}</p>' if len(p)==2 else ''
        return f'<blockquote class="q">{ar}<p>{en}</p><p class="by">{a(f"https://quran.com/{s}/{v}",f"Quran {s}:{v}")}</p></blockquote>'
    return '<p>'+ppl(cite(where(l)),me)+'</p>'
TALES={}
for f in ('prophets.txt','imams.txt','more.txt'):
    for part in open(D+f).read().split('@@ ')[1:]:
        h,b=part.split('\n',1); i,sub,pic,cards,who=[x.strip() for x in h.split(' | ')]
        USED.clear(); SEEN.clear(); arts=toc=''
        for n,c in enumerate(re.split(r'^## ',b,flags=re.M)[1:],1):
            t,ls=c.split('\n',1)
            arts+=f'<article id="c{n}"><h2>{t}</h2>\n'+'\n'.join(block(l,i) for l in ls.split('\n') if l.strip())+'</article>\n'; toc+=f'<a href="#c{n}">{t}</a>'
        w=''
        for x in who.split():
            if x in IDS: w+=f'<div><dt><a href="person.html?id={x}">{NAMES[x]}</a></dt><dd>{TIT[x]}</dd></div>'
            else: w+=f'<div><dt>{MIN[x][0]}</dt><dd>{MIN[x][1]}</dd></div>'
        for x in cards.split(): assert x in IDS,x
        TALES[i]=dict(sub=sub,pic=pic if pic!='-' else None,cards=cards,who=w,arts=arts,toc=toc,file=f'story-{i}.html',src=[[t,u] for u,t in USED.items() if u.startswith('http')and 'quran.com' not in u])
EVENTS={}; PE={}
for part in open(D+'events.txt').read().split('@@ ')[1:]:
    h,b=part.split('\n',1); i,t,g,sub,pic,who=[x.strip() for x in h.split(' | ')]
    USED.clear(); SEEN.clear(); arts=toc=''; info=[l[2:].split(' | ',1) for l in b.split('\n') if l.startswith('! ')]; info=[[k,where(v) if k=='Where' else v] for k,v in info]; SEEN.clear()
    for n,c in enumerate(re.split(r'^## ',b,flags=re.M)[1:],1):
        ct,ls=c.split('\n',1); arts+=f'<article id="c{n}"><h2>{ct}</h2>\n'+'\n'.join(block(l,'') for l in ls.split('\n') if l.strip())+'</article>\n'; toc+=f'<a href="#c{n}">{ct}</a>'
    w=''
    for x in who.split():
        if x in IDS: w+=f'<div><dt><a href="person.html?id={x}">{NAMES[x]}</a></dt><dd>{TIT[x]}</dd></div>'; PE.setdefault(x,[]).append(i)
        else: w+=f'<div><dt>{MIN[x][0]}</dt><dd>{MIN[x][1]}</dd></div>'
    EVENTS[i]=dict(t=t,g=g,sub=sub,pic=pic if pic!='-' else None,who=w,cards=[x for x in who.split() if x in IDS][:8],arts=arts,toc=toc,info=info,file=f'event-{i}.html')
ALSO={}
for l in open(D+'alias.txt'):
    if l.strip(): i,v=l.strip().split(': ',1); assert i in IDS,i; ALSO[i]=v
LIFE={};LINK={};SRC={}
for b in re.split(r'^(?=\w+(?: > \w+)?$)',open(D+'lives.txt').read(),flags=re.M):
    if not b.strip(): continue
    h,t=b.split('\n',1); i,_,up=h.partition(' > '); assert i in IDS,i; assert not up or up in TALES,up
    USED.clear(); SEEN.clear(); LIFE[i]=''.join(block(l,i) for l in t.split('\n') if l.strip())
    SRC[i]=[[t,u] for u,t in USED.items()]
    if up: LINK[i]=['story-'+up+'.html','In the story of '+NAMES[up]]
for i,t in TALES.items():
    LINK[i]=[t['file'],'Read the full story']; SRC[i]=t['src']
FACTS=[]
for l in open(D+'funfacts.txt'):
    if l.strip():
        i,h,t=l.rstrip('\n').split('|',2)if '[' not in l else (lambda x:(x[0],x[1],x[2]))(l.rstrip('\n').split('|',2)); assert i in IDS,i; FACTS.append([i,h,cite(t)])
print('missing',MISS,'| no alias',IDS-set(ALSO),'| no story',IDS-set(LIFE)-set(TALES))
open(R+'js/more.js','w').write('// Made by the story builder: other names, short lives, links to stories, sources.\nconst ALSO='+json.dumps(ALSO,ensure_ascii=False)+';\nconst LIFE='+json.dumps(LIFE,ensure_ascii=False)+';\nconst STORY='+json.dumps(LINK,ensure_ascii=False)+';\nconst FACTS='+json.dumps(FACTS,ensure_ascii=False)+';\nconst EV='+json.dumps({k:[v['t'],v['file']] for k,v in EVENTS.items()},ensure_ascii=False)+';\nconst PEV='+json.dumps(PE)+';\nconst SRC='+json.dumps(SRC,ensure_ascii=False)+';\n')
# ---------- Shia and Sunni pages (split.txt)
SPLIT={}
def ex(t):
    for c,b,n in (('B','bukhari','Sahih al-Bukhari'),('M','muslim','Sahih Muslim'),('T','tirmidhi','Jami al-Tirmidhi'),('D','abudawud','Sunan Abi Dawud')):
        t=re.sub(r'\['+c+r' (\w+)\]',lambda m:f'[X https://sunnah.com/{b}:{m[1]}|{n} {m[1]}]',t)
    return t
def inl(t): return ppl(cite(where(ex(t))))
for part in open(D+'split.txt').read().split('@@ ')[1:]:
    h,b=part.split('\n',1); i,t,sub,who=[x.strip() for x in h.split(' | ')]
    SEEN.clear(); info=[[x.strip() for x in l[2:].split(' | ',1)] for l in b.split('\n') if l.startswith('! ')]
    rows=[[x.strip() for x in l[2:].split(' | ',2)] for l in b.split('\n') if l.startswith('| ')]
    arts=toc=''
    if rows:
        arts='<article id="c0"><h2>Side by side</h2><div class="cmp" role="table" aria-label="Shia and Sunni beliefs"><div class="cr ch" role="row"><b role="columnheader">Topic</b><b role="columnheader">Shia</b><b role="columnheader">Sunni</b></div>'
        for r in rows: assert len(r)==3,r; SEEN.update(PG); arts+=f'<div class="cr" role="row"><b role="rowheader">{r[0]}</b><div role="cell" data-s="Shia">{inl(r[1])}</div><div role="cell" data-s="Sunni">{inl(r[2])}</div></div>'
        arts+='</div></article>\n'; toc='<a href="#c0">Side by side</a>'
    for n,c in enumerate(re.split(r'^## ',b,flags=re.M)[1:],1):
        ct,ls=c.split('\n',1); o='';sides='';links='';lis=''
        for l in ls.split('\n'):
            if not l.strip(): continue
            k,v=l[:2],l[2:]
            if k=='* ':
                w,p=v.split(' | '); o+=f'<p class="wh"><b>When</b> {w}<br><b>Where</b> {p}</p><h3>What happened</h3>'
                for z in PR.findall(p): SEEN.add(SAME.get(z,z))
            elif k=='? ': o+=f'<h3>Why it matters</h3><p>{inl(v)}</p>'
            elif k=='+ ': sides+=f'<div><h3>What Shias say</h3><p>{inl(v)}</p></div>'
            elif k=='- ': sides+=f'<div><h3>What Sunnis say</h3><p>{inl(v)}</p></div>'
            elif k=='> ': u,x=v.split(' | '); links+=f'<a href="{u}">{x}</a>'
            elif k=='. ': o+=f'<p class="short">{inl(v)}</p>'
            elif k=='= ': lis+=f'<li>{v}</li>'
            else: o+=f'<p>{inl(l)}</p>'
        o+=(f'<div class="sides">{sides}</div>' if sides else '')+(f'<ul>{lis}</ul>' if lis else '')+(f'<p class="evl"><span>Read more:</span>{links}</p>' if links else '')
        arts+=f'<article id="c{n}"><h2>{ct}</h2>\n{o}</article>\n'; toc+=f'<a href="#c{n}">{ct}</a>'
    w=''
    for x in ([] if who=='-' else who.split()):
        w+=f'<div><dt><a href="person.html?id={x}">{NAMES[x]}</a></dt><dd>{TIT[x]}</dd></div>' if x in IDS else f'<div><dt>{MIN[x][0]}</dt><dd>{MIN[x][1]}</dd></div>'
    SPLIT[i]=dict(t=t,sub=sub,info=info,arts=arts,toc=toc,who=w,file=i+'.html')
# ---------- Start here, beliefs, living, questions (learn.txt)
LEARN={}
for part in open(D+'learn.txt').read().split('@@ ')[1:]:
    h,b=part.split('\n',1); i,t,sub,pic=[x.strip() for x in h.split(' | ')]
    SEEN.clear(); info=[[x.strip() for x in l[2:].split(' | ',1)] for l in b.split('\n') if l.startswith('! ')]; arts=toc=''
    for n,c in enumerate(re.split(r'^## ',b,flags=re.M)[1:],1):
        ct,ls=c.split('\n',1); o=links=rows=''
        for l in [x for x in ls.split('\n') if x.strip()]+['']:
            k,v=l[:2],l[2:]
            if k!='/ ' and rows: o+=f'<dl class="facts defs">{rows}</dl>'; rows=''
            if not l: break
            if k=='/ ':
                x,y=v.split(' | ',1); z=y if re.match(r'^[^,]+, |^Near Dam',x) else inl(y); rows+=f'<div><dt>{x}</dt><dd>{z}</dd></div>'
                if z is y: SEEN.update(p for p in PG if p in x)
            elif k=='>>': o+=block(l,'')
            elif k=='> ': u,x=v.split(' | '); links+=f'<a href="{u}">{x}</a>'
            elif k=='. ': o+=f'<p class="short">{inl(v)}</p>'
            elif k=='b ': x,y=v.split(': ',1); o+=f'<p class="life"><b>{x}</b>{inl(y[0].upper()+y[1:])}</p>'
            elif k=='^ ': o+='<dl class="facts defs">'+''.join(f'<div><dt><a href="story-{x}.html">{NAMES[x]}</a></dt><dd>{TIT[x]}</dd></div>' for x in v.split())+'</dl>'
            else: o+=f'<p>{inl(l)}</p>'
        o+=f'<p class="evl"><span>Read more:</span>{links}</p>' if links else ''
        arts+=f'<article id="c{n}"><h2>{ct}</h2>\n{o}</article>\n'; toc+=f'<a href="#c{n}">{ct}</a>'
    LEARN[i]=dict(t=t,sub=sub,pic=pic if pic!='-' else None,info=info,arts=arts,toc=toc,file=i+'.html')
assert not MISS,MISS
