// usage: node calm.js index.html
// Covers: taps that drift, stale pointers, stable swatches, colour ideas, premium palettes, calm music.
const {chromium}=require('playwright');const path=require('path');
const FILE='file://'+path.resolve(process.argv[2]||'../index.html');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});
 const ctx=await b.newContext({viewport:{width:1280,height:900}});const pg=await ctx.newPage();
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.route(/^https?:/,r=>r.abort());await pg.goto(FILE);await pg.evaluate(()=>localStorage.clear());await pg.reload();
 await pg.evaluate(()=>open(0));await pg.waitForTimeout(150);

 // a big, empty shape to tap, and where it sits on screen
 const spot=async()=>pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')].filter(e=>S.data[S.cur].f[e.dataset.i]===undefined&&e.getBBox().width>40&&e.getBBox().height>40);
  for(const e of els){const bb=e.getBBox(),p=document.getElementById('art').createSVGPoint();for(let t=0;t<60;t++){p.x=bb.x+Math.random()*bb.width;p.y=bb.y+Math.random()*bb.height;if(!e.isPointInFill(p))continue;
   const s=p.matrixTransform(e.getScreenCTM()),top=document.elementFromPoint(s.x,s.y);if(top===e&&targetAt(s.x,s.y)===e&&s.x>20&&s.y>20&&s.x<1260&&s.y<700)return{n:e.dataset.i,x:s.x,y:s.y}}}return null});
 const painted=n=>pg.evaluate(n=>S.data[S.cur].f[n]!==undefined,n);
 const tap=async(p,drift,hold=40)=>{await pg.mouse.move(p.x,p.y);await pg.mouse.down();if(drift)await pg.mouse.move(p.x+drift,p.y+drift*.4,{steps:3});await pg.waitForTimeout(hold);await pg.mouse.up();await pg.waitForTimeout(80)};

 // ---- taps
 let p=await spot();await tap(p,0);ok(await painted(p.n),'plain tap paints');
 p=await spot();await tap(p,9);ok(await painted(p.n),'a tap that drifts 10px while pressed still paints');
 p=await spot();await tap(p,18);ok(await painted(p.n),'a tap that drifts 20px while pressed still paints (it was dropped before)');
 p=await spot();await tap(p,70);ok(!(await painted(p.n)),'a 70px drag is a drag, not a tap');
 // a press is painted where it started, not where it ended
 p=await spot();const q=await spot();
 await pg.mouse.move(p.x,p.y);await pg.mouse.down();await pg.mouse.move(p.x+6,p.y+3,{steps:2});await pg.mouse.up();await pg.waitForTimeout(80);
 ok(await painted(p.n),'the shape under the press is the one painted');
 // a lost release must never block later taps
 await pg.evaluate(()=>{pts.set(99,[0,0]);gesture=true});
 p=await spot();await tap(p,0);ok(await painted(p.n),'a stale pointer left behind does not block the next tap');

 // ---- swatches
 const sw=await pg.$('#cols button.sw:not(.on):not(.erase)');const key=await sw.getAttribute('data-k');
 await pg.evaluate(k=>{const b=document.querySelector(`#cols [data-k="${k}"]`);b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerType:'mouse',button:0}))},key);
 ok(await pg.evaluate(()=>S.color)===key,'a swatch is chosen on press, no second click needed');
 const held=await pg.evaluateHandle(()=>document.querySelector('#cols .sw'));
 p=await spot();await tap(p,0);
 ok(await held.evaluate(e=>e.isConnected),'swatch buttons are not rebuilt while you paint');

 // ---- colour ideas
 await pg.evaluate(()=>{S.color=pal(plist(S.cur,S.pal))[0][0];ui()});
 ok(await pg.evaluate(()=>document.querySelectorAll('#suggest .chip').length)===3,'three "pairs well with" colours are shown');
 const chip=await pg.$('#suggest .chip');const ck=await chip.getAttribute('data-k');await chip.click();
 ok(await pg.evaluate(()=>S.color)===ck,'tapping a suggested colour selects it');
 ok(!(await pg.evaluate(c=>[...document.querySelectorAll('#suggest .chip')].some(x=>x.dataset.k===c),ck)),'a colour is never suggested next to itself');
 const labels=[];
 for(let i=0;i<3;i++){await pg.click('#bSug');labels.push(await pg.evaluate(()=>({l:document.querySelector('#suggest .sl').textContent,rec:document.querySelectorAll('#cols .sw.rec').length,guide:document.getElementById('cols').classList.contains('guide')})))}
 ok(labels.every(x=>x.guide&&x.rec>=3&&x.rec<=5),'each suggestion rings 3 to 5 colours: '+labels.map(x=>x.l+' '+x.rec).join(' / '));
 ok(new Set(labels.map(x=>x.l)).size===3,'three different combinations');
 await pg.click('#bSug');ok(await pg.evaluate(()=>!document.getElementById('cols').classList.contains('guide')),'a fourth press switches suggestions off');
 // every page offers combinations in every palette that is open to it
 const all=await pg.evaluate(()=>{let bad=[];for(let i=0;i<ART.length;i++){S.cur=i;for(let k=0;k<PALS.length;k++){S.pal=k;const c=combos(swatches());if(c.length!==3||c.some(x=>x.items.length<3))bad.push(i+1+'/'+PALS[k])}}S.cur=0;S.pal=0;return bad});
 ok(all.length===0,'combinations exist for every page and palette'+(all.length?': '+all.join(', '):''));

 // ---- premium palettes
 await pg.evaluate(()=>{open(0);ui()});
 const state=()=>pg.evaluate(()=>[...document.querySelectorAll('#pals button')].map(b=>b.textContent.replace('✦ ','')+(b.disabled?'*':'')).join('|'));
 ok((await state()).includes('Gilded · locked*'),'Gilded starts locked: '+await state());
 await pg.evaluate(()=>{shapes(0).forEach((s,n)=>{if(s[1]==0)S.data[0].f[n]="#c4973f"});open(0)});
 ok((await state()).includes('Gilded · locked*'),'one finished page is not enough');
 // finish page 2 for real, with the last tap, to see the unlock message
 const last=await pg.evaluate(()=>{open(1);const sh=shapes(1);let lastN=null;sh.forEach((s,n)=>{if(s[1]===0)lastN=n});sh.forEach((s,n)=>{if(s[1]===0&&n!==lastN)S.data[1].f[n]="#c4973f"});persist();open(1);
  const e=document.querySelector(`#art [data-i="${lastN}"]`),bb=e.getBBox(),r=e.getBoundingClientRect();return{n:lastN,small:Math.max(bb.width,bb.height)<110,x:r.left+r.width/2,y:r.top+r.height/2}});
 await pg.evaluate(()=>{S.color="#8d4f4a";ui()});
 await pg.evaluate(n=>colourAt(document.querySelector(`#art [data-i="${n}"]`),0,0),last.n);await pg.waitForTimeout(2800);
 const msg=await pg.evaluate(()=>document.getElementById('dB').textContent);
 ok(/Gilded/.test(msg)&&/now open/.test(msg),'finishing the second page announces the Gilded palette');
 await pg.evaluate(()=>document.getElementById('dlg').close());
 ok((await state()).includes('✦ Gilded')===false&&/\|Gilded\|/.test('|'+await state()+'|'),'Gilded is now open: '+await state());
 await pg.click('#pals button[data-p="3"]');
 const premium=await pg.evaluate(()=>[...document.querySelectorAll('#cols .sw:not(.erase)')].map(b=>b.title));
 ok(premium.length===10&&premium.includes('Gold leaf')&&premium.includes('Rose gold'),'Gilded offers ten named colours: '+premium.join(', '));
 ok(await pg.evaluate(()=>S.color===pal(plist(S.cur,3))[0][0]),'choosing a palette selects its first colour');
 await pg.evaluate(()=>open(2));await pg.click('#pals button[data-p="3"]');
 p=await spot();await tap(p,0);ok(await painted(p.n),'a premium colour paints');
 await pg.evaluate(()=>{persist()});await pg.reload();await pg.evaluate(()=>open(2));
 ok(await pg.evaluate(()=>Object.values(S.data[2].f).includes(C.champagne)),'premium fills survive a reload');
 ok(/Premium palettes open: 1 of 3/.test(await pg.evaluate(()=>{home();return document.querySelector('.hero .pre').textContent})),'the contents page counts the open premium palettes');

 // ---- calm music
 await pg.evaluate(()=>open(0));
 ok(await pg.evaluate(()=>Calm.playing)===false,'music is off by default');
 await pg.click('#bMusic');await pg.waitForTimeout(1800);
 const m=await pg.evaluate(()=>({playing:Calm.playing,state:Calm.ctx&&Calm.ctx.state,gain:Calm.rig&&Calm.rig.master.gain.value,btn:document.getElementById('bMusic').classList.contains('on')}));
 ok(m.playing&&m.state==='running'&&m.gain>.02&&m.btn,'Calm music starts and fades in: '+JSON.stringify(m));
 await pg.evaluate(()=>{const v=document.querySelector('.vol');v.value=80;v.dispatchEvent(new Event('input',{bubbles:true}))});await pg.waitForTimeout(600);
 ok(await pg.evaluate(()=>Calm.rig.master.gain.value)>m.gain,'the volume slider changes the level');
 await pg.keyboard.press('u');await pg.waitForTimeout(2800);
 ok(await pg.evaluate(()=>!Calm.playing&&Calm.ctx.state==='suspended'),'U switches it off and the audio engine rests');
 await pg.keyboard.press('u');await pg.waitForTimeout(500);ok(await pg.evaluate(()=>Calm.playing),'U switches it back on');
 // remembered between visits: it starts with the first tap, never before
 await pg.reload();await pg.waitForTimeout(150);
 ok(await pg.evaluate(()=>!Calm.playing),'after a reload nothing plays until you touch the page');
 await pg.mouse.click(300,300);await pg.waitForTimeout(800);ok(await pg.evaluate(()=>Calm.playing),'your choice resumes with your first tap');
 await pg.click('.musicBtn >> nth=0');await pg.waitForTimeout(300);ok(await pg.evaluate(()=>!Calm.playing),'the music button still turns it off');
 // is it gentle? render 40 seconds offline at full volume
 const lev=await pg.evaluate(async()=>{const sr=22050,ctx=new OfflineAudioContext(2,sr*40,sr),rig=calmRig(ctx,ctx.destination);rig.master.gain.value=.9;for(let s=0;s<4;s++)calmSlot(ctx,rig,s*SLOT,s,rng(s*977+13));
  const buf=await ctx.startRendering();let pk=0,sum=0,n=0;for(let c=0;c<2;c++){const d=buf.getChannelData(c);for(let i=0;i<d.length;i++){const a=Math.abs(d[i]);if(a>pk)pk=a;sum+=d[i]*d[i];n++}}return{peak:+pk.toFixed(3),rms:+Math.sqrt(sum/n).toFixed(4)}});
 ok(lev.peak<.5&&lev.rms>.004,'at full volume the music is audible but never loud: '+JSON.stringify(lev));

 ok(errs.length===0,'no page errors'+(errs.length?': '+errs.join(' | '):''));
 await b.close();console.log(fails?`\n${fails} FAILED`:'\nALL PASSED');process.exit(fails?1:0);
})();
