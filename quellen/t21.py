import subprocess,time,os,shutil,sqlite3,json,datetime,urllib.request,zoneinfo
from playwright.sync_api import sync_playwright
from PIL import Image
D='/tmp/t21';shutil.rmtree(D,ignore_errors=True);os.mkdir(D)
a=subprocess.Popen(['node','server.js'],cwd='/home/claude/v11',env={**os.environ,'PORT':'3321','DATA_DIR':D,'ADMIN_KEY':'x','NODE_NO_WARNINGS':'1'},stdout=-3);time.sleep(1);B='http://localhost:3321';bad=[];ok=0
def soll(t,x,y=True):
    global ok
    if x!=y:bad.append((t,x,y));print('FEHLER',t,x,'soll',y)
    else:ok+=1
def get(p):return json.load(urllib.request.urlopen(B+p))
try:
    soll('leer',get('/api/laender')['top'],[])
    heute=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Zurich')).date();mo=heute-datetime.timedelta(days=heute.weekday());db=sqlite3.connect(D+'/papuca.db',timeout=5)
    def sp(i,land,tage):
        db.execute("INSERT INTO spieler(id,name,land,am,schl) VALUES(?,?,?,?,?)",(i,i,land,'x',i))
        for t,p in tage:db.execute("INSERT INTO tage VALUES(?,?,?,?)",(str(t),i,p,'x'))
    for k in range(7):sp(f'ch{k}','CH',[(heute,1000*(k+1))])
    sp('hr1','HR',[(heute,20000),(mo-datetime.timedelta(days=2),9000)]);sp('ba1','BA',[(heute,99000)]);sp('xx1','XX',[(heute,50000)]);sp('leer1','',[(heute,50000)]);db.execute("INSERT INTO gesperrt VALUES('ba1','x')");db.commit()
    r=get('/api/laender');soll('Top 5 pro Land',r['top'],[{'land':'CH','score':25000},{'land':'HR','score':20000}]);soll('Vorwoche',r['vor'],'HR');soll('Montag',r['ab'],str(mo))
    with sync_playwright() as p:
        b=p.chromium.launch();er=[]
        def neu(w=375,h=667,st=None,url=B):
            c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2)
            if st:c.add_init_script(f"if(!localStorage.getItem('papuca.v5'))localStorage.setItem('papuca.v5',JSON.stringify({st}))")
            g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:200]));g.goto(url);g.wait_for_timeout(600);return g
        alt="{stars:[[3,2,3],[2],[]],best:[15450,9000,12000],endless:23400,diff:1,load:[0,1,2],name:'Mati',id:'11111111-1111-1111-1111-111111111111',land:'CH',tag:{d:'2026-12-30',p:8410,n:3},coins:333,own:['leo'],skin:'leo',erf:['kurve'],weg:['0123456789abcdef'],snd:true,mus:false}"
        g=neu(st=alt);T=g.evaluate('papuca.T');soll('Alter Stand',[T['coins'],T['own'],T['skin'],T['endless'],T['best'],T['name'],T['land'],T['mus'],T['weg'],T['erf'],T['tag']['n'],T['stars'][0],T['load']],[333,['leo'],'leo',23400,[15450,9000,12000],'Mati','CH',False,['0123456789abcdef'],['kurve'],3,[3,2,3],[0,1,2]]);soll('Kleid leer',[T['kleid'],T['kown']],['',[]])
        # Sprueche
        for land,verb in(('HR','s'),('RS','h'),('BA','s'),('','')):
            q=g.evaluate("l=>{papuca.T.land=l;const o={};for(const k in papuca.MAMA){const a=[];for(let i=0;i<60;i++)a.push(papuca.spruch(k));o[k]=a}return o}",land)
            for k,v in q.items():
                n=len({x[1] for x in v});soll(f'{land} {k} keine Wiederholung',all(v[i][1]!=v[i+1][1] for i in range(59)));soll(f'{land} {k} alle dran',len({x[1] for x in v[:n]}),n)
                if land=='HR':soll('HR nur kroatisch',[x for x in v if len(x)>2 and 'h' not in x[2]],[])
                if land=='RS':soll('RS nur serbisch',[x for x in v if len(x)>2 and 's' not in x[2]],[])
                if land=='BA':soll('BA nur bosnisch',[x for x in v if len(x)>2 and 'b' not in x[2]],[])
        print('Sprueche',g.evaluate("Object.values(papuca.MAMA).flat().length"),'verschieden',g.evaluate("new Set(Object.values(papuca.MAMA).flat().map(q=>q[1])).size"));g.evaluate("papuca.T.land='CH'")
        # Kleider
        g.evaluate('papuca.T.coins=130;papuca.menu()');g.screenshot(path='w1.png');g.click('#bSh');g.click('#tD');g.click('#Ddisco');soll('zu teuer',g.is_disabled('#skB'));g.screenshot(path='w2.png');soll('Vorschau aendert nichts',g.evaluate('papuca.T.skin'),'leo')
        g.click('#tK');g.click('#Ksport');g.click('#skB');soll('Kleid gekauft',g.evaluate('[papuca.T.coins,papuca.T.kown,papuca.T.kleid]'),[10,['sport'],'sport']);g.click('#Kdorf');soll('Dorf gesperrt',[g.is_disabled('#skB'),g.inner_text('#skB')],[True,'Gibts für 25 Sterne']);g.click('#Kchefin');g.screenshot(path='w3.png')
        g.reload();g.wait_for_timeout(500);soll('Kleid bleibt',g.evaluate('papuca.T.kleid'),'sport')
        # Wochenaufgaben
        g.evaluate("papuca.S.i=0;papuca.begin();Object.assign(papuca.S,{hits:200,dop:9,got:20,gold:7,maxC:12,gast:5,pts:4000});papuca.finish(true)");g.wait_for_timeout(200);a_=g.evaluate('papuca.aufg(papuca.WOCHE())');z=g.evaluate('papuca.T.wo.z');print([x['t'] for x in a_],z);g.screenshot(path='w4.png')
        g.evaluate("papuca.T.wo.z=[1e6,1e6,1e6].map((v,i)=>papuca.aufg(papuca.WOCHE())[i].n)");c0=g.evaluate('papuca.T.coins');g.click('#end [data-go]');soll('Menuetext',g.inner_text('#bWo'),'Woche: 3 von 3');g.click('#bWo');g.screenshot(path='w5.png')
        for i in range(3):g.click('#wA_ li:nth-child(%d) button'%(i+1))
        soll('Muenzen',g.evaluate('papuca.T.coins')-c0,sum(x['m'] for x in a_)+50);soll('Stempel',g.evaluate('papuca.T.wo.st'),1);soll('nicht doppelt',g.locator('#wA_ button:disabled').count(),3);g.screenshot(path='w6.png')
        # Wochenwechsel: Nichtabgeholtes wird gutgeschrieben, Fortschritt neu
        c1=g.evaluate('papuca.T.coins');m=g.evaluate("(()=>{const w=papuca.WOCHE()-1,a=papuca.aufg(w);papuca.T.wo={w,z:[a[0].n,a[1].n,0],c:[1,0,0],b:0,st:2};papuca.wo_();return a[1].m})()");soll('Gutschrift',g.evaluate('papuca.T.coins')-c1,m);soll('neue Woche',g.evaluate('[papuca.T.wo.z,papuca.T.wo.st]'),[[0,0,0],2])
        g.evaluate("papuca.T.wo.st=3;papuca.T.kleid='chefin';papuca.save?.()");
        soll('Aufgaben wechseln',g.evaluate("new Set([...Array(30)].map((_,i)=>papuca.aufg(3000+i).map(q=>q.t).join())).size")>8)
        # Laender
        g.evaluate('papuca.menu()');g.click('#bBo');g.click('#tW');g.wait_for_timeout(600);soll('Laenderliste',g.inner_text('#list').replace('\n',' '),"1. 🇨🇭 Schweiz 25'000 2. 🇭🇷 Kroatien 20'000");soll('Scope weg',g.is_visible('#wo'),False);g.screenshot(path='w7.png');g.click('#tH');g.wait_for_timeout(600);soll('zurueck auf Heute',[g.is_visible('#wo'),g.locator('#list li').count()>5],[True,True]);soll('Melden noch da',g.locator('#list .pt').count()>3)
        g.locator('#list .pt').nth(4).click();g.click('#list .wahl button');g.wait_for_timeout(600);soll('gemeldet',get('/api/offen')['offene_meldungen'],1)
        g.click('#del');g.wait_for_timeout(600);soll('geloescht',g.evaluate('papuca.T.name'),'');db.close();db=sqlite3.connect(D+'/papuca.db',timeout=5);soll('weg aus Datenbank',db.execute("SELECT COUNT(*) FROM spieler WHERE name LIKE 'Mati%'").fetchone()[0],0)
        # ohne Namen alles sichtbar
        n=neu();n.click('#bUe');n.click('#bBo');n.wait_for_timeout(600);soll('ohne Namen sichtbar',n.locator('#list li').count()>5)
        # Mimik
        g.evaluate("""()=>{const c=document.createElement('canvas');c.width=1500;c.height=640;c.id='mm';const x=c.getContext('2d');x.fillStyle='#248388';x.fillRect(0,0,1500,640);x.scale(1.6,1.6);['bruder','tata','tante','cousin'].forEach((k,i)=>papuca.person(x,k,60+i*95,190,1.1,{hit:.3,fall:0,face:i,still:1}));['bruder','tata','tante','stipe'].forEach((k,i)=>papuca.person(x,k,480+i*110,190,1.1,{angst:1,still:1}));
          ['','schock','stolz','froh'].forEach((m,i)=>{x.save();x.translate(70+i*110,300);papuca.mug(x,.3,m);x.restore()});papuca.KLEIDER.forEach((k,i)=>{papuca.T.kleid=k.id;papuca.T.wo.st=3;x.save();papuca.poster(x,530+i*68,390,.33,'start');x.restore()});window.__b=c.toDataURL()}""");open('mimik.png','wb').write(__import__('base64').b64decode(g.evaluate("__b.split(',')[1]")))
        # Spielbilder mit neuen Looks
        for i,(k,d,l) in enumerate((('diva','glam',0),('turbo','hai',2),('riviera','hendl',5),('gold','rakete',4))):
            q=neu(390,780,alt);q.evaluate("([k,d,l])=>{papuca.T.wo.st=3;papuca.T.stars[0]=Array(17).fill(3);papuca.T.kleid=k;papuca.T.skin=d;papuca.T.own.push(d);papuca.S.i=l;papuca.begin()}",[k,d,l]);q.wait_for_timeout(1900);q.evaluate("(()=>{const e=papuca.S.ents.find(e=>!e.hit),b=e?papuca.box(e):{x:200,t:300};papuca.launch({q:{x:b.x,y:b.t+30},c:.3})})()");q.wait_for_timeout(150);q.screenshot(path=f'z{i}.png')
            if i<2:q.evaluate("papuca.S.pts=9000;papuca.finish(true)");q.wait_for_timeout(300);q.click('#e2');q.wait_for_timeout(500);q.screenshot(path=f'z{i+4}.png')
        q=neu(390,780,alt);q.evaluate("papuca.T.coins=1200;papuca.shoesFrom('start','k')");q.click('#Kdiva');q.wait_for_timeout(200);q.screenshot(path='z6.png');q.click('#tD');q.click('#Dhendl');q.wait_for_timeout(200);q.screenshot(path='z7.png')
        # alle Groessen
        for w,h in((320,480),(320,568),(375,667),(430,932),(768,1024)):
            g=neu(w,h,alt)
            for k,js in(('start','papuca.menu()'),('woche',"papuca.menu();document.getElementById('bWo').click()"),('designs',"papuca.shoesFrom('start',true)"),('mama',"papuca.shoesFrom('start','k')"),('board',"papuca.menu('board')"),('laender',"document.getElementById('tW').click()")):
                g.evaluate(js);g.wait_for_timeout(250);o=g.evaluate("[...document.querySelectorAll('button,.card,canvas,img')].filter(e=>e.offsetParent&&e.id!='c').filter(e=>{const r=e.getBoundingClientRect();return r.left<-1||r.right>innerWidth+1||e.tagName=='BUTTON'&&e.id!='bSh'&&e.scrollWidth>e.clientWidth+2}).map(e=>e.id||e.textContent)");soll(f'{w}x{h} {k}',o,[])
                if w==320 and h==568 and k in('start','woche'):g.screenshot(path=f'w8{k}.png')
        print('JS-Fehler',er)
finally:a.kill()
print('bestanden',ok,'Fehler',bad)
q=Image.new('RGB',(9*262,560),'white')
for i,f in enumerate(['w1','w2','w3','w4','w5','w6','w7','w8start','w8woche']):
    m=Image.open(f+'.png').convert('RGB');m.thumbnail((256,560));q.paste(m,(i*262,0))
q.save('w.png')
q=Image.new('RGB',(8*272,535),'white')
for i in range(8):
    m=Image.open(f'z{i}.png').convert('RGB');m.thumbnail((268,535));q.paste(m,(i*272,0))
q.save('z.png')
