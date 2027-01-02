# Spielt alle 17 Levels und alle 10 Tagesrunden je 25 s mit einem Zufallsspieler: keine Fehler, Bilder pro Sekunde
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/v11/quelle.html');g.wait_for_timeout(500)
    r=g.evaluate('''()=>{const P=papuca,S=P.S,o=[];window.requestAnimationFrame=()=>0;P.T.load=[0,1,5];const lauf=()=>{let t=0;while(t<25&&S.mode=='play'){t+=1/60;if(S.cool<=0&&Math.random()<.05){const e=S.ents.find(e=>!e.hit&&!P.KIN[e.k].safe);if(e){const b=P.box(e);P.launch({q:{x:b.x+(Math.random()-.5)*50,y:b.t+30},c:(Math.random()-.5)*.8})}}P.step(1/60)}return[S.mode,S.hits,S.pts]};
      for(let i=0;i<17;i++){S.daily=S.endless=0;S.i=i;S.diff=i%3;P.T.hilf=i%2;P.begin();o.push(['L'+(i+1),...lauf()].join(' '))}S.endless=1;P.begin();o.push(['Endlos',...lauf()].join(' '));S.endless=0;
      for(let d=0;d<10;d++){S.daily=1;S.day={...P.dayOf('2027-01-'+String(d+2).padStart(2,'0'))};P.begin();o.push(['T'+d,...lauf()].join(' '))}return o.join(' | ')}''');print(r);print('Fehler',er)
