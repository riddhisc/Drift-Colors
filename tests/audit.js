// usage: node audit.js file.html out.json [--trace]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
  const [,,file,out,trace]=process.argv;
  let src=fs.readFileSync(file,'utf8');
  const lines=src.split('\n');
  const tmp='/home/claude/work/_audit_tmp.html';
  if(trace){
    src=src.replace("const f=d=>F.push([d,0]), k=(d,w=1)=>F.push([d,1,w]), ink=d=>F.push([d,2]);",
      "var TR=[];const T=()=>TR.push(new Error().stack);const f=d=>{T();return F.push([d,0])}, k=(d,w=1)=>{T();return F.push([d,1,w])}, ink=d=>{T();return F.push([d,2])};");
    src=src.replace("draw:()=>{F=[];seed(o.seed||7);fn();return F}","draw:()=>{F=[];TR=[];seed(o.seed||7);fn();return F}");
  }
  fs.writeFileSync(tmp,src);
  const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1100,height:900}});
  const errs=[];pg.on('pageerror',e=>errs.push('pageerror '+e.message));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_|Failed to load resource/.test(m.text()))errs.push('console '+m.text())});
  await pg.route(/^https?:/,r=>r.abort());
  await pg.goto('file://'+tmp);
  const res=await pg.evaluate((trace)=>{
    const out=[];
    for(let i=0;i<ART.length;i++){
      let attrib=null,who={},tinyAttrib={};
      if(trace){
        const raw=ART[i].draw(); const tr=TR.slice();
        const sk=new Set(SKIP[i]||[]);
        attrib={};
        raw.forEach((s,n)=>{ if(s[1]!==0||sk.has(n))return;
          const fr=tr[n].split('\n').slice(1).map(l=>l.trim()).filter(l=>l.startsWith('at '));
          // frame 0 = T, 1 = f/k/ink
          let name=null,line=null;
          for(let q=2;q<fr.length;q++){const m=fr[q].match(/^at (?:async )?([^\s(]+) \(.*:(\d+):(\d+)\)$/);const m2=fr[q].match(/^at .*:(\d+):(\d+)$/);
            if(/^draw$|^Object\.draw|^shapes|^cover|^open|^Array|^eval/.test(m?m[1]:'')) break;
            if(m){name=m[1];continue}   // keep climbing: outermost named helper wins
            if(m2&&!m){ if(!name)line=+m2[1]; break }
          }
          const key=name?name:('inline L'+line);
          attrib[key]=(attrib[key]||0)+1;who[n]=key;
        });
      }
      S.cur=i; open(i);
      const els=[...document.querySelectorAll('#art [data-i]')];
      const g=clusters(i);for(const e of els){const b=e.getBBox();if(b.width*b.height<200&&who[e.dataset.i]){const kk=who[e.dataset.i];tinyAttrib[kk]=(tinyAttrib[kk]||0)+1}}
      const info=els.map(e=>({n:e.dataset.i,b:e.getBBox()}));
      const keyOf=n=>g[n]?g[n].slice().sort((a,b)=>a-b)[0]:n;
      const taps={};
      for(const {n,b} of info){const k=keyOf(n);const t=taps[k]||(taps[k]={x0:1e9,y0:1e9,x1:-1e9,y1:-1e9,c:0});t.x0=Math.min(t.x0,b.x);t.y0=Math.min(t.y0,b.y);t.x1=Math.max(t.x1,b.x+b.width);t.y1=Math.max(t.y1,b.y+b.height);t.c++}
      const tv=Object.values(taps);
      const area=b=>b.width*b.height;
      out.push({page:i+1,name:ART[i].name,level:LEVELS[level(i)],fillable:total(i),skipped:(SKIP[i]||[]).length,
        tinyRegions:info.filter(o=>area(o.b)<200).length, smallRegions:info.filter(o=>area(o.b)<600).length,
        taps:tv.length, tinyTaps:tv.filter(t=>(t.x1-t.x0)*(t.y1-t.y0)<200).length, smallTaps:tv.filter(t=>(t.x1-t.x0)*(t.y1-t.y0)<600).length,
        attrib,tinyAttrib});
    }
    return out;
  },!!trace);
  fs.writeFileSync(out,JSON.stringify({res,errs},null,1));
  console.log('errors:',errs.length?errs:'none');
  console.log('pg name                      lvl    regions skip tinyR smallR | taps tinyT smallT');
  for(const r of res)console.log(String(r.page).padStart(2),r.name.padEnd(26),r.level.padEnd(6),String(r.fillable).padStart(6),String(r.skipped).padStart(5),String(r.tinyRegions).padStart(5),String(r.smallRegions).padStart(6),'|',String(r.taps).padStart(4),String(r.tinyTaps).padStart(5),String(r.smallTaps).padStart(6));
  await b.close();
})();
