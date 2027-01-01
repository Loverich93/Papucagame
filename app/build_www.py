# Baut das Spiel fuer die App: gleiche Quelle wie die Web-App, Schriften und Code liegen in der App
import pathlib,shutil,re
R=pathlib.Path(__file__).parent;SRC=next(p for p in(R/'../public',R/'../webapp/public') if p.exists());W=R/'www'
shutil.rmtree(W,ignore_errors=True);W.mkdir()
s=(SRC/'index.html').read_text()
i=s.index('<meta name="description"');j=s.index('</script>',i)+9
s=s[:i]+'''<script>self.PAPUCA_API='https://mamageddon.up.railway.app/api';self.PAPUCA_SITE='https://mamageddon.up.railway.app'</script>
<style>body{padding:env(safe-area-inset-top) 0 env(safe-area-inset-bottom);background:#2b1230!important}</style>'''+s[j:]
s=s.replace('maximum-scale=1">','maximum-scale=1,viewport-fit=cover">',1)
assert 'viewport-fit=cover' in s and 'serviceWorker' not in s
(W/'index.html').write_text(s)
for f in SRC.glob('*.woff2'):shutil.copy(f,W)
print('www bereit:',len(list(W.iterdir())),'Dateien')
