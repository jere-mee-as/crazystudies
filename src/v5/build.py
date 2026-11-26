import json,re,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shell5 import page4
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'crazystudies.json'))); DEAD=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'crazystudies-dead.json')))
V=[g['n'] for g in DEAD]; ver={t['t']:i for i,g in enumerate(DEAD) for t in g['t']}
VC=['#d10600','#a25f00','#555555','#0a7a3a']
fields={'n':'By field','items':[{'id':f'f{i}','n':f['n'],'i':f.get('i','')} for i,f in enumerate(P)]}
verds={'n':'By how it ended','nohome':1,'items':[{'id':f'v{i}','n':v,'i':'●','c':VC[i]} for i,v in enumerate(V)]}
units=[];KINDS=[]
for fi,f in enumerate(P):
    kind={}
    for u in f['u']:
        for i in u['t']: kind.setdefault(i,u['n'])
    for ti,t in enumerate(f['t']):
        st=[]
        for k in t['k']:
            y=re.search(r'(1[6-9]\d\d|20\d\d)',k.get('q','')); st.append({'y':int(y.group(1)) if y else 0,'q':k.get('q',''),'f':k['f'],'m':k.get('m','')})
        st.sort(key=lambda s:s['y'])
        v=ver.get(t['t'],-1)
        kn=kind.get(ti,'')
        if kn not in KINDS: KINDS.append(kn)
        units.append({'it':f'f{fi}','its':[f'f{fi}',f'v{v}',f'k{KINDS.index(kn)}'],'g':kind.get(ti,''),'fn':f['n'],'fi':fi,'t':t['t'],'v':v,'s':st,'c':t['k'][0].get('c',t['t'])})
korder={}
for u in units: korder.setdefault((u['it'],u['g']),len(korder))
units.sort(key=lambda u:(u['fi'],korder[(u['it'],u['g'])]))
kinds={'n':'By kind of crazy','nohome':1,'items':[{'id':f'k{i}','n':k,'i':''} for i,k in enumerate(KINDS)]}
site={'tree':[fields,verds,kinds],'units':units,'noun':['claim','claims'],'V':V,'VC':VC,'by':'field','NOGRID':1,
 'INTRO':'Real studies with outrageous findings. Most did not survive. A few, unsettlingly, did.'}
theme=r'''
:root{--bg:#fbf9f1;--fg:#111;--fg2:#222;--dim:#5e5e5e;--line:#d9d6cc;--line2:#e9e6dc;--acc:#d10600;--hov:#f3f0e4;--sel:#fff6b8;--hl:#ffe500;--panel:#fffef8;
--bar:#d10600;--barfg:#fff;--bardim:#ffd7d4;--barline:#ff8a80;--field:#b00500;--sayacc:#ffe500;
--display:Anton,Impact,sans-serif;--text:"PT Serif",Georgia,serif;--label:Oswald,"Arial Narrow",sans-serif}
header{border-bottom:4px solid #ffe500}#say{font-size:28px;letter-spacing:.005em}
.gh,.sub,.crumb .c,.d .lab,.hw h3,.hg .hgr h4{text-transform:uppercase;letter-spacing:.05em;font-weight:500}
.sub{color:var(--acc)}
.row .p1{font-weight:700;font-size:16px;line-height:1.3}
.vt{background:var(--c);color:#fff;border-color:transparent}
.d h3{font:700 21px/1.25 var(--text)}
.tl{list-style:none;margin:0 0 0 22px;padding:0;border-left:2px solid var(--line)}
.tl li{position:relative;padding:0 0 14px 16px}
.tl li::before{content:"";position:absolute;left:-7px;top:5px;width:10px;height:10px;border-radius:50%;background:var(--panel);border:2px solid var(--fg)}
.tl li:last-child::before{background:var(--c);border-color:var(--c)}
.tl .yr{position:absolute;left:-60px;top:2px;width:44px;text-align:right}
.tl .c{font-size:12.5px;color:var(--dim)}
.tl .fd{font-size:14.5px;margin:2px 0}
.tl .vd{font-size:14px;font-style:italic}.tl .vd b{font:500 11.5px var(--label);letter-spacing:.06em;text-transform:uppercase;font-style:normal;color:var(--acc);margin-right:6px}
.tlw{padding-left:38px}
.mx{width:100%;border-collapse:collapse;font-size:14px}
.mx th{font:500 11.5px var(--label);text-transform:uppercase;letter-spacing:.05em;text-align:left;color:var(--dim);padding:6px 8px;border-bottom:2px solid var(--fg)}
.mx td{padding:6px 8px;border-bottom:1px solid var(--line2)}
.mx td.n{width:22%}.mx .bar{display:flex;height:12px;width:100%}.mx .bar i{display:block;height:100%}
.mx button:hover{color:var(--acc);text-decoration:underline}
.mx .num{font:12px var(--mono);color:var(--dim);text-align:right;width:40px}
.lg{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;margin:8px 0 0}.lg i{display:inline-block;width:10px;height:10px;margin-right:5px;vertical-align:-1px}
'''
js=r'''
const V=SITE.V,VC=SITE.VC;
SITE.BLOB=u=>[u.t,u.g,u.fn,...u.s.map(s=>s.q+' '+s.f+' '+s.m)].join(' ');
SITE.GROUP=(u,it)=>it&&(it.id[0]==='v'||it.id[0]==='k')?u.fn:u.g;
const span=u=>{const ys=u.s.map(s=>s.y).filter(Boolean);return ys.length?(ys[0]===ys[ys.length-1]?ys[0]:ys[0]+'–'+ys[ys.length-1]):''};
const vt=v=>v>=0?`<span class="t vt" style="--c:${VC[v]}">${esc(V[v])}</span>`:'';
SITE.SAY=(it,u,q)=>{const L=window.LEAD;return q?`${L} “${esc(q)}”?`:!it?L+'…':u?`${L} <b>${esc(u.t.charAt(0).toLowerCase()+u.t.slice(1))}</b>?`:it.id[0]==='v'?`${L} which studies are <b>${esc(it.n.toLowerCase())}</b>?`:it.id[0]==='k'?`${L} these studies: <b>${esc(it.n.toLowerCase())}</b>?`:`${L} a <b>${esc(it.n.toLowerCase())}</b> study found…`};
window.LEAD=[...'did you know'].map(c=>Math.random()<.5?c.toUpperCase():c).join('');
SITE.ROW=(u,Q)=>`<span class="p1">${hl(u.t,Q)}${cpb(u.c)}</span><span class="meta">${vt(u.v)}</span>`;
SITE.DETAIL=(u,Q)=>`${vt(u.v)} <span class="m">${u.s.length} stud${u.s.length==1?'y':'ies'}, ${span(u)}</span>${lab('What happened')}<div class="tlw"><ol class="tl" style="--c:${VC[u.v]||'#111'}">${u.s.map(s=>`<li><span class="yr m">${s.y||''}</span><div class="c">${hl(s.q,Q)}</div><div class="fd">${hl(s.f,Q)}</div>${s.m?`<div class="vd"><b>Verdict</b>${hl(s.m,Q)}</div>`:''}</li>`).join('')}</ol></div>`;
SITE.HEAD=it=>{const us=BY[it.id]||[];if(it.id[0]!=='f')return '';return `<p class="lead">${V.map((v,i)=>{const n=us.filter(u=>u.v===i).length;return n?`<span class="t vt" style="--c:${VC[i]}">${n} ${esc(v)}</span>`:''}).join(' ')}</p>`};
SITE.FEATURE=()=>{const F=SITE.tree[0].items;const rows=F.map(f=>{const us=BY[f.id]||[];return {f,us,n:us.length}});const mx=Math.max(...rows.map(r=>r.n));
 return `<h3>How each field’s claims ended</h3><table class="mx"><thead><tr><th>Field</th><th>Dead · Contested · Real data, wrong conclusion · Held up</th><th></th></tr></thead><tbody>${rows.map(r=>`<tr><td class="n"><button data-id="${r.f.id}">${esc(r.f.n)}</button></td><td><span class="bar" style="width:${r.n/mx*100}%">${V.map((v,i)=>{const k=r.us.filter(u=>u.v===i).length;return k?`<i style="width:${k/r.n*100}%;background:${VC[i]}" title="${k} ${esc(v)}"></i>`:''}).join('')}</span></td><td class="num">${r.n}</td></tr>`).join('')}</tbody></table>
 <p class="lg">${V.map((v,i)=>`<button data-id="v${i}"><i style="background:${VC[i]}"></i>${esc(v)} (${(BY['v'+i]||[]).length})</button>`).join('')}</p>`};
'''
page4('crazystudies','DiD yOu KnOw…','family=Anton&family=Oswald:wght@500&family=PT+Serif:ital,wght@0,400;0,700;1,400',theme,site,js)
