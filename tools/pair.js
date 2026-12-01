const sharp=require('sharp');(async()=>{for(let i=1;i<=12;i++){const n=String(i).padStart(2,'0');
const a=await sharp(`shots_before/p${n}.png`).resize(900).toBuffer(),b=await sharp(`shots_after/p${n}.png`).resize(900).toBuffer();
const h=(await sharp(a).metadata()).height;
await sharp({create:{width:1840,height:h,channels:3,background:'#d8cdb8'}}).composite([{input:a,left:0,top:0},{input:b,left:940,top:0}]).png().toFile(`/mnt/user-data/outputs/screenshots/page${n}_before_after.png`)}
await sharp('sheetP.png').toFile('/mnt/user-data/outputs/screenshots/coloured_preview_pages_4_6_7_12.png');
await sharp('ui_app.png').toFile('/mnt/user-data/outputs/screenshots/ui_whats_left_and_progress.png');
await sharp('ui_contents.png').toFile('/mnt/user-data/outputs/screenshots/ui_contents.png');
})();
