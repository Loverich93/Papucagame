exec(open('/home/claude/v11/patch18.py').read())
# ===== Phase 1: Uebung, Wurf, Tagesrunde im Menue, Rekordkarte =====
# --- Wurf: Vorschau und Flug rechnen gleich, Vorhalten stimmt, kleine Schritte
r("const blocked=p=>{if(SCENE==3)for(let t=.08;t<.8;t+=.04){const q=at(p,t);for(const[a,b,h]of ISO)if(q.x+5>a&&q.x-5<b&&q.y+4>ISLE.y-h&&q.y<ISLE.y)return true}return false};",
"""const wand=p=>{if(SCENE==3)for(let t=.08;t<.8;t+=.01){const q=at(p,t);for(const[a,b,h]of ISO)if(q.x+5>a&&q.x-5<b&&q.y+4>ISLE.y-h&&q.y<ISLE.y)return t}return 0}, blocked=p=>wand(p)>0; // wo der Finken anstoesst
const tempo=e=>e.peek||e.halt>0?0:e.v*e.dir*sz(e.z)*1.15; // Pixel pro Sekunde, wie in step()
const hilf=()=>S.tut||T.hilf&&!S.daily&&!S.endless&&S.diff<2; // Zielhilfe: nur in Levels, damit Ranglisten fair bleiben""")
r("lead=e.peek?0:e.v*e.dir*SHOES[S.w].t,cx","lead=tempo(e)*SHOES[S.w].t,cx")
r("let bt=null,bd=.11*D().aim;","const hz=hilf(),mg=hz?Math.max(2.2,D().aim*1.5):D().aim;let bt=null,bd=.11*(hz?1.9:D().aim);")
r("{bd=D;bt={x:cx,y:cy}}}","{bd=D;bt={x:cx,y:cy,e}}}")
r("q={x:mix(h.x+dx*f,bt.x,.3*D().aim),y:mix(h.y+dy*f,bt.y,.3*D().aim)}}","q={x:mix(h.x+dx*f,bt.x,Math.min(.95,.3*mg)),y:mix(h.y+dy*f,bt.y,Math.min(.95,.3*mg))}}\n  else if(hz&&bt&&Math.hypot(q.x-bt.x,q.y-bt.y)<80)q={x:mix(q.x,bt.x,.7),y:mix(q.y,bt.y,.7)};")
r("q.y=clamp(q.y,40,G-120);return{q,c}}","q.y=clamp(q.y,40,G-120);return{q,c,e:hz&&bt?bt.e:null}}")
r("else S.shots.push({i,p:path(A.q,A.c),t:0,c:A.c,z:aimProp(A.q)?1:depth(A.q),","else S.shots.push({i,p:path(A.q,A.c),w:wand(path(A.q,A.c)),t:0,c:A.c,z:aimProp(A.q)?1:depth(A.q),")
r("if(SCENE==3&&!s.home&&s.i!=3&&t>.08&&t<.8)for(const[a,b,h]of ISO)if(q.x+5>a&&q.x-5<b&&q.y+4>ISLE.y-h&&q.y<ISLE.y){SFX.dong();bits(q.x,q.y,6,['#fff','#dfe5ec']);pop(q.x,q.y-22,'Klong!','#fff',22);S.fx.push({n:'shoe',i:s.i,x:q.x,y:q.y,k:1,vx:q.x<(a+b)/2?-90:90,",
"if(!s.home&&s.i!=3&&s.w&&t>=s.w){const o=q.x<165?ISO[0]:ISO[1];SFX.dong();buzz('LIGHT');S.fx.push({n:'ring',x:q.x,y:q.y,t:0,d:.3,col:'#fff'});bits(q.x,q.y,8,['#fff','#dfe5ec']);pop(q.x,q.y-22,S.klong++<3?'Klong! Im Bogen!':'Klong!','#fff',22);S.fx.push({n:'shoe',i:s.i,x:q.x,y:q.y,k:1,vx:q.x<(o[0]+o[1])/2?-90:90,")
r("for(const s of[...S.shots])if(stepShot(s,dt))s.dead=1;","for(const s of[...S.shots]){const n=Math.ceil(dt/SHOES[s.i].t/.045);for(let k=0;k<n&&!s.dead;k++)if(stepShot(s,dt/n))s.dead=1}")
# --- Rueckmeldung bei Fehlwuerfen
r("    if(!s.ok){SFX.thud();bits(q.x,q.y,4,['#ffffffaa'])}","""    if(!s.ok){SFX.thud();bits(q.x,q.y,5,['#ffffffaa','#fff']);S.fx.push({n:'ring',x:q.x,y:q.y,t:0,d:.28,col:'#ffffffaa'});
      if(!quiet()&&!visit()&&S.mode=='play'){let n=null,nd=46;for(const e of S.ents){if(e.hit||KIN[e.k].safe)continue;const b=box(e);if(b.b-b.t<14)continue;const dx=Math.max(b.l-q.x,0,q.x-b.r),dy=Math.max(b.t-q.y,0,q.y-b.b),w=Math.hypot(dx,dy);if(w<nd){nd=w;n={e,dx,dy,b}}}
        if(n){pop(q.x,Math.max(120,q.y-20),n.dy>n.dx?q.y<n.b.t?'Zu hoch!':'Zu kurz!':'Knapp vorbei!','#fff',20);if(!n.e.peek&&Math.random()<.4)S.fx.push({n:'say',e:n.e,txt:pick(['Haha!','Daneben!','Puh!','Knapp!']),t:0,d:.8})}}}""")
r("S.glad=.9;S.fx.push({n:'burst',x,y,t:0,d:.2});","S.glad=.9;S.fx.push({n:'burst',x,y,t:0,d:.2},{n:'ring',x,y,t:0,d:.32,col:skin()&&s.i!=3?skin().col:'#ffd23f'});")
r("    if(f.n=='txt')text(f.txt","    if(f.n=='ring'){X.beginPath();X.arc(f.x,f.y,12+u*(calm?14:34),0,7);X.lineWidth=5*(1-u)+.5;X.strokeStyle=f.col;X.stroke()}\n    if(f.n=='txt')text(f.txt")
r("try{NAT?.Haptics?.impact({style})?.catch?.(()=>{})}catch{}};","try{if(NAT)NAT.Haptics?.impact({style})?.catch?.(()=>{});else if(snd)navigator.vibrate?.({LIGHT:12,MEDIUM:24,HEAVY:45}[style])}catch{}};")
# --- Zielhilfe zeichnen: Ziel markieren, Hinweis auf den Bogen
r("const p=path(A.q,A.c),no=S.w!=3&&blocked(p),pr=aimProp(A.q);","const p=path(A.q,A.c),no=S.w!=3&&blocked(p),pr=aimProp(A.q);if(A.e&&!A.e.hit){const b=box(A.e),x=b.x,y=(b.t+b.b)/2,w=(b.r-b.l)/2+9,v=(b.b-b.t)/2+8;X.lineCap='round';for(const[cw,cs]of[[7,INK],[3.5,'#9be37a']]){X.lineWidth=cw;X.strokeStyle=cs;for(const i of[-1,1])for(const j of[-1,1]){X.beginPath();X.moveTo(x+i*w,y+j*(v-12));X.lineTo(x+i*w,y+j*v);X.lineTo(x+i*(w-12),y+j*v);X.stroke()}}}if(no)text('Im Bogen!',clamp(A.q.x,60,W-60),Math.max(118,A.q.y-26),20,'#ff8fb0');")
r("skin:'',erf:[],weg:[],","skin:'',erf:[],weg:[],tut:0,hilf:0,")
r("if(d){T.mus=d.mus!==false;","if(d){T.tut=d.tut?1:0;T.hilf=d.hilf?1:0;T.mus=d.mus!==false;")
r("const S={mode:'start',","const S={tut:0,tT:0,klong:0,mode:'start',")
# --- Uebung
r("L=()=>S.daily?S.day:","L=()=>S.tut?UEB:S.daily?S.day:")
r("LOAD=()=>S.daily?","LOAD=()=>S.tut?[0,1,2]:S.daily?")
r("const END={n:'Endlos'","const UEB={n:'Übung',c:1e9,gap:1e9,max:0,sp:.5,kin:['bruder']};\nconst END={n:'Endlos'")
r("function daily(){S.daily=1;","""// Uebung in drei Schritten: gerade, im Bogen, Goldfinken. Nichts kann verloren gehen.
const UT=[null,['Werfen','Wisch vom Finken zum Dieb.'],['Kurvenwurf','Der Deckel hält gerade Würfe auf. Wisch im Bogen!'],['Goldfinken','5 Treffer am Stück bringen ihn. Er trifft alle auf einmal. Wisch!']];
const dieb=(k,x,o={})=>{const e={k,ph:0,loot:o.lid?'torte':'burek',load:1,dir:1,age:1,x,z:.3,lid:0,v:0,halt:1e9,...o};S.ents.push(e);return e};
function uebung(){S.daily=S.endless=0;S.i=0;S.tut=1;begin();Object.assign(S,{spawn:1e9,left:99,guestT:1e9,safeT:1e9,sayC:1e9,rugT:1e9,fx:[]});vase.back=1e9;$('hud').hidden=$('bar').hidden=true;$('tut').hidden=false;schritt(1)}
function schritt(n){S.tut=n;S.tT=0;S.tN=0;S.tW=0;S.got=0;S.combo=0;S.next=null;S.shots=[];S.ents=S.ents.filter(e=>e.hit);S.w=0;$('tutN').textContent=`Übung ${n} von 3`;$('tutH').textContent=UT[n][0];$('tutT').textContent=UT[n][1];
  if(n==1)dieb('bruder',170);if(n==2)dieb('tante',150,{lid:1});if(n==3){['bruder','tata','tante','cousin'].forEach((k,i)=>dieb(k,62+i*88,{z:i%2?.93:.3,dir:i%2?-1:1}));S.ammo[3]=1;S.w=3}}
function uebStep(dt){S.tT+=dt;S.combo=0;S.buf=S.max;const da=S.ents.filter(e=>!e.hit);
  for(const e of da){if(e.v&&(e.x>330||e.x<70))e.dir=e.x>200?-1:1;if(S.tut==2&&!e.lid&&!e.hit)e.lid=1}
  if(S.tW>0){if((S.tW-=dt)<=0){if(S.tut<3)schritt(S.tut+1);else uebEnde()}return}
  if(!da.length&&!S.shots.length){SFX.tick();S.tN++;if(S.tut==1&&S.tN<3){dieb(pick(['bruder','cousin']),S.tN==1?60:330,{halt:-9,v:S.tN==1?34:48,dir:S.tN==1?1:-1});$('tutT').textContent=S.tN==1?'Gut! Jetzt läuft er langsam.':'Noch einer. Wisch dorthin, wo er hinläuft.';S.tT=0}
    else if(S.tut==2&&S.tN<2){dieb('tante',250,{lid:1,dir:-1});$('tutT').textContent='Super! Nochmals, in die andere Richtung.';S.tT=0}
    else{S.tW=S.tut==3?1.5:.7;pop(200,YW+70,S.tut==3?'Jetzt kannst dus!':'Prima!','#9be37a',36)}}
  if(S.tut==3&&da.length&&!(S.ammo[3]>0)&&!S.shots.length){S.ammo[3]=1;S.w=3}}
function uebEnde(){const neu=!T.tut;T.tut=1;save();S.tut=0;$('tut').hidden=true;S.i=nextLv();if(neu&&!total())begin();else menu()}
function finger(){if(!S.tut||S.tW>0||drag||S.shots.length)return;const z=S.ents.find(e=>!e.hit);if(!z)return;const b=box(z),h=hand(),bo=S.tut==2?(z.x<200?-.34:.34):0,u=S.tT%1.9/1.35;if(u>1)return;const zx=S.tut==3?200:b.x+tempo(z)*.3,zy=S.tut==3?YW+30:(b.t+b.b)/2,p=path({x:zx,y:zy},bo);p.b.y+=34;const e=u*u*(3-2*u)*.62,q=at(p,e);
  X.globalAlpha=Math.min(1,u*6,(1-u)*5);X.lineCap='round';for(const[w,c]of[[13,'#2b123066'],[7,'#ffd23f']]){X.beginPath();for(let i=0;i<=14;i++){const k=at(p,e*i/14);i?X.lineTo(k.x,k.y):X.moveTo(k.x,k.y)}X.lineWidth=w;X.strokeStyle=c;X.stroke()}
  X.translate(q.x,q.y);X.rotate(-.28);rr(X,-10,-10,20,46,10,INK);rr(X,-17,20,42,36,13,INK);rr(X,-7,-7,14,42,7,'#fff6ec');rr(X,-14,23,36,30,10,'#fff6ec');for(const x of[-3,8])ln(X,[[x+4,25],[x+4,34]],2.5,'#2b123055');X.rotate(.28);X.translate(-q.x,-q.y);X.globalAlpha=1}
function daily(){S.daily=1;""")
r("  if(S.mode=='play'){const l=L();S.t+=dt;","  if(S.mode=='play'&&S.tut)uebStep(dt);\n  if(S.mode=='play'){const l=L();S.t+=dt;")
r("  if(S.mode=='play'&&!S.throws&&S.t>1){","  finger();\n  if(S.mode=='play'&&!S.tut&&!S.throws&&S.t>1){")
r("if(S.mode=='play'){if(S.combo>1)text(","if(S.mode=='play'&&!S.tut){if(S.combo>1)text(")
r("pop(200,YW+40,S.daily?'60 Sekunden!'","S.klong=T.klong||0;if(!S.tut)pop(200,YW+40,S.daily?'60 Sekunden!'")
r("38:44);ev('start');von(2)}","38:44);if(!S.tut){ev('start');von(2)}}")
r("function menu(id='start'){S.daily=0;","function menu(id='start'){S.daily=0;S.tut=0;$('tut').hidden=true;")
r("function pause(){if(S.mode=='play'){","function pause(){if(S.mode=='play'){$('tut').hidden=true;$('hlB').hidden=$('ueB').hidden=!!S.tut;hlUi();")
r("$('pause').hidden=true;S.card='';S.mode='play'}","$('pause').hidden=true;S.card='';S.mode='play';$('tut').hidden=!S.tut}")
r("$('rest').onclick=()=>{audio();begin()};","$('rest').onclick=()=>{audio();if(S.tut){$('pause').hidden=true;uebung()}else begin()};$('tutX').onclick=()=>{audio();uebEnde()};$('ueB').onclick=$('iUe').onclick=()=>{audio();$('pause').hidden=true;uebung()};const hlUi=()=>{for(const b of[$('hlB'),$('iHl')]){b.textContent='Zielhilfe '+(T.hilf?'an':'aus');b.setAttribute('aria-pressed',!!T.hilf)}};$('hlB').onclick=$('iHl').onclick=()=>{T.hilf=T.hilf?0:1;save();hlUi()};")
r('<button class="s" id="rest">Neu starten</button>','<button class="s" id="hlB" aria-pressed="false">Zielhilfe aus</button><button class="s" id="ueB">Übung</button><button class="s" id="rest">Neu starten</button>')
r('<button class="s" id="iSh">Schuhe wechseln</button><button class="s" data-go="start">Menü</button>','<button class="s" id="iHl" aria-pressed="false">Zielhilfe aus</button><button class="s" id="iUe">Übung</button><button class="s" id="iSh">Schuhe wechseln</button><button class="s" data-go="start">Menü</button>')
r('<div id="bar" hidden></div>','<div id="bar" hidden></div>\n  <div id="tut" hidden><div><small id="tutN"></small><b id="tutH"></b><p id="tutT" aria-live="polite"></p></div><button class="s" id="tutX">Überspringen</button></div>')
r("#list li .pt{","#tut{position:absolute;left:12px;right:12px;top:calc(var(--st,env(safe-area-inset-top,0px)) + 12px);display:flex;gap:10px;align-items:flex-start;justify-content:space-between;background:#fff6ec;border-radius:20px;padding:12px 12px 12px 16px;z-index:3}#tut[hidden]{display:none}#tut small{font:900 14px/1.2 Nunito,sans-serif;color:var(--plum)}#tut b{display:block;font:400 22px/1.15 'Titan One',Nunito,sans-serif}#tut p{margin:2px 0 0;font:700 16px/1.3 Nunito,sans-serif}#tut .s{flex:none;min-height:44px;padding:4px 12px;font-size:14px}#rek{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0!important;padding:0;list-style:none}#rek li{flex:1 1 30%;background:#ffece2;border-radius:12px;padding:6px 8px;text-align:center;font:700 13px/1.25 Nunito,sans-serif}#rek b{display:block;font:400 17px/1.2 'Titan One',Nunito,sans-serif;color:var(--plum)}#tkI{display:block;margin:0 auto;border-radius:14px;max-width:100%;max-height:min(46vh,380px)}#list li .pt{")
# Level 1: Text kuerzer, die Uebung zeigt es
r("S.i==0&&!S.endless?'<li><b>Wischen</b> Richtung Dieb: Der Finken fliegt.</li><li><b>Im Bogen wischen:</b> Kurvenwurf, 25 % mehr Punkte.</li><li><b>5 Treffer am Stück:</b> Goldfinken, der alle trifft.</li>':'';$('iSh').hidden=S.daily||S.i==0&&!S.endless;","S.i==0&&!S.endless?'<li><b>Im Bogen:</b> 25 % mehr Punkte.</li><li><b>5 Treffer am Stück:</b> Goldfinken, der alle trifft.</li>':'';$('iSh').hidden=S.daily||S.i==0&&!S.endless;$('iUe').hidden=!S.daily&&!(S.i==0&&!S.endless);$('iHl').hidden=S.daily||S.endless||S.diff>1;hlUi();")
# --- Menue: Tagesrunde immer, Einstieg ohne Namen, Bestleistungen
r("b.hidden=!open(1)&&!c;b.firstChild","b.hidden=false;const neu=!T.tut&&!total();$('n1').hidden=$('n1').hidden||neu;$('dA').hidden=neu;$('bUe').hidden=!neu;const tage=T.tag.d==today()||dayNo(T.tag.d||0)==dayNo(today())-1?T.tag.n:0,rk=[[mine(),fmt(mine()),'Heute'],[T.endless,fmt(T.endless),'Endlos'],[total(),total()+' / '+N*3,'Sterne'],[tage>1,tage,'Tage in Folge']].filter(q=>q[0]);$('rek').hidden=!rk.length;$('rek').replaceChildren(...rk.slice(0,3).map(q=>{const l=document.createElement('li'),w=document.createElement('b');w.textContent=q[1];l.append(w,q[2]);return l}));b.firstChild")
r("""    <button class="s day" id="bDay" hidden><b></b><small></small></button>""","""    <button class="s day" id="bDay" hidden><b></b><small></small></button>
    <button class="s breit" id="bUe" hidden>Ich kenne das Spiel schon</button>
    <ul id="rek" aria-label="Deine Bestleistungen" hidden></ul>""")
r("$('play').textContent=`Level ${n+1} spielen`;","$('play').textContent=!T.tut&&!total()?'Jetzt spielen':`Level ${n+1} spielen`;")
r("setName('nick1');S.endless=0;S.i=nextLv();intro()};","setName('nick1');if(!T.tut&&!total())return uebung();S.endless=0;S.i=nextLv();intro()};$('bUe').onclick=()=>{T.tut=1;save();menu()};")
r("save();who();board()}","save();who();board()}")
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
