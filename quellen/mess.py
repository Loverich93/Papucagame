# Trefferquote eines perfekten Spielers: wischt genau Richtung Gegner. Vergleich vorher/nachher
import sys,subprocess,time
from playwright.sync_api import sync_playwright
JS='''(()=>{const P=papuca,S=P.S,o={};let sd=5;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
for(const diff of[0,1,2])for(const w of[0,2,1])for(const z of[.3,.93]){let n=0,tr=0;S.diff=diff;S.endless=S.daily=0;S.i=0;P.T.hilf=0;P.T.load=[0,1,2];P.begin();S.spawn=1e9;S.left=99;S.guestT=1e9;S.sayC=1e9;
 for(let r=0;r<60;r++){for(const k of['bruder','cousin','tata']){S.ents=[];S.shots=[];S.fx=[];S.cool=0;S.combo=0;S.ammo=S.ammo.map(()=>99);S.w=w;S.buf=S.max;S.done=0;S.rugT=S.lampT=99;
  const dir=r%2?1:-1,e={k,ph:0,loot:'burek',load:1,dir,age:1,x:90+((r*37)%220),z,lid:0,halt:-9,v:P.KIN[k].v*.95*(P.DIFF[diff].sp)};S.ents.push(e);const h=P.hand(),b=P.box(e);
  const cx=b.x+e.v*dir*P.SHOES[w].t,cy=(b.t+Math.min(b.b,b.t+60))/2,L=90/Math.hypot(b.x-h.x,cy-h.y);const d={p:[{x:200,y:400},{x:200+(b.x-h.x)*L,y:400+(cy-h.y)*L}]};
  const A=P.aimOf(d,true);if(!A)continue;const j=Math.random;Math.random=()=>.9;P.launch(A);Math.random=j;n++;for(let t=0;t<40&&!e.hit;t++)P.step(1/60);if(e.hit)tr++;}}
 o[P.DIFF[diff].n+' '+P.SHOES[w].name+(z>.5?' hinten':' vorn')]=Math.round(tr/n*100)}
 // Hindernisse: stimmt Vorschau und Flug ueberein?
 S.diff=1;S.i=2;P.begin();S.spawn=1e9;S.guestT=1e9;S.sayC=1e9;let falsch=0,m=0;for(const fps of[60,30,25])for(let x=20;x<380;x+=9)for(let y=150;y<330;y+=14)for(const c of[0,.25,-.3]){S.ents=[];S.shots=[];S.fx=[];S.ammo=S.ammo.map(()=>99);S.w=2;S.done=0;S.buf=5;const A={q:{x,y},c};const v=P.blockiert?P.blockiert(A):null;P.launch(A);let k=0;for(let t=0;t<30&&S.shots.length;t++){P.step(1/fps);if(S.fx.some(f=>f.txt=='Klong!')){k=1;break}}m++;if(v!=null&&v!=!!k)falsch++}
 return[o,'Vorschau falsch: '+falsch+' von '+m]})()'''
f=sys.argv[1]
s=open(f).read().replace('window.papuca={','window.papuca={blockiert:A=>blocked(path(A.q,A.c)),');open('/tmp/mess.html','w').write(s)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///tmp/mess.html');g.wait_for_timeout(500);g.evaluate("window.requestAnimationFrame=()=>0");g.wait_for_timeout(60)
    for z in g.evaluate(JS):print(z)
    print(er)
