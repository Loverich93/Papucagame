from playwright.sync_api import sync_playwright
from PIL import Image
import base64
bad=[];ok=0
def soll(t,x,y=True):
    global ok
    if x!=y:bad.append((t,x,y));print('FEHLER',t,x,'soll',y)
    else:ok+=1
BOT='''window.bot=(klug,max=150,tempo=.55)=>{const P=papuca,S=P.S;let t=0,w=0;while(t<max&&S.mode=='play'){t+=1/60;w-=1/60;if(S.cool<=0&&w<=0&&!S.done){const B=S.ents.find(e=>e.boss&&!e.hit),L=S.ents.filter(e=>!e.hit&&!P.KIN[e.k].safe&&!P.KIN[e.k].bonus&&e.x>15&&e.x<385);let e=L.filter(e=>!e.boss).sort((a,b)=>(a.dir>0?400-a.x:a.x)-(b.dir>0?400-b.x:b.x))[0],c=0;
  if(B&&B.x>25&&B.x<375&&(!e||Math.random()<.6)){let g=true;if(klug){if(B.k=='mara'&&!B.offen){c=B.seite*.3;if(B.zt>2)g=false}if(B.k=='akk'&&B.spiel)g=false;if(B.k=='baba'&&(B.ph3==1||B.ph3==2))g=false;if(B.k=='stipe'&&B.guard)c=.3}if(g)e=B}
  if(e){const b=P.box(e),vor=e.v*e.dir*.36*(e.halt>0?0:1);S.w=S.ammo[3]>0?3:S.w;P.launch({q:{x:b.x+vor+(Math.random()-.5)*36,y:b.t+34+(Math.random()-.5)*20},c});w=tempo*(.7+Math.random()*.6)}}
  P.step(1/60)}return[S.mode,S.win,Math.round(t),S.buf,S.pts]}'''
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def neu(w=390,h=780):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:250]));g.goto('file:///home/claude/v11/quelle.html');g.wait_for_timeout(450);g.evaluate("papuca.T.tut=1;papuca.T.stars[0]=Array(24).fill(3);papuca.T.stars[1]=Array(24).fill(1);papuca.T.name='Mati';papuca.T.land='BA'");g.evaluate(BOT);g.evaluate('papuca.menu()');return g
    g=neu();g.evaluate("window.requestAnimationFrame=()=>0");g.wait_for_timeout(60)
    # Jeder neue Level: schlau und blind gespielt
    for i in range(17,24):
        z=[]
        for diff in(0,1,2):
            for klug in(1,0):
                r=[g.evaluate("([i,d,k])=>{const S=papuca.S;S.par=S.daily=S.endless=0;S.duell=null;S.i=i;S.diff=d;papuca.T.load=[0,1,2];papuca.begin();return bot(k)}",[i,diff,klug]) for _ in range(8)]
                z.append(f"{'klug' if klug else 'blind'} {sum(x[1] and x[0]=='end' for x in r)}/8 {sum(x[2] for x in r)//8}s")
        print('Level',i+1,g.evaluate(f'papuca.LV[{i}].n'),'|',' | '.join(z))
    for klug in(1,0):print('Parade','klug' if klug else 'blind',[g.evaluate("k=>{const S=papuca.S;S.diff=0;S.par=1;papuca.begin();const r=bot(k,300);return[r,S.pn]}",klug) for _ in range(4)])
    g.evaluate("papuca.menu()");soll('Parade-Rekord',g.evaluate('papuca.T.par')>0)
    # Regeln einzeln
    R=lambda js:g.evaluate("()=>{const P=papuca,S=P.S;S.par=S.daily=S.endless=0;S.diff=0;"+js+"}")
    soll('Dida dreht um',R("S.i=17;P.begin();S.ents=[{k:'dida',load:1,loot:'burek',dir:1,age:1,x:150,z:.3,v:60,ph:0}];const e=S.ents[0],w=()=>{const b=P.box(e);S.cool=0;P.launch({q:{x:b.x+e.v*e.dir*.3,y:b.t+30},c:0});for(let i=0;i<40;i++)P.step(1/60)};w();const a=[e.dir,!!e.hit];w();return[a,!!e.hit]"),[[-1,False],True])
    soll('Teller reissen mit',R("S.i=20;P.begin();S.left=9;const m=(k,x)=>({k,load:1,loot:'burek',dir:1,age:1,x,z:.3,v:0,halt:1e9,ph:0});S.ents=[m('zet',180),m('bruder',100),m('tante',75),m('tata',380)];const b=P.box(S.ents[0]);P.launch({q:{x:b.x,y:b.t+30},c:0});const v=[...S.ents];for(let i=0;i<30;i++)P.step(1/60);return v.map(e=>!!e.hit)"),[True,True,True,False])
    soll('Wolke weg',R("S.i=18;P.begin();S.wolk.push({x:200,y:330,z:.3,r:60,t:1,d:99,v:0});P.launch({q:{x:200,y:330},c:0});for(let i=0;i<50;i++)P.step(1/60);return S.wolk.length"),0)
    M="S.i=%d;P.begin();S.ents=S.ents.filter(e=>e.boss);const e=S.ents[0];Object.assign(e,{x:200,age:%s,v:0});%s;const h=e.hp;S.cool=0;S.ammo[1]=9;S.ammo[5]=9;S.ammo[3]=1;S.w=%d;const b=P.box(e);P.launch({q:{x:b.x,y:b.t+40},c:%s});for(let i=0;i<%d;i++)P.step(1/60);return h-e.hp"
    for n,i,age,vor,w,c,t,s_ in(('Mara gerade',19,1,'e.seite=-1;e.zt=-9',0,0,45,0),('Mara falsch',19,1,'e.seite=-1;e.zt=-9',0,.3,45,0),('Mara richtig',19,1,'e.seite=-1;e.zt=-9',0,-.3,45,1),('Mara rechts',19,1,'e.seite=1;e.zt=-9',0,.3,45,1),('Mara Gold',19,1,'e.seite=1;e.zt=-9',3,0,45,4),('Akk offen',21,.1,'',0,0,30,0),('Akk Pause',21,2.2,'',0,0,35,1),('Akk Stikla',21,.1,'',5,0,30,2),('Baba normal',23,.3,'',0,0,35,1),('Baba schlaegt',23,2.35,'',0,0,35,0),('Baba schwindlig',23,3.25,'',0,0,35,2)):
        soll(n,R(M%(i,age,vor,w,c,t)),s_)
    # Duell: beide dieselbe Runde
    g2=neu();g2.click('#bDu');g2.screenshot(path='d1.png');g2.fill('#du1','Mama');g2.fill('#du2','Tata');g2.click('#duF .go');g2.wait_for_timeout(300);soll('Duell laeuft',g2.evaluate('[papuca.S.mode,papuca.S.duell.n,papuca.S.daily]'),['play',['Mama','Tata'],1]);g2.evaluate("window.requestAnimationFrame=()=>0");g2.wait_for_timeout(60)
    sp="(()=>{const S=papuca.S,o=[];for(let i=0;i<1200&&S.mode=='play';i++){papuca.step(1/60);if(i%300==299)o.push(S.ents.map(e=>e.k+(e.x|0)).join())}return o.join('|')})()"
    g2.evaluate("papuca.begin()");a=g2.evaluate(sp);t0=g2.evaluate('JSON.stringify(papuca.T.tag)');g2.evaluate("papuca.S.pts=5000;papuca.finish(true)");g2.screenshot(path='d2.png');soll('Weitergeben',g2.inner_text('#again'),'Tata spielt');g2.click('#again');c=g2.evaluate(sp);soll('gleiche Runde',a,c);g2.evaluate("papuca.S.pts=7000;papuca.finish(true)");soll('Sieger',g2.inner_text('#rank'),'Tata gewinnt!');g2.screenshot(path='d3.png');soll('Tagesrekord unberuehrt',g2.evaluate('JSON.stringify(papuca.T.tag)'),t0)
    g2.click('#e2');g2.wait_for_timeout(300);g2.screenshot(path='d4.png');g2.click('#tkZ');g2.click('#again');soll('Revanche tauscht',g2.evaluate('papuca.S.duell.n'),['Tata','Mama']);g2.evaluate('papuca.menu()');soll('Menue setzt zurueck',g2.evaluate('[papuca.S.duell,papuca.S.daily,papuca.S.par]'),[None,0,0])
    # Bilder
    for n,(i,js) in enumerate(((17,"S.ents.push({k:'dida',loot:'burek',load:1,dir:1,age:1,x:110,z:.3,v:1,ph:1},{k:'dida',loot:'wurst',load:1,dir:-1,age:1,x:280,z:.3,v:1,ph:2,wende:1})"),(18,"S.ents.push({k:'kuma',loot:'torte',load:1,dir:1,age:1,x:120,z:.3,v:1,ph:1,sp:1},{k:'tata',loot:'burek',load:2,dir:1,age:1,x:280,z:.3,v:1,ph:1});S.wolk.push({x:270,y:papuca.pose?300:330,z:.3,r:58,t:.5,d:9,v:0})"),(19,"Object.assign(S.ents[0],{x:200,v:1,zt:.5})"),(20,"S.ents.push({k:'zet',loot:'torte',load:3,dir:1,age:1,x:170,z:.3,v:1,ph:1},{k:'cousin',loot:'burek',load:1,dir:1,age:1,x:270,z:.3,v:1,ph:1})"),(21,"Object.assign(S.ents[0],{x:200,v:1,age:.2})"),(23,"Object.assign(S.ents[0],{x:200,v:1,age:2.1})"))):
        q=neu();q.evaluate("([i,js])=>{const S=papuca.S;S.diff=0;S.i=i;papuca.begin();S.spawn=9;S.guestT=99;S.fx=[];(new Function('S',js))(S)}",[i,js]);q.wait_for_timeout(700);q.screenshot(path=f'y{n}.png')
    q=neu();q.evaluate("papuca.menu()");q.screenshot(path='y6.png');q.click('#bLv');q.evaluate("document.querySelector('#levels .card').scrollTop=9999");q.wait_for_timeout(200);q.screenshot(path='y7.png')
    for w,h in((320,480),(320,568),(375,667),(430,932),(768,1024)):
        q=neu(w,h)
        for k,js in(('start','papuca.menu()'),('levels',"papuca.menu('levels')"),('duell',"papuca.menu();document.getElementById('bDu').click()"),('boss',"papuca.S.i=23;papuca.intro()")):
            q.evaluate(js);q.wait_for_timeout(200);soll(f'{w} {k}',q.evaluate("[...document.querySelectorAll('button,input,.card')].filter(e=>e.offsetParent).filter(e=>{const r=e.getBoundingClientRect();return r.left<-1||r.right>innerWidth+1||e.tagName=='BUTTON'&&e.id!='bSh'&&e.scrollWidth>e.clientWidth+2}).map(e=>e.id||e.textContent)"),[])
    print('JS-Fehler',er[:5])
print('bestanden',ok,'Fehler',len(bad))
q=Image.new('RGB',(12*272,535),'white')
for i,f in enumerate([f'y{i}' for i in range(8)]+['d1','d2','d3','d4']):
    m=Image.open(f+'.png').convert('RGB');m.thumbnail((268,535));q.paste(m,(i*272,0))
q.crop((0,0,6*272,535)).save('y.png');q.crop((6*272,0,12*272,535)).save('yy.png')
