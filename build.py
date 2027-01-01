# Baut aus ../papuca/index.html die Web-App in public/
import hashlib,re,pathlib
P=pathlib.Path(__file__).parent/'public';s=(P.parent.parent/'papuca/index.html').read_text()
face=''.join("@font-face{font-family:%s;font-weight:%s;font-display:swap;src:url(%s-%s-%s-normal.woff2) format('woff2');unicode-range:%s}\n"%(n,w,f,sub,w,ur) for f,n,ws in(('titan-one',"'Titan One'",(400,)),('nunito','Nunito',(700,900))) for w in ws for sub,ur in(('latin','U+0000-00FF,U+2000-206F,U+20AC'),('latin-ext','U+0100-02FF,U+1E00-1EFF')))
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]+>','<style>\n'+face+'</style>',s)
s=s.replace('<!--WEB-->','''<meta name="description" content="Wirf als Mama Finken auf die hungrige Verwandtschaft. Gratis im Browser.">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Mamageddon"><meta name="apple-mobile-web-app-status-bar-style" content="black"><meta name="theme-color" content="#123f45">
<meta property="og:title" content="Mamageddon"><meta property="og:description" content="Die Verwandtschaft klaut das Buffet. Mama hat Finken."><meta property="og:image" content="https://mamageddon.up.railway.app/og.png"><meta property="og:url" content="https://mamageddon.up.railway.app/"><meta name="twitter:card" content="summary_large_image">
<script>self.PAPUCA_API='/api';if('serviceWorker'in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>''')
s=re.sub(r'<meta name="claude:search"[^>]+>\n','',s)
(P/'index.html').write_text(s)
(P/'manifest.webmanifest').write_text('{"name":"Mamageddon","short_name":"Mamageddon","start_url":"/","display":"standalone","orientation":"portrait","background_color":"#123f45","theme_color":"#123f45","lang":"de-CH","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]}')
fs=sorted(f.name for f in P.iterdir() if f.is_file() and f.name not in('sw.js','og.png'));v=hashlib.sha256(b''.join((P/f).read_bytes() for f in fs)).hexdigest()[:10]
(P/'sw.js').write_text("const V='papuca-%s',F=%s;\n"%(v,['/']+['/'+f for f in fs if not f.endswith('.html')])+'''addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!=V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin||u.pathname.startsWith('/api/'))return;
  e.respondWith(e.request.mode=='navigate'?fetch(e.request).then(r=>{if(r.ok&&u.pathname=='/'){const c=r.clone();caches.open(V).then(k=>k.put('/',c))}return r}).catch(()=>caches.match('/')):caches.match(e.request).then(r=>r||fetch(e.request)))});''')
