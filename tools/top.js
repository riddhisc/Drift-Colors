const d=require('./'+process.argv[2]);const L=require('fs').readFileSync(process.argv[3],'utf8').split('\n');
const only=(process.argv[4]||'').split(',').filter(Boolean).map(Number);
for(const r of d.res){if(only.length&&!only.includes(r.page))continue;
const e=Object.entries(r.attrib).sort((a,b)=>b[1]-a[1]).slice(0,10);
console.log('\n#'+r.page,r.name,'('+r.fillable+' regions, '+r.taps+' taps, tinyTaps '+r.tinyTaps+')');
for(const [k,v] of e){let ctx='';const m=k.match(/inline L(\d+)/);if(m)ctx='  '+L[+m[1]-1].trim().slice(0,80);const t=r.tinyAttrib[k]||0;console.log('  ',String(v).padStart(4),(t?'(tiny '+t+') ':'').padEnd(10),k+ctx)}}
