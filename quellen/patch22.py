exec(open('/home/claude/v11/patch21.py').read())
# ===== Echte Looks fuer Mama und Papuce mit eigener Form =====
zw("// k Kleid, p Punkte","const muster=(c,k)=>",lambda t:r'''// Mamas Looks. Kopf: hin = Haare hinten, vor = Haare vorn, auf = Schmuck darueber, ohr, lid, lip, braue. Koerper: k Stoff, mu Muster, fr Vorderseite, hals, arm = Aermel (null = nackt), reif.
// Von hinten: rh = Frisur, rk = Ruecken. pr = Muenzen, sonst durch Spielen (ok). Nie fuer echtes Geld.
const F_=(c,f,...p)=>{c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=4)c.quadraticCurveTo(p[i],p[i+1],p[i+2],p[i+3]);c.closePath();P(c,f)};
const Z_=(c,f,w,...p)=>{c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=4)c.quadraticCurveTo(p[i],p[i+1],p[i+2],p[i+3]);c.lineWidth=w;c.lineCap='round';c.strokeStyle=f;c.stroke()};
const funk=(c,x,y,r,f='#fff')=>{c.beginPath();for(let i=0;i<8;i++){const a=i*.7854-1.5708,q=i%2?r*.28:r;c.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}c.closePath();P(c,f)};
const fleck=(c,x0,y0,nx,ny,d=13)=>{for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const x=x0+i*d+(j%2)*d/2,y=y0+j*d*.8;el(c,x,y,4.6,3.8,'#4b2c14',i+j);el(c,x+.8,y+.3,2.300,1.800,'#c47d2b',i)}};
const blume=(c,x,y,r,f,m='#ffd23f')=>{for(let i=0;i<5;i++)el(c,x+Math.cos(i*1.257)*r,y+Math.sin(i*1.257)*r,r*.8,r*.8,f);el(c,x,y,r*.6,r*.6,m)};
const glanz=(t,i)=>calm?.7:.5+.5*Math.sin(S.clock*4+i*1.7);
const KLEIDER=[
  {id:'',n:'Original'},
  {id:'sport',n:'Turbo-Training',pr:120,haar:'#5a2d14',braue:'#4a2115',lip:'#e8638c',lid:'#ffb3c6',
    hin(c){const w=calm?0:Math.sin(S.clock*5)*4;F_(c,'#5a2d14',8,-44,48,-86,62+w,-46,70+w,-18,54+w,4,54,-26,26,-38);Z_(c,'#8a4d24',3,26,-48,54,-62,56+w,-20);el(c,0,-8,43,42,'#5a2d14')},
    vor(c){F_(c,'#5a2d14',-38,2,-38,-36,0,-37,38,-36,38,2,30,-22,0,-23,-30,-22,-38,2);for(const x of[-20,-7,7,20])Z_(c,'#8a4d24',2,x*1.3,-22,x*.9,-33,x*.3+4,-42);F_(c,'#19c2b0',-39,-9,0,-38,39,-9,39,-16,38,-20,0,-48,-38,-20,-39,-16,-39,-9);Z_(c,'#fff',2.500,-37,-15,0,-43,37,-15);el(c,18,-45,10,7,'#ff4fa0',.5);el(c,22,-47,5,3.500,'#ff9ccb',.5)},
    ohr(c){for(const d of[-1,1])el(c,d*39,17,3,3,'#19c2b0')},k:'#19c2b0',arm:'#19c2b0',
    mu(c){c.fillStyle='#7a3fc4';c.fillRect(-60,-80,120,26);c.fillStyle='#fff';c.fillRect(-60,-55,120,4)},
    fr(c){ln(c,[[0,-74],[0,16]],3,'#fff');ln(c,[[0,-50],[0,-43]],4,'#ffd23f');F_(c,'#7a3fc4',-16,-79,0,-60,16,-79,12,-84,0,-82,-12,-84,-16,-79);for(const d of[-1,1]){ln(c,[[d*18,-77],[d*24,-44],[d*23,-22]],11,'#fff');ln(c,[[d*18,-28],[d*28,-28]],2.500,'#ff4fa0')}},
    streif:'#fff',reif:'#ff4fa0',
    rk(c){c.fillStyle='#7a3fc4';c.fillRect(-64,-60,128,24);c.fillStyle='#fff';c.fillRect(-64,-36,128,4);c.font='900 19px "Titan One",Nunito,sans-serif';c.textAlign='center';c.fillText('MAMA',0,-12)},
    rh(c){const w=calm?0:Math.sin(S.clock*5)*5;el(c,0,-92,35,34,'#5a2d14');Z_(c,'#19c2b0',7,-34,-100,0,-112,34,-100);F_(c,'#5a2d14',-9,-122,-34+w,-96,-12+w,-58,2+w,-50,14+w,-60,32+w,-98,9,-122);Z_(c,'#8a4d24',3,0,-112,6+w,-88,1+w,-64);el(c,0,-120,13,8,'#ff4fa0')}},
  {id:'riviera',n:'Riviera',pr:250,haar:'#2e1a14',braue:'#2e1a14',lip:'#d3122c',lid:'#e8b48c',duenn:1,
    hin(c){el(c,0,-9,45,43,'#2e1a14')},
    vor(c){F_(c,'#2e1a14',-37,8,-36,-28,6,-30,30,-28,37,4,24,-16,4,-18,-22,-16,-30,6);F_(c,'#ffb020',-42,10,-50,-54,0,-55,50,-54,42,10,38,-28,0,-29,-38,-28,-42,10);c.save();c.clip();for(let i=0;i<22;i++)el(c,-42+i%8*12,-50+(i/8|0)*13+(i%2)*5,3,3,i%3?'#fff':'#e8412f');c.restore();Z_(c,'#e8412f',3.500,-40,2,-36,-26,0,-28,36,-26,40,2)},
    ohr(c){for(const d of[-1,1]){el(c,d*39,16,4.500,4.500,'#fffaf0');el(c,d*39-1,15,1.500,1.500,'#fff')}},
    auf(c,m){const y=m=='schock'?15:4;for(const d of[-1,1]){F_(c,'#1b1420',d*3,y-7,d*16,y-14,d*33,y-9,d*33,y+12,d*16,y+13,d*3,y+10,d*3,y-7);Z_(c,'#8d5fc4',3,d*11,y+4,d*14,y-4,d*20,y-6);el(c,d*30,y-7,2,2,'#ffd23f')}ln(c,[[-5,y-5],[5,y-5]],3.500,'#1b1420')},
    k:'#ffffff',arm:'#ffffff',mu(c){c.fillStyle='#1f3f8f';for(let y=-72;y<20;y+=12)c.fillRect(-60,y,120,5.500)},streifen:'#1f3f8f',
    fr(c){F_(c,'#f2b690',-19,-79,0,-58,19,-79,0,-74,-19,-79);F_(c,'#e8412f',-50,-10,0,2,50,-10,52,18,50,18,0,22,-50,18,-52,0,-50,-10);for(const x of[-9,9])for(const y of[2,11])el(c,x,y,2.600,2.600,'#ffd23f')},
    hals(c){for(let i=-4;i<5;i++)el(c,i*4.600,-65-Math.abs(i)**1.6*.9,3,3,'#fffaf0')},reif:'#ffd23f',
    rk(c){c.fillStyle='#fff';c.fillRect(-64,-60,128,100);c.fillStyle='#1f3f8f';for(let y=-54;y<40;y+=13)c.fillRect(-64,y,128,6)},
    rh(c){el(c,0,-90,35,34,'#2e1a14');F_(c,'#ffb020',-36,-82,-44,-132,0,-130,44,-132,36,-82,22,-66,0,-62,-22,-66,-36,-82);c.save();c.clip();for(let i=0;i<24;i++)el(c,-36+i%6*14,-122+(i/6|0)*15+(i%2)*6,3.500,3.500,i%3?'#fff':'#e8412f');c.restore();F_(c,'#e8412f',0,-70,-26,-66,-20,-46,-8,-54,0,-66,8,-54,20,-46,26,-66,0,-70);el(c,0,-68,6,5,'#ffb020')}},
  {id:'turbo',n:'Turbofolk',pr:400,haar:'#f6dd86',braue:'#8a5a1f',lip:'#ff3d97',lid:'#2fa8ff',duenn:1,rouge:'#ff6fa3',
    hin(c){for(const[x,y,a,b]of[[0,-30,56,40],[-42,-8,24,32],[42,-8,24,32],[-46,24,19,30],[46,24,19,30],[-24,-54,26,20],[24,-54,26,20]])el(c,x,y,a,b,'#e9c661');for(const[x,y,a,b]of[[0,-36,46,32],[-44,0,17,34],[44,0,17,34],[0,-60,24,14]])el(c,x,y,a,b,'#f6dd86');for(const d of[-1,1]){Z_(c,'#fff3c0',3,d*30,-46,d*58,-24,d*50,22);Z_(c,'#c99a35',2.500,d*40,-34,d*50,0,d*42,44)}},
    vor(c){F_(c,'#f6dd86',-38,4,-44,-42,-8,-46,20,-52,40,-24,42,-8,38,4,32,-18,14,-22,4,-4,-20,-12,-30,-10,-38,4);Z_(c,'#c99a35',2.500,-8,-44,8,-34,14,-22);Z_(c,'#fff3c0',3,-26,-34,-10,-36,-2,-24);Z_(c,'#c99a35',2,18,-44,32,-32,34,-16)},
    ohr(c){for(const d of[-1,1]){c.beginPath();c.arc(d*39,26,10,0,7);c.lineWidth=3.500;c.strokeStyle='#ffd23f';c.stroke()}},
    k:'#e0a24a',arm:'#e0a24a',mu(c){fleck(c,-56,-76,10,11)},
    fr(c){F_(c,'#1b1420',-20,-80,-10,-30,-17,20,0,22,17,20,10,-30,20,-80,0,-70,-20,-80);F_(c,'#f2b690',-15,-80,0,-52,15,-80,0,-74,-15,-80);for(const d of[-1,1])F_(c,'#c47d2b',d*20,-80,d*30,-66,d*17,-44,d*12,-60,d*14,-80)},
    hals(c){Z_(c,'#ffd23f',4,-13,-76,-10,-48,0,-44,10,-48,13,-76);el(c,0,-40,7.500,7.500,'#ffd23f');el(c,0,-40,5,5,'#d99a12');funk(c,0,-40,5,'#fff6c8')},reif:'#ffd23f',nagel:'#ff3d97',
    rk(c){c.fillStyle='#e0a24a';c.fillRect(-64,-60,128,100);fleck(c,-58,-54,10,9,14)},
    rh(c){for(const[x,y,a,b]of[[0,-100,46,38],[-30,-76,24,30],[30,-76,24,30],[0,-66,34,30]])el(c,x,y,a,b,'#e9c661');for(const[x,y,a,b]of[[0,-106,38,28],[-28,-74,17,28],[28,-74,17,28],[0,-64,20,26]])el(c,x,y,a,b,'#f6dd86');for(const x of[-26,-9,9,26])Z_(c,x%2?'#fff3c0':'#c99a35',3,x*.6,-124,x*1.5,-90,x,-48)}},
  {id:'diva',n:'Hochzeits-Diva',pr:700,haar:'#3a1a12',braue:'#2e140d',lip:'#c8102e',lid:'#8d4fb8',duenn:1,rouge:'#f08a86',glitz:1,
    hin(c){for(const[x,y,a,b]of[[0,-8,43,42],[0,-50,28,20],[-16,-60,15,13],[16,-60,15,13],[0,-70,15,12]])el(c,x,y,a,b,'#3a1a12');for(const[x,y]of[[-16,-60],[16,-60],[0,-71],[-4,-52]]){c.beginPath();for(let q=0;q<9;q+=.5)c.lineTo(x+Math.cos(q)*q*1.05,y+Math.sin(q)*q*.9);c.lineWidth=2.500;c.strokeStyle='#7a3f26';c.stroke()}},
    vor(c){F_(c,'#3a1a12',-38,6,-42,-34,0,-38,38,-36,39,8,34,-14,16,-22,-10,-30,-26,-6,-32,0,-38,6);Z_(c,'#7a3f26',2.500,14,-32,-16,-30,-30,-8);for(const d of[-1,1])Z_(c,'#3a1a12',5,d*36,2,d*46,16,d*37,26,d*31,34,d*38,42);
      F_(c,'#ffd23f',-27,-30,0,-44,27,-30,30,-40,28,-44,20,-42,17,-36,12,-46,0,-62,-12,-46,-17,-36,-20,-42,-28,-44,-30,-40,-27,-30);el(c,0,-46,4,5,'#ff4f7b');el(c,-17,-39,2.500,2.500,'#8ae9ff');el(c,17,-39,2.500,2.500,'#8ae9ff');c.globalAlpha*=glanz(0,1);funk(c,5,-54,8);c.globalAlpha=1},
    ohr(c){for(const d of[-1,1]){el(c,d*39,16,3,3,'#ffd23f');el(c,d*39,24,4,6,'#ff4f7b');ln(c,[[d*39,30],[d*39,40]],2.500,'#ffd23f');el(c,d*39,41,3,3,'#ffd23f')}},
    k:'#b3122f',arm:null,mu(c){for(let i=0;i<34;i++){c.globalAlpha=.25+.75*glanz(0,i);funk(c,-50+(i*37)%102,-58+(i*23)%76,2.800,i%3?'#ff8fa3':'#ffe9a0')}c.globalAlpha=1},
    fr(c){F_(c,'#f2b690',-48,-52,-46,-82,0,-82,46,-82,48,-52,26,-66,14,-58,4,-54,0,-50,-4,-54,-14,-58,-26,-66,-48,-52);Z_(c,'#ff5a78',4,-50,-50,-26,-66,-14,-58,-4,-54,0,-50,4,-54,14,-58,26,-66,50,-50);F_(c,'#ffd23f',-46,-14,0,-6,46,-14,47,-4,46,-4,0,4,-46,-4,-47,-8,-46,-14);blume(c,26,-8,6,'#fff','#ffd23f')},
    hals(c){Z_(c,'#fff6c8',3,-15,-76,0,-60,15,-76);for(const[x,y]of[[-9,-70],[0,-67],[9,-70]])el(c,x,y,2.600,2.600,'#8ae9ff');el(c,0,-59,4,5.500,'#ff4f7b')},reif:'#ffd23f',nagel:'#c8102e',
    rk(c){F_(c,'#f0b48c',-62,-60,0,-70,62,-60,62,-34,40,-34,16,-30,0,-2,-16,-30,-40,-34,-62,-34,-62,-60);for(let i=0;i<5;i++)Z_(c,'#ff5a78',2.500,-20+i*3.5,-30+i*6,0,-26+i*6,20-i*3.5,-30+i*6);for(let i=0;i<16;i++)funk(c,-56+(i*41)%112,-24+(i*17)%44,2.800,'#ffb3c0')},
    rh(c){for(const[x,y,a,b]of[[0,-92,34,33],[0,-116,26,18],[-15,-124,14,12],[15,-124,14,12],[0,-132,14,11]])el(c,x,y,a,b,'#3a1a12');for(const[x,y]of[[-14,-122],[14,-122],[0,-132],[0,-104]]){c.beginPath();for(let q=0;q<9;q+=.5)c.lineTo(x+Math.cos(q)*q,y+Math.sin(q)*q*.9);c.lineWidth=2.500;c.strokeStyle='#7a3f26';c.stroke()}Z_(c,'#ffd23f',4,-28,-108,0,-98,28,-108);for(const x of[-18,0,18])el(c,x,-103+Math.abs(x)*.12,3,3,'#8ae9ff')}},
  {id:'dorf',n:'Dorffest',will:'25 Sterne',ok:()=>total()>=25,haar:'#b9742a',braue:'#7a4716',lip:'#d8344a',lid:'#f0b48c',rouge:'#ff7f7a',
    hin(c){el(c,0,-8,43,42,'#b9742a');for(const d of[-1,1])for(let i=0;i<5;i++)el(c,d*(40+i%2*2),22+i*11,9-i*.6,8,i%2?'#a5641f':'#c98a3a',d*.4);for(const d of[-1,1]){rr(c,d*41-6,74,12,6,2,'#d8243a');el(c,d*41,84,5,7,'#c98a3a')}},
    vor(c){F_(c,'#b9742a',-38,4,-36,-34,0,-35,36,-34,38,4,24,-18,0,-22,-24,-18,-38,4);ln(c,[[0,-34],[0,-22]],2,'#8a5218');for(let i=-5;i<6;i++){const a=i*.27;el(c,Math.sin(a)*40,-2-Math.cos(a)*40,9,7.500,i%2?'#a5641f':'#d79a48',a+.5)}for(const[x,y,r,f]of[[-26,-34,5,'#fff'],[-11,-43,6,'#e8243a'],[7,-44,5.500,'#ffd23f'],[23,-37,6,'#e8243a']])blume(c,x,y,r,f,f=='#ffd23f'?'#d8743a':'#ffd23f')},
    ohr(c){for(const d of[-1,1])el(c,d*38,17,3.500,3.500,'#e8243a')},
    k:'#fffaf0',arm:'#fffaf0',mu(){},
    fr(c){F_(c,'#c3182f',-33,-78,-20,-30,-38,18,0,22,38,18,20,-30,33,-78,20,-80,16,-78,10,-40,0,-36,-10,-40,-16,-78,-20,-80,-33,-78);for(const d of[-1,1]){Z_(c,'#ffd23f',2.500,d*18,-76,d*12,-40,d*3,-36);blume(c,d*22,-44,4.500,'#ffd23f','#fff');Z_(c,'#6fbf5a',2.500,d*22,-36,d*30,-20,d*24,-8);blume(c,d*24,-4,5,'#fff','#ffd23f')}for(let i=0;i<4;i++)ln(c,[[-7,-28+i*10],[7,-20+i*10]],2,'#ffd23f'),ln(c,[[7,-28+i*10],[-7,-20+i*10]],2,'#ffd23f')},
    hals(c){for(let i=-3;i<4;i++)el(c,i*5,-66-Math.abs(i)**1.6,3.400,3.400,'#e8243a')},borte:'#c3182f',
    rk(c){c.fillStyle='#fffaf0';c.fillRect(-64,-60,128,100);F_(c,'#c3182f',-38,-62,-26,-20,-44,36,0,40,44,36,26,-20,38,-62,0,-56,-38,-62);blume(c,0,-22,8,'#ffd23f','#fff');for(const d of[-1,1]){Z_(c,'#6fbf5a',3,d*10,-20,d*20,-30,d*24,-42);blume(c,d*22,-6,5.500,'#fff','#ffd23f')}},
    rh(c){el(c,0,-92,35,34,'#b9742a');for(let i=-6;i<7;i++){const a=i*.26;el(c,Math.sin(a)*34,-90-Math.cos(a)*34,8.500,7,i%2?'#a5641f':'#d79a48',a+.5)}for(const[x,y,f]of[[-20,-118,'#fff'],[0,-125,'#e8243a'],[20,-118,'#ffd23f']])blume(c,x,y,5.500,f,'#d8743a');for(const d of[-1,1]){for(let i=0;i<5;i++)el(c,d*(20+i%2*2),-66+i*10,7.500-i*.5,7,i%2?'#a5641f':'#d79a48',d*.4);rr(c,d*21-6,-20,12,6,2,'#d8243a')}}},
  {id:'chefin',n:'Chefin',will:'3 Stempel',ok:()=>T.wo.st>=3,haar:'#17131c',braue:'#17131c',lip:'#8c1238',lid:'#a67c6d',duenn:1,
    hin(c){el(c,0,-8,42,42,'#17131c');el(c,0,-50,19,15,'#17131c');Z_(c,'#4b4458',3,-10,-54,0,-62,11,-54);ln(c,[[-24,-62],[22,-46]],3.500,'#ffd23f');el(c,-25,-63,4,4,'#ff4f7b')},
    vor(c){F_(c,'#17131c',-38,10,-40,-36,-4,-36,-6,-26,-26,-20,-34,-8,-38,10);F_(c,'#17131c',38,10,40,-36,-6,-36,2,-26,26,-22,34,-8,38,10);Z_(c,'#4b4458',3,-32,-14,-26,-30,-9,-33);Z_(c,'#4b4458',3,30,-16,22,-30,6,-33)},
    ohr(c){for(const d of[-1,1]){el(c,d*39,17,4.500,4.500,'#fffaf0');el(c,d*39-1,16,1.500,1.500,'#fff')}},
    auf(c,m){const y=m=='schock'?9:4;for(const d of[-1,1]){c.beginPath();c.roundRect(d*15-11.500,y-10,23,20,8);c.lineWidth=2.800;c.strokeStyle='#ffd23f';c.stroke();c.save();c.globalAlpha=.3;ln(c,[[d*15-4,y+5],[d*15+5,y-6]],3,'#fff');c.restore()}ln(c,[[-4,y-3],[4,y-3]],2.800,'#ffd23f')},
    k:'#23202e',arm:'#23202e',mu(c){c.fillStyle='#ffffff10';for(let x=-56;x<60;x+=8)c.fillRect(x,-80,1.800,100)},
    fr(c){F_(c,'#fffaf0',-15,-80,-6,-50,0,-26,6,-50,15,-80,0,-74,-15,-80);F_(c,'#f2b690',-9,-80,0,-60,9,-80,0,-76,-9,-80);for(const d of[-1,1])F_(c,'#3b3650',d*15,-82,d*32,-70,d*26,-54,d*18,-52,d*20,-48,d*8,-36,d*1,-22,d*6,-54,d*15,-82);for(const y of[-14,0])el(c,0,y,3.200,3.200,'#ffd23f');blume(c,-25,-46,3.500,'#ff4f7b','#ffd23f');ln(c,[[16,-34],[30,-34]],2,'#ffd23f')},
    hals(){},reif:'#ffd23f',nagel:'#8c1238',
    rk(c){c.fillStyle='#23202e';c.fillRect(-64,-60,128,100);ln(c,[[0,-46],[0,34]],2,'#3b3650');F_(c,'#3b3650',-24,-62,0,-44,24,-62,0,-54,-24,-62);rr(c,-24,-6,48,6,3,'#3b3650');for(const d of[-1,1])el(c,d*18,-3,3,3,'#ffd23f')},
    rh(c){el(c,0,-92,34,34,'#17131c');for(const d of[-1,1])Z_(c,'#4b4458',3,d*26,-108,d*18,-92,d*6,-80);el(c,0,-74,19,16,'#17131c');c.beginPath();for(let q=2;q<12;q+=.5)c.lineTo(Math.cos(q)*q*1.25,-74+Math.sin(q)*q);c.lineWidth=2.500;c.strokeStyle='#4b4458';c.stroke();ln(c,[[-26,-86],[24,-64]],3.500,'#ffd23f');el(c,-27,-87,4,4,'#ff4f7b')}},
  {id:'gold',n:'Königin Mama',will:'alle 51 Sterne',ok:()=>total()>=N*3,haar:'#8a2f14',braue:'#6b2410',lip:'#b3122f',lid:'#ffd23f',duenn:1,rouge:'#f08a70',glitz:1,
    hin(c){el(c,0,-6,46,44,'#8a2f14');for(const d of[-1,1]){F_(c,'#8a2f14',d*30,-20,d*66,0,d*50,24,d*64,44,d*44,66,d*30,58,d*26,30,d*30,-20);Z_(c,'#c9602f',3.500,d*42,-10,d*54,8,d*44,26,d*52,44,d*42,56)}},
    vor(c){F_(c,'#8a2f14',-39,8,-42,-36,0,-36,42,-36,39,8,30,-18,2,-24,-30,-18,-39,8);Z_(c,'#c9602f',3,-4,-30,-26,-26,-34,-6);Z_(c,'#c9602f',3,6,-30,26,-26,34,-6);
      c.beginPath();c.moveTo(-29,-28);c.quadraticCurveTo(0,-40,29,-28);for(const[x,y]of[[35,-60],[20,-46],[13,-68],[0,-50],[-13,-68],[-20,-46],[-35,-60]])c.lineTo(x,y);c.closePath();P(c,'#ffd23f');Z_(c,'#d99a12',5,-29,-31,0,-43,29,-31);for(const[x,y,f]of[[-35,-61,'#ff4f7b'],[-13,-69,'#8ae9ff'],[13,-69,'#8ae9ff'],[35,-61,'#ff4f7b'],[0,-44,'#3fd07a']])el(c,x,y,4,4,f);c.globalAlpha*=glanz(0,2);funk(c,-22,-52,8);c.globalAlpha=1},
    ohr(c){for(const d of[-1,1]){el(c,d*39,17,3.500,3.500,'#ffd23f');el(c,d*39,26,4,5,'#3fd07a')}},
    k:'#5b2390',arm:'#5b2390',mu(c){for(let i=0;i<30;i++)funk(c,-54+i%6*22+(i/6&1)*11,-70+(i/6|0)*20,4,'#ffd23f')},
    fr(c){F_(c,'#ffd23f',-17,-78,-10,-30,-22,18,0,20,22,18,10,-30,17,-78,0,-72,-17,-78);for(let i=0;i<4;i++)funk(c,0,-46+i*16,5.500,'#fff6c8');F_(c,'#fff',-36,-82,-34,-60,-10,-54,0,-52,10,-54,34,-60,36,-82,20,-68,0,-66,-20,-68,-36,-82);for(const[x,y]of[[-27,-69],[-17,-61],[-5,-59],[8,-59],[19,-62],[28,-70]])el(c,x,y,1.800,3.500,'#2b1230')},
    hals(){},reif:'#ffd23f',nagel:'#b3122f',borte:'#fff',
    rk(c){c.fillStyle='#5b2390';c.fillRect(-64,-60,128,100);for(let i=0;i<20;i++)funk(c,-54+i%5*27+(i/5&1)*13,-36+(i/5|0)*18,5,'#ffd23f');F_(c,'#fff',-64,-62,0,-70,64,-62,62,-42,30,-36,0,-30,-30,-36,-62,-42,-64,-62);for(const x of[-46,-28,28,46])el(c,x,-50,2,4,'#2b1230')},
    rh(c){el(c,0,-92,37,35,'#8a2f14');F_(c,'#8a2f14',-36,-92,-48,-60,-32,-40,-26,-22,0,-20,26,-22,32,-40,48,-60,36,-92);for(const x of[-22,-8,8,22])Z_(c,'#c9602f',3.500,x,-108,x*1.5,-84,x,-62,x*.6,-44,x,-30);c.beginPath();c.moveTo(-30,-112);c.quadraticCurveTo(0,-104,30,-112);for(const[x,y]of[[35,-140],[19,-126],[12,-146],[0,-130],[-12,-146],[-19,-126],[-35,-140]])c.lineTo(x,y);c.closePath();P(c,'#ffd23f');for(const[x,y,f]of[[-35,-140,'#ff4f7b'],[-12,-146,'#8ae9ff'],[12,-146,'#8ae9ff'],[35,-140,'#ff4f7b']])el(c,x,y,4,4,f)}}];
for(const k of KLEIDER)k.a=k.id?'':'o';
let tryK=null;const kleid=()=>KLEIDER.find(q=>q.id==(tryK??T.kleid))||KLEIDER[0], hatK=k=>!k.id||T.kown.includes(k.id)||!!k.ok?.();
''')
# Gesicht
def mg(t):
    t=ers(t,"el(c,0,-8,45,42,'#4a2115');","if(M.hin)M.hin(c);else el(c,0,-8,45,42,'#4a2115');",1)
    t=ers(t,"el(c,-39,18,4,4,'#ffd23f');el(c,39,18,4,4,'#ffd23f');","if(M.ohr)M.ohr(c);else{el(c,-39,18,4,4,'#ffd23f');el(c,39,18,4,4,'#ffd23f')}",1)
    a=t.index("  c.beginPath();c.moveTo(-38,4)");b=t.index("  const happy=")
    t=t[:a]+"  if(M.vor)M.vor(c);else{\n"+ers(ers(t[a:b],"M.w[0]","'#ff8fb0'"),"M.w[1]","'#c94f7c'")+"  }\n  const wim=M.lid&&mood!='froh';if(M.lid)for(const e of[-14,14]){el(c,e+Math.sign(e),-1,11.500,mood=='froh'?8:10,M.lid);if(M.glitz)el(c,e+Math.sign(e)*5,-7,2,2,'#fff')}if(M.rouge)for(const e of[-25,25])el(c,e,17,7,4.500,M.rouge+'88');\n"+t[b:]
    # Brauen
    t=t.replace("'#4a2115');ln(c,[[7,-9]","M.braue||'#4a2115');ln(c,[[7,-9]")
    i=t.index("  const happy=");kopf,rest=t[:i],t[i:]
    rest=rest.replace("'#4a2115'","(M.braue||'#4a2115')").replace("M.braue||(M.braue||'#4a2115')","M.braue||'#4a2115'")
    rest=rest.replace(",5.500,(M.braue",",M.duenn?4:5.500,(M.braue").replace(",5,(M.braue",",M.duenn?3.500:5,(M.braue")
    # Lippen: geschminkter Rand um jeden Mund
    rest=rest.replace("el(c,0,26,8,10,'#7a1f2c')","if(M.lip)el(c,0,26,11.500,13,M.lip);el(c,0,26,8,10,'#7a1f2c')")
    rest=rest.replace("c.lineWidth=4.500;c.strokeStyle='#8a2433'","c.lineWidth=M.lip?8:4.500;c.strokeStyle=M.lip||'#8a2433'")
    rest=rest.replace("c.quadraticCurveTo(-12,34,-15,18);P(c,'#7a1f2c')","c.quadraticCurveTo(-12,34,-15,18);if(M.lip){c.lineWidth=7;c.lineJoin='round';c.strokeStyle=M.lip;c.stroke()}P(c,'#7a1f2c')")
    rest=rest.replace("rr(c,-15,19,30,14,6,'#7a1f2c')","if(M.lip)rr(c,-18.5,15.500,37,21,9,M.lip);rr(c,-15,19,30,14,6,'#7a1f2c')")
    # Wimpern vor der Nase
    rest=ers(rest,"  el(c,0,13,6,5,sh);","  if(wim)for(const d of[-1,1]){Z_(c,'#17131c',3,d*5,-3,d*14,mood=='stolz'?-3:-9,d*24,-2);for(const[x,y]of[[27,-8],[29,-3]])ln(c,[[d*22,-2],[d*x,y]],2.200,'#17131c')}else if(M.lid)for(const d of[-1,1])for(const x of[22,25])ln(c,[[d*20,4],[d*(x+2),x==22?-1:3]],2.200,'#17131c');\n  el(c,0,13,6,5,sh);",1)
    rest=ers(rest,"el(c,13,20,1.800,1.800,'#5b2a1a');","el(c,M.lip?19:13,M.lip?13:20,1.800,1.800,'#5b2a1a');if(M.auf)M.auf(c,mood);",1)
    return kopf+rest
zw("function mug(c,a,mood)","\nfunction poster(",mg)
# Koerper von vorn
def ps(t):
    t=t.replace("const M=kleid();","const M=kleid(),O=!M.id,K0=O?'#d93b74':M.k,arm=(p,w)=>{if(O||M.arm)ln(c,p,w,O?K0:M.arm);if(!O){const[a,b]=p,dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,n=(u,w2,f)=>ln(c,[[a[0]+dx*u-dy/l*w/2.300,a[1]+dy*u+dx/l*w/2.300],[a[0]+dx*u+dy/l*w/2.300,a[1]+dy*u-dx/l*w/2.300]],w2,f);if(M.streif)for(const q of[-4,4])ln(c,[[a[0]-dy/l*q,a[1]+dx/l*q],[b[0]-dy/l*q,b[1]+dx/l*q]],2.500,M.streif);if(M.streifen)for(const u of[.2,.65,1.1])n(u,4,M.streifen);if(M.id=='turbo'){el(c,a[0]+dx*.3,a[1]+dy*.3,4,3.500,'#4b2c14');el(c,b[0],b[1],4,3.500,'#4b2c14')}if(M.borte)n(1.250,5,M.borte)}},hand=(x,y)=>{if(M.reif){el(c,x,y,10.500,4,M.reif);el(c,x,y-.8,7,1.500,'#fff8')}};",1)
    t=ers(t,"P(c,M.k);c.save();c.clip();for(let i=0;i<30;i++)el(c,-52+i%6*22+(i/6&1)*11,-72+(i/6|0)*19,4,4,M.p);","P(c,K0);c.save();c.clip();if(O)for(let i=0;i<30;i++)el(c,-52+i%6*22+(i/6&1)*11,-72+(i/6|0)*19,4,4,'#ffd98a');else M.mu(c);",1)
    a=t.index("  c.beginPath();c.moveTo(-24,-56)");b=t.index("\n",a)
    t=t[:a]+"  if(O){"+t[a+2:b].replace("M.s","'#fff6ec'").replace("M.p","'#ffd98a'")+"}else M.fr(c);"+t[b:]
    import re as _r
    t=_r.sub(r"ln\(c,(\[\[[^;]*?\]\]),24,M\.k\)",r"arm(\1,24)",t)
    assert 'M.k)' not in t.split('const win=')[1].replace("K0=O?'#d93b74':M.k",''),t
    t=ers(t,"el(c,68,-124,11,11,skin)}","el(c,68,-124,11,11,skin);hand(69,-108);if(M.nagel)for(const q of[-5,0,5])el(c,68+q,-116,2,2.800,M.nagel)}",1)
    t=ers(t,"el(c,-20,-39,10,8,skin)}","el(c,-20,-39,10,8,skin);if(M.nagel)for(const q of[-4,0,4])el(c,-27,-39+q,2.800,2,M.nagel)}",1)
    t=ers(t,"mug(c,win?0:start?.35:1,win?'froh':'');c.restore()}","mug(c,win?0:start?M.id?.18:.35:1,win?'froh':start&&M.duenn?'stolz':'');if(M.hals){c.scale(1/1.050,1/1.050);c.translate(0,112);M.hals(c)}c.restore()}",1)
    return t
zw("function poster(c,x,y,k,mood)","\nfunction mama(c)",ps)
# Mama von hinten
def mh(t):
    t=t.replace("const M=kleid();","const M=kleid(),O=!M.id;",1)
    t=ers(t,"rr(c,-62,-58,124,90,36,M.k);c.save();c.clip();for(let i=0;i<15;i++)el(c,-54+i%5*27+(i/5&1)*12,-46+(i/5|0)*20,5,5,M.p);","rr(c,-62,-58,124,90,36,O?'#d93b74':M.k);c.save();c.clip();if(O)for(let i=0;i<15;i++)el(c,-54+i%5*27+(i/5&1)*12,-46+(i/5|0)*20,5,5,'#ffd98a');else M.rk(c);",1)
    a=t.index("  ln(c,[[-20,-58]");b=t.index("\n",a);t=t[:a]+"  if(O){"+t[a+2:b].replace("M.s","'#fff6ec'")+"}"+t[b:]
    t=ers(t,"27,M.k);","27,O?'#d93b74':M.arm||'#f0b48c');if(M.reif)el(c,mix(50,ax,.8),mix(-40,ay,.8),12,5,M.reif,.6);",1)
    a=t.index("el(c,0,-92,35,34,'#4a2115')");b=t.index("\n",a);t=t[:a]+"if(M.rh)M.rh(c);else{"+t[a:b].replace("M.w[0]","'#ff8fb0'")+"}"+t[b:]
    return t
zw("\nfunction mama(c)","/* ---------- Ton",mh)
r("q.translate(74,52);q.scale(.92,.92);mug(q,.1,'froh')","q.translate(74,k.id?60:52);q.scale(.6,.6);mug(q,.1,k.duenn?'stolz':'froh')")
r("$('skN').textContent='Kleid, Schürze und Lockenwickler. Nur fürs Auge, Mama wirft genau gleich.';","$('skN').textContent='Frisur, Schminke, Schmuck und Kleid. Nur fürs Auge, Mama wirft genau gleich.';")
r("#sk canvas{max-width:100%;height:auto}","#sk canvas{max-width:100%;height:auto;aspect-ratio:222/138}")

# ---------- Papuce mit eigener Form: un = hinter dem Schuh, auf = darueber ----------
DEKO={
'leo':("const w=calm?0:Math.sin(S.clock*7)*5;Z_(c,'#e0a24a',6,-24,2,-42,2,-42,-14+w);el(c,-42,-16+w,4.500,4.500,'#5b3a1c')",
 "for(const x of[7,25]){el(c,x,-19,5.500,6,'#e0a24a');el(c,x,-18,3,3.500,'#ff9fb0')}for(const x of[12,24]){el(c,x,-10,4,4.500,'#fff');el(c,x+1,-9.500,2,3,INK)}el(c,29,-4,3.500,2.600,'#3b2212');for(const q of[-3,1])ln(c,[[29,-2],[41,-4+q*2]],1.300,'#fff')"),
'pick':("","ln(c,[[16,-34],[16,-16]],2,'#8a5a2a');F_(c,'#d8453e',16,-34,26,-32,28,-28,22,-27,16,-25);el(c,16,-16,14,4,'#e3a867');el(c,16,-19,14,3,'#6fbf5a');rr(c,3,-23,26,4,1,'#ffd23f');el(c,16,-24,13,5,'#e3a867');for(const x of[9,15,21])el(c,x,-26,1.200,.9,'#fff6ec');for(let i=0;i<3;i++){const x=-20+((calm?0:S.clock*9)+i*9)%26;el(c,x,-8,2.200,1.700,INK);el(c,x+2.500,-8.500,1.500,1.500,INK)}"),
'kuh':("const w=calm?0:Math.sin(S.clock*6)*5;Z_(c,'#fff',4,-25,0,-40,0,-38,-14+w);el(c,-38,-17+w,4,5,'#3b2b2b')",
 "for(const d of[0,1]){const x=d?27:6;Z_(c,'#f3e0b0',5,x,-17,x+(d?7:-7),-20,x+(d?6:-6),-30);el(c,x+(d?8:-8),-15,6,3.500,'#3b2b2b',d?.4:-.4)}for(const x of[11,22]){el(c,x,-12,3.800,4.300,'#fff');el(c,x+.5,-11.500,2,2.600,INK)}el(c,26,-1,10,7,'#ff9fb8');for(const x of[22.5,29])el(c,x,-1,1.700,2.400,'#b9476a');el(c,-2,7,5,5,'#ffd23f');el(c,-2,10,1.700,1.700,'#a86f0a')"),
'melone':("","c.save();c.translate(15,-17);c.rotate(-.25);c.beginPath();c.rect(-30,-40,60,60);c.arc(15,-17,7,0,7,true);c.clip('evenodd');c.beginPath();c.arc(0,-2,19,Math.PI,0);c.closePath();P(c,'#2f8f4e');c.beginPath();c.arc(0,-2,16,Math.PI,0);c.closePath();P(c,'#eaffd6');c.beginPath();c.arc(0,-2,13.500,Math.PI,0);c.closePath();P(c,'#ff4f62');for(const[x,y]of[[-7,-6],[0,-10],[7,-6],[0,-5]])el(c,x,y,1.300,2,INK);c.restore();Z_(c,'#3f7d45',3,-14,-5,-22,-14,-16,-20);el(c,-11,-19,6,3.500,'#6fbf5a',-.4)"),
'burek':("","for(let i=0;i<3;i++){const u=calm?.3:(S.clock*.7+i/3)%1;c.globalAlpha*=1-u;Z_(c,'#fff',2.500,6+i*8,-20-u*14,2+i*8,-26-u*14,7+i*8,-32-u*14);c.globalAlpha=Math.min(1,c.globalAlpha/(1-u||1))}for(let q=0;q<2;q++)el(c,16,-16-q*4,17-q*5,7-q*1.500,q?'#f3c26b':'#d98a32');Z_(c,'#a95d1c',2,4,-17,16,-27,27,-17,20,-10,10,-15,15,-20,20,-17);rr(c,-22,-20,13,16,2,'#fff');rr(c,-22,-15,13,5,0,'#2f6fe0');el(c,-15.500,-20,6.500,2,'#f4f8ff');ln(c,[[-14,-20],[-8,-31]],2,'#ff6b8e')"),
'disco':("","c.save();const t=calm?0:S.clock*2|0;el(c,16,-20,14,14,'#8a7fd0');c.beginPath();c.ellipse(16,-20,14,14,0,0,7);c.clip();for(let i=0;i<7;i++)for(let j=0;j<7;j++){c.fillStyle=['#fff','#ff8ae0','#8ae9ff','#fff0a0','#b9a4ff'][(i*3+j*2+t)%5];c.fillRect(2.500+i*4.200,-33.500+j*4.200,3.400,3.400)}c.restore();for(let i=0;i<3;i++){c.save();c.globalAlpha*=glanz(0,i*2);funk(c,[4,30,20][i],[-32,-27,-38][i],8,['#fff','#ff8ae0','#ffe66b'][i]);c.restore()}"),
'nacht':("el(c,-16,15,13,6,'#dfe6ff');el(c,2,17,16,7,'#fff');el(c,21,15,13,6,'#dfe6ff')",
 "c.beginPath();c.arc(17,-22,13,0,7);P(c,'#ffe9a0');ln(c,[[11,-23],[15,-21]],2,'#a86f0a');ln(c,[[19,-21],[23,-23]],2,'#a86f0a');Z_(c,'#a86f0a',2,13,-16,17,-13,21,-16);el(c,9,-18,2.500,1.600,'#ffb36b');el(c,25,-18,2.500,1.600,'#ffb36b');F_(c,'#5a63d8',5,-27,6,-44,-10,-46,10,-50,28,-28,16,-32,5,-27);el(c,-11,-45,4,4,'#fff');for(const[x,y]of[[-22,-14],[-14,-26]])funk(c,x,y,6*glanz(0,x),'#ffe66b')"),
'feuer':("const f=calm?0:S.clock*14;for(const[l,w,k]of[[36,9,'#ff5a1f'],[25,6,'#ffae2e'],[15,3.500,'#fff2a0']]){const q=l+Math.sin(f+l)*5;F_(c,k,-16,-w*.3,-30-q*.3,-w-6,-26-q,-2+Math.sin(f)*3,-30-q*.3,w+4,-16,w*.5,-10,0,-16,-w*.3)}",
 "const f=calm?0:S.clock*10;for(const[x,h]of[[6,17],[15,24],[24,18]])for(const[m,k]of[[1,'#ff5a1f'],[.6,'#ffd23f']]){const q=h*m+Math.sin(f+x)*2.500;F_(c,k,x-6*m,-14,x-5*m,-14-q*.5,x+Math.sin(f+x)*2,-14-q,x+6*m,-14-q*.4,x+6*m,-14)}for(const x of[12,24]){el(c,x,-7,4.500,4,'#fff');el(c,x+1,-6.500,2,2.300,INK);ln(c,[[x-5,-12+(x>20?3:0)],[x+5,-12+(x>20?0:3)]],2.500,INK)}"),
}
for k,(un,auf) in DEKO.items():
    i=s.index("{id:'%s',n:"%k);s=s[:i]+"{id:'%s',un(c){%s},auf(c){%s},"%(k,un,auf)+s[i+len("{id:'%s',"%k):]
i=s.index("}}}];\nconst skin=()=>")
s=s[:i]+"}}},\n"+r'''  {id:'hai',n:'Haifisch',pr:250,col:'#5f8fb4',sole:'#35566f',trail:['#bfe6ff','#5f8fb4'],bits:['#8fd3ff','#fff','#5f8fb4'],p(c){c.fillStyle='#eaf4fa';c.fillRect(-32,2,74,14)},
    un(c){const w=calm?0:Math.sin(S.clock*9)*5;F_(c,'#4c7898',-20,-2,-32,-4,-44,-20+w,-38,-2,-44,14+w,-32,8,-20,6)},
    auf(c){F_(c,'#4c7898',2,-14,0,-28,-8,-34,12,-32,18,-15);for(const x of[20]){el(c,x,-10,4,4.500,'#fff');el(c,x+1,-9.500,2.200,3,INK);ln(c,[[x-5,-16],[x+5,-13]],2.500,'#35566f')}F_(c,'#7a1f2c',10,2,22,-3,37,-4,36,6,26,8,16,8,10,2);for(let i=0;i<5;i++){const x=14+i*4.600;c.beginPath();c.moveTo(x,.6-i*.9);c.lineTo(x+4,0-i*.9);c.lineTo(x+2,4.500-i*.7);P(c,'#fff')}for(const x of[1,5])Z_(c,'#35566f',1.800,x,-4,x+2,0,x,4)}},
  {id:'hendl',n:'Verrücktes Huhn',pr:350,col:'#fff6ec',sole:'#e8912a',trail:['#fff','#ffd98a'],bits:['#fff','#ffe9c8','#e8243a'],p(){},
    un(c){for(const[x,y,r]of[[-34,-16,-.9],[-38,-7,-.5],[-34,2,-.1]])el(c,x,y,11,4.500,y==-7?'#ffd98a':'#fff',r+1.2)},
    auf(c){const w=calm?0:Math.sin(S.clock*14)*.5;for(const[x,h]of[[10,7],[16,9],[22,7]])el(c,x,-20-h/2,4.500,h,'#e8243a');el(c,16,-12,13,11,'#fff6ec');for(const[x,r]of[[12,5.500],[22,4.500]]){el(c,x,-14,r,r,'#fff');c.beginPath();c.arc(x,-14,r,0,7);c.lineWidth=1.500;c.strokeStyle=INK;c.stroke();el(c,x+(x>20?-1:1.500),-13,1.900,1.900,INK)}c.beginPath();c.moveTo(26,-12);c.lineTo(40,-7);c.lineTo(26,-3);P(c,'#ffae2e');ln(c,[[27,-7.500],[37,-7]],1.500,'#b9701a');el(c,27,2,3,5,'#e8243a');c.save();c.translate(-4,-4);c.rotate(-.5+w);el(c,-7,0,12,6,'#ffe9c8');el(c,-9,3,8,4,'#fff');c.restore()}},
  {id:'opanke',n:'Goldene Opanke',pr:450,col:'#a8552a',sole:'#5b2a12',trail:['#ffd23f','#c3182f'],bits:['#ffd23f','#c3182f','#fff'],p(c){for(let i=-8;i<12;i++){ln(c,[[i*7,-22],[i*7+22,14]],2.500,'#d99a4a');ln(c,[[i*7+22,-22],[i*7,14]],2.500,'#7a3a18')}},
    un(){},
    auf(c){Z_(c,'#a8552a',9,24,3,42,4,42,-12,40,-24,30,-20);Z_(c,'#ffd23f',2.500,26,1,38,2,39,-12,37,-20,31,-18);el(c,30,-19,5,5,'#c3182f');el(c,28.500,-20.500,1.700,1.700,'#ff8f86');F_(c,'#c3182f',-2,-4,2,-20,14,-19,18,-13,12,-6,4,-8,-2,-4);blume(c,7,-13,3.600,'#ffd23f','#fff');for(let i=0;i<4;i++)el(c,-22+i*6,-4,2,2,'#ffd23f');Z_(c,'#c3182f',3,-16,-4,-20,-16,-10,-22)}},
  {id:'rakete',n:'Papuča-Rakete',pr:750,col:'#eef2f7',sole:'#c3261f',trail:['#fff2a0','#ffae2e','#c8ced8'],tbig:1,bits:['#ffd23f','#ff5a1f','#c8ced8'],p(c){c.fillStyle='#d8453e';c.fillRect(24,-30,20,50);c.fillStyle='#c8ced8';c.fillRect(-1,-30,5,50)},
    un(c){const f=calm?0:S.clock*18;for(const[l,w,k]of[[30,9,'#ff5a1f'],[20,6,'#ffd23f'],[11,3.500,'#fff']]){const q=l+Math.sin(f+l)*5;F_(c,k,-26,-w,-34-q*.4,-w,-28-q,0,-34-q*.4,w,-26,w)}F_(c,'#c3261f',-6,-6,-18,-14,-32,-26,-30,-12,-26,2);F_(c,'#c3261f',-8,8,-20,14,-34,22,-28,10,-24,4)},
    auf(c){rr(c,-31,-7,8,13,2,'#6b7280');el(c,13,-9,7.500,7.500,'#6b7280');el(c,13,-9,5.500,5.500,'#8ae9ff');el(c,11,-11,2,2,'#fff');for(const x of[-18,-10])el(c,x,1,1.500,1.500,'#8b97a8');ln(c,[[22,-16],[28,-28]],2,'#6b7280');el(c,28.500,-29,3.500,3.500,(calm||S.clock%1<.5)?'#ff4f7b':'#7a1f2c')}},
  {id:'glam',n:'Diva-Federn',pr:1100,col:'#ff5fa8',sole:'#c98a12',trail:['#ffb3d6','#ffe9a0','#fff'],tstar:1,bits:['#ffb3d6','#fff','#ffe66b'],p(c){for(let i=0;i<22;i++){c.save();c.globalAlpha*=glanz(0,i);funk(c,-28+(i*19)%66,-16+(i*11)%28,2.800,'#fff');c.restore()}},
    un(c,i){if(i!=1&&i!=5)F_(c,'#ffd23f',-26,2,-25,14,-22,25,-18,25,-18,14,-14,5)},
    auf(c){const w=calm?0:Math.sin(S.clock*6);for(const[x,y,a]of[[0,-14,-.9],[6,-21,-.5],[14,-24,0],[22,-22,.5],[28,-15,.9]]){c.save();c.translate(15,-9);c.rotate(a+w*.06);el(c,0,-14,5.500,12,'#ffb3d6');el(c,0,-15,3,9,'#ffe0ef');c.restore()}for(let i=0;i<7;i++)el(c,2+i*4.400,-9+Math.abs(i-3)*1.300,5,5,i%2?'#ffd1e6':'#fff');c.beginPath();c.moveTo(8,-10);c.lineTo(12,-16);c.lineTo(20,-16);c.lineTo(24,-10);c.lineTo(16,-1);P(c,'#8ae9ff');c.beginPath();c.moveTo(12,-10);c.lineTo(16,-16);c.lineTo(20,-10);c.lineTo(16,-1);P(c,'#e3fbff');c.save();c.globalAlpha*=glanz(0,3);funk(c,23,-17,9);c.restore()}}];
const skin=()=>'''+s[i+len("}}}];\nconst skin=()=>"):]
def sh(t):
    t=ers(t,"c.scale(s,s);\n","c.scale(s,s);if(sk?.un)sk.un(c,i);\n",1)
    t=ers(t,"muster(c,sk);if(!sk)el(c,14,0,7,2,'#ff7d97',.15);c.restore();return}","muster(c,sk);if(!sk)el(c,14,0,7,2,'#ff7d97',.15);if(sk?.auf){c.translate(3,8);sk.auf(c)}c.restore();return}",1)
    t=ers(t,"P(c,d.col);muster(c,sk);\n","P(c,d.col);muster(c,sk);if(sk?.auf){sk.auf(c);c.restore();return}\n",1)
    return t
zw("function shoe(c,i,x,y,s,rot,sk=skin())","\nfunction mug(",sh)
r('q.scale(3,3);shoe(q,i,34,26,k,0,sk);return c}','q.scale(3,3);sk?.auf?shoe(q,i,38,33,k*.68,0,sk):shoe(q,i,34,26,k,0,sk);return c}')
r('shoe(q,m,22,17,.68,0);e.append','const dk=m!=3&&skin()?.auf;shoe(q,m,dk?25:22,dk?20:17,dk?.5:.68,0);e.append')
r('poster(c,520,o.h,o.k,win','const kk=o.k*(kleid().id?.8:1);poster(c,520,o.h-75*(o.k-kk),kk,win')
r('id="bSh">Schuhe</button>','id="bSh">Garderobe</button>')
r('<h2>Schuhschrank</h2>','<h2>Garderobe</h2>')
r('Neu im Schuhschrank:','Neu in der Garderobe:')
r('Schuhschrank mit sechs','Garderobe mit sechs')
r("#bSh.neu::after{content:'';position:absolute;top:5px;right:6px;","#start .row .s{font-size:clamp(11.500px,3.800vw,17px)}#bSh.neu::after{content:'';position:absolute;top:-4px;right:-3px;")
r('window.papuca={spruch,','window.papuca={shoe,mama,spruch,')
open(p,'w').write(s);open('/home/claude/v11/g.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])
