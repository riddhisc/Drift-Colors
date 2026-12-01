from lib import P
p=P('new.html')
# windows: restore the two sash panes (they are big enough to enjoy)
p.R("f(sh(x,y,w,h));\n const m=x+w/2,mh=y+(ar?w/2:h*.4);k(line(m,y,m,y+h),1.4);k(line(x,mh,x+w,mh),1.4);",
    "f(sh(x,y,w,h));\n const m=x+w/2,mh=y+(ar?w/2:h*.4);f(box(x+3,mh+3,w/2-5,h-(mh-y)-6));f(box(m+2,mh+3,w/2-5,h-(mh-y)-6));k(line(m,y,m,y+h),1.4);k(line(x,mh,x+w,mh),1.4);")
p.R("// a window: frame with sill is one shape, the glass is one, mullions are strokes, each shutter is one","// a window: frame with sill is one shape, the glass is one, the two sashes and each shutter are one each, mullions are strokes")
focal=r'''// ---- focal objects: a few larger shapes with character (3 to 7 taps each, none of them tiny) ----
// every one is drawn standing on (x,y) and scales with s
function globe(x,y,s=1){const cy=y-36*s;fm([ell(x,y-3*s,19*s,4*s),box(x-2.5*s,y-15*s,5*s,12*s)]);f(ell(x,cy,22*s));fm([ell(x-8*s,cy-6*s,8*s,6*s),ell(x+8*s,cy+4*s,6*s,9*s),ell(x-5*s,cy+13*s,6*s,3.5*s)]);k(`M${n(x-27*s)} ${n(cy+4*s)}A${n(27*s)} ${n(27*s)} 0 0 1 ${n(x+8*s)} ${n(cy-26*s)}`,1.6)}
function vase(x,y,s=1,c=3){const top=y-38*s;f(`M${n(x-9*s)} ${n(y)}Q${n(x-19*s)} ${n(y-19*s)} ${n(x-6*s)} ${n(y-30*s)}L${n(x-5*s)} ${n(top)}H${n(x+5*s)}L${n(x+6*s)} ${n(y-30*s)}Q${n(x+19*s)} ${n(y-19*s)} ${n(x+9*s)} ${n(y)}Z`);
 foliage([[x,top+2*s,-PI/2-.95,26*s,7*s],[x,top+2*s,-PI/2+.95,26*s,7*s]],0);
 for(let j=0;j<c;j++){const bx=x+(j-(c-1)/2)*19*s,by=y-60*s-(j%2)*9*s;k(line(x,top,bx,by+9*s),1.2);bloom(bx,by,10*s,5+j%3)}}
function bookstack(x,y,w,c=3){let t=y;for(let i=0;i<c;i++){const bw=w*(1-i*.12),h=12+i%2*3;f(box(x-bw/2+((i*7)%5-2),t-h,bw,h,2));k(line(x-bw/2+6,t-h/2,x+bw/2-6,t-h/2),.8);t-=h}return t}
function fruitBasket(x,y,s=1){const w=46*s,h=24*s;k(`M${n(x-w/2)} ${n(y-h)}Q${n(x)} ${n(y-h-46*s)} ${n(x+w/2)} ${n(y-h)}`,1.8);
 f(ell(x-12*s,y-h-3*s,10*s,9*s));f(ell(x+9*s,y-h-4*s,10*s,9*s));f(ell(x-1*s,y-h-13*s,9*s,8.5*s));f(`M${n(x-w/2)} ${n(y-h)}H${n(x+w/2)}L${n(x+w*.4)} ${n(y)}H${n(x-w*.4)}Z`);
 km([-1,0,1].map(i=>line(x+i*w*.22,y-h+2*s,x+i*w*.17,y-2*s)).concat([line(x-w*.45,y-h*.5,x+w*.45,y-h*.5)]),.7)}
function birdcage(x,y,s=1,dir=1){fm([ell(x,y-3*s,22*s,5*s)]);f(`M${n(x-20*s)} ${n(y-8*s)}V${n(y-34*s)}Q${n(x-20*s)} ${n(y-62*s)} ${n(x)} ${n(y-64*s)}Q${n(x+20*s)} ${n(y-62*s)} ${n(x+20*s)} ${n(y-34*s)}V${n(y-8*s)}Z`);
 km([-2,-1,0,1,2].map(i=>line(x+i*8*s,y-8*s,x+i*8*s*.85,y-62*s)),.9);k(`M${n(x)} ${n(y-64*s)}v${n(-10*s)}`,1.4);k(ell(x,y-78*s,6*s,6*s),1.2);bird(x+6*s*dir,y-6*s,.7*s,dir)}
function suitcases(x,y,s=1){const c=[[0,92,46],[-4,76,38],[2,60,32]];let t=y;for(const[o,w,h]of c){const W=w*s,H=h*s;f(box(x-W/2+o*s,t-H,W,H,5*s));k(box(x-W*.28+o*s,t-H,W*.12,H),.9);k(box(x+W*.16+o*s,t-H,W*.12,H),.9);k(`M${n(x-W*.12+o*s)} ${n(t-H)}v${n(-6*s)}h${n(W*.24)}v${n(6*s)}`,1.6);t-=H}
 f(ell(x+4*s,t-9*s,26*s,10*s));f(box(x-26*s+4*s,t-9*s,52*s,19*s,3));k(ell(x+4*s,t-9*s,26*s,10*s),1)}
function cakeStand(x,y,s=1){k(`M${n(x)} ${n(y)}V${n(y-62*s)}`,3);f(ell(x,y-2*s,16*s,4*s));
 for(const[dy,w]of[[0,40],[-24,30],[-46,20]]){const t=y-14*s+dy*s;f(ell(x,t,w*s,5*s));f(`M${n(x-w*.6*s)} ${n(t-1*s)}Q${n(x-w*.6*s)} ${n(t-18*s)} ${n(x)} ${n(t-18*s)}Q${n(x+w*.6*s)} ${n(t-18*s)} ${n(x+w*.6*s)} ${n(t-1*s)}Z`)}}
function balloons(x,y,s=1){[[-18,-62,'a'],[2,-82,'b'],[20,-58,'c']].forEach(([dx,dy])=>{k(`M${n(x)} ${n(y)}Q${n(x+dx*s*.4)} ${n(y+dy*s*.5)} ${n(x+dx*s)} ${n(y+dy*s+16*s)}`,.8);f(ell(x+dx*s,y+dy*s,14*s,17*s));ink(poly(x+dx*s,y+dy*s+16*s,x+dx*s-3*s,y+dy*s+21*s,x+dx*s+3*s,y+dy*s+21*s))})}
function kite(x,y,s=1){const a=[x,y-34*s],b=[x+24*s,y],c=[x,y+40*s],d=[x-24*s,y];f(poly(...a,x,y,...d));f(poly(...a,...b,x,y));f(poly(x,y,...b,...c));f(poly(x,y,...c,...d));k(`M${n(x)} ${n(y+40*s)}q${n(-14*s)} ${n(26*s)} ${n(6*s)} ${n(46*s)}t${n(-4*s)} ${n(40*s)}`,1);km([[-4,66],[2,84]].map(([dx,dy])=>poly(x+dx*s,y+dy*s,x+dx*s-7*s,y+dy*s-5*s,x+dx*s-7*s,y+dy*s+5*s)),.9)}
function lifebuoy(x,y,r){f(ell(x,y,r));f(ell(x,y,r*.55));fm([0,1,2,3].map(i=>{const a=i*PI/2,b=a+.55;return `M${n(x+Math.cos(a)*r*.56)} ${n(y+Math.sin(a)*r*.56)}L${n(x+Math.cos(a)*r)} ${n(y+Math.sin(a)*r)}A${n(r)} ${n(r)} 0 0 1 ${n(x+Math.cos(b)*r)} ${n(y+Math.sin(b)*r)}L${n(x+Math.cos(b)*r*.56)} ${n(y+Math.sin(b)*r*.56)}Z`}))}
function picture(x,y,w,h,kind=0){f(box(x,y,w,h,2));f(box(x+6,y+6,w-12,h-12));const cx=x+w/2,cy=y+h/2;
 if(kind==0){f(`M${x+6} ${y+h-6}Q${x+w*.3} ${cy-8} ${cx} ${cy+6}T${x+w-6} ${cy-2}V${y+h-6}Z`);ink(ell(x+w*.72,y+h*.3,w*.07))}
 else if(kind==1)bloom(cx,cy,Math.min(w,h)*.3,6);
 else{f(poly(x+w*.2,cy+10,x+w*.8,cy+10,x+w*.7,cy+h*.22,x+w*.3,cy+h*.22));f(poly(cx,y+h*.22,cx+w*.26,cy+6,cx,cy+6))}}
'''
p.R("// a sitting cat, adult proportions",focal+"// a sitting cat, adult proportions")
p.save()
