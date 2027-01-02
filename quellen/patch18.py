exec(open('/home/claude/test/patch17.py').read())
# Version 1.1: eindeutige Namen, Ranglisten nach Land und Familie, Geraete verbinden. Schreibt nur in die Kopie v11.
p='/home/claude/v11/quelle.html'
r('<ul id="list"></ul>','''<div class="seg" id="wo" role="group" aria-label="Wer zählt"><button id="wA" aria-pressed="true">Alle</button><button id="wL" aria-pressed="false">Mein Land</button><button id="wF" aria-pressed="false">Familie</button></div>
    <ul id="list"></ul>''')
r('<button class="s day" id="gc" hidden>','''<div id="fam" hidden><p class="code" id="famC" hidden></p>
      <div class="row two" id="famM" hidden><button class="s gelb" id="famE">Einladen</button><button class="s" id="famV">Verlassen</button></div>
      <div id="famN" hidden><button class="s day" id="famG">Familienrunde gründen</button><form class="nm cf" id="famF"><input id="famI" maxlength="8" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Code" aria-label="Code der Familienrunde"><button class="s">Beitreten</button></form></div></div>
    <button class="s day" id="gc" hidden>''')
r('<button class="s" id="del">Mich löschen</button></div>','''<button class="s" id="del">Mich löschen</button></div>
    <button class="s breit" id="vbB" hidden>Anderes Gerät verbinden</button>
    <div id="vb" hidden><p class="note" id="vbT"></p><p class="code" id="vbC" hidden></p><button class="s breit" id="vbG">Code für das andere Gerät zeigen</button>
      <form class="nm cf" id="vbF"><input id="vbI" maxlength="8" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Code" aria-label="Code vom anderen Gerät"><button class="s">Verbinden</button></form></div>''')
r("#list li .pt{","#wo{margin-top:-4px;background:none;padding:0}#wo button{min-height:44px;box-shadow:inset 0 0 0 2px #ffe0d2}.breit{width:100%;margin-top:8px}.gelb{background:var(--sun)}#famF,#vbF{margin:10px 0 0}.cf input{text-transform:uppercase;min-width:0}.code{margin:8px 0 0!important;text-align:center;font:700 15px/1.35 Nunito,sans-serif}.code b{display:block;font:400 30px/1.2 'Titan One',Nunito,sans-serif;letter-spacing:.12em;color:var(--plum)}#list li .pt{")
# Daten laden je nach Auswahl
r("let which='heute';","let which='heute',wo='alle',fam=null;const post=(p,b,m='POST')=>call(p,{method:m,body:JSON.stringify(b||{})});")
r("async function board(){","""function famUi(){const an=API&&wo=='fam';$('fam').hidden=!an;$('wo').hidden=!API;for(const[i,w]of[['wA','alle'],['wL','land'],['wF','fam']])$(i).setAttribute('aria-pressed',wo==w);$('wL').textContent=T.land?(flag(T.land)+' Land'):'Mein Land';
  const d=fam?.code;$('famM').hidden=$('famC').hidden=!d;$('famN').hidden=!!d||!T.name;if(d){const b=document.createElement('b');b.textContent=d;$('famC').replaceChildren('Euer Code',b,fam.n==1?'Noch bist du allein. Lad jemanden ein!':fam.n+' spielen mit')}
  $('vbB').hidden=!API;$('vbG').hidden=!T.name}
async function board(){""")
r("$('nick').value=T.name;\n","$('nick').value=T.name;famUi();\n")
r("call('/top?m='+w);if(w!=which)return;rows(d.top)","call('/top?m='+w+(wo=='land'?'&land='+T.land:wo=='fam'?'&g=1':''));if(w!=which||wo!=wo0)return;if(wo=='fam'){fam=d.g||{};famUi()}rows(d.top)")
r("rows([]);note('Wird geladen…');const w=which;","const wo0=wo;if(wo=='land'&&!T.land){rows([]);note('Wähl zuerst deine Flagge. Sie steht links neben dem Spitznamen.');$('nm').hidden=false;$('me').hidden=true;return}rows([]);note('Wird geladen…');const w=which;")
r("if(!d.top.length&&T.name&&!own)note('Noch niemand da. Hol dir Platz 1!')","if(!d.top.length&&T.name&&!own)note('Noch niemand da. Hol dir Platz 1!');if(wo=='fam'&&!fam.code)note(T.name?'Spiel nur gegen deine Familie und deine Freunde.':'Trag zuerst einen Spitznamen ein, dann kannst du eine Familienrunde gründen.')")
# Server vergibt den Namen nur einmal
r("{tag:{d:T.tag.d,p:T.tag.p}}:{})})}).catch(()=>{})","{tag:{d:T.tag.d,p:T.tag.p}}:{})})}).then(q=>{if(q?.name&&q.name!=T.name&&T.name){const alt=T.name;T.name=q.name;save();who();if(S.card=='board')setTimeout(()=>$('bn').textContent=`«${alt}» gibt es schon. Du heisst jetzt «${q.name}».`,900)}if(EINL&&T.name){const c=EINL;EINL='';return rein(c)}},e=>{if(e==410){T.name='';T.id=neuId();save();who();if(S.card=='board')setTimeout(()=>$('bn').textContent='Dein Eintrag wurde auf einem anderen Gerät gelöscht.',900)}})")
r("if(!T.id)T.id=(self.crypto?.randomUUID?.()||Array.from({length:32},()=>(Math.random()*16|0).toString(16)).join(''));","if(!T.id)T.id=neuId();")
r("function load(){const num","const neuId=()=>self.crypto?.randomUUID?.()||Array.from({length:32},()=>(Math.random()*16|0).toString(16)).join('');\nfunction load(){const num")
r("const KURZ=self.PAPUCA_KURZ","""let EINL='';const code=v=>v.toUpperCase().replace(/[^A-Z0-9]/g,'');
const rein=async c=>{try{await post('/familie/bei',{code:c});wo='fam';if(S.mode=='start'){menu('board')}return true}catch(e){if(S.card=='board')$('bn').textContent=e==404?'Diesen Code gibt es nicht.':e==409?'Diese Runde ist voll.':'Keine Verbindung. Versuch es nochmals.';return false}};
for(const[i,w]of[['wA','alle'],['wL','land'],['wF','fam']])$(i).onclick=()=>{wo=w;fam=null;board()};
$('famG').onclick=async()=>{$('famG').disabled=true;try{await send();await post('/familie');await board()}catch{$('bn').textContent='Keine Verbindung. Versuch es nochmals.'}$('famG').disabled=false};
$('famF').onsubmit=async e=>{e.preventDefault();const c=code($('famI').value);$('famI').blur();if(c.length<6){$('bn').textContent='Der Code hat 6 Zeichen.';return}await send();if(await rein(c))$('famI').value=''};
$('famV').onclick=async()=>{try{await post('/familie',{},'DELETE');fam=null;await board()}catch{$('bn').textContent='Keine Verbindung. Versuch es nochmals.'}};
$('famE').onclick=()=>{const u=self.PAPUCA_SITE||location.origin,t=`Komm in meine Mamageddon-Familienrunde! Code: ${fam.code}`,url=u+'/?g='+fam.code;const k=()=>navigator.clipboard.writeText(t+' '+url).then(()=>$('bn').textContent='Einladung kopiert.',()=>$('bn').textContent='Schick deiner Familie den Code.');if(NAT?.Share)NAT.Share.share({text:t,url}).catch(()=>{});else if(navigator.share)navigator.share({text:t,url}).catch(e=>{if(e.name!='AbortError')k()});else k()};
$('vbB').onclick=()=>{const z=$('vb').hidden;$('vb').hidden=!z;$('vbC').hidden=true;$('vbT').textContent='So zählen Handy, Browser und App als ein Eintrag. Sterne und Münzen bleiben auf dem jeweiligen Gerät.';if(z)$('vb').scrollIntoView({block:'nearest'})};
$('vbG').onclick=async()=>{try{await send();const q=await post('/geraet',{id:T.id}),b=document.createElement('b');b.textContent=q.code;$('vbC').replaceChildren('Gib diesen Code auf dem anderen Gerät ein',b,'10 Minuten gültig, nur einmal');$('vbC').hidden=false}catch{$('vbT').textContent='Keine Verbindung. Versuch es nochmals.'}};
$('vbF').onsubmit=async e=>{e.preventDefault();const c=code($('vbI').value);$('vbI').blur();if(c.length<8){$('vbT').textContent='Der Code hat 8 Zeichen.';return}try{if(T.name)await send();const q=await post('/geraet/bei',{code:c});T.id=q.id;T.name=q.name;T.land=q.land;save();who();$('vbI').value='';$('vb').hidden=true;await board();$('bn').textContent=`Verbunden. Du spielst jetzt auch hier als «${q.name}».`}catch(x){$('vbT').textContent=x==404?'Dieser Code gilt nicht oder nicht mehr.':x==429?'Zu viele Versuche. Warte eine Minute.':'Keine Verbindung. Versuch es nochmals.'}};
const KURZ=self.PAPUCA_KURZ""")
r("if(q.has('d')||q.has('v'))history","const g=code(q.get('g')||'');if(API&&g.length==6)EINL=g;if(q.has('d')||q.has('v')||q.has('g'))history")
r("T.name='';$('nick1').value='';save();who();board()}","T.name='';T.id=neuId();fam=null;$('nick1').value='';save();who();board()}")
r("Unter «Rangliste» löschst du","In einer Familienrunde sehen sich alle, die den Code haben. Unter «Rangliste» löschst du")
r("document.querySelectorAll('form.nm')","document.querySelectorAll('form.nm:not(.cf)')")
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
