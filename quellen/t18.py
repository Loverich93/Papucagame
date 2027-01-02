import subprocess,time,os,shutil,json,urllib.request,uuid
from playwright.sync_api import sync_playwright
D='/tmp/t18';shutil.rmtree(D,ignore_errors=True);os.mkdir(D);E={**os.environ,'PORT':'3318','DATA_DIR':D,'ADMIN_KEY':'x','NODE_NO_WARNINGS':'1'};B='http://localhost:3318'
def srv(cwd):
    p=subprocess.Popen(['node','server.js'],cwd=cwd,env=E,stdout=-3);time.sleep(1);return p
def rq(p,d=None,i=None,m=None):
    q=urllib.request.Request(B+p,data=json.dumps(d).encode() if d is not None else None,method=m,headers={'content-type':'application/json',**({'x-id':i} if i else {})})
    try:return 200,json.loads(urllib.request.urlopen(q).read())
    except urllib.error.HTTPError as e:return e.code,None
U=[str(uuid.uuid4()) for _ in range(9)];ok=0
def soll(t,a,b):
    global ok
    if a==b:ok+=1
    else:print('FEHLER',t,a,'statt',b)
sc=lambda n,i,e=0,l=0,land='':rq('/api/score',{'name':n,'endlos':e,'levels':l,'land':land},i)
top=lambda q='m=levels',i=None:[(x['rank'],x['name']) for x in rq('/api/top?'+q,i=i)[1]['top']]
a=srv('/home/claude/webapp')   # Live-Stand legt die Datenbank an
sc('Mati',U[0],0,79400);time.sleep(.02);sc('Mati',U[1],0,32990);sc('Luca',U[2],0,17500);sc('Bommb',U[3],0,9120);a.kill();a.wait()
a=srv('/home/claude/v11')
try:
    soll('Umzug',top(),[(1,'Mati'),(2,'Mati 2'),(3,'Luca'),(4,'Bommb')])
    soll('alte App behaelt',sc('Mati',U[1],0,33000)[1]['name'],'Mati 2')
    soll('neu belegt',sc('mati',U[4],0,50)[1]['name'],'mati 3');soll('nochmals',sc('mati 3',U[4],0,60)[1]['name'],'mati 3')
    soll('Akzent',sc('Máti',U[5],0,10)[1]['name'],'Máti 4');soll('lang',sc('Abcdefghijklmn',U[6],0,5)[1]['name'],'Abcdefghijklmn');soll('lang 2',sc('Abcdefghijklmn',U[7],0,4)[1]['name'],'Abcdefghijkl 2')
    for i,n in((5,1),(6,1),(7,1)):rq('/api/me',None,U[i],'DELETE')
    soll('Schimpf 1',sc('Wichser',U[5],0,10)[1]['name'],'Finkenfan');soll('Schimpf 2',sc('Kurac',U[6],0,9)[1]['name'],'Finkenfan 2')
    sc('Luca',U[2],0,17500,'BA');sc('Bommb',U[3],0,9120,'BA')
    r=rq('/api/top?m=levels&land=BA',i=U[3])[1];soll('Land',[(x['rank'],x['name']) for x in r['top']],[(1,'Luca'),(2,'Bommb')]);soll('Land ich',r['me']['rank'],2);soll('Land falsch',rq('/api/top?m=levels&land=QQ')[0],400)
    c=rq('/api/familie',{},U[2])[1]['code'];soll('falscher Code',rq('/api/familie/bei',{'code':'XXXXXX'},U[3])[0],404);soll('bei',rq('/api/familie/bei',{'code':c},U[3])[0],200)
    r=rq('/api/top?m=levels&g=1',i=U[2])[1];soll('Familie',([x['name'] for x in r['top']],r['g']),(['Luca','Bommb'],{'code':c,'n':2}));soll('fremd',rq('/api/top?m=levels&g=1',i=U[0])[1]['g'],{})
    soll('ohne Eintrag',rq('/api/familie/bei',{'code':c},U[8])[0],400)
    g=rq('/api/geraet',{},U[0])[1]['code'];soll('Code falsch',rq('/api/geraet/bei',{'code':'BBBBBBBB'},U[1])[0],404)
    sc('Mati',U[1],700,99999);v=rq('/api/geraet/bei',{'code':g},U[1])[1];soll('verbunden',(v['id'],v['name']),(U[0],'Mati'));soll('Code nur einmal',rq('/api/geraet/bei',{'code':g},U[1])[0],404)
    soll('zusammen',top()[:2],[(1,'Mati'),(2,'Luca')]);soll('Endlos mit',top('m=endlos'),[(1,'Mati')])
    rq('/api/me',None,U[0],'DELETE');soll('geloescht bleibt weg',sc('Mati',U[0],0,1)[0],410);soll('weg',top()[0],(1,'Luca'))
    with sync_playwright() as p:
        b=p.chromium.launch();er=[]
        def neu(u='/',w=375,h=667):
            x=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2);x.add_init_script("window.__t=[];navigator.share=o=>{__t.push(o);return Promise.resolve()}");g=x.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.goto(B+u);g.wait_for_timeout(600)
            if g.is_visible('#bUe'):g.click('#bUe');g.wait_for_timeout(150)
            return g
        pts=lambda g,v:g.evaluate("v=>{papuca.T.best=[v];papuca.T.stars[0]=[3]}",v)
        m=neu();pts(m,20000);m.fill('#nick1','Luca');m.click('#n1 button');m.wait_for_timeout(1300);soll('Name angepasst',m.evaluate('papuca.T.name'),'Luca 2')
        m.click('#bBo');m.click('#tL');m.wait_for_timeout(500);m.screenshot(path='u1.png');m.click('#wL');m.wait_for_timeout(300);print('Land ohne Flagge:',m.inner_text('#bn'));m.evaluate("document.querySelector('#nm select').value='CH';document.querySelector('#nm select').dispatchEvent(new Event('change'))");m.wait_for_timeout(700);soll('Land UI',m.locator('#list li').count(),1)
        m.click('#wF');m.wait_for_timeout(500);m.screenshot(path='u2.png');m.click('#famG');m.wait_for_timeout(700);co=m.inner_text('#famC b');m.click('#famE');url=m.evaluate('__t[0].url');print('Einladung:',m.evaluate('__t[0]'))
        k=neu('/'+url.split('/')[-1]);soll('Adresse sauber',k.url,B+'/');pts(k,15000);k.fill('#nick1','Baka');k.click('#n1 button');k.wait_for_timeout(1500);soll('beigetreten',k.inner_text('#famC b'),co);k.click('#tL');k.wait_for_timeout(500);print('Familie:',k.inner_text('#list').replace('\n',' '),'|',k.inner_text('#famC').replace('\n',' '));k.screenshot(path='u3.png')
        k.click('#vbB');k.click('#vbG');k.wait_for_timeout(400);gc=k.inner_text('#vbC b');k.screenshot(path='u4.png')
        z=neu(w=320,h=568);z.click('#bBo');z.click('#vbB');z.fill('#vbI',gc.lower());z.click('#vbF button');z.wait_for_timeout(900);print('2. Geraet:',z.inner_text('#bn'));soll('gleiche id',z.evaluate('papuca.T.id'),k.evaluate('papuca.T.id'));z.screenshot(path='u5.png')
        o=z.evaluate("[...document.querySelectorAll('#board button,#board input')].filter(e=>e.offsetParent&&(e.getBoundingClientRect().right>innerWidth-8||e.scrollWidth>e.clientWidth+2)).map(e=>e.id||e.innerText)");soll('320 passt',o,[])
        k.click('#del');k.wait_for_timeout(600);soll('k weg',k.evaluate('papuca.T.name'),'');z.click('#tE');z.wait_for_timeout(1700);soll('z auch weg',z.evaluate('papuca.T.name'),'');soll('Hinweis',z.inner_text('#bn'),'Dein Eintrag wurde auf einem anderen Gerät gelöscht.');m.click('#famV');m.wait_for_timeout(500);soll('verlassen',m.is_visible('#famG'),True);print('JS-Fehler',er)
finally:a.kill()
print('bestanden',ok)
from PIL import Image
q=Image.new('RGB',(5*385,670),'white')
for i in range(5):
    im=Image.open(f'u{i+1}.png').convert('RGB');im.thumbnail((375,667));q.paste(im,(i*385,0))
q.save('u.png')
