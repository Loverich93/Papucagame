from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844},device_scale_factor=2);g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/v11/quelle.html');g.wait_for_timeout(700)
    def hol(n,js):
        d=g.evaluate("js=>{const c=document.createElement('canvas'),x=c.getContext('2d');(new Function('c','x',js))(c,x);return c.toDataURL().split(',')[1]}",js);open(n,'wb').write(base64.b64decode(d))
    hol('l1.png',"""c.width=1720;c.height=1180;x.fillStyle='#1f7478';x.fillRect(0,0,1720,1180);const P=papuca;P.T.wo.st=3;P.KLEIDER.forEach((k,i)=>{P.T.kleid=k.id;P.poster(x,190+i%4*425,490+(i>>2)*580,2.25,'start')});P.T.kleid=''""")
    hol('l2.png',"""c.width=1680;c.height=900;x.fillStyle='#248388';x.fillRect(0,0,1680,900);const P=papuca;P.KLEIDER.forEach((k,i)=>{P.T.kleid=k.id;['','schock','stolz','froh'].forEach((m,j)=>{x.save();x.translate(110+i*208,110+j*190);x.scale(1.5,1.5);P.mug(x,j?.2:.9,m);x.restore()})});P.T.kleid=''""")
    hol('l3.png',"""c.width=1680;c.height=1100;x.fillStyle='#e3cdb4';x.fillRect(0,0,1680,1100);const P=papuca;P.SKINS.forEach((k,i)=>{P.shoe(x,0,140+i%5*330,120+(i/5|0)*190,3,0,k)});P.SKINS.forEach((k,i)=>{P.shoe(x,i%2?5:1,90+i*122,700,1.5,0,k);P.shoe(x,2,90+i*122,820,1,-.4,k);P.shoe(x,4,90+i*122,920,.7,0,k)})""")
    hol('l4.png',"""c.width=1680;c.height=330;x.fillStyle='#c98a5a';x.fillRect(0,0,1680,330);const P=papuca;P.KLEIDER.forEach((k,i)=>{P.T.kleid=k.id;x.save();x.scale(1.5,1.5);x.translate(-188+70+i*140,-P.view().G+175);P.mama(x);x.restore()});P.T.kleid=''""")
