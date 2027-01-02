exec(open('/home/claude/v11/patch20.py').read())
# ===== Phase 2: Sprueche, Mimik, Wochenaufgaben, Mamas Kleider, Vorschau, Laenderwertung =====
def zw(a,b,f): # Bereich [a,b) umschreiben
    global s
    i=s.index(a);j=s.index(b,i+1);s=s[:i]+f(s[i:j])+s[j:]
def ers(t,o,n,z=None):
    c=t.count(o);assert c and (z is None or c==z),(o,c);return t.replace(o,n)

# --- 1. Sprueche: drittes Feld = Sprache (b Bosnisch, h Kroatisch, s Serbisch), leer = ueberall gleich
zw("// Mamas Sprueche: Original","function mama_(",lambda t:r'''// Mamas Sprueche: Original, Uebersetzung, Sprache (b, h, s; leer = ueberall gleich). Die freiwillige Flagge waehlt die passende Fassung.
const MAMA={
  los:[['Ruke k sebi!','Hände weg!'],['Samo ti dođi!','Komm du nur!'],['Nema ništa do ručka!','Vor dem Essen gibts nichts!'],['Vidim ja tebe!','Ich sehe dich!'],['Prvo operi ruke!','Zuerst Hände waschen!'],['Brojim do tri!','Ich zähle bis drei!'],['To je za goste!','Das ist für die Gäste!'],['Nemoj da ustajem!','Zwing mich nicht aufzustehen!'],['Izuj se na vratima!','Schuhe aus an der Tür!']],
  serie:[['Tako ti i treba!','Geschieht dir recht!'],['Imam ja još papuča!','Ich hab noch mehr Finken!'],['Imam ja oči i na leđima!','Ich hab auch hinten Augen!'],['Ovu si zaslužio!','Den hast du verdient!'],['Još jedna, za sreću!','Noch einer, als Glücksbringer!'],['Nije mama od jučer!','Mama ist nicht von gestern!','bh'],['Nije mama od juče!','Mama ist nicht von gestern!','s'],['Sad ćeš ti vidjeti!','Jetzt kannst du was erleben!','bh'],['Sad ćeš ti videti!','Jetzt kannst du was erleben!','s']],
  weg:[['Jesam li rekla da ne diraš?!','Hab ich nicht gesagt: Finger weg?!'],['Čekaj dok ti otac dođe!','Warte, bis dein Vater kommt!'],['Nisam ja vaša sluškinja!','Ich bin nicht eure Dienerin!'],['Sve moram sama!','Alles muss ich allein machen!'],['Od jutra sam na nogama!','Seit dem Morgen bin ich auf den Beinen!'],['Kao da hranim vojsku!','Als würde ich eine Armee füttern!'],['E, sad je dosta!','So, jetzt reichts!'],['Ja kuham, a vi kradete!','Ich koche, und ihr klaut!','bh'],['Ja kuvam, a vi kradete!','Ich koche, und ihr klaut!','s'],['Tko je to pojeo?!','Wer hat das gegessen?!','h'],['Ko je to pojeo?!','Wer hat das gegessen?!','bs']],
  knapp:[['Ostavite bar nešto!','Lasst wenigstens etwas übrig!'],['Što ću dati gostima?!','Was geb ich jetzt den Gästen?!','h'],['Šta ću dati gostima?!','Was geb ich jetzt den Gästen?!','bs']],
  daneben:[['Vrati se ovamo!','Komm sofort zurück!'],['To je bila samo opomena!','Das war nur eine Warnung!'],['Stani mirno!','Halt still!'],['Ne bježi kad ti govorim!','Lauf nicht weg, wenn ich rede!','bh'],['Ne beži kad ti govorim!','Lauf nicht weg, wenn ich rede!','s'],['Gdje ćeš?!','Wohin willst du?!','bh'],['Gde ćeš?!','Wohin willst du?!','s']],
  gold:[['Evo ti zlatna!','Da hast du einen goldenen!'],['Ova je za nedjelju!','Der ist für sonntags!','bh'],['Ova je za nedelju!','Der ist für sonntags!','s']],
  kafana:[['To je tvoj posao, ha?!','Das ist also deine Arbeit?!'],['Kući! Odmah!','Nach Hause! Sofort!'],['Ručak se hladi!','Das Essen wird kalt!'],['Samo jedno piće, je li?!','Nur ein Glas, ja?!'],['Djeca te čekaju!','Die Kinder warten auf dich!','bh'],['Deca te čekaju!','Die Kinder warten auf dich!','s']],
  froh:[['Ajde, svi za stol!','So, alle an den Tisch!','h'],['Ajde, svi za sto!','So, alle an den Tisch!','bs'],['Ima još u loncu!','Es hat noch im Topf!'],['Ponesi i za sutra!','Nimm auch etwas für morgen mit!'],['Tako se brani burek!','So verteidigt man Burek!'],['Jesi li jeo? Jedi još malo!','Hast du gegessen? Iss noch ein bisschen!'],['Jedi, propast će!','Iss, sonst wird es schlecht!','bh'],['Jedi, propašće!','Iss, sonst wird es schlecht!','s'],['Tko nije gladan, dobije još!','Wer keinen Hunger hat, bekommt noch mehr!','h'],['Ko nije gladan, dobije još!','Wer keinen Hunger hat, bekommt noch mehr!','bs'],['Zatvori prozor, propuh je!','Mach das Fenster zu, es zieht!','h'],['Zatvori prozor, promaja je!','Mach das Fenster zu, es zieht!','bs'],['Mama uvijek sve vidi.','Mama sieht immer alles.','bh'],['Mama uvek sve vidi.','Mama sieht immer alles.','s']],
  rekord:[['Nazovi tetku, neka čuje!','Ruf die Tante an, sie soll es hören!'],['Eto, to je moje dijete!','Na also, das ist mein Kind!','bh'],['Eto, to je moje dete!','Na also, das ist mein Kind!','s'],['Pričat ću cijelom selu!','Das erzähl ich dem ganzen Dorf!','bh'],['Pričaću celom selu!','Das erzähl ich dem ganzen Dorf!','s']],
  traurig:[['Nisam ljuta. Samo razočarana.','Ich bin nicht wütend. Nur enttäuscht.'],['Sutra ponovo. I jače.','Morgen nochmals. Und fester.'],['Ništa, ništa. Kuhat ću opet.','Schon gut. Dann koche ich halt nochmals.','bh'],['Ništa, ništa. Kuvaću opet.','Schon gut. Dann koche ich halt nochmals.','s'],['Dobro. Jedite kruh i sol.','Gut. Dann esst Brot und Salz.','h'],['Dobro. Jedite hljeb i so.','Gut. Dann esst Brot und Salz.','b'],['Dobro. Jedite hleb i so.','Gut. Dann esst Brot und Salz.','s'],['Nitko me ne sluša.','Niemand hört auf mich.','h'],['Niko me ne sluša.','Niemand hört auf mich.','bs'],['Za koga ja ovo kuham?','Für wen koche ich das eigentlich?','bh'],['Za koga ja ovo kuvam?','Für wen koche ich das eigentlich?','s']]};
// Jeder Spruch kommt erst wieder, wenn alle anderen dran waren. Ohne Flagge mischen sich die Sprachen, aber nie derselbe Spruch zweimal.
const BEUTEL={};
function spruch(k){const f={BA:'b',ME:'b',HR:'h',RS:'s'}[T.land]||'',B=BEUTEL[k]||(BEUTEL[k]={a:[],l:'',f});if(!B.a.length||B.f!=f){const je={};for(const q of MAMA[k])if(!q[2]||!f||q[2].includes(f))(je[q[1]]=je[q[1]]||[]).push(q);B.f=f;B.a=Object.values(je).map(v=>v[Math.random()*v.length|0]).sort(()=>Math.random()-.5);if(B.a.length>1&&B.a[B.a.length-1][1]==B.l)B.a.unshift(B.a.pop())}const q=B.a.pop();B.l=q[1];return q}
''')
r("const a=MAMA[k].filter(q=>q!=S.sayL),q=a[Math.random()*a.length|0];S.sayL=q;","const q=spruch(k);")
r("const q=pick(MAMA[win?'froh':'traurig']),b=document","const q=spruch(win=='rekord'?'rekord':win?'froh':'traurig'),b=document")
r("quote(win);\n  $('again').textContent='Nochmals'","quote(win&&old&&neu?'rekord':win);\n  $('again').textContent='Nochmals'")
r("const more=win&&S.i<N-1;$('again')","if(rec&&(win||S.endless)&&S.pts>3000&&Math.random()<.6)quote('rekord');const more=win&&S.i<N-1;$('again')")
s=s.replace("mama_('weg',.8);hud","mama_(S.buf==1?'knapp':'weg',.8);hud").replace("mama_(kaf()?'kafana':'weg',.8);hud","mama_(kaf()?'kafana':S.buf==1?'knapp':'weg',.8);hud")
r("S.ammo[i]--;S.throws++;","S.ammo[i]--;S.throws++;if(i==3){S.gold++;if(!kaf())mama_('gold',.6)}")

# --- 2. Mimik: vier Gesichter beim Treffer, Schreck bei den anderen, Mama erschrickt oder ist stolz
def mimik(t):
    a=t.index("  if(hit){for(const e of[-3,12])");b=t.index("\n  else{if(blink)",a)
    t=t[:a]+r'''  if(hit){const F=o.face||0;if(F==1)for(const e of[-3,12]){el(c,e,-2,7.500,8.500,'#fff');c.beginPath();for(let q=0;q<11;q+=.5){const w=q*.55;c.lineTo(e+Math.cos(q)*w,-2+Math.sin(q)*w)}c.lineWidth=2;c.strokeStyle=INK;c.stroke()}
    else if(F==2){ln(c,[[-8,-7],[1,-2],[-8,3]],3,INK);ln(c,[[17,-7],[8,-2],[17,3]],3,INK);for(const e of[-9,19]){const u=calm?.4:(S.clock*2+e)%1;el(c,e,4+u*16,3,4.500,'#8fd3ff')}}
    else if(F==3)for(const e of[-3,13]){el(c,e,-3,8,10,'#fff');el(c,e,-3,2,2.500,INK);ln(c,[[e-5,-17],[e+5,-18]],3,d.hair)}
    else for(const e of[-3,12]){ln(c,[[e-4,-6],[e+4,2]],3,INK);ln(c,[[e+4,-6],[e-4,2]],3,INK)}
    if(F==2){c.beginPath();c.moveTo(-3,17);c.quadraticCurveTo(1,9,5,14);c.quadraticCurveTo(9,19,14,12);c.lineWidth=3.500;c.strokeStyle='#7a1f2c';c.lineCap='round';c.stroke()}else{el(c,5,13,F==3?8:6,F==3?9:7,'#7a1f2c');el(c,6,16,4,3,'#f08a94')}}
  else if(o.angst){for(const e of[-3,13]){el(c,e,-3,7.500,9,'#fff');el(c,e-1,-2,2.400,3,INK)}ln(c,[[-9,-15],[0,-18]],3,d.hair);ln(c,[[10,-18],[19,-15]],3,d.hair);el(c,6,13,5,6,'#7a1f2c');const u=calm?.3:S.clock*1.5%1;el(c,-18,-16+u*14,2.800,4,'#8fd3ff')}'''+t[b:]
    return t
zw("function person(c,k,x,y,s,o)","\nfunction hen(",mimik)
r("hands:e.pants||tab()&&e.peek,","hands:e.pants||tab()&&e.peek,face:e.face,angst:e.angst>0,")
r("if(!big||e.hp<=0){e.hit=.001;e.fall=0;","for(const o of S.ents)if(o!=e&&!o.hit&&thief(o)&&Math.abs(o.x-e.x)<130)o.angst=.9;if(!big||e.hp<=0){e.hit=.001;e.fall=0;e.face=Math.random()*4|0;")
r("e.up=Math.max(0,(e.up||0)-dt);","e.up=Math.max(0,(e.up||0)-dt);e.angst=Math.max(0,(e.angst||0)-dt);")
def gesicht(t):
    t=ers(t,"const happy=mood=='froh';","""const happy=mood=='froh';
  if(mood=='schock'){for(const e of[-14,14]){el(c,e,2,10,12,'#fff');el(c,e,3,3,3.600,INK);ln(c,[[e-8,-15],[e+8,-15]],5,'#4a2115')}el(c,0,26,8,10,'#7a1f2c');el(c,0,31,5,4,'#f08a94')}else
  if(mood=='stolz'){for(const e of[-14,14]){el(c,e,4,8.500,6,'#fff');el(c,e+2,4,4,4,INK);c.fillStyle=skin;c.fillRect(e-10,-5,20,6)}ln(c,[[-24,-4],[-5,-3]],5.500,'#4a2115');ln(c,[[6,-12],[24,-14]],5.500,'#4a2115');c.beginPath();c.moveTo(-10,24);c.quadraticCurveTo(4,31,16,19);c.lineWidth=4.500;c.strokeStyle='#8a2433';c.lineCap='round';c.stroke()}else""",1)
    t=ers(t,"'#ff8fb0'","M.w[0]",1);t=ers(t,"'#c94f7c'","M.w[1]",2)
    return t.replace("function mug(c,a,mood){ // Mamas Gesicht, Mitte 0,0, Radius ca. 40. a = Wut 0..1","function mug(c,a,mood){const M=kleid(); // Mamas Gesicht, Mitte 0,0, Radius ca. 40. a = Wut 0..1")
zw("function mug(c,a,mood)","\nfunction poster(",gesicht)
r("(S.look||S.glad>0)&&S.red<=0?'froh':'')}","S.red>.2?'schock':S.look||S.glad>0?S.combo>=5?'stolz':'froh':'')}")

# --- 3. Mamas Kleider: reine Optik, mit Muenzen oder durch Spielen
def kl(t,kopf):
    t=ers(t,"'#d93b74'","M.k");t=ers(t,"'#ffd98a'","M.p");t=ers(t,"'#fff6ec'","M.s");return t.replace(kopf,kopf+"const M=kleid();",1)
zw("function poster(c,x,y,k,mood)","\nfunction mama(c)",lambda t:kl(t,"function poster(c,x,y,k,mood){"))
zw("\nfunction mama(c)","/* ---------- Ton",lambda t:kl(t,"function mama(c){").replace("'#ff8fb0'","M.w[0]"))
r("const muster=(c,k)=>","""// k Kleid, p Punkte, s Schuerze, w Lockenwickler. pr = Muenzen, sonst durch Spielen (ok), nie fuer Geld
const KLEIDER=[
  {id:'',n:'Original',k:'#d93b74',p:'#ffd98a',s:'#fff6ec',w:['#ff8fb0','#c94f7c']},
  {id:'markt',n:'Markttag',pr:120,k:'#2f6fe0',p:'#ffffff',s:'#fff1c9',w:['#8fd3ff','#3f7fb5']},
  {id:'garten',n:'Garten',pr:250,k:'#3f9a55',p:'#ffe66b',s:'#fff6ec',w:['#ffd23f','#b98a12']},
  {id:'nachtk',n:'Kafana-Nacht',pr:500,k:'#2b1230',p:'#ffd23f',s:'#8d2f5c',w:['#ffd23f','#b98a12']},
  {id:'dorf',n:'Dorffest',will:'25 Sterne',ok:()=>total()>=25,k:'#fff6ec',p:'#d8243a',s:'#d8243a',w:['#ff6b5e','#a3202a']},
  {id:'chefin',n:'Chefin',will:'3 Stempel',ok:()=>T.wo.st>=3,k:'#5b2a86',p:'#d9b8ff',s:'#ffd23f',w:['#d9b8ff','#7d52b0']},
  {id:'gold',n:'Goldmama',will:'alle 51 Sterne',ok:()=>total()>=N*3,k:'#f0b429',p:'#fffbe0',s:'#fffbe0',w:['#ffe9a0','#c98a12']}];
let tryK=null;const kleid=()=>KLEIDER.find(q=>q.id==(tryK??T.kleid))||KLEIDER[0], hatK=k=>!k.id||T.kown.includes(k.id)||!!k.ok?.();
const muster=(c,k)=>""")
r("tut:0,hilf:0,snd:true,mus:true}; //","tut:0,hilf:0,kleid:'',kown:[],wo:{w:0,z:[0,0,0],c:[0,0,0],b:0,st:0},snd:true,mus:true}; //")
r("T.hilf=d.hilf?1:0;","T.hilf=d.hilf?1:0;T.kown=[...new Set(Array.isArray(d.kown)?d.kown:[])].filter(i=>KLEIDER.some(q=>q.id==i&&q.pr));T.kleid=KLEIDER.some(q=>q.id==d.kleid)?d.kleid:'';if(d.wo&&Array.isArray(d.wo.z)&&Array.isArray(d.wo.c))T.wo={w:num(d.wo.w,1e5),z:[0,1,2].map(i=>num(d.wo.z[i],1e6)),c:[0,1,2].map(i=>d.wo.c[i]?1:0),b:d.wo.b?1:0,st:num(d.wo.st,9999)};")
r("if(!T.id)T.id=neuId();","if(!hatK(kleid()))T.kleid='';if(!T.id)T.id=neuId();")
# Vorschau direkt an Mama
r('<button id="tD" aria-pressed="false">Designs</button></div>','<button id="tD" aria-pressed="false">Designs</button><button id="tK" aria-pressed="false">Mama</button></div>')
r('<div class="seg two" id="shT">','<div class="seg" id="shT" style="margin-top:0">')
r('<div id="pD" hidden><p class="coin" id="wal"></p>','<div id="pD" hidden><canvas id="vor" width="788" height="340" role="img" aria-label="Vorschau: Mama mit ihren Finken"></canvas><p class="coin" id="wal"></p>')
r("#skB{margin-top:10px;","#vor{width:100%!important;height:auto!important;aspect-ratio:788/340;border-radius:16px;margin-bottom:10px!important}@media(min-height:600px){#vor{position:sticky!important;top:0;z-index:2}}#sk canvas{max-width:100%;height:auto}#sk button{min-width:0;overflow-wrap:anywhere}#wA_ small{display:block;font:700 13px/1.3 Nunito,sans-serif}#skB{margin-top:10px;")
zw("let pickS='';","function shoesFrom(",lambda t:r'''let pickS='',pickK='',reiter='m';
function vorschau(){const v=$('vor'),c=v.getContext('2d'),sk=SKINS.find(q=>q.id==pickS)||null;c.setTransform(2,0,0,2,0,0);c.fillStyle='#1f7478';c.fillRect(0,0,394,170);c.fillStyle='#248388';for(let i=0;i<8;i++){c.beginPath();c.moveTo(110,120);c.arc(110,120,420,i*.785,i*.785+.39);c.fill()}
  tryOn=pickS||'-';tryK=pickK;poster(c,104,176,.86,'start');
  const m=LOAD();for(let i=7;i>0;i--){const t=1-i*.085,x=mix(200,318,t),y=78-Math.sin(t*2.6)*36+14;c.globalAlpha=sk?.85-i*.09:.4-i*.04;const f=sk?sk.trail[(i-1)%sk.trail.length]:'#fff';if(sk?.tstar){const a=[];c.beginPath();for(let q=0;q<10;q++){const w=q*.6283-1.57,g=q%2?4:9;c.lineTo(x+Math.cos(w)*g,y+Math.sin(w)*g)}c.closePath();P(c,f)}else el(c,x,y,15-i,12-i*.9,f)}c.globalAlpha=1;
  shoe(c,m[0],326,72,1.5,-.35,sk);shoe(c,m[1],246,140,.95,0,sk);shoe(c,m[2],336,140,.95,0,sk);tryOn='';tryK=null}
function designs(){const K=reiter=='k';$('wal').innerHTML=COIN;const w=document.createElement('span');w.textContent=`${fmt(T.coins)} Münzen`;$('wal').append(w);const b=$('skB');
  const mk=(id,n,own,on,an,bild,k,wahl)=>{const b=document.createElement('button'),t=document.createElement('small');b.id=(K?'K':'D')+(id||'0');b.setAttribute('aria-pressed',an);b.className=on?'in':'';if(own)t.textContent=on?'Aktiv':'Gehört dir';else if(k.pr){t.innerHTML=COIN;t.append(fmt(k.pr))}else t.textContent=k.will;b.append(bild,n,t);b.onclick=()=>{wahl();designs()};return b};
  const kv=k=>{const c=document.createElement('canvas');c.width=222;c.height=138;const q=c.getContext('2d');q.scale(1.5,1.5);tryK=k.id;q.translate(74,52);q.scale(.92,.92);mug(q,.1,'froh');tryK=null;return c};
  if(K){$('sk').replaceChildren(...KLEIDER.map(k=>mk(k.id,k.n,hatK(k),T.kleid==k.id,pickK==k.id,kv(k),k,()=>pickK=k.id)));const k=KLEIDER.find(q=>q.id==pickK),own=hatK(k),on=T.kleid==k.id,zu=k.pr&&T.coins<k.pr;
    b.disabled=on||!own&&(!k.pr||zu);b.textContent=on?'Wird getragen':own?'Anziehen':!k.pr?`Gibts für ${k.will}`:zu?`Noch ${fmt(k.pr-T.coins)} Münzen`:`Für ${fmt(k.pr)} holen`;$('skN').textContent='Kleid, Schürze und Lockenwickler. Nur fürs Auge, Mama wirft genau gleich.';
    b.onclick=()=>{audio();if(!hatK(k)){if(!k.pr||T.coins<k.pr)return;T.coins-=k.pr;T.kown.push(k.id);SFX.gold()}T.kleid=k.id;save();designs()}}
  else{$('sk').replaceChildren(mk('','Original',true,!T.skin,!pickS,shoeCv(T.load[0],1,null),null,()=>pickS=''),...SKINS.map(k=>mk(k.id,k.n,T.own.includes(k.id),T.skin==k.id,pickS==k.id,shoeCv(T.load[0],1,k),k,()=>pickS=k.id)));const k=SKINS.find(q=>q.id==pickS),own=!k||T.own.includes(k.id);
    b.disabled=own?T.skin==pickS:T.coins<k.pr;b.textContent=own?T.skin==pickS?'Wird getragen':'Anziehen':T.coins<k.pr?`Noch ${fmt(k.pr-T.coins)} Münzen`:`Für ${fmt(k.pr)} holen`;$('skN').textContent='Ein Design gilt für alle deine Finken. Es ändert nur das Aussehen, nicht die Wurfkraft.';
    b.onclick=()=>{audio();if(!own){if(T.coins<k.pr)return;T.coins-=k.pr;T.own.push(k.id);SFX.gold();ev('kauf',SKINS.indexOf(k)+1)}T.skin=pickS;save();designs();rack();gcSync()}}
  vorschau()}
function shTab(d){reiter=d===true?'d':d||'m';const m=reiter=='m';$('pM').hidden=!m;$('pD').hidden=m;for(const[i,q]of[['tM','m'],['tD','d'],['tK','k']])$(i).setAttribute('aria-pressed',q==reiter);pickS=T.skin;pickK=T.kleid;if(reiter=='d'){const k=SKINS.find(k=>!T.own.includes(k.id)&&k.pr<=T.coins);if(k)pickS=k.id}if(!m)designs();$('shoes').firstElementChild.scrollTop=0}
''')
r("$('tD').onclick=()=>shTab(true);","$('tD').onclick=()=>shTab(true);$('tK').onclick=()=>shTab('k');")

# --- 4. Wochenaufgaben: freiwillig, drei pro Woche, fuer alle gleich
r("const COIN='<svg","""const WOCHE=()=>Math.floor((dayNo(today())+3)/7); // Montag bis Sonntag, Schweizer Zeit
// n Ziel, m Muenzen, z Zuwachs pro Runde; max = bester Wert einer einzelnen Runde zaehlt
const AUFG=[[
  {t:'Triff 80 Diebe',n:80,m:25,z:()=>S.hits},{t:'Spiel 12 Runden',n:12,m:25,z:()=>1},{t:'Triff 8-mal mehrere auf einmal',n:8,m:30,z:()=>S.dop}],[
  {t:'Lande 15 Kurventreffer',n:15,m:30,z:()=>S.got},{t:'Wirf 6 Goldfinken',n:6,m:30,z:()=>S.gold},{t:'Schaff eine 8er-Serie',n:8,m:35,max:1,z:()=>S.maxC},{t:'Triff 4 Überraschungsgäste',n:4,m:35,z:()=>S.gast}],[
  {t:'Spiel an 4 Tagen die Tagesrunde',n:4,m:40,z:()=>S.daily&&S.neuTag?1:0},{t:'Gewinn 2 Levels ohne Verlust',n:2,m:40,z:win=>!S.daily&&!S.endless&&win&&S.buf==S.max?1:0},{t:'Hol 5 Levelsiege',n:5,m:35,z:win=>!S.daily&&!S.endless&&win?1:0}]];
const aufg=w=>{const d=dice(w*7919);d();return AUFG.map(a=>a[d()*a.length|0])}, WB=50;
function wo_(){const w=WOCHE(),o=T.wo;if(o.w!=w){if(o.w){const a=aufg(o.w);let m=0;a.forEach((q,i)=>{if(!o.c[i]&&o.z[i]>=q.n)m+=q.m});if(!o.b&&a.every((q,i)=>o.z[i]>=q.n)){m+=WB;o.st++}T.coins=Math.min(1e6,T.coins+m)}T.wo={w,z:[0,0,0],c:[0,0,0],b:0,st:o.st};save()}return aufg(w)} // nicht Abgeholtes wird beim Wochenwechsel gutgeschrieben
const wFertig=()=>wo_().filter((q,i)=>T.wo.z[i]>=q.n).length, wOffen=()=>{const a=wo_(),o=T.wo;return a.some((q,i)=>o.z[i]>=q.n&&!o.c[i])};
function wZaehl(win){const neu=[];wo_().forEach((q,i)=>{const v=T.wo.z[i],x=q.z(win)||0;T.wo.z[i]=Math.min(q.n,q.max?Math.max(v,x):v+x);if(v<q.n&&T.wo.z[i]>=q.n)neu.push(q.t)});S.wNeu=neu}
function wUi(){const a=wo_(),o=T.wo,tage=7-((dayNo(today())+3)%7);$('wT').textContent=`Noch ${tage} ${tage==1?'Tag':'Tage'}. Am Montag kommen drei neue.`;
  $('wA_').replaceChildren(...a.map((q,i)=>{const l=document.createElement('li'),b=document.createElement('b'),p=document.createElement('progress'),k=document.createElement('button'),done=o.z[i]>=q.n;b.textContent=q.t;const sm=document.createElement('small');sm.textContent=q.m+' Münzen';b.append(sm);p.max=q.n;p.value=o.z[i];p.setAttribute('aria-label',q.t);k.className='s';k.disabled=!done||!!o.c[i];k.innerHTML=done&&!o.c[i]?COIN:'';k.append(o.c[i]?'Geholt':done?`+${q.m} holen`:`${o.z[i]} / ${q.n}`);if(done&&!o.c[i])k.classList.add('gelb');
    k.onclick=()=>{audio();if(o.c[i]||o.z[i]<q.n)return;o.c[i]=1;T.coins=Math.min(1e6,T.coins+q.m);SFX.gold();if(o.c.every(Boolean)&&!o.b){o.b=1;o.st++;T.coins=Math.min(1e6,T.coins+WB)}save();wUi()};l.append(b,p,k);return l}));
  $('wS').textContent=o.b?`Alle drei geschafft! Dafür gab es ${WB} Münzen und einen Wochenstempel.`:`Alle drei geschafft? Dann gibt es ${WB} Münzen und einen Wochenstempel dazu.`;const c=KLEIDER.find(k=>k.id=='chefin');$('wK').textContent=hatK(c)?`Du hast ${o.st} Wochenstempel. Das Kleid «Chefin» gehört dir.`:`Stempel: ${o.st} von 3 bis zum Kleid «Chefin». Stempel verfallen nie.`}
const COIN='<svg""")
r("'end','teil'];","'end','teil','woche'];")
r('  <section class="over" id="levels" hidden>','''  <section class="over" id="woche" hidden><div class="card"><div class="top"><h2>Diese Woche</h2><button class="s" data-go="start">Zurück</button></div>
    <p class="sub" id="wT"></p><ul id="wA_"></ul><p class="note" id="wS"></p><p class="note" id="wK"></p></div></section>
  <section class="over" id="levels" hidden>''')
r('    <ul id="rek"','    <button class="s breit" id="bWo" hidden></button>\n    <ul id="rek"')
r("#vor{width","#wA_{margin:10px 0 0;gap:8px}#wA_ li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;align-items:center;padding:10px 12px;border-radius:14px;background:#ffece2}#wA_ b{font-size:16px;line-height:1.2;color:var(--ink)}#wA_ progress{grid-row:2;width:100%;height:12px;appearance:none;-webkit-appearance:none;border:0;border-radius:6px;overflow:hidden;background:#f3cdbb}#wA_ progress::-webkit-progress-bar{background:#f3cdbb}#wA_ progress::-webkit-progress-value{background:#e29b00;border-radius:6px}#wA_ progress::-moz-progress-bar{background:#e29b00}#wA_ .s{grid-column:2;grid-row:1/3;min-width:96px;padding:6px 10px;font-size:15px;display:flex;gap:5px;align-items:center;justify-content:center}#wA_ svg{width:20px;height:20px}#wA_ .gelb{background:var(--sun)}#bWo{position:relative;min-height:44px}#bWo.neu::after{content:'';position:absolute;top:5px;right:8px;width:12px;height:12px;border-radius:50%;background:#e8251a;border:2px solid #fff}#tabs{grid-template-columns:repeat(4,minmax(0,1fr))}#vor{width")
r("$('bUe').hidden=!neu;","$('bUe').hidden=!neu;$('bWo').hidden=neu;$('bWo').textContent=`Wochenaufgaben: ${wFertig()} von 3`;$('bWo').classList.toggle('neu',wOffen());")
r("$('bSh').onclick=()=>shoesFrom('start');","$('bSh').onclick=()=>shoesFrom('start');$('bWo').onclick=()=>{audio();wUi();show('woche')};")
r("Object.assign(S,{t:0,pts:0,combo:0,","Object.assign(S,{maxC:0,dop:0,gast:0,gold:0,neuTag:0,wNeu:[],t:0,pts:0,combo:0,")
r("const n=S.combo;S.combo++;S.hits++;","const n=S.combo;S.combo++;S.hits++;S.maxC=Math.max(S.maxC,S.combo);")
r("if(++g.n>1){","if(++g.n>1){if(g.n==2)S.dop++;")
r("e.hit=.001;e.fall=0;const p=Math.round(d.pts","S.gast++;e.hit=.001;e.fall=0;const p=Math.round(d.pts")
r("same?'':'Tagesbonus');save();","same?'':'Tagesbonus');S.neuTag=!same;wZaehl(win);save();")
r("else earn(3);if(win)S.fails=0;save();","else earn(3);if(win)S.fails=0;wZaehl(win);save();")
r("function share(){","const wTxt=()=>{if(S.wNeu?.length){const p=document.createElement('b');p.className='wn';p.textContent='Wochenaufgabe geschafft: '+S.wNeu.join(', ')+'. Hol die Münzen im Menü!';$('txt').append(' ',p)}};\nfunction share(){")
s=s.replace("$('nick2').value='';show('end');\n","$('nick2').value='';wTxt();show('end');\n").replace("if(rec)send();show('end')}","if(rec)send();wTxt();show('end')}").replace("$('txt').textContent=`Heute Platz ${q.me.rank} von ${q.n}. `+base}","$('txt').textContent=`Heute Platz ${q.me.rank} von ${q.n}. `+base,wTxt()}")
assert s.count('wTxt()')==4-0 or s.count('wTxt()')==3,s.count('wTxt()')
r(".lnk{background",".wn{display:block;margin-top:4px;color:#8a5a00}.lnk{background")

# --- 5. Laenderwertung der Woche
r('<button id="tL" aria-pressed="false">Levels</button></div>','<button id="tL" aria-pressed="false">Levels</button><button id="tW" aria-pressed="false">Länder</button></div>')
r("async function board(){for(const[i,w]of[['tH','heute'],['tE','endlos'],['tL','levels']])","""async function laender(){const note=t=>$('bn').textContent=t;famUi();$('fam').hidden=$('wo').hidden=$('nm').hidden=$('me').hidden=$('zeig').hidden=true;$('list').replaceChildren();if(!API){note('Die Länderwertung gibt es in der Web-App.');return}note('Wird geladen…');
  try{await send();const d=await call('/laender');if(which!='laender')return;const nm=c=>LAND.find(l=>l[0]==c)?.[1]||c;$('list').replaceChildren(...d.top.map((q,i)=>{const l=document.createElement('li');if(q.land==T.land)l.className='me';for(const[t,v]of[['b',i+1+'.'],['span',flag(q.land)+' '+nm(q.land)],['b',fmt(q.score)]]){const e=document.createElement(t);e.textContent=v;l.append(e)}return l}));
    note((d.vor?`Letzte Woche gewann ${flag(d.vor)} ${nm(d.vor)}. `:'')+(d.top.length?'':'Diese Woche hat noch niemand gespielt. ')+'Pro Tag zählen die fünf besten Tagesrunden jedes Landes, von Montag bis Sonntag. '+(T.land&&T.land!='XX'?T.name?'':'Mit einem Spitznamen hilfst du deinem Land.':'Wähl bei deinem Spitznamen eine Flagge, dann hilfst du deinem Land.'))}catch{note('Keine Verbindung. Versuch es nochmals.')}}
async function board(){$('tW').setAttribute('aria-pressed',which=='laender');for(const[i,w]of[['tH','heute'],['tE','endlos'],['tL','levels']])""")
r("$(i).setAttribute('aria-pressed',which==w);const own=","$(i).setAttribute('aria-pressed',which==w);if(which=='laender')return laender();const own=")
r("$('tL').onclick=()=>{which='levels';board()};","$('tL').onclick=()=>{which='levels';board()};$('tW').onclick=()=>{which='laender';board()};")
r("window.papuca={","window.papuca={spruch,BEUTEL,KLEIDER,AUFG,aufg,wo_,wZaehl,WOCHE,mug,poster,person,")
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
