const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const FILE='file://'+path.resolve(process.argv[2]),OLD='file://'+path.resolve(process.argv[3]);
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1200,height:900},acceptDownloads:true});
 const pg=await ctx.newPage();const errs=[];
 pg.on('pageerror',e=>errs.push('pageerror: '+e.message));pg.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED|ERR_INTERNET|Failed to load resource/.test(m.text()))errs.push('console: '+m.text())});
 await pg.route(/^https?:/,r=>r.abort());
 await pg.goto(FILE);
 ok(await pg.locator('.card').count()===12,'contents shows 12 page cards');
 ok(await pg.evaluate(()=>!!document.querySelector('.hero svg path')),'cover illustration renders');
 // ---- drawing diff old vs new => REV must differ for every changed page
 const sig=async url=>{const q=await ctx.newPage();await q.route(/^https?:/,r=>r.abort());await q.goto(url);const r=await q.evaluate(()=>({sig:ART.map((c,i)=>{let h=0;const s=JSON.stringify(shapes(i).map(x=>[x[0],x[1]===3?0:x[1]]));for(let k=0;k<s.length;k++)h=(h*31+s.charCodeAt(k))|0;return h}),rev:ART.map((c,i)=>REV[i]||0)}));await q.close();return r};
 const A=await sig(OLD),B=await sig(FILE);
 let allBumped=true;const changed=[];A.sig.forEach((h,i)=>{if(h!==B.sig[i]){changed.push(i+1);if(B.rev[i]===A.rev[i])allBumped=false}});
 ok(allBumped,`every redrawn page (${changed.join(',')}) has a bumped REV`);
 // ---- old saves are discarded for redrawn pages
 const q=await ctx.newPage();await q.route(/^https?:/,r=>r.abort());
 await q.addInitScript(()=>{if(!sessionStorage.seeded){sessionStorage.seeded=1;localStorage.setItem('driftcolors2',JSON.stringify({data:Array.from({length:12},(_,i)=>({f:{3:'#c98b8b',5:'#9cab88'},r:i===1?2:0}))}))}});
 await q.goto(FILE);const sv=await q.evaluate(()=>S.data.map(d=>Object.keys(d.f).length));ok(sv.every(n=>n===0),'old saves dropped on every redrawn page: '+sv.join(','));await q.close();
 // ---- every page: open, count, paint, undo, redo
 const counts=[];
 for(let i=0;i<12;i++){
  await pg.evaluate(i=>{document.querySelector(`.card[data-i="${i}"]`).disabled=false;},i);
  await pg.evaluate(i=>open(i),i);
  const info=await pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')],g=clusters(S.cur),keys=new Set(els.map(e=>g[e.dataset.i]?Math.min(...g[e.dataset.i]):e.dataset.i));return{regions:els.length,taps:keys.size}});
  counts.push(info);
  // real mouse click on the biggest region near the stage centre
  const pt=await pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')];let best=null,ba=0;for(const e of els){const b=e.getBBox();const a=b.width*b.height;if(a>ba&&a<60000){ba=a;best=e}}const r=best.getBoundingClientRect();return{n:best.dataset.i,x:r.left+r.width/2,y:r.top+r.height/2}});
  const before=await pg.evaluate(()=>Object.keys(S.data[S.cur].f).length);
  const hit=await pg.evaluate(([x,y])=>{const e=document.elementFromPoint(x,y);return e&&e.dataset&&e.dataset.i},[pt.x,pt.y]);
  if(hit!=null){await pg.mouse.click(pt.x,pt.y);await pg.waitForTimeout(80)}
  const after=await pg.evaluate(()=>Object.keys(S.data[S.cur].f).length);
  ok(after>before,`page ${i+1}: click paints (${before}→${after}), ${info.regions} regions / ${info.taps} taps`);
  if(i===0||i===5||i===11){
   await pg.click('#bUndo');await pg.waitForTimeout(60);ok(await pg.evaluate(()=>Object.keys(S.data[S.cur].f).length)===before,`page ${i+1}: undo`);
   await pg.click('#bRedo');await pg.waitForTimeout(60);ok(await pg.evaluate(()=>Object.keys(S.data[S.cur].f).length)===after,`page ${i+1}: redo`);
  }
 }
 // ---- save + reload persistence
 await pg.evaluate(()=>open(0));
 await pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')];S.color=C.terra;for(const e of els.slice(0,25))colourAt(e,0,0)});
 await pg.waitForTimeout(300);
 const n0=await pg.evaluate(()=>Object.keys(S.data[0].f).length);await pg.click('#bSave');
 await pg.reload();const n1=await pg.evaluate(()=>Object.keys(S.data[0].f).length);ok(n1===n0&&n0>0,`save + reload keeps fills (${n0} → ${n1})`);
 ok(await pg.evaluate(()=>!!document.querySelector('.card[data-i="0"] .st')&&/coloured · /.test(document.querySelector('.card[data-i="0"] .st').textContent)),'contents card shows percent + medals');
 // ---- download PNG
 await pg.evaluate(()=>open(0));
 const [dl]=await Promise.all([pg.waitForEvent('download',{timeout:8000}),pg.click('#bDl')]);
 const f=await dl.path();ok(fs.statSync(f).size>20000&&fs.readFileSync(f).slice(1,4).toString()==='PNG',`download produced a PNG (${fs.statSync(f).size} bytes, ${dl.suggestedFilename()})`);
 // ---- what's left / next spot
 await pg.click('#bLeft');ok(await pg.evaluate(()=>$('art').classList.contains('hl')&&$('bLeft').getAttribute('aria-pressed')==='true'),'Show what\'s left toggles highlight');
 const glow=await pg.evaluate(()=>{const e=document.querySelector('#art [data-i][fill="#fffaf0"]');return e?getComputedStyle(e).stroke:null});ok(glow&&glow!=='none'&&glow.includes('194'),'uncoloured shapes get the highlight stroke: '+glow);
 await pg.click('#bLeft');
 const left0=await pg.evaluate(()=>leftSpots().length);await pg.click('#bNext');await pg.waitForTimeout(400);
 ok(await pg.evaluate(()=>document.querySelectorAll('#art .ping').length>0),'Next spot pings a shape');
 ok(left0>0&&/spots? left/.test(await pg.textContent('#left')),'progress shows spots left: '+await pg.textContent('#left'));
 // ---- palette unlock: Studio at 25%
 await pg.evaluate(()=>{S.data[0]={f:{},h:[],r:[]};open(0)});
 ok(await pg.evaluate(()=>$('pals').children[2].disabled),'Studio locked at 0%');
 await pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')];S.color=C.terra;const need=Math.ceil(els.length*.26);let c=0;for(const e of els){if(c>=need)break;colourAt(e,0,0);c=Object.keys(S.data[0].f).length}ui()});
 await pg.waitForTimeout(200);
 ok(await pg.evaluate(()=>!$('pals').children[2].disabled),'Studio opens at 25%');
 await pg.evaluate(()=>{document.getElementById('dlg').open&&document.getElementById('dlg').close()});
 await pg.click('#pals button[data-p="2"]');ok(await pg.evaluate(()=>$('cols').children.length===11),'Studio palette shows 10 colours + eraser');
 // ---- snapping: tap just beside a tiny shape
 const snap=await pg.evaluate(()=>{open(5);const sm=S.boxes.filter(c=>c.w*c.h<260&&c.w*c.h>40).slice(0,60);const r=$('art').getBoundingClientRect(),sc=r.width/800;
   for(const c of sm){const px=r.left+(c.x+c.w+3/sc)*sc,py=r.top+(c.y+c.h/2)*sc;const e=document.elementFromPoint(px,py);if(e&&e.dataset.i!==c.e.dataset.i){const got=targetAt(px,py),gi=got&&got.dataset.i,dist=cc=>{const dx=Math.max(cc.x-(c.x+c.w+3/sc),0,(c.x+c.w+3/sc)-cc.x-cc.w),dy=Math.max(cc.y-(c.y+c.h/2),0,(c.y+c.h/2)-cc.y-cc.h);return Math.hypot(dx,dy)};const gb=S.boxes.find(q=>q.e===got);return{want:c.e.dataset.i,got:gi,hit:e.dataset.i,ok:gi===c.e.dataset.i||(clusters(5)[c.e.dataset.i]||[]).includes(gi)||(gb&&dist(gb)<=dist(c)+1e-6)}}}return null});
 ok(snap&&snap.ok&&snap.got!==snap.hit,'tap just beside a small shape snaps to it: '+JSON.stringify(snap));
 // ---- keyboard shortcuts don't throw
 await pg.evaluate(()=>open(2));for(const k of['l','n','p','b','+','0','e','1']){await pg.keyboard.press(k)}
 // ---- Auto-finish still appears at 80%
 await pg.evaluate(()=>{S.data[1]={f:{},h:[],r:[]};open(1);const els=[...document.querySelectorAll('#art [data-i]')];S.color=C.sage;els.slice(0,Math.ceil(els.length*.82)).forEach(e=>colourAt(e,0,0));ui()});
 ok(await pg.evaluate(()=>!$('bAuto').hidden),'Auto-finish appears at 80%');
 // ---- driftAudit tool
 const au=await pg.evaluate(()=>window.driftAudit().map(r=>r.taps));ok(au.length===12,'driftAudit() works: '+au.join(','));
 console.log('COUNTS',JSON.stringify(counts.map(c=>c.taps)));
 console.log('console errors:',errs.length?errs:'none');ok(errs.length===0,'no console errors');
 // ---- phone viewport tap
 const m=await b.newContext({viewport:{width:390,height:780},hasTouch:true,isMobile:true});const mp=await m.newPage();const me=[];mp.on('pageerror',e=>me.push(e.message));await mp.route(/^https?:/,r=>r.abort());await mp.goto(FILE);
 await mp.evaluate(()=>open(0));await mp.waitForTimeout(100);
 const tp=await mp.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')];let best=null,ba=0;for(const e of els){const b=e.getBBox(),a=b.width*b.height;if(a>ba&&a<30000){ba=a;best=e}}const r=best.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2}});
 await mp.touchscreen.tap(tp.x,tp.y);await mp.waitForTimeout(100);
 ok(await mp.evaluate(()=>Object.keys(S.data[0].f).length>0),'phone: tap paints');ok(me.length===0,'phone: no errors');
 await mp.screenshot({path:'phone.png'});
 await b.close();console.log(fails?`\n${fails} FAILED`:'\nALL PASSED');process.exit(fails?1:0);
})();
