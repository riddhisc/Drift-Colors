const sharp=require('sharp');const [,,dir,out,...pages]=process.argv;
(async()=>{const W=560,H=420,cols=2;const rows=Math.ceil(pages.length/cols);
const comps=[];for(let i=0;i<pages.length;i++){const b=await sharp(`${dir}/p${pages[i].padStart(2,'0')}.png`).resize(W,H).toBuffer();comps.push({input:b,left:(i%cols)*W,top:Math.floor(i/cols)*H})}
await sharp({create:{width:W*cols,height:H*rows,channels:3,background:'#fff'}}).composite(comps).png().toFile(out)})();
