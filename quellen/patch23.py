exec(open('/home/claude/v11/patch22.py').read())
# ===== Phase 3: neue Verwandte, drei Bosskaempfe, zwei Schauplaetze, sieben Levels, Duell und Boss-Parade =====
# --- Figuren
r("  katze:{pts:-100","""  dida:{pts:160,v:80,shirt:'#7a5a3a',pants:'#3f4a5a',hair:'#dcdce2',cut:'flach',skin:'#eab38c',glasses:1,stache:1,say:['Ich hab Vortritt!','Meine Bremse!','Zu meiner Zeit wurde gezielt!','Nur ein Häppchen!','Achtung, Rollator!']},
  kuma:{pts:150,v:92,shirt:'#8d5fc4',pants:'#2b1230',hair:'#f0c95a',cut:'bob',skin:'#f4c19c',say:['Mein Parfüm!','Das war teuer!','Ich bin die Patin!','Hatschi!','Riechst du das?']},
  zet:{pts:220,v:60,shirt:'#9fd0e8',pants:'#2f3a5a',hair:'#2a1a12',cut:'quiff',skin:'#e9ae82',say:['Ich wollte nur abräumen!','Schwiegermama, bitte!','Die guten Teller!','Ich mach das sauber!']},
  mara:{pts:150,v:46,boss:1,name:'Tante Mara',shirt:'#e0488b',pants:'#4b2a78',hair:'#7a1f5c',cut:'bob',skin:'#f4c19c',say:['Zu langsam!','Da war kein Salz drin!','Ich nehms nur mit!','Mein guter Deckel!','Frechheit!']},
  akk:{pts:150,v:42,boss:1,name:'Onkel Stipe',shirt:'#c3182f',pants:'#2b2430',hair:'#5a4a42',cut:'hat',skin:'#eba67e',belly:1,stache:1,say:['Mein Solo!','Falscher Ton!','Noch eine Runde!','Alle mitsingen!','Aj, mein Akkordeon!']},
  baba:{pts:150,v:40,boss:1,name:'Baba',shirt:'#46386e',pants:'#2f2750',hair:'#eceaf0',cut:'tuch',skin:'#eebb98',glasses:1,say:['Das nennst du werfen?','Ich hab das erfunden!','Kind, iss etwas!','Ajme, mein Rücken!','Früher ging das härter!']},
  katze:{pts:-100""")
r("  stipe:{pts:150,v:44,","  stipe:{pts:150,v:44,boss:1,name:'Onkel Stipe',")
r("const GAIT={","const GAIT={dida:{w:1,h:.92,st:11,bob:2,lean:.2,roll:0},kuma:{w:1,h:1.02,st:10,bob:4,lean:.03,roll:.05,fast:1.4},zet:{w:1,h:1.03,st:8,bob:2,lean:-.07,roll:.04},mara:{w:1.1,h:1,st:10,bob:4,lean:.04,roll:.05},akk:{w:1.14,h:1,st:10,bob:7,lean:-.03,roll:.08},baba:{w:1.08,h:.9,st:7,bob:3,lean:.06,roll:.04},")
def pers(t):
    t=ers(t,"if(k=='grosi'||k=='ruza'){","if(k=='grosi'||k=='ruza'||k=='baba'){",1)
    t=ers(t,"  el(c,0,0,24,25,d.skin);","  if(d.cut=='tuch')el(c,-3,-2,31,31,'#c3182f');\n  el(c,0,0,24,25,d.skin);",1)
    t=ers(t,"  if(d.cut=='bald')","""  if(d.cut=='tuch'){F_(c,'#c3182f',-30,10,-36,-34,0,-34,32,-34,27,2,16,-15,0,-15,-18,-14,-22,12);for(const[x,y]of[[-22,-12],[-10,-24],[6,-26],[20,-18],[-25,2]])blume(c,x,y,2.400,'#fff','#ffd23f');F_(c,'#c3182f',-4,24,-16,34,-10,42,-2,34,2,26,8,36,16,40,16,30,6,24);ln(c,[[-14,-15],[18,-15]],3,'#eceaf0')}
  if(d.cut=='flach'){rr(c,-26,-8,9,18,5,d.hair);F_(c,'#6b5a3c',-27,-6,-26,-32,4,-31,26,-28,34,-10,12,-16,-27,-6);Z_(c,'#54452c',3,-26,-7,6,-16,35,-9)}
  if(d.cut=='bald')""",1)
    return t
zw("function person(c,k,x,y,s,o)","\nfunction hen(",pers)
# --- Werkzeug der neuen Figuren
r("function star(x,y,r,f){","""function zeug(e,p){const s=p.s,d=e.dir;if(e.hit&&e.k!='akk')return;X.save();X.translate(p.x,p.y);X.scale(s*d,s);const t=calm?0:S.clock;
  if(e.k=='dida'){for(const x of[14,46]){el(X,x,-5,7,7,INK);el(X,x,-5,3,3,'#dfe5ec')}ln(X,[[14,-8],[22,-58],[12,-66]],4,'#8b97a8');ln(X,[[46,-8],[34,-58],[20,-66]],4,'#8b97a8');rr(X,16,-44,26,20,3,'#b93a30');rr(X,16,-44,26,5,2,'#d8453e');loot(X,e.loot||'burek',29,-50);if(e.wende)for(let i=0;i<3;i++)ln(X,[[-26-i*9,-20-i*18],[-44-i*9,-20-i*18]],3,'#ffffffcc')}
  if(e.k=='kuma'){rr(X,25,-102,14,19,4,'#ff8fd0');rr(X,28,-109,8,7,2,'#ffd23f');el(X,41,-106,3,3,'#ffd23f');for(const x of[-13,14])el(X,x,-106,3.500,3.500,'#ffd23f')}
  if(e.k=='zet'){for(let i=0;i<9;i++){const w=Math.sin(t*5+i*.35)*i*.9;el(X,28+w,-88-i*6.500,16,4,i%3==2?'#9fd0e8':'#fff');el(X,28+w,-89-i*6.500,10,2,'#dfe5ec')}const w=Math.sin(t*5+3)*8;loot(X,'torte',28+w,-152)}
  if(e.k=='mara'){const q=e.seite*d,weg=e.offen>0?1:0,u=Math.min(1,e.zt*5);X.save();X.translate(q*mix(-34,38,u)+(weg?q*18:0),-64+(weg?34:0));X.rotate(weg?q*.9:0);el(X,0,0,24,36,'#7d899a');el(X,-2,-2,21,33,'#cfd7e2');el(X,-7,-12,6,12,'#fff');el(X,0,0,6,7,INK);X.restore();if(!weg){const a=(t*1.6)%1;X.globalAlpha=1-a*.6;Z_(X,'#9be37a',5,-q*(74-a*14),-96,-q*(66-a*14),-70,-q*(44-a*10),-66);X.globalAlpha=1}}
  if(e.k=='akk'){const w=e.hit?6:e.spiel?34+Math.sin(t*9)*5:9;for(const z of[-1,1]){ln(X,[[z*17,-84],[z*(w+8),-70]],10,'#c3182f');el(X,z*(w+10),-66,6,6,'#eba67e')}for(let i=0;i<9;i++){const x=mix(-w,w,i/8);rr(X,x-w/9-.5,-88+(i%2)*2,w/4.500+1,40,1,i%2?'#fff1df':'#2b1230')}rr(X,-w-11,-92,12,48,4,'#d8243a');rr(X,w-1,-92,12,48,4,'#d8243a');for(let i=0;i<5;i++){rr(X,w+5,-88+i*8.500,5,6,1,'#fff');el(X,-w-5,-85+i*8.500,2,2,'#ffd23f')}}
  if(e.k=='baba'){const f=e.ph3,a=f==1?-1.9*Math.min(1,e.pu*3):f==2?-1.9+Math.sin(t*16)*.9+1.2:f==3?.9:-.5;X.save();X.translate(22,-82);X.rotate(a);ln(X,[[0,0],[16,-18]],10,'#46386e');el(X,17,-20,7,7,'#eebb98');X.translate(17,-20);X.rotate(.7);rr(X,-4,-58,8,62,3,'#8a5a2a');rr(X,-9,-50,18,42,7,'#d9a566');rr(X,-6,-48,4,38,2,'#efc894');X.restore();if(f==2&&!calm)for(let i=0;i<3;i++){X.globalAlpha=.7;Z_(X,'#fff',4,30+i*9,-150+i*8,64+i*6,-110,40+i*8,-60);X.globalAlpha=1}}
  X.restore();if(e.boss&&!e.hit){const w=62,m=clamp(e.hp/e.hp0,0,1),y=p.y-176*s;rr(X,p.x-w/2-3,y-3,w+6,14,7,INK);if(m>0)rr(X,p.x-w/2,y,Math.max(8,w*m),8,4,m>.5?'#9be37a':'#ff6b5e')}
  if(e.k=='baba'&&e.ph3==1)text('!',p.x,p.y-184*s,40,'#ffd23f');if(e.k=='baba'&&e.ph3==3)for(let i=0;i<4;i++){const a=S.clock*6+i*1.57;star(p.x+Math.cos(a)*30,p.y-150*s+Math.sin(a)*8,7,'#ffd23f')}
  if(e.k=='akk'&&e.spiel&&!calm)for(let i=0;i<4;i++){const u=(S.clock*.8+i/4)%1,nx=p.x+(i%2?1:-1)*(40+u*40),ny=p.y-90*s-u*60;X.globalAlpha=1-u;el(X,nx,ny,6,4.500,i%2?'#ffd23f':'#ff8fd0',-.3);ln(X,[[nx+5,ny],[nx+5,ny-17],[nx+12,ny-13]],2.500,i%2?'#ffd23f':'#ff8fd0');X.globalAlpha=1}}
function wolken(nah){for(const w of S.wolk)if((w.z<=.52)==nah){const a=Math.min(1,w.t*4,(w.d-w.t)*3);X.globalAlpha=Math.max(0,a)*.96;for(let i=0;i<7;i++){const q=i*.9+w.x,b=calm?0:Math.sin(S.clock*2+i)*3;el(X,w.x+Math.cos(q)*w.r*.55,w.y+Math.sin(q)*w.r*.6+b,w.r*.55,w.r*.5,i%2?'#ffc4e6':'#f6a9d8')}el(X,w.x,w.y,w.r*.6,w.r*.65,'#ffd9ef');for(let i=0;i<3;i++)funk(X,w.x+Math.cos(i*2.1)*w.r*.5,w.y+Math.sin(i*2.1)*w.r*.5,8*glanz(0,i),'#fff');X.globalAlpha=1}}
function star(x,y,r,f){""")
r("  if(e.flash>0)for(let i=0;i<5;i++)star(p.x","  zeug(e,p);\n  if(e.flash>0)for(let i=0;i<5;i++)star(p.x")
r("es.filter(e=>e.z>.52).forEach(drawEnt);","es.filter(e=>e.z>.52).forEach(drawEnt);wolken(false);")
r("es.filter(e=>e.z<=.52).forEach(drawEnt);","es.filter(e=>e.z<=.52).forEach(drawEnt);wolken(true);")
# --- Regeln: Boss allgemein statt nur Stipe
s=s.replace("S.ents.find(e=>e.k=='stipe')","S.ents.find(e=>e.boss)")
r("&&o.k!='stipe'&&","&&!o.boss&&")
r("const big=e.k=='stipe';","const big=!!e.boss;")
r("if(e.peek||e.k=='stipe'||","if(e.peek||e.boss||")
r("if(e.k=='stipe'&&!e.hit){const u=e.age%4.2;e.guard=u>2.3?1:0;if(","if(e.k=='kuma'&&!e.hit&&!e.peek&&S.mode=='play'){e.sp=(e.sp??.9)-dt;if(e.sp<=0&&e.x>40&&e.x<W-40){e.sp=2.100;const p=pose(e);S.wolk.push({x:e.x+e.dir*18,y:p.y-78*p.s,z:e.z,r:62*p.s,t:0,d:3.400,v:e.v*e.dir*.35});noise(.3,2600,900,.25)}}\n    if(e.boss&&!e.hit){bossZug(e,dt);if(")
r("/* ---------- Takt ---------- */","""/* ---------- Bosse: jeder hat eine eigene Aufgabe ---------- */
const BOSS={stipe:{hp:1},mara:{hp:1},akk:{hp:.95},baba:{hp:1.35}};
function holBoss(k,f=1){const d=D(),l=L(),hp=Math.max(6,Math.round(d.boss*(k=='stipe'?l.boss||1:BOSS[k].hp)*f)),e={k,boss:1,ph:0,loot:k=='stipe'?'ferkel':null,load:2,dir:1,age:0,x:-60,z:.3,sc:1.42,v:KIN[k].v*d.sp*(l.boss||1),hp,hp0:hp,guard:0,seite:-1,zt:0,offen:0,ph3:0,pu:0};S.ents.push(e);return e}
function bossZug(e,dt){if(!e.wut&&e.k!='stipe'&&e.hp<=e.hp0/2){e.wut=1;e.v*=1.18;pop(e.x,YW+50,{mara:'Jetzt dreht sie auf!',akk:'Schneller, Musikanten!',baba:'Baba krempelt die Ärmel hoch!'}[e.k],'#ff8fb0',26)}
  if(e.k=='stipe')e.guard=e.age%4.2>2.3?1:0;
  if(e.k=='mara'){e.offen=Math.max(0,e.offen-dt);e.zt+=dt;if(!e.offen&&e.zt>(e.wut?2:2.800)*Math.min(1.200,D().life)){e.zt=0;e.seite*=-1;tone(700,900,.1,'triangle',.12)}}
  if(e.k=='akk'){const z=e.wut?3:3.600,u=e.age%z,sp=u<z*.55;if(sp&&!e.spiel)S.nt=0;e.spiel=sp?1:0;if(sp){for(const o of S.ents)if(o!=e&&thief(o)&&!o.hit&&!o.peek)o.tanz=.15;S.nt-=dt;if(S.nt<=0){S.nt=.17;tone([392,466,523,587,622][Math.random()*5|0],440,.15,'sawtooth',.05)}}}
  if(e.k=='baba'){const z=e.wut?3.500:4.300,u=e.age%z,f=u<z-2.5?0:u<z-1.9?1:u<z-1?2:3;if(f!=e.ph3){e.ph3=f;e.pu=0;if(f==1)tone(300,620,.35,'triangle',.18);if(f==2)noise(.5,500,1600,.3)}e.pu+=dt;if(f)e.halt=.05}}
// Abwehr: gibt true zurueck, wenn der Wurf nicht zaehlt. Goldfinken kommen immer durch.
function abwehr(e,s,x,y){if(s.i==3)return false;const weg=(t,c='#fff')=>{pop(x,y-26,t,c,22);S.fx.push({n:'shoe',i:s.i,x,y,k:.9,vx:x<200?-120:120,vy:-230,g:G*.9,t:0,d:.9});s.ok=1;return true};
  if(e.k=='mara'){if(e.offen>0)return false;const von=curved(s)&&s.p?Math.sign(s.p.b.x-(s.p.a.x+s.p.q.x)/2):0;if(SHOES[s.i].hard){e.offen=1.700;SFX.clang();bits(x,y,8,['#dfe5ec','#fff']);return weg('Deckel weg! Jetzt!','#9be37a')}if(von==-e.seite)return false;SFX.clang();bits(x,y,7,['#dfe5ec','#fff']);return weg(von?'Andere Seite!':e.seite<0?'Bogen von rechts!':'Bogen von links!')}
  if(e.k=='akk'&&e.spiel&&s.i!=5){tone(180,420,.25,'sine',.25);if(e.hp<e.hp0&&++S.boing>1){e.hp=Math.min(e.hp0,e.hp+1);hud();return weg('Boing! Stipe erholt sich +1','#ff8fb0')}return weg('Boing! Warte die Pause ab!')}
  if(e.k=='baba'&&e.ph3==2){SFX.dong();S.combo=0;S.cool=Math.max(S.cool,.8);S.red=.2;S.next=null;const wv=++S.retour>1&&alive().length;if(wv){const a=alive();S.dish[a[a.length-1]]=0;S.buf--;S.red=.5;SFX.bad();hud()}pop(200,G-150,wv?'Retour! 1 Gericht weg':'Retour! Warte beim !','#ff6b5e',wv?30:28);S.fx.push({n:'shoe',i:s.i,x,y,k:1.2,vx:(200-x)/.7,vy:-120,g:G-60,t:0,d:.9});s.ok=1;bar();return true}
  return false}
/* ---------- Takt ---------- */""")
r("function smack(e,s,x,y){const d=KIN[e.k];s.seen.push(e);","""function smack(e,s,x,y){const d=KIN[e.k];s.seen.push(e);if(e.boss&&abwehr(e,s,x,y))return;
  if(e.k=='dida'&&!e.wende&&s.i!=3){e.wende=1;e.dir*=-1;e.v*=1.220;e.flash=.18;s.ok=1;S.combo++;S.maxC=Math.max(S.maxC,S.combo);SFX.hit();tone(1300,1500,.12,'triangle',.2);bits(x,y,8,['#ffd23f','#fff']);pop(x,y-24,'Kehrtwende!','#8ae9ff',26);S.fx.push({n:'say',e,txt:pick(d.say),t:0,d:1});bar();return}""")
r("dmg=M.dmg||1;","dmg=(M.dmg||1)*(e.k=='baba'&&e.ph3==3?2:1);if(e.k=='mara'&&!e.offen&&e.zt>.4)e.zt=9;")
r("  if(e.loot&&e.hit)for(let i=0;","""  if(e.k=='zet'&&e.hit){SFX.glass();bits(x,y-30,22,['#fff','#dfe5ec','#9fd0e8']);const o2=S.ents.filter(o=>o!=e&&!o.hit&&thief(o)&&!o.boss&&!o.peek&&Math.abs(o.x-e.x)<125).sort((a,b)=>Math.abs(a.x-e.x)-Math.abs(b.x-e.x)).slice(0,2);if(o2.length)pop(200,YW+92,'Tellerlawine!','#8ae9ff',34);for(const o of o2){o.lid=0;o.wende=1;smack(o,{i:0,c:0,seen:[],tag:e.tag},o.x,pose(o).y-90)}}
  if(e.loot&&e.hit)for(let i=0;""")
r("e.load>1?'2 weg!':'Weg!'","e.load>1?e.load+' weg!':'Weg!'")
r("e.x+=e.v*e.dir*dt*sz(e.z)*1.15;","e.tanz=Math.max(0,(e.tanz||0)-dt);e.x+=e.v*e.dir*dt*sz(e.z)*1.15*(e.tanz>0?1.3:1);")
r("if(e.peek&&tab())y-=24;if(e.pants)","if(e.peek&&tab())y-=24;if(e.tanz>0&&!e.hit&&!calm)y-=Math.abs(Math.sin(S.clock*9+e.ph))*16*s;if(e.pants)")
r("const q=at(s.p,t);s.x=q.x;s.y=q.y;","const q=at(s.p,t);s.x=q.x;s.y=q.y;for(const w of S.wolk)if(w.t<w.d-.3&&Math.hypot(q.x-w.x,(q.y-w.y)*.9)<w.r&&t>.25){w.t=w.d-.3;bits(w.x,w.y,8,['#ffc4e6','#fff'])}")
r("  for(const e of S.ents){e.age+=dt;","  S.wolk=S.wolk.filter(w=>{w.x+=w.v*dt;return(w.t+=dt)<w.d});\n  for(const e of S.ents){e.age+=dt;")
r("maxC:0,dop:0,","wolk:[],boing:0,retour:0,nt:0,pn:0,pw:0,maxC:0,dop:0,")
r("const S={tut:0,","const S={wolk:[],duell:null,par:0,pn:0,pw:0,nt:0,tut:0,")
s=s.replace("S.mess=[];S.dark=0;S.max=L()","S.mess=[];S.wolk=[];S.dark=0;S.max=L()")
r("const e={k,ph:rnd(0,6),","const neuK=k=='dida'||k=='kuma'||k=='zet',e={k,ph:rnd(0,6),")
r("lid:l.lid&&k=='tante'?1:0};","lid:l.lid&&k=='tante'?1:0};if(k=='zet')e.load=3;")
r("if(!safe&&!e.lid&&!quiet()&&R()<.34)","if(!safe&&!e.lid&&!neuK&&!quiet()&&R()<.34)")
i=s.index("if(l.boss)S.ents.push({k:'stipe'");j=s.index("\n",i);s=s[:i]+"if(l.boss&&!S.daily){const e=holBoss(S.par?PARADE[0]:l.wer||'stipe',S.par?.55:1);if(S.par||l.wer)pop(200,YW+84,KIN[e.k].name+'!','#ff8fb0',32)}"+s[j:]
r("const hp=Math.round(d.boss*(l.boss||1));","")
r("boss?`Onkel Stipe hätte noch ${boss.hp} Treffer gebraucht.`","boss?`${KIN[boss.k].name} hätte noch ${boss.hp} Treffer gebraucht.`")
r("l.boss?'Stipe':","l.boss?S.par?`Boss ${S.pn+1}/4`:{mara:'Mara',akk:'Stipe',baba:'Baba'}[l.wer]||'Stipe':")
# --- Schauplaetze
r("scn=()=>S.mode=='start'||S.endless?1:","scn=()=>S.mode=='start'||S.endless?1:L().hof?6:L().saal?7:")
r("if(SCENE==5)return paintKafana();","if(SCENE==5)return paintKafana();if(SCENE==6)return paintHof();if(SCENE==7)return paintSaal();")
s=s.replace("l.table||l.visit?1e9:0","l.table||l.visit||l.hof||l.saal?1e9:0").replace("L().table||L().visit?1e9:0","L().table||L().visit||L().hof||L().saal?1e9:0")
r("function paintKafana(){","""const neuSofa=()=>{sofa=document.createElement('canvas');sofa.width=cv.width;sofa.height=cv.height;const q=sofa.getContext('2d');q.scale(K*dpr,K*dpr);q.translate(0,TOP);const b=fy(.52);SOFA.x=96;SOFA.w=214;SOFA.y=b-88;SOFA.b=b;return[q,b]};
const tafel=(c,y,tuch,rand)=>{el(c,200,y+46,112,7,'#0003');for(const x of[104,290])rr(c,x,y+8,7,40,2,'#5b3018');c.beginPath();c.moveTo(92,y);c.lineTo(308,y);c.lineTo(312,y+22);for(let i=0;i<9;i++)c.quadraticCurveTo(300-i*25,y+34,287.500-i*25,y+22);c.lineTo(88,y+22);P(c,tuch);c.fillStyle=rand;c.fillRect(92,y,216,4)};
function paintHof(){const c=room.getContext('2d');c.scale(K*dpr,K*dpr);c.translate(0,TOP); // Babas Hof am Abend
  const g=c.createLinearGradient(0,-TOP,0,YW);g.addColorStop(0,'#3b4f9c');g.addColorStop(.55,'#f08a6a');g.addColorStop(1,'#ffd08a');c.fillStyle=g;c.fillRect(0,-TOP,W,YW+TOP);el(c,246,YW-74,30,30,'#fff1c0');
  F_(c,'#8a5f94',90,YW,120,YW-110,190,YW-84,250,YW-150,320,YW-70,370,YW-90,420,YW);F_(c,'#5a7f5c',80,YW,150,YW-64,230,YW-40,320,YW-74,420,YW-30,420,YW-10,420,YW);
  for(let x=96;x<400;x+=19){rr(c,x,YW-46,12,48,[6,6,0,0],'#c98f4e');rr(c,x,YW-46,4,48,[6,0,0,0],'#a9702f')}c.fillStyle='#a9702f';c.fillRect(92,YW-34,308,6);c.fillRect(92,YW-14,308,6);
  // Haus
  c.fillStyle='#f3e3c8';c.fillRect(0,YW-190,94,192);for(const[x,y,w]of[[4,-60,22],[30,-44,18],[2,-30,26],[66,-58,22],[70,-26,20],[6,-12,20]])rr(c,x,YW+y,w,12,4,'#d9c3a0');rr(c,26,YW-104,44,106,[20,20,0,0],'#5b3018');rr(c,31,YW-98,34,100,[16,16,0,0],'#3f7a4c');el(c,59,YW-46,3,3,'#ffd23f');
  rr(c,22,YW-168,46,40,3,'#8a4f28');rr(c,26,YW-164,38,32,1,'#ffe08a');ln(c,[[45,YW-164],[45,YW-132]],3,'#8a4f28');for(const x of[8,68])rr(c,x,YW-168,13,40,2,'#3f7a4c');for(let i=0;i<5;i++)blume(c,26+i*9.500,YW-124,3.500,i%2?'#e8243a':'#ff8fb0');
  F_(c,'#b9482e',-10,YW-188,40,YW-214,108,YW-188,100,YW-180,-10,YW-180);for(let i=0;i<9;i++)el(c,2+i*12,YW-184,7,5,i%2?'#d8603e':'#b9482e');
  c.font='14px "Titan One",Nunito,sans-serif';c.textAlign='center';rr(c,316,YW-98,70,26,4,'#8a4f28');rr(c,320,YW-94,62,18,2,'#fff6ec');ln(c,[[351,YW-72],[351,YW-30]],6,'#8a4f28');c.fillStyle='#8d2f5c';c.fillText('Babas Hof',351,YW-80,58);
  // Weinlaube und Lichter
  const l=Math.max(70,YW-226);for(let x=-6;x<W;x+=18){el(c,x,l-12+Math.sin(x)*6,15,12,x%4?'#4f8f4a':'#3f7a3c');el(c,x+9,l-22+Math.cos(x)*5,14,11,'#68a85a')}for(const x of[118,178,262,338])for(let j=0;j<4;j++)for(let i=0;i<4-j;i++)el(c,x-9+i*6+j*3,l+4+j*6,4,4,(i+j)%2?'#7a3fa4':'#9a5fc4');
  c.beginPath();for(let x=0;x<=W;x+=8)c.lineTo(x,l+20+Math.sin(x/W*Math.PI*3)**2*18);c.lineWidth=2;c.strokeStyle='#4a2f1f';c.stroke();for(let i=0;i<13;i++){const x=14+i*31,y=l+24+Math.sin(x/W*Math.PI*3)**2*18;el(c,x,y+4,10,10,'#ffe08a44');el(c,x,y+4,4.500,6,'#ffe08a')}
  // Wiese und Steinweg
  const f=c.createLinearGradient(0,YW,0,G);f.addColorStop(0,'#7fae52');f.addColorStop(1,'#5f9440');c.fillStyle=f;c.fillRect(0,YW,W,H);for(let j=0;j<7;j++){const y=YW+14+j*j*7+j*12,w=50+j*17;for(let i=-1;i<2;i++)el(c,200+i*w*.9+(j%2)*w*.4,y,w*.42,7+j*2.200,(i+j)%2?'#d8c8a8':'#c6b491')}for(let i=0;i<34;i++){const x=(i*71)%W,y=YW+20+(i*47)%(H-YW);if(Math.abs(x-200)>90){ln(c,[[x,y],[x-3,y-9]],2,'#4a7a34');ln(c,[[x,y],[x+4,y-8]],2,'#4a7a34');if(i%4==0)blume(c,x+9,y-4,3,'#fff')}}
  SILL=YW-26;tafel(c,SILL,'#fff6ec','#c3182f');
  const[q,b]=neuSofa();el(q,205,b+2,120,9,'#0003'); // Heuwagen und Fass
  for(const[x,w,y]of[[104,98,b-60],[204,98,b-60],[152,100,b-90]]){rr(q,x,y,w,y<b-70?34:60,8,'#d9a63a');rr(q,x+4,y+4,w-8,y<b-70?12:22,5,'#efc55a');for(let i=0;i<9;i++)ln(q,[[x+8+i*10,y+8+i%3*6],[x+16+i*10,y+12+i%3*6]],2,'#b9862a');for(const u of[.28,.72])q.fillStyle='#a8452e',q.fillRect(x+w*u,y,4,y<b-70?34:60)}
  for(let i=0;i<14;i++)ln(q,[[100+i*16,b],[96+i*16,b-8-i%3*3]],2.500,'#efc55a');
  const t=fy(.42);el(q,58,t+2,30,6,'#0003');rr(q,32,t-62,52,64,12,'#a9702f');rr(q,32,t-62,14,64,[12,0,0,12],'#8a5524');for(const y of[-52,-34,-14])rr(q,30,t+y,56,5,2,'#6b7280');el(q,58,t-62,24,6,'#c98f4e');el(q,58,t-64,17,4,'#7a1f4c')}
function paintSaal(){const c=room.getContext('2d');c.scale(K*dpr,K*dpr);c.translate(0,TOP); // Hochzeitssaal
  const g=c.createLinearGradient(0,-TOP,0,YW);g.addColorStop(0,'#4a1f5c');g.addColorStop(1,'#8d3f7c');c.fillStyle=g;c.fillRect(0,-TOP,W,YW+TOP);for(let x=0;x<W;x+=50)F_(c,x%100?'#7d366f':'#6d2c64',x,-TOP,x+14,YW/2,x+4,YW,x+46,YW,x+34,YW/2,x+50,-TOP);
  // Stoffbahnen und Kugel
  const l=Math.max(64,YW-236);for(let i=0;i<5;i++){F_(c,i%2?'#ffe3ef':'#fff6ec',i*84-12,l-20,i*84+30,l+34,i*84+74,l-20,i*84+30,l+6,i*84-12,l-20);blume(c,i*84-10,l-14,7,'#ff8fb0')}
  ln(c,[[200,-TOP],[200,l+12]],2,'#fff');el(c,200,l+30,20,20,'#9d93dc');c.save();c.beginPath();c.arc(200,l+30,20,0,7);c.clip();for(let i=0;i<8;i++)for(let j=0;j<8;j++){c.fillStyle=['#fff','#d9d2ff','#8ae9ff','#ffb3e0'][(i*3+j)%4];c.fillRect(180+i*5.200,l+10+j*5.200,4.200,4.200)}c.restore();
  for(const[x,y,f]of[[40,-150,'#ff8fb0'],[62,-166,'#ffd23f'],[24,-172,'#fff6ec'],[352,-154,'#ffd23f'],[374,-172,'#ff8fb0'],[334,-176,'#fff6ec']]){ln(c,[[x,YW+y+16],[x<200?44:356,YW-88]],1.500,'#fff8');el(c,x,YW+y,14,17,f);el(c,x-5,YW+y-6,3,5,'#fff9')}
  // Herz mit Namen
  c.beginPath();c.moveTo(200,YW-76);c.bezierCurveTo(140,YW-112,150,YW-156,182,YW-152);c.quadraticCurveTo(196,YW-150,200,YW-136);c.quadraticCurveTo(204,YW-150,218,YW-152);c.bezierCurveTo(250,YW-156,260,YW-112,200,YW-76);P(c,'#ff5f86');c.font='17px "Titan One",Nunito,sans-serif';c.textAlign='center';c.fillStyle='#fff';c.fillText('Svadba!',200,YW-114);
  // Boxen und Torte
  for(const x of[16,334]){rr(c,x,YW-92,50,94,5,'#1b1420');rr(c,x+4,YW-88,42,86,3,'#2f2638');el(c,x+25,YW-66,12,12,'#4b4458');el(c,x+25,YW-66,6,6,'#1b1420');el(c,x+25,YW-28,18,18,'#4b4458');el(c,x+25,YW-28,9,9,'#1b1420')}
  c.fillStyle='#4a1f4c';c.fillRect(0,YW-8,W,8);
  const f=c.createLinearGradient(0,YW,0,G);f.addColorStop(0,'#b98ac4');f.addColorStop(1,'#e8c8e8');c.fillStyle=f;c.fillRect(0,YW,W,H);for(let j=0,y=YW;y<H;j++){const h=9+j*8;for(let i=-9;i<14;i++)if(i+j&1){const q=v=>200+(v-2)*(34+j*9),z=v=>200+(v-2)*(34+(j+1)*9);c.beginPath();c.moveTo(q(i),y);c.lineTo(q(i+1),y);c.lineTo(z(i+1),y+h);c.lineTo(z(i),y+h);P(c,'#a06fb080')}y+=h}
  for(const[x,y,f]of[[90,40,'#8ae9ff'],[300,70,'#ffb3e0'],[180,120,'#fff0a0'],[330,170,'#8ae9ff'],[60,190,'#ffb3e0']])el(c,x,YW+y,20,8,f+'77');
  SILL=YW-26;tafel(c,SILL,'#fff','#ffd23f');
  const[q,b]=neuSofa();el(q,205,b+2,122,10,'#0003'); // Brauttafel
  q.beginPath();q.moveTo(96,b-74);q.lineTo(310,b-74);q.lineTo(318,b-2);for(let i=0;i<9;i++)q.quadraticCurveTo(306-i*25,b+8,293-i*25,b-2);q.lineTo(88,b-2);P(q,'#fff');for(let i=0;i<5;i++)F_(q,'#ffe3ef',100+i*42,b-70,121+i*42,b-34,142+i*42,b-70,121+i*42,b-50,100+i*42,b-70);for(let i=0;i<6;i++)blume(q,100+i*42,b-68,6,i%2?'#ff8fb0':'#ffd23f','#fff');rr(q,92,b-80,222,9,4,'#ffe9f2');
  for(const x of[130,284]){ln(q,[[x,b-80],[x,b-92]],3,'#dfe5ec');F_(q,'#9fd0e8cc',x-6,b-104,x-5,b-91,x,b-90,x+5,b-91,x+6,b-104)}rr(q,192,b-104,26,24,5,'#ffd9ec');for(const[a,d]of[[-8,-110],[0,-116],[9,-110],[-3,-106],[5,-105]])blume(q,205+a,b+d,5,a>0?'#ff5f86':'#fff');
  const t=fy(.42);for(const x of[44,74]){el(q,x,t+2,18,5,'#0003');ln(q,[[x-10,t-26],[x-12,t]],3,'#d99a12');ln(q,[[x+10,t-26],[x+12,t]],3,'#d99a12');rr(q,x-13,t-32,26,8,3,'#ff8fb0');rr(q,x-12,t-66,24,34,8,'#ffd23f');rr(q,x-8,t-61,16,24,6,'#8d3f7c')}}
function paintKafana(){""")
# --- Levels
i=s.index("  {n:'Stipe ist sauer'");j=s.index("}];",i)
s=s[:j]+"""},
  {n:'Didas Rollator',hof:1,tip:'Nach dem ersten Treffer dreht Dida um und rast zurück. Wirf gleich nochmals!',c:17,gap:1.75,max:2,sp:.95,kin:['dida','bruder','dida','tante']},
  {n:'Kumas Parfüm',saal:1,tip:'Kuma sprüht Duftwolken, und darin verstecken sich alle. Ein Finken, der hindurchfliegt, bläst die Wolke weg.',c:20,gap:1.5,max:3,sp:.95,safe:1,kin:['kuma','cousin','tata','kuma','bruder']},
  {n:'Boss: Tante Mara',wer:'mara',tip:'Sie hält den Deckel mal links, mal rechts. Der grüne Pfeil zeigt die offene Seite: Wirf von dort im Bogen. Zoggel und Štikla stossen den Deckel kurz weg.',c:99,gap:2.800,max:1,sp:.9,boss:1,kin:['bruder','tata']},
  {n:'Der Tellerturm',saal:1,tip:'Der Schwiegersohn trägt drei Gerichte auf einmal. Triff ihn, wenn andere in der Nähe sind: Die Teller reissen sie mit.',c:25,gap:1.300,max:4,sp:.92,safe:1,kin:['zet','bruder','cousin','tante','bruder']},
  {n:'Boss: Stipe spielt auf',saal:1,wer:'akk',tip:'Ist das Akkordeon offen, prallt alles ab, und die Familie tanzt schneller. Triff Stipe, wenn er Luft holt. Nur die Štikla sticht durch.',c:99,gap:2.400,max:2,sp:.95,boss:1,kin:['cousin','bruder','kuma']},
  {n:'Das Familienfest',hof:1,tip:'Alle sind gekommen: Rollator, Parfüm und Tellerturm auf einmal. Schau zuerst, wer am meisten trägt.',c:40,gap:1.150,max:4,sp:1,safe:1,lid:1,kin:['dida','kuma','zet','cousin','tante','tata']},
  {n:'Boss: Babas Nudelholz',hof:1,wer:'baba',tip:'Von ihr hat Mama das Werfen gelernt. Beim Ausrufezeichen nicht werfen: Baba schlägt alles zurück! Danach ist ihr schwindlig, dann zählt jeder Treffer doppelt.',c:99,gap:2.600,max:2,sp:1,safe:1,boss:1,kin:['dida','cousin','tante']}];"""+s[j+3:]
r("alle:()=>LV.every((_,i)=>top3(i)>0)","alle:()=>LV.slice(0,17).every((_,i)=>top3(i)>0)")
r("will:'alle 51 Sterne'","will:'alle Sterne'")
# --- Spielarten
r("const PT0=" if False else "const END={n:'Endlos'","""const PARADE=['stipe','mara','akk','baba'], PAR={n:'Boss-Parade',tip:'Alle vier Bosse hintereinander, mit weniger Kraft, aber ohne Pause. Nach jedem Sieg kocht Mama ein Gericht nach.',hof:1,c:1e9,gap:3.400,max:1,sp:.9,boss:1,kin:['bruder','cousin','tata']};
const DUELLE=()=>[...DAYS.filter(d=>!d.kafana),{n:'Rollator-Rennen',gap:1.200,max:3,sp:.9,hof:1,kin:['dida','dida','bruder','tante'],load:[0,1,2]},{n:'Parfümalarm',gap:1.100,max:4,sp:.9,saal:1,safe:1,kin:['kuma','cousin','tata'],load:[2,0,4]},{n:'Tellerlawine',gap:1,max:5,sp:.88,saal:1,kin:['zet','bruder','cousin','tante'],load:[0,2,5]}];
const END={n:'Endlos'""")
r("L=()=>S.tut?UEB:","L=()=>S.tut?UEB:S.par?PAR:")
r("const b=DAYS[dayNo(S.day.d)%DAYS.length],q=S.t/DAYT","const b=S.day.basis||DAYS[dayNo(S.day.d)%DAYS.length],q=S.t/DAYT")
r("function menu(id='start'){S.daily=0;","function menu(id='start'){S.duell=null;S.par=0;S.daily=0;")
r("function daily(){S.daily=1;","function daily(){S.duell=null;S.par=0;S.daily=1;")
r("""if(S.buf<=0){S.done=.9;S.win=false}else if(S.daily?""","""if(S.buf<=0){S.done=.9;S.win=false}else if(S.par&&(!b||b.hit)&&S.pn<3){S.pw=(S.pw||0)+dt;if(S.pw>1.600){S.pw=0;S.pn++;const f=S.dish.indexOf(0);if(f>=0){S.dish[f]=1;S.buf++}const e=holBoss(PARADE[S.pn],.55);pop(200,YW+50,KIN[e.k].name+(f>=0?'! Und ein Gericht dazu':'!'),'#ffd23f',28);S.pts+=1000;hud()}}else if(S.daily?""")
r("S.par?`Boss ${S.pn+1}/4`","S.par?'Boss '+(S.pn+1)")
r("$('lvl').textContent=S.daily?'Heute':","$('lvl').textContent=S.duell?S.duell.n[S.duell.z]:S.par?'Parade':S.daily?'Heute':")
r("pop(200,YW+40,S.daily?'60 Sekunden!':S.endless?'Endlos':","pop(200,YW+40,S.duell?S.duell.n[S.duell.z]+', los!':S.daily?'60 Sekunden!':S.par?'Boss-Parade':S.endless?'Endlos':")
r("if(!S.tut){ev('start');von(2)}","if(!S.tut){if(!S.duell&&!S.par)ev('start');von(2)}")
r("lv:lv??(S.daily?20:S.endless?0:S.i+1)","lv:lv??(S.daily?20:S.endless?0:S.i<19?S.i+1:S.i+11)")
r("function finish(win){if(S.daily)","""function finishDuell(win){S.mode='end';drag=null;S.win=true;const d=S.duell;S.pts+=Math.round(S.buf*150/10)*10;d.p[d.z]=S.pts;SFX.gold();$('stars').hidden=true;$('final').hidden=false;$('n2').hidden=true;const e=$('e2');
  if(d.z==0){$('rank').textContent=`${d.n[0]} ist fertig!`;$('final').textContent=fmt(d.p[0])+' Punkte';$('txt').textContent=`Gib das Handy weiter. ${d.n[1]} bekommt genau dieselbe Runde.`;$('mq').replaceChildren();$('eC').hidden=true;e.hidden=true;$('again').textContent=`${d.n[1]} spielt`;$('again').onclick=()=>{audio();d.z=1;begin()};$('e1').textContent='Nochmals';$('e1').onclick=()=>{audio();begin()}}
  else{const g=d.p[0]==d.p[1]?-1:d.p[0]>d.p[1]?0:1;S.pts=Math.max(...d.p);quote('rekord');$('rank').textContent=g<0?'Unentschieden!':`${d.n[g]} gewinnt!`;$('final').textContent=`${fmt(d.p[0])} : ${fmt(d.p[1])}`;$('txt').textContent=g<0?'Beide gleich gut. Das schreit nach einer Revanche.':`${d.n[1-g]} fehlten ${fmt(Math.abs(d.p[0]-d.p[1])+1)} Punkte. Der Verlierer wäscht ab!`;d.g=g<0?0:g;$('eC').hidden=false;earn(5);save();e.hidden=false;e.textContent='Teilen';$('again').textContent='Revanche';$('again').onclick=()=>{audio();duellStart(d.n[1],d.n[0])};$('e1').textContent='Namen';$('e1').onclick=()=>{menu();duell()}}
  show('end')}
function duell(){$('du1').value=$('du1').value||T.name;show('duell')}
function duellStart(a,b){const k=DUELLE(),m=k[Math.random()*k.length|0];S.par=S.endless=0;S.daily=1;S.duell={n:[a,b],p:[0,0],z:0};S.day={...m,basis:m,c:1e9,d:'duell',seed:Math.random()*1e9|0};begin();pop(200,YW+84,m.n,'#ff8fb0',26)}
function finishPar(win){quote(win);S.mode='end';drag=null;S.win=win;const n=win?4:S.pn;if(win){S.pts+=Math.round((S.buf*400+2000)*D().pt/10)*10;SFX.gold()}else{SFX.bad();SFX.end()}const rec=S.pts>T.par;if(rec)T.par=S.pts;earn(5+n*12,n?n+(n==1?' Boss':' Bosse')+' besiegt':'');wZaehl(false);save();$('rank').textContent=win?'Alle Bosse besiegt!':'Heute gibts Toast';$('stars').hidden=true;$('final').hidden=false;$('final').textContent=fmt(S.pts)+' Punkte';$('txt').textContent=(rec?'Neuer Rekord! ':`Dein Rekord: ${fmt(T.par)}. `)+(win?'Nicht einmal Baba hat dich aufgehalten.':`${KIN[PARADE[S.pn]].name} war zu stark.`);$('again').textContent='Nochmals';$('again').onclick=()=>{audio();begin()};$('e1').textContent='Schuhe';$('e1').onclick=()=>{audio();intro();shoesFrom('intro')};$('e2').textContent='Teilen';$('n2').hidden=true;wTxt();show('end')}
function finish(win){$('eC').hidden=false;$('e2').hidden=false;if(S.duell)return finishDuell(win);if(S.par)return finishPar(win);if(S.daily)""")
r("$('iN').textContent=S.endless?'Endlos':`Level ${S.i+1}: ${l.n}`;","$('iN').textContent=S.par?l.n:S.endless?'Endlos':`Level ${S.i+1}: ${l.n}`;")
s=s.replace("S.i==0&&!S.endless","S.i==0&&!S.endless&&!S.par")
r("hilf:0,kleid:'',","hilf:0,par:0,kleid:'',");r("T.hilf=d.hilf?1:0;T.kown","T.hilf=d.hilf?1:0;T.par=num(d.par,1e6);T.kown")
r("S.daily?'Heute: '+S.day.n:S.endless?'Endlos-Modus':","S.duell?'Duell: '+S.day.n:S.par?'Boss-Parade':S.daily?'Heute: '+S.day.n:S.endless?'Endlos-Modus':")
r("t(win?(T.name?`Schlägst du ${T.name}?`","t(S.duell?`${S.duell.n[S.duell.g||0]} gewinnt!`:win?(T.name?`Schlägst du ${T.name}?`")
r("const shareText=()=>{const t=S.daily?","const shareText=()=>{const t=S.duell?`${S.duell.n[S.duell.g||0]} gewinnt das Mamageddon-Duell mit ${fmt(Math.max(...S.duell.p))} zu ${fmt(Math.min(...S.duell.p))}. Wer fordert uns heraus?`:S.par?`Ich habe in der Boss-Parade von Mamageddon ${fmt(S.pts)} Punkte geholt. Schaffst du Baba?`:S.daily?")
r("url:S.daily&&sp?","url:S.daily&&!S.duell&&sp?")
r("'teil','woche'];","'teil','woche','duell'];")
r('    <button class="s breit" id="bWo" hidden></button>','    <div class="row two" id="rWo" style="margin-top:8px" hidden><button class="s" id="bWo"></button><button class="s" id="bDu">Duell zu zweit</button></div>')
r("$('bWo').hidden=neu;$('bWo').textContent=`Wochenaufgaben: ${wFertig()} von 3`","$('rWo').hidden=neu;$('bWo').textContent=`Woche: ${wFertig()} von 3`")
r('  <section class="over" id="woche" hidden>','''  <section class="over" id="duell" hidden><div class="card"><div class="top"><h2>Duell zu zweit</h2><button class="s" data-go="start">Zurück</button></div>
    <p>Ein Handy, zwei Mamas: Zuerst wirft die eine, dann die andere. Beide haben 60 Sekunden und dieselbe Runde.</p>
    <form id="duF"><div class="nm"><input id="du1" maxlength="10" autocomplete="off" autocapitalize="words" spellcheck="false" placeholder="Spieler 1" aria-label="Name von Spieler 1"><input id="du2" maxlength="10" autocomplete="off" autocapitalize="words" spellcheck="false" placeholder="Spieler 2" aria-label="Name von Spieler 2"></div><button class="go">Los</button></form></div></section>
  <section class="over" id="woche" hidden>''')
r("$('bWo').onclick=()=>{","$('bDu').onclick=()=>{audio();duell()};$('duF').onsubmit=e=>{e.preventDefault();audio();document.activeElement?.blur?.();let a=clean($('du1').value).slice(0,10)||'Spieler 1',b=clean($('du2').value).slice(0,10)||'Spieler 2';if(a==b)b=b.slice(0,8)+' 2';duellStart(a,b)};$('bWo').onclick=()=>{")
r("'Schaffe zuerst Level 2'}</small></button>`;","'Schaffe zuerst Level 2'}</small></button><button class=\"tile wide\" id=\"LP\" ${open(20)?'':'disabled'}><span>Boss-Parade</span><small>${open(20)?'Alle vier Bosse hintereinander. Rekord: '+fmt(T.par):'Besiege zuerst Tante Mara in Level 20'}</small></button><button class=\"tile wide\" id=\"LD\"><span>Duell zu zweit</span><small>Ein Handy, zwei Mamas, dieselbe Runde</small></button>`;$('LP').onclick=()=>{audio();S.endless=0;S.par=1;intro()};$('LD').onclick=()=>{audio();duell()};")
r("document.querySelectorAll('form.nm:not(.cf)')","document.querySelectorAll('form.nm:not(.cf)')")
r(".tile:disabled{opacity:.45}",".tile{font-size:clamp(14px,4.300vw,17px);hyphens:auto;overflow-wrap:break-word}#lvl{white-space:nowrap}.tile:disabled{opacity:.45}")
r("safeT:rnd(2,4),shake:0","safeT:S.daily?3:rnd(2,4),shake:0")
zw("function guest(){","\n",lambda t:ers(t,"Math.random()","R()").replace("function guest(){","function guest(){if(!S.daily)return guest0();R=dice(S.day.seed+77777);try{guest0()}finally{R=Math.random}}\nfunction guest0(){",1))
r("window.papuca={shoe,","window.papuca={holBoss,duellStart,BOSS,shoe,")
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
