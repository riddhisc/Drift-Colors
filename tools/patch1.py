import re
s=open('new.html',encoding='utf8').read()
L=s.split('\n')
def idx(prefix):
    for i,l in enumerate(L):
        if l.startswith(prefix): return i
    raise Exception(prefix)
# --- replace helper block: from 'function bloom' to the end of 'function flowerbox' (keeping monstera, cloud, star, lf, leaf, vein)
a=idx('function bloom(');b=idx('function flowerbox(')
keep={}
for i in range(a,b+1):
    for nm in('monstera','cloud','star'):
        if L[i].startswith('function '+nm+'('):keep[nm]=L[i]
helpers=r'''// ---- house rules for drawing a page ---------------------------------------------------------
// Easy pages should land on about 150 to 180 taps, with almost nothing smaller than a fingertip.
//   f() = something worth choosing a colour for    k() = decoration    ink() = dots and flecks
// Rows and clusters of small things (leaves, petals, bricks, cobbles, panes, flags, stars) are ONE region made of
// many outlines: use fm([...]) or the helpers below, never a loop of f(). Prefer fewer, larger objects with
// character. driftAudit() in the console prints the region and tap counts for every page.
const fm=ds=>{ds=ds.filter(Boolean);if(ds.length)f(ds.join(""))};   // many outlines, one tap
const km=(ds,w=1)=>{if(ds.length)k(ds.join(""),w)};                 // many strokes, one path
const foliage=(list,veins=1)=>{fm(list.map(a=>leaf(...a)));if(veins)km(list.map(([x,y,a,l])=>line(x,y,...at(x,y,a,l*.75))),.6)};
const petals=(x,y,r,p=6)=>Array.from({length:p},(_,i)=>leaf(x,y,i*2*PI/p-.3,r,r*.55));
function bloom(x,y,r,p=6){fm(petals(x,y,r,p));if(r>=11)f(ell(x,y,r*.32));else k(ell(x,y,r*.3),.8)}
const starD=(x,y,r)=>`M${x} ${y-r}Q${x+r*.18} ${y-r*.18} ${x+r} ${y}Q${x+r*.18} ${y+r*.18} ${x} ${y+r}Q${x-r*.18} ${y+r*.18} ${x-r} ${y}Q${x-r*.18} ${y-r*.18} ${x} ${y-r}Z`;
const stars=list=>fm(list.map(([x,y,r])=>starD(x,y,r)));               // a whole sky of stars, one tap
function tulips(list){fm(list.map(([x,y,s])=>{k(`M${x} ${y}q${s*.3} ${s*1.2} 0 ${s*2.4}`,1.2);k(leaf(x,y+s*2.2,-PI/2-.6,s*1.5,s*.35),.8);
 return `M${x-s*.55} ${y-s*.7}Q${x-s*.8} ${y+s*.35} ${x} ${y+s*.35}Q${x+s*.8} ${y+s*.35} ${x+s*.55} ${y-s*.7}L${x+s*.25} ${y-s*.3}L${x} ${y-s*.85}L${x-s*.25} ${y-s*.3}Z`}))}
const tulip=(x,y,s)=>tulips([[x,y,s]]);
// a pot is one shape; only big pots get a separate rim. Dots and bands are line work.
function pot(x,y,w,h,style=0){const body=poly(x-w/2,y-h,x+w/2,y-h,x+w*.36,y,x-w*.36,y),rim=box(x-w*.58,y-h-h*.18,w*1.16,h*.22,2);
 if(w>=44&&h>=34){f(body);f(rim)}else fm([rim,body]);
 if(style==1)km([-1,0,1].map(i=>ell(x+i*w*.24,y-h*.48,w*.07)),.8);
 if(style==2)km([line(x-w*.44,y-h*.64,x+w*.44,y-h*.64),line(x-w*.41,y-h*.44,x+w*.41,y-h*.44)],.9)}
// a fern is one or two shapes (left and right fronds), the fronds' spines are strokes
function fern(x,y,s,c=5){const G=[[],[]];for(let i=0;i<c;i++){const a=-PI+.25+i*(PI-.5)/(c-1),m=at(x,y,a,s*.6),e=[m[0]+Math.cos(a)*s*.45,m[1]+Math.sin(a)*s*.2+s*.18];k(`M${x} ${y}Q${n(m[0])} ${n(m[1]-s*.15)} ${n(e[0])} ${n(e[1])}`);
  for(let j=1;j<5;j++){const t=j/5,px=(1-t)**2*x+2*t*(1-t)*m[0]+t*t*e[0],py=(1-t)**2*y+2*t*(1-t)*(m[1]-s*.15)+t*t*e[1];G[c>4&&i>=c/2?1:0].push(leaf(px,py,a-.95,s*.2,s*.055),leaf(px,py,a+.95,s*.2,s*.055))}}G.forEach(fm)}
'''+keep['monstera']+r'''
// a vine: the strand is a stroke, its leaves are shapes grouped six to a tap
function vine(x,y,len,s=11){let px=x,py=y,G=[[]];for(let i=0;i<len;i++){const nx=x+Math.sin(i*.9+x)*8,ny=py+s*1.15;k(`M${n(px)} ${n(py)}L${n(nx)} ${n(ny)}`);if(G[G.length-1].length>=6)G.push([]);G[G.length-1].push(leaf(nx,ny,i%2?.45:PI-.45,s*1.25,s*.55));px=nx;py=ny}G.forEach(fm)}
// a shelf of books: one tap per spine, chunky spines, lettering and bands are line work
function books(x,y,w,h){let c=x;while(c<x+w-14){const bw=Math.min(rnd(17,27),x+w-c);if(bw<13)break;
  if(rnd()<.14&&bw>=20){for(let i=0;i<2;i++)f(box(c+i*2,y-(i+1)*13,bw-i*4,13,1.5));c+=bw+2;continue}
  const bh=rnd(h*.62,h*.95);f(box(c,y-bh,bw,bh,2));const t=rnd();
  if(t<.4){k(line(c+2,y-bh+9,c+bw-2,y-bh+9));k(line(c+2,y-bh+13,c+bw-2,y-bh+13))}
  else if(t<.7){k(line(c+2,y-12,c+bw-2,y-12));k(line(c+2,y-16,c+bw-2,y-16))}
  else k(ell(c+bw/2,y-bh*.55,bw*.2),.8);
  c+=bw}}
// a cup and saucer is one shape, the rim and the steam are line work
function cup(x,y,s,steam=1){fm([ell(x,y,s*1.25,s*.28),`M${x+s*.7} ${y-s}q${s*.75} ${-s*.05} ${s*.5} ${s*.45}q${-s*.15} ${s*.3} ${-s*.65} ${s*.2}Z`,`M${x-s*.85} ${y-s*1.2}H${x+s*.85}Q${x+s*.8} ${y} ${x} ${y}Q${x-s*.8} ${y} ${x-s*.85} ${y-s*1.2}Z`]);k(ell(x,y-s*1.2,s*.85,s*.2),.8);if(steam)k(`M${x-s*.2} ${y-s*1.6}q${-s*.6} ${-s*.6} 0 ${-s*1.1}t0 ${-s}M${x+s*.4} ${y-s*1.7}q${s*.4} ${-s*.4} 0 ${-s*.9}`,.8)}
// a teapot is one shape (big ones get their own lid)
function teapot(x,y,s){const body=[`M${x+s*.8} ${y-s*.6}Q${x+s*1.5} ${y-s*.7} ${x+s*1.6} ${y-s*1.4}L${x+s*1.85} ${y-s*1.35}Q${x+s*1.75} ${y-s*.2} ${x+s*.8} ${y-s*.15}Z`,`M${x-s*.8} ${y-s}C${x-s*1.9} ${y-s*1.2} ${x-s*1.7} ${y} ${x-s*.8} ${y-s*.25}Z`,ell(x,y-s*.65,s,s*.65)],lid=[ell(x,y-s*1.28,s*.55,s*.16),ell(x,y-s*1.52,s*.16)];
 k(`M${x-s*.98} ${y-s*.75}Q${x} ${y-s*.4} ${x+s*.98} ${y-s*.75}M${x-s*.99} ${y-s*.5}Q${x} ${y-s*.15} ${x+s*.99} ${y-s*.5}`,.9);
 if(s>=18){fm(body);fm(lid)}else fm([...body,...lid])}
'''+keep['cloud']+'\n'+r'''function star(x,y,r){f(starD(x,y,r))}
// bunting: the rope is a stroke, flags are three shapes (every third flag shares a colour)
function bunting(x1,y1,x2,y2,sag,c,s=14){k(`M${x1} ${y1}Q${(x1+x2)/2} ${(y1+y2)/2+sag*2} ${x2} ${y2}`);const G=[[],[],[]];for(let i=0;i<c;i++){const pt=t=>[x1+(x2-x1)*t,(1-t)**2*y1+2*t*(1-t)*((y1+y2)/2+sag*2)+t*t*y2];const a=pt((i+.15)/c),b=pt((i+.85)/c);G[i%3].push(poly(...a,...b,(a[0]+b[0])/2,(a[1]+b[1])/2+s))}G.forEach(fm)}
// an awning is two shapes: the odd stripes and the even stripes
function awning(x,y,w,h,c){const s=w/c,A=[[],[]];for(let i=0;i<c;i++){const a=x+i*s,t=x+w*.06+i*s*.88;A[i%2].push(`M${n(t)} ${n(y)}h${n(s*.88)}L${n(a+s)} ${n(y+h)}v5a${n(s/2)} ${n(s/2)} 0 0 1 ${n(-s)} 0Z`)}A.forEach(fm)}
// a paper lantern: the glowing body is the shape; caps, tassel and ribs are line work
function lantern(x,y,s,hang=20){k(line(x,y-s*1.3-hang,x,y-s*1.3));f(ell(x,y,s,s*1.1));k(ell(x,y,s*.55,s*1.1),.9);ink(box(x-s*.5,y-s*1.35,s,s*.35,2));ink(box(x-s*.5,y+s*.98,s,s*.35,2));k(line(x,y+s*1.33,x,y+s*2),1.4)}
// a window: frame with sill is one shape, the glass is one, mullions are strokes, each shutter is one
function windowPane(x,y,w,h,shut=0,ar=1){const sh=ar?arch:(a,b,c,d)=>box(a,b,c,d);fm([sh(x-5,y-5,w+10,h+7),box(x-9,y+h,w+18,7,2)]);f(sh(x,y,w,h));
 const m=x+w/2,mh=y+(ar?w/2:h*.4);k(line(m,y,m,y+h),1.4);k(line(x,mh,x+w,mh),1.4);
 if(shut){const t=y+(ar?w*.3:0),hh=h-(ar?w*.3:0),sw=w*.4;for(const sx of[x-5-sw,x+w+5]){f(box(sx,t,sw,hh,2));km([1,2,3,4,5].map(i=>line(sx+3,t+i*hh/6,sx+sw-3,t+i*hh/6)),.7)}}}
// a flower box is three shapes: box, foliage, flowers
function flowerbox(x,y,w){const lv=[],fl=[],mid=[];for(let i=0;i<w/11;i++){const px=x+6+i*11;lv.push(leaf(px,y,-PI/2+rnd(-1,1),rnd(12,18),5));if(i%2==0){const by=y-rnd(8,14);fl.push(...petals(px+2,by,6.5,5));mid.push(ell(px+2,by,2))}}
 fm(lv);fm(fl);km(mid,.7);f(box(x,y-2,w,12,2))}
// ---- patterns: a base shape plus a few tones, not a hundred pieces ----
function bricks(x,y,w,h,bh=28,bw=54,r=0){f(box(x,y,w,h,r));const Ls=[],rows=Math.ceil(h/bh);for(let q=0;q<rows;q++){const y0=y+q*bh,y1=Math.min(y+h,y0+bh);if(q)Ls.push(line(x,y0,x+w,y0));for(let j=q%2?bw/2:bw;j<w;j+=bw)Ls.push(line(x+j,y0,x+j,y1))}km(Ls,.8)}
function cobbles(x,y,w,h,rows,cols){const A=[],B=[],cw=w/cols,rh=h/rows;f(box(x,y,w,h));
 for(let q=0;q<rows;q++)for(let i=0;i<=cols;i++){const cx=x+i*cw+(q%2?cw/2:0),cy=y+(q+.5)*rh;if(cx-cw/2<x-1||cx+cw/2>x+w+1)continue;((i+q)&1?A:B).push(ell(cx,cy,cw*.44,rh*.4))}fm(A);fm(B)}
function tiles(x,y,w,h,tw,th,dark=1){const A=[];f(box(x,y,w,h));for(let q=0;q*th<h+th;q++)for(let i=-1;i*tw<w+tw;i++){const cx=x+i*tw+(q%2?tw/2:0)+tw/2,cy=y+q*th/2;if((i+q)%2==0)continue;if(cx-tw/2>=x&&cx+tw/2<=x+w&&cy-th/2>=y&&cy+th/2<=y+h)A.push(poly(cx-tw/2,cy,cx,cy-th/2,cx+tw/2,cy,cx,cy+th/2))}fm(A)}'''
# cat/bird: replace bird body
newL=L[:a]+helpers.split('\n')+L[b+1:]
s='\n'.join(newL)
# bird
bs=s.index('function bird(');be=s.index('// Lumi: a slender snail')
bird=r'''function bird(x,y,s,dir=1){const X=v=>n(x+v*s*dir),Y=v=>n(y+v*s);
 k(`M${X(-2)} ${Y(-3)}V${Y(4)}M${X(5)} ${Y(-3)}V${Y(4)}`);
 fm([poly(X(10),Y(-10),X(27),Y(-4),X(25),Y(1),X(8),Y(-4)),`M${X(-12)} ${Y(-15)}C${X(-16)} ${Y(1)} ${X(8)} ${Y(3)} ${X(14)} ${Y(-10)}C${X(6)} ${Y(-14)} ${X(0)} ${Y(-27)} ${X(-8)} ${Y(-24)}Q${X(-13)} ${Y(-21)} ${X(-12)} ${Y(-15)}Z`,poly(X(-11),Y(-21),X(-19),Y(-18),X(-11),Y(-16))]);
 f(leaf(x-2*s*dir,y-11*s,dir>0?.28:PI-.28,17*s,5.5*s));ink(ell(X(-6),Y(-19),1.4*s));}
'''
s=s[:bs]+bird+s[be:]
# scene wrapper unchanged. SKIP: cleared (indices are no longer valid once pages are redrawn)
ss=s.index('const SKIP=[[');se=s.index('\n',ss)
s=s[:ss]+'const SKIP=[]; // per-page shape indices to render as plain, uncolourable shapes (indices break when a page is redrawn, so keep it empty and draw less instead)'+s[se:]
open('new.html','w',encoding='utf8').write(s)
