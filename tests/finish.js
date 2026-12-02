// usage: node finish.js index.html  -- finishing a page: buttons rest, celebration, then the way forward
const {chromium}=require('playwright');const path=require('path');
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:900}});
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.route(/^https?:/,r=>r.abort());await pg.goto('file://'+path.resolve(process.argv[2]||'../index.html'));
 await pg.evaluate(()=>localStorage.clear());await pg.reload();
 await pg.evaluate(()=>{open(1);S.color="#8d4f4a";ui()});await pg.waitForTimeout(200);
 const st=()=>pg.evaluate(()=>({next:document.getElementById('bNext').disabled,left:document.getElementById('bLeft').disabled,go:!document.getElementById('bGo').hidden,goText:document.getElementById('bGo').textContent,dlg:document.getElementById('dlg').open,conf:document.querySelectorAll('.cele i').length,hl:document.getElementById('art').classList.contains('hl')}));
 ok(!(await st()).next&&!(await st()).go,'while colouring: Next spot is on, no Next page button');
 // colour everything except one shape, switch on the highlight
 const lastN=await pg.evaluate(()=>{const sh=shapes(1);let l=null;sh.forEach((s,n)=>{if(s[1]===0)l=n});sh.forEach((s,n)=>{if(s[1]===0&&n!==l)S.data[1].f[n]="#c4973f"});persist();open(1);S.color="#8d4f4a";ui();return l});
 await pg.click('#bLeft');ok((await st()).hl,'Show what\'s left is on with one spot remaining');
 ok(!(await st()).next,'one spot left: Next spot is active');
 // paint the last spot with a real tap
 await pg.evaluate(n=>colourAt(document.querySelector(`#art [data-i="${n}"]`),0,0),lastN);await pg.waitForTimeout(500);
 let s=await st();
 ok(s.next&&s.left,'page finished: Next spot and Show what\'s left are switched off');
 ok(!s.hl,'the highlight is switched off too');
 ok(s.go&&s.goText==='Next page','a Next page button appears in the toolbar');
 ok(s.conf>20,'the celebration plays over the page ('+s.conf+' petals)');
 ok(!s.dlg,'the dialog waits for the celebration instead of covering it');
 await pg.keyboard.press('n');await pg.waitForTimeout(100);ok(!(await pg.evaluate(()=>document.querySelectorAll('.ping').length)),'the N key does nothing on a finished page');
 await pg.waitForTimeout(1600);s=await st();
 const txt=await pg.evaluate(()=>({k:document.getElementById('dK').textContent,t:document.getElementById('dT').textContent,ok:document.getElementById('dOk').textContent,alt:document.getElementById('dAlt').textContent,altHidden:document.getElementById('dAlt').hidden}));
 ok(s.dlg&&/complete/.test(txt.k)&&txt.ok==='Next page'&&txt.alt==='Read the story'&&!txt.altHidden,'then the dialog offers: '+JSON.stringify(txt));
 // read the story, then go on
 await pg.click('#dAlt');await pg.waitForTimeout(100);
 const sd=await pg.evaluate(()=>({t:document.getElementById('dT').textContent,ok:document.getElementById('dOk').textContent,altHidden:document.getElementById('dAlt').hidden}));
 ok(sd.t==='After Closing'&&sd.ok==='Next page'&&sd.altHidden,'Read the story shows the story, still ending in Next page');
 await pg.click('#dOk');await pg.waitForTimeout(300);
 ok(await pg.evaluate(()=>S.cur)===2,'Next page opens page 3');
 // back to page 2: undo wakes the buttons, redo rests them
 await pg.evaluate(()=>open(1));await pg.waitForTimeout(150);ok((await st()).next&&(await st()).go,'reopening the finished page: Next spot off, Next page shown');
 await pg.click('#bUndo');await pg.waitForTimeout(300);s=await st();
 ok(!s.next&&!s.left&&!s.go,'after Undo: Next spot and Show what\'s left come back, Next page goes');
 await pg.click('#bNext');await pg.waitForTimeout(150);ok(await pg.evaluate(()=>document.querySelectorAll('.ping').length)>0,'Next spot points at the one remaining spot');
 await pg.click('#bRedo');await pg.waitForTimeout(500);s=await st();
 ok(s.next&&s.left&&s.go,'after Redo the page is finished again: buttons rest');
 ok(!s.dlg,'undo and redo do not throw the celebration dialog again');
 // an undo during the pause must cancel the dialog
 await pg.evaluate(()=>{document.getElementById('bUndo').click()});
 await pg.evaluate(n=>{S.color="#8d4f4a";colourAt(document.querySelector(`#art [data-i="${n}"]`),0,0)},lastN);await pg.waitForTimeout(300);
 await pg.click('#bUndo');await pg.waitForTimeout(2200);
 ok(!(await st()).dlg,'if you undo during the celebration, no "complete" dialog appears');
 // last page ends at the contents
 await pg.evaluate(()=>{open(ART.length-1);ui()});
 await pg.evaluate(()=>{shapes(S.cur).forEach((s,n)=>{if(s[1]===0)S.data[S.cur].f[n]="#c4973f"});persist();open(S.cur)});
 ok((await st()).goText==='Back to contents','the final page offers Back to contents');
 ok(errs.length===0,'no page errors'+(errs.length?': '+errs.join(' | '):''));
 await pg.screenshot({path:'/tmp/claude-0/-home-claude/85adc2ac-c1c6-5fc8-88ec-a20c48c1ea03/scratchpad/final.png'});
 await b.close();console.log(fails?`\n${fails} FAILED`:'\nALL PASSED');process.exit(fails?1:0);
})();
