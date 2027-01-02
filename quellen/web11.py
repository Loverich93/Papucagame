import time,json,urllib.request as U
from playwright.sync_api import sync_playwright
from PIL import Image
B='http://localhost:3100';F=[]
def req(p,m='GET',d=None,i=None):
    q=U.Request(B+p,method=m,data=json.dumps(d).encode() if d is not None else None,headers={'content-type':'application/json',**({'x-id':i} if i else {})})
    try:
        with U.urlopen(q) as r:return r.status,json.loads(r.read())
    except U.HTTPError as e:return e.code,None
A='a'*32;C='c'*32
print('Server:',req('/api/score','POST',{'name':'Zorica','endlos':9000,'levels':20000},A)[0],req('/api/score','POST',{'name':'<b>Ivo</b>','endlos':12000,'levels':100},C)[0],'zu hoch',req('/api/score','POST',{'name':'X1','endlos':9e9,'levels':0},A)[0],'ohne id',req('/api/score','POST',{'name':'X1','endlos':1,'levels':0})[0],'kleiner Wert',req('/api/score','POST',{'name':'Zorica','endlos':5,'levels':0},A)[0],'falsch',req('/api/score','POST',[1],A)[0])
print([ (x['name'],x['score']) for x in req('/api/top?m=endlos',i=A)[1]['top']],'Pfadtrick',req('/..%2fserver.js')[0],'Zahlen ohne Key',req('/api/zahlen')[0])
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True,device_scale_factor=2,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 Version/26.0 Mobile/15E148 Safari/604.1');pg=c.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    def sh(n):pg.screenshot(path=f'/home/claude/test/w_{n}.png');F.append(n)
    cdp=c.new_cdp_session(pg)
    def touch(pts):
        t=lambda k,a:cdp.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':a[0],'y':a[1]}] if a else []})
        t('touchStart',pts[0]);[t('touchMove',q) for q in pts[1:]];t('touchEnd',None)
    def play(mx=60):
        t=time.time()
        while time.time()-t<mx and pg.evaluate("papuca.S.mode")=='play':
            q=pg.evaluate("(()=>{const P=papuca,S=P.S;const e=S.ents.filter(e=>!e.hit&&!P.KIN[e.k].safe&&e.x>15&&e.x<385).sort((a,b)=>b.age-a.age)[0];if(!e||S.cool>0)return null;const b=P.box(e),h=P.hand();return[b.x+(e.peek?0:e.v*e.dir*.3)-h.x,b.t+35-h.y]})()")
            if q:L=(q[0]**2+q[1]**2)**.5;k=110/L;touch([(190,560),(190+q[0]*k/2,560+q[1]*k/2),(190+q[0]*k,560+q[1]*k)])
            time.sleep(.1)
    pg.goto(B,wait_until='load');time.sleep(1.5);sh('menu');pg.tap('#bUe');time.sleep(.2);pg.tap('#bLv');time.sleep(.2);sh('levels0');pg.tap('#levels [data-go]')
    pg.tap('#play');time.sleep(.3);sh('intro');pg.tap('#iGo');time.sleep(2.5);play();time.sleep(.4);sh('win');print('L1:',pg.inner_text('#end').replace('\n',' | '))
    pg.tap('#again');time.sleep(.2);print('Intro2:',pg.inner_text('#iN'));pg.tap('#iSh');time.sleep(.2);sh('shoes');pg.tap('#S0');pg.tap('#M2');print('Ausruestung',pg.evaluate('papuca.T.load'));pg.tap('#shOk');pg.tap('#iGo');time.sleep(1);print('Leiste',pg.inner_text('#bar').split('\n'));pg.tap('#pz');time.sleep(.2);sh('pause');pg.tap('#snd');print('Ton',pg.inner_text('#snd'));pg.tap('#quit')
    pg.evaluate("for(let i=0;i<6;i++){papuca.T.stars[0][i]=3}");pg.tap('#bLv');pg.tap('#dB1');time.sleep(.1);pg.tap('#dB0');sh('levels');pg.tap('#LE');pg.tap('#iGo');time.sleep(1);play(25);
    pg.evaluate("papuca.S.dish.fill(0);papuca.S.buf=0;papuca.S.pts+=10000");time.sleep(1.6);sh('endlos');print('Endlos:',pg.inner_text('#end').replace('\n',' | '))
    pg.tap('#end [data-go]');pg.tap('#bBo');time.sleep(.5);pg.fill('#nick','Šime 🔥<i>');pg.tap('#nm button');time.sleep(.6);sh('board');print('Rangliste:',pg.inner_text('#list').replace('\n',' '));pg.tap('#tL');time.sleep(.4);print('Levels:',pg.inner_text('#list').replace('\n',' '))
    c.set_offline(True);pg.reload(wait_until='load');time.sleep(1);print('Offline:',pg.inner_text('#play'),'| Schrift',pg.evaluate("document.fonts.check('20px \"Titan One\"')"));pg.tap('#bBo');time.sleep(.5);print('Offline-Rangliste:',pg.inner_text('#bn'));c.set_offline(False)
    pg.tap('#del');time.sleep(.5);print('Geloescht:',[x['name'] for x in req('/api/top?m=endlos')[1]['top']])
    for w,h in((360,600),(820,1000)):pg.set_viewport_size({'width':w,'height':h});time.sleep(.3);pg.evaluate("papuca.menu()");pg.tap('#bSh');time.sleep(.2);sh(f's{w}')
    print('ERR',errs);print('Zahlen',req('/api/zahlen?key=t')[1][:5]);b.close()
for k,g in(('x1',F[:6]),('x2',F[6:])):
    im=[Image.open(f'/home/claude/test/w_{x}.png').convert('RGB') for x in g];im=[i.resize((int(i.width*760/i.height),760)) for i in im];o=Image.new('RGB',(sum(i.width for i in im),760));x=0
    for i in im:o.paste(i,(x,0));x+=i.width
    o.save(f'/home/claude/test/{k}.png')
