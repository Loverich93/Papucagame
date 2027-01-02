// Mamageddon Web-App: liefert das Spiel aus und führt die Rangliste. Keine Abhängigkeiten, Node 22.5+.
const http=require('http'),fs=require('fs'),path=require('path'),crypto=require('crypto'),{DatabaseSync}=require('node:sqlite');
const PORT=process.env.PORT||3000,DATA=process.env.DATA_DIR||__dirname,KEY=process.env.ADMIN_KEY||'',PUB=path.join(__dirname,'public');
const db=new DatabaseSync(path.join(DATA,'papuca.db'));
db.exec(`PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS spieler(id TEXT PRIMARY KEY,name TEXT NOT NULL,endlos INTEGER NOT NULL DEFAULT 0,levels INTEGER NOT NULL DEFAULT 0,am TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS i1 ON spieler(endlos DESC);CREATE INDEX IF NOT EXISTS i2 ON spieler(levels DESC);
CREATE TABLE IF NOT EXISTS zahlen(tag TEXT,e TEXT,lv INTEGER,diff INTEGER,n INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(tag,e,lv,diff));
CREATE TABLE IF NOT EXISTS tage(tag TEXT,id TEXT,p INTEGER NOT NULL,am TEXT NOT NULL,PRIMARY KEY(tag,id));
CREATE TABLE IF NOT EXISTS meldungen(id TEXT,von TEXT,name TEXT NOT NULL,am TEXT NOT NULL,PRIMARY KEY(id,von,name));
CREATE TABLE IF NOT EXISTS gesperrt(id TEXT PRIMARY KEY,am TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS mitglied(id TEXT PRIMARY KEY,code TEXT NOT NULL,am TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS mitglied_code ON mitglied(code);
CREATE TABLE IF NOT EXISTS verbunden(id TEXT PRIMARY KEY,weg TEXT NOT NULL DEFAULT '');`);
if(!db.prepare('PRAGMA table_info(spieler)').all().some(c=>c.name=='land'))db.exec("ALTER TABLE spieler ADD COLUMN land TEXT NOT NULL DEFAULT ''");
const LAND=new Set(['','BA','DE','XK','HR','ME','MK','AT','CH','RS','SI','XX']);
const tag=(ms=Date.now())=>new Date(ms).toLocaleDateString('sv-SE',{timeZone:'Europe/Zurich'}); // Tagesrunde wechselt um Mitternacht Schweizer Zeit
const MAX={endlos:2e6,levels:2e6},EV=new Set(['start','win','lose','neu','tag1','kauf','teilen','tt','ig','ad']),WEG={'/tiktok':'tt','/instagram':'ig','/ads':'ad'};
const TYPES={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.json':'application/json','.webmanifest':'application/manifest+json','.png':'image/png','.woff2':'font/woff2'};
// Namensfilter: Akzente, Zahlen statt Buchstaben, Trennzeichen und gedehnte Buchstaben helfen nicht beim Umgehen
const dehn=w=>[...w].map(c=>c+'+').join('');
const TEIL='hitler siegheil nigger nigga faggot fuck cunt bitch whore motherf bastard porn penis vagina hurensohn fotze ficken ficker gefickt wichser wixer nutte schlampe schwuchtel missgeburt kanake zigeuner arschloch scheiss mutterfick vergasen kurva kurvin kurac kurcina picka picku pizda jebem jebote jebiga jebac jebat jeban govno sranje cetnik chetnik ustasa ustase balija siptar shiptar holocaust terrorist'.split(' ').map(dehn).join('|');
const WORT='nazi nazis hure huren neger arsch fick schwanz spast sex sexy dick cock slut kike retard rape anal peder pederu jebi kkk isis'.split(' ').map(dehn).join('|');
const BAD1=new RegExp(TEIL),BAD2=new RegExp('(^|[^a-z])('+WORT+')([^a-z]|$)');
const glatt=n=>n.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/ß/g,'ss');
const leet=n=>n.replace(/[013457]/g,c=>({0:'o',1:'i',3:'e',4:'a',5:'s',7:'t'})[c]);
const BAD={test:n=>{const g=glatt(String(n));return[g,leet(g)].some(x=>BAD1.test(x.replace(/[^a-z]/g,''))||BAD2.test(x)||/^(.[ ._-])+.$/.test(x)&&BAD2.test(x.replace(/[^a-z]/g,'')))}};
const APPS=new Set(['capacitor://localhost']); // die iOS-App
const putz=()=>{db.prepare('DELETE FROM tage WHERE tag<?').run(tag(Date.now()-30*864e5));db.prepare("DELETE FROM verbunden WHERE weg<>'' AND weg<?").run(tag(Date.now()-365*864e5))};putz();setInterval(putz,864e5).unref();
const hits=new Map();setInterval(()=>hits.clear(),60000).unref();
const limit=(q,k,m)=>{const ip=q.headers['x-real-ip']||q.socket.remoteAddress,a=k+ip,n=(hits.get(a)||0)+1;hits.set(a,n);return n>m};
const json=(r,c,o)=>{r.writeHead(c,{'content-type':'application/json','cache-control':'no-store'});r.end(JSON.stringify(o))};
const body=q=>new Promise((ok,no)=>{let s='';q.on('data',d=>{s+=d;if(s.length>2000){no(413);q.destroy()}});q.on('end',()=>{try{const o=JSON.parse(s);o&&typeof o=='object'?ok(o):no(400)}catch{no(400)}});q.on('error',()=>no(400))});
const who=q=>{const i=String(q.headers['x-id']||'');return/^[0-9a-f-]{32,36}$/i.test(i)?crypto.createHash('sha256').update(i).digest('hex'):null};
const ref=id=>crypto.createHash('sha256').update('r'+id).digest('hex').slice(0,16); // oeffentliches Zeichen fuer einen Eintrag, ohne die Kennung zu verraten
const suche=r=>/^[0-9a-f]{16}$/.test(r||'')?db.prepare('SELECT id,name FROM spieler').all().find(p=>ref(p.id)===r):null;
// Gesperrt oder von drei Spielern gemeldet: nur noch ein neutraler Name
const zeig=p=>BAD.test(p.name)||db.prepare('SELECT 1 x FROM gesperrt WHERE id=?').get(p.id)||db.prepare('SELECT COUNT(*) n FROM meldungen WHERE id=? AND name=?').get(p.id,p.name).n>=3?'Finkenfan':p.name;
// Jeder Name nur einmal: «Mati», «Mati 2», «Mati 3». Aeltere App-Versionen schicken weiter ihren Wunschnamen, der Zusatz bleibt ihnen erhalten.
if(!db.prepare('PRAGMA table_info(spieler)').all().some(c=>c.name=='schl'))db.exec("ALTER TABLE spieler ADD COLUMN schl TEXT NOT NULL DEFAULT ''");
const schl=n=>glatt(n).replace(/[^\p{L}\p{N}]/gu,'')||n;
const belegt=(n,id)=>!!db.prepare('SELECT 1 x FROM spieler WHERE schl=? AND id<>?').get(schl(n),id);
const eindeutig=(n,id)=>{if(!belegt(n,id))return n;const hat=db.prepare('SELECT name,schl FROM spieler WHERE id=?').get(id),st=i=>n.slice(0,14-String(i).length-1).trim()+' '+i;
  if(hat?.schl&&/ \d+$/.test(hat.name)&&hat.name==st(+hat.name.split(' ').pop()))return hat.name;for(let i=2;i<100000;i++)if(!belegt(st(i),id))return st(i)};
// Meldungen haengen am Namen: aendert sich nur Zusatz, Schreibweise oder Akzent, wandern sie mit, sonst waere ein ausgeblendeter Name wieder sichtbar
const stamm=n=>schl(n.replace(/ \d+$/,'')).slice(0,11);
const umzug=(id,alt,neu)=>{if(alt!==neu&&stamm(alt)===stamm(neu))db.prepare('UPDATE OR IGNORE meldungen SET name=? WHERE id=? AND name=?').run(neu,id,alt)};
for(const p of db.prepare("SELECT id,name FROM spieler WHERE schl='' ORDER BY am").all()){const n=eindeutig(p.name,p.id);umzug(p.id,p.name,n);db.prepare('UPDATE spieler SET name=?,schl=? WHERE id=?').run(n,schl(n),p.id)}
db.exec("CREATE UNIQUE INDEX IF NOT EXISTS spieler_schl ON spieler(schl) WHERE schl<>''");
const neuerCode=n=>Array.from({length:n},()=>'BCDFGHJKLMNPQRSTVWXZ23456789'[crypto.randomInt(28)]).join(''); // ohne Vokale, damit keine Woerter entstehen
const geraete=new Map();setInterval(()=>{for(const[k,v]of geraete)if(v.bis<Date.now())geraete.delete(k)},60000).unref(); // Codes nur im Arbeitsspeicher
const int=(v,m)=>Number.isInteger(v)&&v>=0&&v<=m;
async function api(q,r,u){const id=who(q);
  if(u.pathname=='/api/top'&&q.method=='GET'){const g=u.searchParams.get('g')?(id&&db.prepare('SELECT code FROM mitglied WHERE id=?').get(id)?.code||''):null,l=u.searchParams.get('land');
    if(g==='')return json(r,200,{top:[],me:null,n:0,g:{}});if(l!=null&&(!l||!LAND.has(l)))return json(r,400,{});
    const F=g?' AND s.id IN (SELECT id FROM mitglied WHERE code=?)':l?' AND s.land=?':'',A=g?[g]:l?[l]:[],x=g?{g:{code:g,n:db.prepare('SELECT COUNT(*) n FROM mitglied WHERE code=?').get(g).n}}:{};
    const pub=(p,i)=>({rank:i+1,ref:ref(p.id),name:zeig(p),land:p.land,score:p.score,me:p.id===id});
    if(u.searchParams.get('m')=='heute'){const a=db.prepare('SELECT t.id,name,land,p score FROM tage t JOIN spieler s ON s.id=t.id WHERE tag=?'+F+' ORDER BY p DESC,t.am').all(tag(),...A),k=a.findIndex(p=>p.id===id);return json(r,200,{top:a.slice(0,20).map(pub),me:k<0?null:pub(a[k],k),n:a.length,...x})}
    const m=u.searchParams.get('m')=='levels'?'levels':'endlos',top=db.prepare(`SELECT id,name,land,${m} score FROM spieler s WHERE ${m}>0${F} ORDER BY ${m} DESC,am LIMIT 20`).all(...A).map(pub);
    const p=id&&db.prepare(`SELECT id,name,land,${m} score,am FROM spieler s WHERE id=?${F}`).get(id,...A);
    return json(r,200,{top,me:p&&p.score>0?pub(p,db.prepare(`SELECT COUNT(*) n FROM spieler s WHERE (${m}>? OR (${m}=? AND am<?))${F}`).get(p.score,p.score,p.am,...A).n):null,...x})}
  // Laenderwertung der Woche: pro Tag die fuenf besten Tagesrunden jedes Landes. Nutzt nur vorhandene Tagespunkte, gesperrte Eintraege zaehlen nicht.
  if(u.pathname=='/api/laender'&&q.method=='GET'){if(limit(q,'l',60))return json(r,429,{});const t=Date.parse(tag()),mo=t-((t/864e5+3)%7)*864e5,d=x=>new Date(x).toISOString().slice(0,10),w=(a,b)=>db.prepare(`SELECT land,SUM(p) score FROM (SELECT s.land,t.p,ROW_NUMBER() OVER (PARTITION BY t.tag,s.land ORDER BY t.p DESC) k FROM tage t JOIN spieler s ON s.id=t.id WHERE t.tag>=? AND t.tag<? AND s.land NOT IN ('','XX') AND s.id NOT IN (SELECT id FROM gesperrt)) WHERE k<=5 GROUP BY land ORDER BY score DESC,land`).all(a,b);
    return json(r,200,{ab:d(mo),top:w(d(mo),d(mo+7*864e5)),vor:w(d(mo-7*864e5),d(mo))[0]?.land||''})}
  if(u.pathname=='/api/score'&&q.method=='POST'){if(!id)return json(r,400,{});if(limit(q,'s',40))return json(r,429,{});const b=await body(q);
    const name=String(b.name||'').normalize('NFC').replace(/[^\p{L}\p{N} ._-]/gu,'').replace(/\s+/g,' ').trim().slice(0,14);
    if(name.length<2||!int(b.endlos,MAX.endlos)||!int(b.levels,MAX.levels))return json(r,400,{});
    if(db.prepare("SELECT 1 x FROM verbunden WHERE id=? AND weg<>''").get(id))return json(r,410,{}); // auf einem verbundenen Geraet geloescht
    const nm=eindeutig(BAD.test(name)?'Finkenfan':name,id),hat=db.prepare('SELECT name FROM spieler WHERE id=?').get(id);if(hat)umzug(id,hat.name,nm);
    db.prepare(`INSERT INTO spieler(id,name,schl,endlos,levels,am) VALUES(?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET name=excluded.name,schl=excluded.schl,am=CASE WHEN excluded.endlos>endlos OR excluded.levels>levels THEN excluded.am ELSE am END,endlos=MAX(endlos,excluded.endlos),levels=MAX(levels,excluded.levels)`).run(id,nm,schl(nm),b.endlos,b.levels,new Date().toISOString());
    if(typeof b.land=='string'&&LAND.has(b.land))db.prepare('UPDATE spieler SET land=? WHERE id=?').run(b.land,id);
    const t=b.tag;if(t&&int(t.p,1e5)&&t.p>0&&(t.d===tag()||t.d===tag(Date.now()-3e5)))db.prepare('INSERT INTO tage VALUES(?,?,?,?) ON CONFLICT DO UPDATE SET am=CASE WHEN excluded.p>p THEN excluded.am ELSE am END,p=MAX(p,excluded.p)').run(t.d,id,t.p,new Date().toISOString());return json(r,200,{ok:1,name:nm})}
  if(u.pathname=='/api/familie'){if(!id)return json(r,400,{});if(limit(q,'f',20))return json(r,429,{});
    if(q.method=='DELETE'){db.prepare('DELETE FROM mitglied WHERE id=?').run(id);return json(r,200,{ok:1})}
    if(q.method=='POST'){if(!db.prepare('SELECT 1 x FROM spieler WHERE id=?').get(id))return json(r,400,{});let c;do c=neuerCode(6);while(db.prepare('SELECT 1 x FROM mitglied WHERE code=?').get(c));db.prepare('INSERT OR REPLACE INTO mitglied VALUES(?,?,?)').run(id,c,new Date().toISOString());return json(r,200,{code:c})}}
  if(u.pathname=='/api/familie/bei'&&q.method=='POST'){if(!id)return json(r,400,{});if(limit(q,'f',20))return json(r,429,{});const c=String((await body(q)).code||''),n=db.prepare('SELECT COUNT(*) n FROM mitglied WHERE code=?').get(c).n;
    if(!n)return json(r,404,{});if(n>=50&&!db.prepare('SELECT 1 x FROM mitglied WHERE id=? AND code=?').get(id,c))return json(r,409,{});if(!db.prepare('SELECT 1 x FROM spieler WHERE id=?').get(id))return json(r,400,{});
    db.prepare('INSERT OR REPLACE INTO mitglied VALUES(?,?,?)').run(id,c,new Date().toISOString());return json(r,200,{code:c})}
  if(u.pathname=='/api/geraet'&&q.method=='POST'){if(!id)return json(r,400,{});if(limit(q,'g',6))return json(r,429,{});if(!db.prepare('SELECT 1 x FROM spieler WHERE id=?').get(id))return json(r,400,{});
    for(const[k,v]of geraete)if(v.h==id)geraete.delete(k);const c=neuerCode(8);geraete.set(c,{roh:String(q.headers['x-id']),h:id,bis:Date.now()+6e5});return json(r,200,{code:c})}
  if(u.pathname=='/api/geraet/bei'&&q.method=='POST'){if(!id)return json(r,400,{});if(limit(q,'g',6))return json(r,429,{});const c=String((await body(q)).code||''),v=geraete.get(c),z=v&&v.bis>Date.now()&&db.prepare('SELECT * FROM spieler WHERE id=?').get(v.h);if(!z)return json(r,404,{});
    geraete.delete(c);if(v.h!=id){const w=db.prepare('SELECT * FROM spieler WHERE id=?').get(id);db.exec('BEGIN');try{
      if(w){if(w.endlos>z.endlos||w.levels>z.levels)db.prepare('UPDATE spieler SET endlos=MAX(endlos,?),levels=MAX(levels,?) WHERE id=?').run(w.endlos,w.levels,v.h);
        for(const t of db.prepare('SELECT * FROM tage WHERE id=?').all(id))db.prepare('INSERT INTO tage VALUES(?,?,?,?) ON CONFLICT DO UPDATE SET p=MAX(p,excluded.p)').run(t.tag,v.h,t.p,t.am);
        if(!db.prepare('SELECT 1 x FROM mitglied WHERE id=?').get(v.h))db.prepare('UPDATE OR IGNORE mitglied SET id=? WHERE id=?').run(v.h,id);
        if(db.prepare('SELECT 1 x FROM gesperrt WHERE id=?').get(id))db.prepare('INSERT OR IGNORE INTO gesperrt VALUES(?,?)').run(v.h,new Date().toISOString());
        for(const t of['spieler','tage','mitglied'])db.prepare(`DELETE FROM ${t} WHERE id=?`).run(id);db.prepare('DELETE FROM meldungen WHERE id=? OR von=?').run(id,id)}
      db.prepare('INSERT OR IGNORE INTO verbunden(id) VALUES(?)').run(v.h);db.exec('COMMIT')}catch(e){db.exec('ROLLBACK');throw e}}
    return json(r,200,{id:v.roh,name:z.name,land:z.land})}
  if(u.pathname=='/api/me'&&q.method=='DELETE'){if(!id)return json(r,400,{});db.prepare('DELETE FROM mitglied WHERE id=?').run(id);db.prepare("UPDATE verbunden SET weg=? WHERE id=?").run(tag(),id);db.prepare('DELETE FROM spieler WHERE id=?').run(id);db.prepare('DELETE FROM tage WHERE id=?').run(id);db.prepare('DELETE FROM meldungen WHERE id=? OR von=?').run(id,id);return json(r,200,{ok:1})}
  if(u.pathname=='/api/melden'&&q.method=='POST'){if(!id)return json(r,400,{});if(limit(q,'m',10))return json(r,429,{});const p=suche((await body(q)).r);if(!p||p.id===id)return json(r,404,{});
    db.prepare('INSERT OR IGNORE INTO meldungen VALUES(?,?,?,?)').run(p.id,id,p.name,new Date().toISOString());return json(r,200,{ok:1})}
  if(u.pathname=='/api/offen'&&q.method=='GET')return json(r,200,{offene_meldungen:db.prepare('SELECT COUNT(DISTINCT m.id) n FROM meldungen m JOIN spieler s ON s.id=m.id WHERE m.id NOT IN (SELECT id FROM gesperrt)').get().n}); // nur die Anzahl, fuer die taegliche Kontrolle
  if(u.pathname=='/api/meldungen'&&KEY&&u.searchParams.get('key')===KEY){
    if(q.method=='POST'){const b=await body(q),p=suche(b.r);if(!p)return json(r,404,{});if(b.was=='sperren')db.prepare('INSERT OR IGNORE INTO gesperrt VALUES(?,?)').run(p.id,new Date().toISOString());else if(b.was=='ok'){db.prepare('DELETE FROM gesperrt WHERE id=?').run(p.id);db.prepare('DELETE FROM meldungen WHERE id=?').run(p.id)}return json(r,200,{ok:1})}
    const h=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),a=db.prepare('SELECT m.id,m.name,COUNT(*) n,MAX(m.am) am,g.id g FROM meldungen m JOIN spieler s ON s.id=m.id LEFT JOIN gesperrt g ON g.id=m.id GROUP BY m.id,m.name ORDER BY am DESC LIMIT 200').all();
    r.writeHead(200,{'content-type':'text/html; charset=utf-8','cache-control':'no-store'});return r.end('<!doctype html><html lang="de"><meta name="viewport" content="width=device-width"><title>Meldungen</title><style>body{font:17px system-ui;margin:20px}button{padding:10px;margin:4px}</style><h1>Gemeldete Namen</h1>'+(a.map(m=>`<p><b>${h(m.name)}</b>: ${m.n}× gemeldet, zuletzt ${h(m.am.slice(0,16).replace('T',' '))} UTC${m.g?', gesperrt':''}<br><button data-r="${ref(m.id)}" data-w="sperren">Sperren</button><button data-r="${ref(m.id)}" data-w="ok">In Ordnung</button></p>`).join('')||'<p>Keine Meldungen.</p>')+'<script>document.onclick=async e=>{const d=e.target.dataset;if(d.r){await fetch(location.href,{method:"POST",body:JSON.stringify({r:d.r,was:d.w})});location.reload()}}</script>')}
  if(u.pathname=='/api/ev'&&q.method=='POST'){if(limit(q,'e',120))return json(r,429,{});const b=await body(q);if(!EV.has(b.e)||!int(b.lv,40)||!int(b.diff,2))return json(r,400,{});
    db.prepare('INSERT INTO zahlen VALUES(?,?,?,?,1) ON CONFLICT DO UPDATE SET n=n+1').run(new Date().toISOString().slice(0,10),b.e,b.lv,b.diff);return json(r,200,{ok:1})}
  if(u.pathname=='/api/zahlen'&&KEY&&u.searchParams.get('key')===KEY)return json(r,200,db.prepare('SELECT * FROM zahlen ORDER BY tag DESC,e,lv,diff').all());
  json(r,404,{})}
http.createServer(async(q,r)=>{r.setHeader('x-content-type-options','nosniff');r.setHeader('referrer-policy','no-referrer');
  if(APPS.has(q.headers.origin)&&q.url.startsWith('/api/')){r.setHeader('access-control-allow-origin',q.headers.origin);r.setHeader('vary','origin');r.setHeader('access-control-allow-headers','content-type,x-id');r.setHeader('access-control-allow-methods','GET,POST,DELETE');if(q.method=='OPTIONS'){r.writeHead(204,{'access-control-max-age':'86400'});return r.end()}}
  try{const u=new URL(q.url,'http://x');if(u.pathname.startsWith('/api/'))return await api(q,r,u);
    if(q.method!='GET'&&q.method!='HEAD'){r.writeHead(405);return r.end()}
    const v=WEG[u.pathname.toLowerCase().replace(/\/$/,'')];if(v){r.writeHead(302,{location:'/?v='+v,'cache-control':'no-store'});return r.end()}
    const f=path.join(PUB,u.pathname=='/'?'index.html':/^\/(apple-touch-icon(-precomposed)?\.png|favicon\.ico)$/.test(u.pathname)?'icon-180.png':path.normalize(decodeURIComponent(u.pathname)));
    if(!f.startsWith(PUB+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404,{'content-type':'text/plain; charset=utf-8'});return r.end('Nicht gefunden')}
    const e=path.extname(f);if(u.pathname.startsWith('/store/'))r.setHeader('access-control-allow-origin','*');r.writeHead(200,{'content-type':TYPES[e]||'application/octet-stream','cache-control':e=='.woff2'||e=='.png'?'public, max-age=604800':'no-cache'});q.method=='HEAD'?r.end():fs.createReadStream(f).pipe(r)}
  catch(e){if(!r.headersSent)json(r,typeof e=='number'?e:e instanceof URIError?400:500,{});if(typeof e!='number')console.error(e)}
}).listen(PORT,()=>console.log('Mamageddon läuft auf Port '+PORT));
