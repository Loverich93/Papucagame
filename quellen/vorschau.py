import base64,re,os
h=open('quelle.html').read();w=open('public/index.html').read()
emb=lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open('public/'+m.group(1),'rb').read()).decode()+')'
css=''.join(re.sub(r'url\(([^)]+)\)',emb,x) for x in re.findall(r'@font-face\s*\{[^}]*\}',w))
h=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]+>',lambda m:'<style>'+css+'</style>',h)
os.makedirs('vorschau',exist_ok=True);open('vorschau/index.html','w').write(h)
