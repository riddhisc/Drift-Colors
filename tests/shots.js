// usage: node shots.js file.html outdir [pages comma list] [--paint]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
 const [,,file,out,pl,paint,grid]=process.argv;fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1200,height:960}});
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.route(/^https?:/,r=>r.abort());await pg.goto('file://'+require('path').resolve(file));
 const pages=(pl&&pl!=='all'?pl.split(',').map(Number):[...Array(12).keys()].map(i=>i+1));
 for(const p of pages){
  await pg.evaluate(i=>{open(i);},p-1);
  if(paint==='--paint'){await pg.evaluate(()=>{const els=[...document.querySelectorAll('#art [data-i]')];const cols=Object.values(C);els.forEach((e,k)=>e.setAttribute('fill',cols[(k*7+3)%cols.length]))})}
  if(grid==='--grid'||paint==='--grid'){await pg.evaluate(()=>{const g=document.createElementNS('http://www.w3.org/2000/svg','g');g.setAttribute('pointer-events','none');let h='';for(let x=0;x<=800;x+=100)h+=`<path d="M${x} 0V600" stroke="#e0245e" stroke-width="1" opacity=".55"/><text x="${x+3}" y="12" font-size="13" fill="#e0245e">${x}</text>`;for(let y=0;y<=600;y+=100)h+=`<path d="M0 ${y}H800" stroke="#e0245e" stroke-width="1" opacity=".55"/><text x="3" y="${y-3}" font-size="13" fill="#e0245e">${y}</text>`;g.innerHTML=h;document.getElementById('art').appendChild(g)})}
  await pg.waitForTimeout(150);
  await (await pg.$('#frame')).screenshot({path:`${out}/p${String(p).padStart(2,'0')}.png`});
 }
 console.log('errors:',errs.length?errs:'none');await b.close();
})();
