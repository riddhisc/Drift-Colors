from lib import P
p=P('new.html')
# p11 snow: outlines, like the original flakes
p.R("if(i%3)ink(ell(x,y,rnd(3,5)));else S.push([x,y,7])","if(i%3)k(ell(x,y,rnd(3,5)),.9);else S.push([x,y,7])")
# ---- REV: every page was redrawn (helpers changed), page 2 was already at 2
p.R("const REV={1:2};","const REV={0:1,1:3,2:1,3:1,4:1,5:1,6:1,7:1,8:1,9:1,10:1,11:1};")
# ---- palette variety
p.R("wine:\"#843f4e\",peach:\"#dca27c\"};","wine:\"#843f4e\",peach:\"#dca27c\",coral:\"#d9806a\",clay:\"#b5846a\",lemon:\"#f0df93\",mint:\"#a9cbb4\",forest:\"#456a4f\",sky:\"#9fc3d9\",lilac:\"#c7b5d9\",berry:\"#9a4a68\",charcoal:\"#4a4550\",pearl:\"#e9e2da\"};\nconst STUDIO=\"coral clay lemon mint forest sky lilac berry charcoal pearl\",plist=(i,k)=>k===2?STUDIO:k?ART[i].b:ART[i].a,NEED=[0,.5,.25],PALS=[\"First light\",\"Evening\",\"Studio\"];")
p.R("[\"First light\",\"Evening\"].map((n,k)=>`<button data-p=\"${k}\" class=\"${k===S.pal?\"on\":\"\"}\" aria-pressed=\"${k===S.pal}\" ${k&&!open?\"disabled title='Colour half the page to open'\":\"\"}>${n}${k&&!open?\" · locked\":\"\"}</button>`).join(\"\");",
    "PALS.map((n,k)=>{const lock=p<NEED[k];return `<button data-p=\"${k}\" class=\"${k===S.pal?\"on\":\"\"}\" aria-pressed=\"${k===S.pal}\" ${lock?`disabled title='Colour ${NEED[k]*100}% of the page to open'`:\"\"}>${n}${lock?\" · locked\":\"\"}</button>`}).join(\"\");")
p.R("const list=(S.pal?c.b:c.a);","const list=plist(i,S.pal);")
p.R("$(\"pals\").onclick=e=>{const b=e.target.closest(\"button\");if(b&&!b.disabled){S.pal=+b.dataset.p;S.color=pal(S.pal?ART[S.cur].b:ART[S.cur].a)[0][0];ui()}};",
    "$(\"pals\").onclick=e=>{const b=e.target.closest(\"button\");if(b&&!b.disabled){S.pal=+b.dataset.p;S.color=pal(plist(S.cur,S.pal))[0][0];ui()}};")
p.R("else if(k===\"p\"){const b=$(\"pals\").children[1-S.pal];if(b.disabled)toast(\"Colour half the page to open the Evening palette.\");else b.click()}",
    "else if(k===\"p\"){const ok=[...$(\"pals\").children].filter(b=>!b.disabled);if(ok.length<2)toast(\"Colour a quarter of the page to open the Studio palette.\");else ok[(ok.findIndex(b=>+b.dataset.p===S.pal)+1)%ok.length].click()}")
# ---- progress: ticks, remaining count, pop
p.R("<span id=\"pct\">0%</span>","<span id=\"pct\">0%</span><span id=\"left\"></span>")
p.R("<div class=\"mark\" title=\"Halfway opens the Evening palette and next page\"></div>","<div class=\"mark m25\" style=\"left:25%\" title=\"A quarter opens the Studio palette\"></div><div class=\"mark\" title=\"Halfway opens the Evening palette and next page\"></div><div class=\"mark m80\" style=\"left:80%\" title=\"80% brings Auto-finish\"></div>")
p.R("$(\"pct\").textContent=shown(i)+\"%\";$(\"fill\").style.width=p*100+\"%\";$(\"sn\").style.left=p*100+\"%\";",
    "const sp=shown(i),L=S.boxes?leftSpots().length:0;$(\"pct\").textContent=sp+\"%\";$(\"left\").textContent=p>=1?\"All done\":L?`${L} ${L===1?\"spot\":\"spots\"} left`:\"\";$(\"fill\").style.width=p*100+\"%\";$(\"sn\").style.left=p*100+\"%\";\n  document.querySelectorAll(\".mark\").forEach((m,q)=>m.classList.toggle(\"hit\",p>=[.25,.5,.8][q]));\n  if(ui.last&&ui.last[0]===i&&sp>ui.last[1]){$(\"pct\").classList.remove(\"pop\");void $(\"pct\").offsetWidth;$(\"pct\").classList.add(\"pop\")}ui.last=[i,sp];")
p.R("if(!done&&after>=AUTO&&before<AUTO)","if(!done&&after>=.25&&before<.25)done=()=>toast(\"A quarter done: the Studio palette is open, ten brighter colours.\");\n  if(!done&&after>=AUTO&&before<AUTO)")
p.R("const after=pct(i),[sx,sy]=toSvg(x,y);","const after=pct(i),[sx,sy]=toSvg(x,y);S.last=[sx,sy];")
p.R("<p class=\"st\">","<p class=\"st\">") if False else None
p.R("${ok?(p?p+\"% coloured\":\"Waiting for colour\"):","${ok?(p?p+\"% coloured · \"+medals(i):\"Waiting for colour\"):")
p.R("function home(){","const medals=i=>{const q=pct(i);return q>=1?\"★★★\":q>=.8?\"★★☆\":q>=.5?\"★☆☆\":\"☆☆☆\"};\nfunction home(){")
# ---- tools: what's left + next spot
p.R("<button id=\"bStory\">Read story</button><span class=\"sep\"></span>","<button id=\"bStory\">Read story</button><span class=\"sep\"></span>\n  <button id=\"bLeft\" aria-pressed=\"false\">Show what's left</button><button id=\"bNext\">Next spot</button><span class=\"sep\"></span>")
p.R("</style>","""#art.hl path[data-i][fill="#fffaf0"]{fill:#f7d9b4;stroke:#c2603f;animation:glow 1.5s ease-in-out infinite}
@keyframes glow{50%{fill:#fff0d8}}
.ping{fill:none;stroke:#d4573b;stroke-width:3;stroke-linejoin:round;pointer-events:none;animation:ping .6s ease-in-out 3}
@keyframes ping{50%{stroke-width:8;opacity:.45}}
.mark.m25,.mark.m80{height:8px;top:-3px}.mark.hit{background:var(--acc);width:2px}
.fill{background:linear-gradient(90deg,var(--acc),#d9a05a)}
#pct{display:inline-block;min-width:2.8em}#left{margin-left:-6px;font-style:italic}
#pct.pop{animation:pop .45s}@keyframes pop{40%{transform:scale(1.35);color:var(--acc)}}
@media (prefers-reduced-motion:reduce){#art.hl path[data-i][fill="#fffaf0"],.ping,#pct.pop{animation:none}}
</style>""")
# ---- open(): remember boxes for snapping and next-spot
p.R("clusters(i);ui();size();$(\"stage\").scrollTo(0,0)}","clusters(i);S.boxes=[...$(\"art\").querySelectorAll(\"[data-i]\")].map(e=>{const b=e.getBBox();return{e,x:b.x,y:b.y,w:b.width,h:b.height}});S.last=null;$(\"art\").classList.toggle(\"hl\",!!S.hl);ui();size();$(\"stage\").scrollTo(0,0)}")
# ---- snapping for small shapes
p.R("const e=document.elementFromPoint(x,y);return e&&e.closest(\"#art [data-i]\")}",
"""const hit=document.elementFromPoint(x,y),e=hit&&hit.closest("#art [data-i]");
  // fat-finger help: a tap that lands just beside a small shape (or on a much bigger shape next to one) goes to the small shape
  const sc=$("art").getBoundingClientRect().width/800,[sx,sy]=toSvg(x,y),eb=e&&e.getBBox(),ea=eb?eb.width*eb.height:1e9;let best=null,bd=(e?9:16)/sc;
  for(const c of S.boxes||[]){if(c.e===e||Math.min(c.w,c.h)*sc>=30||c.w*c.h*4>ea)continue;const dx=Math.max(c.x-sx,0,sx-c.x-c.w),dy=Math.max(c.y-sy,0,sy-c.y-c.h),d=Math.hypot(dx,dy);if(d<bd||(d===bd&&best&&c.w*c.h<best.w*best.h)){bd=d;best=c}}
  return best?best.e:e}""")
# ---- left / next / audit, before home()
p.R("home();\n\n</script>","""// ---------- what is left ----------
function leftSpots(){const d=S.data[S.cur],g=clusters(S.cur),seen=new Set(),out=[];for(const c of S.boxes||[]){const n=c.e.dataset.i;if(d.f[n])continue;const key=g[n]?Math.min(...g[n]):n;if(seen.has(key))continue;seen.add(key);out.push({...c,members:g[n]||[n]})}return out}
$("bLeft").onclick=()=>{S.hl=!S.hl;$("art").classList.toggle("hl",S.hl);$("bLeft").classList.toggle("on",S.hl);$("bLeft").setAttribute("aria-pressed",S.hl)};
$("bNext").onclick=()=>{
  const L=leftSpots();if(!L.length){toast("Everything on this page is coloured.");return}
  const ref=S.last||[400,300];let best=L[0],bs=1e12;
  for(const c of L){const s=Math.hypot(c.x+c.w/2-ref[0],c.y+c.h/2-ref[1])-.6*Math.sqrt(c.w*c.h);if(s<bs){bs=s;best=c}}
  const st=$("stage"),sc=()=>$("art").getBoundingClientRect().width/800,small=Math.min(best.w,best.h)*sc();
  if(small<34&&S.zoom<MAXZ){const b=best.e.getBoundingClientRect();zoom(S.zoom*Math.min(3,Math.max(1.5,34/Math.max(small,1))),b.left+b.width/2,b.top+b.height/2)}
  const r=best.e.getBoundingClientRect(),sr=st.getBoundingClientRect();
  st.scrollTo({left:st.scrollLeft+r.left+r.width/2-(sr.left+st.clientWidth/2),top:st.scrollTop+r.top+r.height/2-(sr.top+st.clientHeight/2),behavior:calm.matches?"auto":"smooth"});
  const g=make("g",{"pointer-events":"none"});for(const n of best.members){const el=$("art").querySelector(`[data-i="${n}"]`);if(el)g.appendChild(make("path",{d:el.getAttribute("d"),class:"ping"}))}
  $("art").appendChild(g);setTimeout(()=>g.remove(),2200);
};
// run driftAudit() in the console: region and tap counts for every page (a quick check while drawing new pages)
window.driftAudit=()=>{const was=document.body.classList.contains("in"),keep=S.cur;const rows=ART.map((c,i)=>{open(i);const els=[...$("art").querySelectorAll("[data-i]")],g=clusters(i),keys=new Set(els.map(e=>g[e.dataset.i]?Math.min(...g[e.dataset.i]):e.dataset.i));return{page:i+1,name:c.name,level:LEVELS[level(i)],regions:els.length,taps:keys.size,tiny:els.filter(e=>{const b=e.getBBox();return b.width*b.height<200}).length}});if(was)open(keep);else home();console.table(rows);return rows};
home();

</script>""")
# help + hints
p.R("B: paint · M: move\\nT: story","B: paint · M: move\\nL: show what is left · N: next spot\\nT: story")
p.R("Colour half a page to open its Evening palette and the next page.","Colour a quarter of a page to open the Studio palette, and half of it to open the Evening palette and the next page. The Show what's left button glows every piece you have not coloured yet, and Next spot takes you to one. Tiny pieces are forgiving: a tap that lands just beside one still colours it.")
p.R("bStory:[\"Read story (T)\",\"T\"],","bStory:[\"Read story (T)\",\"T\"],bLeft:[\"Show what's left (L)\",\"L\"],bNext:[\"Next spot (N)\",\"N\"],")
p.R("else if(k===\"b\")click(\"bBrush\");","else if(k===\"l\")click(\"bLeft\");else if(k===\"n\")click(\"bNext\");else if(k===\"b\")click(\"bBrush\");")
p.save()
