import subprocess,time,os,shutil
from playwright.sync_api import sync_playwright
from PIL import Image
D='/tmp/t20';shutil.rmtree(D,ignore_errors=True);os.mkdir(D)
a=subprocess.Popen(['node','server.js'],cwd='/home/claude/v11',env={**os.environ,'PORT':'3319','DATA_DIR':D,'ADMIN_KEY':'x','NODE_NO_WARNINGS':'1'},stdout=-3);time.sleep(1);B='http://localhost:3319';bad=[]
def soll(t,x,y=True):
    if x!=y:bad.append((t,x,y));print('FEHLER',t,x)
ZIEL="(()=>{const P=papuca,S=P.S;const e=S.ents.filter(e=>!e.hit)[0];if(!e||S.shots.length||S.cool>0)return null;const b=P.box(e),h=P.hand(),k=P.view().K;return[(b.x-h.x)*k,(b.t+30-h.y)*k,e.x]})()"
def wisch(g,q,bogen=0):
    L=(q[0]**2+q[1]**2)**.5;k=120/L;x,y=g.viewport_size['width']*.55,g.viewport_size['height']*.78;dx,dy=q[0]*k,q[1]*k;g.mouse.move(x,y);g.mouse.down()
    for i in range(1,7):
        t=i/6;b=4*t*(1-t)*bogen*120;g.mouse.move(x+dx*t-dy/120*b,y+dy*t+dx/120*b)
    g.mouse.up()
try:
  with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def neu(w=393,h=852,st=None,init=''):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2);c.add_init_script("window.__t=[];navigator.canShare=()=>!window.__no;navigator.share=o=>{__t.push({text:o.text,url:o.url,f:o.files?.map(f=>[f.name,f.size])});return Promise.resolve()};"+init+(f"if(!localStorage.getItem('papuca.v5'))localStorage.setItem('papuca.v5',JSON.stringify({st}));" if st else ''));g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(B);g.wait_for_timeout(700);return g
    g=neu();soll('neu: Jetzt spielen',g.inner_text('#play'),'Jetzt spielen');soll('Heute sichtbar',g.is_visible('#bDay'));soll('kein Namensfeld',g.is_visible('#n1'),False);g.screenshot(path='v1.png')
    g.click('#play');g.wait_for_timeout(700);soll('Uebung 1',g.inner_text('#tutN'),'Übung 1 von 3');g.screenshot(path='v2.png');ss={};t0=time.time()
    while time.time()-t0<60 and g.evaluate('papuca.S.tut'):
        n=g.evaluate('papuca.S.tut');q=g.evaluate(ZIEL)
        if n not in ss and n>1:g.wait_for_timeout(650);g.screenshot(path=f'v{n+1}.png');ss[n]=1;q=g.evaluate(ZIEL)
        if q:wisch(g,q,(.3 if q[2]<200 else -.3) if n==2 else 0)
        g.wait_for_timeout(330)
    soll('Uebung geschafft',g.evaluate('[papuca.S.tut,papuca.T.tut,papuca.S.mode]'),[0,1,'play']);print('Uebung in',round(time.time()-t0),'s')
    g.evaluate("papuca.S.pts=3200;papuca.S.left=0;papuca.S.ents=[]");g.wait_for_timeout(2600);soll('Ende',g.evaluate('papuca.S.card'),'end');soll('Name jetzt angeboten',g.is_visible('#n2'));g.click('#e2');g.wait_for_timeout(400);g.screenshot(path='v5.png');g.click('#tkG');g.wait_for_timeout(200);g.click('#tkC');g.click('#tkG');g.wait_for_timeout(200);print(g.evaluate('__t'))
    with g.expect_download() as dl:g.click('#tkB')
    print('Datei',dl.value.suggested_filename);g.click('#tkZ');soll('zurueck',g.evaluate('papuca.S.card'),'end')
    g.click('#end [data-go]');g.wait_for_timeout(200);g.screenshot(path='v6.png');g.click('#bLv');g.click('#L0');g.wait_for_timeout(200);soll('Uebung wiederholen',g.is_visible('#iUe'));g.click('#iUe');g.wait_for_timeout(300);soll('wieder da',g.evaluate('papuca.S.tut'),1);g.evaluate("document.getElementById('tutX').click()");g.wait_for_timeout(200);soll('dann Menue',g.evaluate('papuca.S.card'),'start')
    # bestehender Spielstand
    alt="{stars:[[3,2,3],[2],[]],best:[15450,9000,12000],endless:23400,diff:1,load:[0,1,2],name:'Mati',id:'11111111-1111-1111-1111-111111111111',land:'CH',tag:{d:papTag(),p:8410,n:3},coins:333,own:['leo'],skin:'leo',erf:['kurve'],weg:[],snd:true,mus:false}"
    g=neu(375,667,alt,"const papTag=()=>new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Zurich'});");T=g.evaluate('papuca.T');soll('Stand bleibt',[T['coins'],T['own'],T['skin'],T['endless'],T['best'],T['name'],T['id'][:4],T['mus'],T['hilf'],T['stars'][0]],[333,['leo'],'leo',23400,[15450,9000,12000],'Mati','1111',False,0,[3,2,3]]);soll('keine Zwangsuebung',g.inner_text('#play').startswith('Level'));g.screenshot(path='v7.png')
    g.click('#play');g.wait_for_timeout(200);g.click('#iHl');soll('Zielhilfe an',g.inner_text('#iHl'),'Zielhilfe an');g.click('#iGo');g.wait_for_timeout(600);g.click('#pz');g.wait_for_timeout(200);g.screenshot(path='v8.png');g.click('#resume')
    for f,js in(('k1',"papuca.S.daily=1;papuca.S.day=papuca.dayOf(papuca.today());papuca.begin();papuca.S.pts=12450;papuca.finish(true)"),('k2',"papuca.S.daily=0;papuca.S.i=6;papuca.begin();papuca.S.pts=2100;papuca.finish(false)")):
        g.evaluate(js);g.wait_for_timeout(300)
        for h in(1,0):open(f'{f}{h}.png','wb').write(__import__('base64').b64decode(g.evaluate(f"papuca.card({h}).toDataURL().split(',')[1]")))
    g.evaluate("papuca.S.daily=1;papuca.S.day=papuca.dayOf(papuca.today());papuca.begin();papuca.S.pts=900;papuca.finish(true)");g.click('#e2');g.click('#tkG');g.wait_for_timeout(200);print(g.evaluate('__t'))
    # iPhone-App
    g=neu(375,667,alt,"const papTag=()=>'2020-01-01';window.calls=[];window.Capacitor={isNativePlatform:()=>true,Plugins:{Haptics:{impact:o=>{calls.push(o.style);return Promise.resolve()}},Filesystem:{writeFile:o=>{calls.push([o.path,o.data.length,o.directory]);return Promise.resolve({uri:'file:///x.jpg'})}},Share:{share:o=>{calls.push(o);return Promise.resolve()}}}};");g.evaluate("papuca.S.i=0;papuca.begin();papuca.S.pts=500;papuca.finish(true)");g.click('#e2');soll('App ohne Speichern-Knopf',g.is_visible('#tkB'),False);g.click('#tkG');g.wait_for_timeout(200);print('App',g.evaluate("calls.filter(c=>typeof c!='string')"))
    # Groessen
    for w,h in((320,480),(320,568),(375,667),(430,932),(768,1024),(844,390)):
        g=neu(w,h)
        for k,js in(('start','papuca.menu()'),('tut','papuca.uebung()'),('intro','papuca.S.i=0;papuca.intro()'),('pause',"papuca.begin();document.getElementById('pz').click()"),('teil',"papuca.S.mode='play';papuca.S.pts=900;papuca.finish(true);document.getElementById('e2').click()")):
            g.evaluate(js);g.wait_for_timeout(250);o=g.evaluate("[...document.querySelectorAll('button,#tut,.card,img')].filter(e=>e.offsetParent).filter(e=>{const r=e.getBoundingClientRect();return r.left<-1||r.right>innerWidth+1||e.tagName=='BUTTON'&&e.scrollWidth>e.clientWidth+2}).map(e=>e.id||e.className)")
            if o:soll(f'{w}x{h} {k}',o,[])
    print('JS-Fehler',er)
finally:a.kill()
print('FEHLER' if bad else 'alles ok',bad)
q=Image.new('RGB',(8*300,660),'white')
for i in range(8):
    m=Image.open(f'v{i+1}.png').convert('RGB');m.thumbnail((292,655));q.paste(m,(i*300,0))
q.save('v.png')
q=Image.new('RGB',(1320,720),'white');x=0
for f in('k11','k10','k21','k20'):
    m=Image.open(f+'.png').convert('RGB');m.thumbnail((400,700) if f[2]=='1' else (380,500));m=m.resize((int(m.width*.8),int(m.height*.8)));q.paste(m,(x,0));x+=m.width+14
q.crop((0,0,x,570)).save('k.png')
