exec(open('/home/claude/v11/patch19.py').read())
# ===== Rekordkarte: zwei Formate, Schwierigkeit, Flagge, Link zu games.sumaro.me =====
r("const neuId=()=>","const SEITE='https://games.sumaro.me/mamageddon/', SEITE_K='games.sumaro.me/mamageddon';\nconst neuId=()=>")
a=s.index("function card(){const v=");b=s.index("function cardFile(){")
s=s[:a]+r'''function card(hoch){const v=document.createElement('canvas'),c=v.getContext('2d'),A=1080,B=hoch?1920:1350,o=hoch?{t:330,l:452,c:545,p:720,u:838,k:4.3,h:1585,q:1345,a:1545,f:1640}:{t:100,l:200,c:282,p:425,u:528,k:3.05,h:1185,q:1040,a:1195,f:1280};v.width=A;v.height=B;const win=S.win||S.endless||S.daily;
  c.fillStyle=win?'#1f7478':'#c3261f';c.fillRect(0,0,A,B);c.save();c.translate(540,B*.62);c.fillStyle=win?'#248388':'#d8453e';for(let i=0;i<14;i++){c.beginPath();c.moveTo(0,0);c.arc(0,0,1700,i*Math.PI/7,i*Math.PI/7+Math.PI/14);c.fill()}c.restore();
  const F=z=>z+'px "Titan One",Nunito,sans-serif',t=(s,x,y,z,col,max=980)=>{c.font=F(z);const w=c.measureText(s).width;if(w>max){z*=max/w;c.font=F(z)}c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=z*.24;c.strokeStyle=INK;c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y)};
  poster(c,520,o.h,o.k,win?'win':'lose');const y0=o.q-110,g=c.createLinearGradient(0,y0,0,y0+170);g.addColorStop(0,'#2b123000');g.addColorStop(1,INK);c.fillStyle=g;c.fillRect(0,y0,A,B-y0);
  t('MAMAGEDDON',540,o.t,112,'#ffd23f');t(S.daily?'Heute: '+S.day.n:S.endless?'Endlos-Modus':`Level ${S.i+1}: ${L().n}`,540,o.l,52,'#fff');
  // Schwierigkeit und freiwillige Flagge
  const ch=[S.daily?'60 Sekunden':DIFF[S.diff].n];if(T.land)ch.push(flag(T.land)+' '+LAND.find(l=>l[0]==T.land)[1]);c.font='900 36px Nunito,sans-serif';const w=ch.map(s=>c.measureText(s).width+52);let x=540-(w.reduce((a,b)=>a+b,0)+(ch.length-1)*16)/2;ch.forEach((s,i)=>{rr(c,x,o.c-32,w[i],64,32,INK);c.fillStyle='#fff6ec';c.textAlign='center';c.textBaseline='middle';c.fillText(s,x+w[i]/2,o.c+2);x+=w[i]+16});
  const fl=['Das Buffet ist leer!',win?'':fmt(S.pts)+' Punkte'];if(win){t(fmt(S.pts),540,o.p,178,'#fff');t('Punkte',540,o.u,54,'#fff')}else{t(fl[0],540,o.p-25,92,'#fff');t(fl[1],540,o.u-22,60,'#ffd23f')}
  const q=$('mq'),a=q.firstChild?.textContent||'',b=q.querySelector('small')?.textContent||'';
  if(a){let z=60;c.font=F(z);let w=c.measureText(a).width;if(w>860){z*=860/w;w=860}c.font='900 38px Nunito,sans-serif';w=Math.max(w,Math.min(860,c.measureText(b).width))+90;c.save();c.translate(540,o.q);c.rotate(-.02);rr(c,-w/2-8,-88,w+16,176,46,INK);rr(c,-w/2,-80,w,160,40,'#fff');c.textAlign='center';c.textBaseline='middle';c.fillStyle='#c3261f';c.font=F(z);c.fillText(a,0,-22);c.fillStyle=INK;c.font='900 38px Nunito,sans-serif';c.fillText(b,0,42,860);c.restore()}
  t(win?(T.name?`Schlägst du ${T.name}?`:'Schlag mich, wenn du kannst!'):'Mach es besser als ich!',540,o.a,66,'#ffd23f');c.font='900 42px Nunito,sans-serif';c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';c.fillText(SEITE_K,540,o.f);return v}
'''+s[b:]
a=s.index("function cardFile(){");b=s.index("const thief=",a)
s=s[:a]+r'''// Teilen: Bild liegt schon bereit, damit der Fingertipp das Teilen-Menue sofort oeffnet
let TK=null,tkH=true;
const shareText=()=>{const t=S.daily?`Ich habe heute bei Mamageddon ${fmt(S.pts)} Punkte geholt (${S.day.n}). Schlag mich, wenn du kannst!`:S.endless?`Ich habe als Mama ${fmt(S.pts)} Punkte im Endlos-Modus geholt. Schaffst du mehr?`:S.win?`Ich habe Level ${S.i+1} bei Mamageddon mit ${fmt(S.pts)} Punkten geschafft. Schaffst du mehr?`:`Onkel & Co. haben mir bei Mamageddon das Buffet leergefressen. Hilf Mama!`;
  const sp=self.PAPUCA_SITE||(API?location.origin:'');return{text:t,url:S.daily&&sp?`${sp}/?d=${S.day.d}&p=${S.pts}&n=${encodeURIComponent(T.name||'Mama')}`:SEITE}}; // Herausforderung fuehrt direkt ins Spiel, sonst geht es kaputt
function karte(){const d=card(tkH).toDataURL('image/jpeg',.9),b=atob(d.split(',')[1]),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);TK={d,f:new File([u],tkH?'Mamageddon-Story.jpg':'Mamageddon.jpg',{type:'image/jpeg'})};$('tkI').src=d;$('tkI').alt=`Rekordkarte: ${fmt(S.pts)} Punkte`;$('tkS').setAttribute('aria-pressed',tkH);$('tkC').setAttribute('aria-pressed',!tkH);$('tkT').textContent=tkH?'Hochformat für Instagram und TikTok':'Für WhatsApp und andere Chats'}
function share(){$('tkN').textContent='';karte();document.fonts?.ready?.then?.(()=>{if(S.card=='teil')karte()});show('teil')}
async function teilen(){ev('teilen');const{text,url}=shareText(),alles=text+' '+url,sag=m=>$('tkN').textContent=m,kopie=()=>navigator.clipboard.writeText(alles).then(()=>sag('Text und Link kopiert.'),()=>sag('Teilen geht hier nicht. Speichere das Bild.'));
  if(NAT?.Share){try{if(NAT.Filesystem){const r=await NAT.Filesystem.writeFile({path:TK.f.name,data:TK.d.split(',')[1],directory:'CACHE'});await NAT.Share.share({text:alles,files:[r.uri]})}else await NAT.Share.share({text,url})}catch{}return}
  const m={files:[TK.f],text:alles};try{if(navigator.canShare?.(m))await navigator.share(m);else if(navigator.share)await navigator.share({text,url});else await kopie()}catch(e){if(e.name!='AbortError')await kopie()}}
function sichern(){const a=document.createElement('a');a.href=TK.d;a.download=TK.f.name;document.body.append(a);a.click();a.remove();$('tkN').textContent='Bild gespeichert.'}
'''+s[b:]
r("'pause','intro','end'];","'pause','intro','end','teil'];")
r('  <section class="over" id="end" hidden>','''  <section class="over" id="teil" hidden><div class="card"><div class="top"><h2>Rekordkarte</h2><button class="s" id="tkZ">Zurück</button></div>
    <div class="seg two" id="tkF"><button id="tkS" aria-pressed="true">Story</button><button id="tkC" aria-pressed="false">Chat</button></div>
    <img id="tkI" alt=""><p class="note" id="tkT" style="text-align:center"></p>
    <button class="go" id="tkG">Teilen</button><button class="s breit" id="tkB">Bild speichern</button><p class="note" id="tkN" aria-live="polite"></p></div></section>
  <section class="over" id="end" hidden>''')
r("$('e2').onclick=share;","$('e2').onclick=share;$('tkZ').onclick=()=>show('end');$('tkG').onclick=teilen;$('tkB').onclick=sichern;$('tkB').hidden=!!NAT;$('tkS').onclick=()=>{tkH=true;karte()};$('tkC').onclick=()=>{tkH=false;karte()};")
# Neue Spieler starten mit Zielhilfe, bestehende behalten ihre Einstellung
r("load();sndUi();","const frisch=!localStorage.getItem?.(KEY);load();if(frisch&&!total())T.hilf=1;sndUi();")
r("window.papuca={card,","window.papuca={uebung,card,")
r('<button class="go" id="play">','<button class="go" id="play" style="margin-top:12px">')
# Handy quer: kurzer Hinweis statt gequetschtem Menue, Spiel macht Pause
r('</style>','#quer{display:none}@media(orientation:landscape) and (max-height:480px) and (pointer:coarse){#quer{display:flex;position:fixed;inset:0;z-index:99;background:var(--night);color:#fff;align-items:center;justify-content:center;text-align:center;font:400 26px "Titan One",sans-serif;padding:24px}}</style>')
r('  <section class="over" id="teil" hidden>','  <div id="quer">Dreh dein Handy hoch. Mama braucht Platz zum Werfen!</div>\n  <section class="over" id="teil" hidden>')
r("const frisch=","self.matchMedia?.('(orientation:landscape) and (max-height:480px) and (pointer:coarse)').addEventListener?.('change',e=>{if(e.matches&&S.mode=='play'&&!S.tut)$('pz').click()});const frisch=")
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
