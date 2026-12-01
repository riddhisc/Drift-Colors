from lib import P
p=P('new.html')
# cobbles: optional per-row grouping
p.R("function cobbles(x,y,w,h,rows,cols,base=1){const A=[],B=[],cw=w/cols,rh=h/rows;if(base)f(box(x,y,w,h));\n for(let q=0;q<rows;q++)for(let i=0;i<=cols;i++){const cx=x+i*cw+(q%2?cw/2:0),cy=y+(q+.5)*rh;if(cx-cw/2<x-1||cx+cw/2>x+w+1)continue;((i+q)&1?A:B).push(ell(cx,cy,cw*.44,rh*.4))}fm(A);fm(B)}",
 "function cobbles(x,y,w,h,rows,cols,base=1,rowwise=0){const A=[],B=[],cw=w/cols,rh=h/rows;if(base)f(box(x,y,w,h));\n for(let q=0;q<rows;q++){const R=[];for(let i=0;i<=cols;i++){const cx=x+i*cw+(q%2?cw/2:0),cy=y+(q+.5)*rh;if(cx-cw/2<x-1||cx+cw/2>x+w+1)continue;(rowwise?R:(i+q)&1?A:B).push(ell(cx,cy,cw*.44,rh*.4))}if(rowwise)fm(R)}fm(A);fm(B)}")
# p1: street rows
p.R("cobbles(0,518,800,82,3,12);","cobbles(0,518,800,82,3,12,1,1);")
# p4 floor rows, upper panes single, dome wedges
p.R("fm(Array.from({length:44},(_,q)=>{const r=q/11|0,i=q%11,x=i*80-(r%2)*40,y=466+r*34;return poly(x,y+17,x+40,y,x+80,y+17,x+40,y+34)}));",
    "for(let r=0;r<4;r++)fm(Array.from({length:11},(_,i)=>{const x=i*80-(r%2)*40,y=466+r*34;return poly(x,y+17,x+40,y,x+80,y+17,x+40,y+34)}));")
p.R("fm(Array.from({length:8},(_,i)=>box(145+i*64.5,288,58.5,108)));","for(let i=0;i<8;i++)f(box(145+i*64.5,288,58.5,108));")
p.R('f("M142 282C142 140 255 24 400 24V282Z");f("M400 24C545 24 658 140 658 282H400Z");',
    "{const sp=[-PI,-2.75,-2.35,-1.96,-1.57,-1.18,-.79,-.39,0],P=(a,r)=>at(400,282,a,r).map(n).join(' ');f(`M${P(-PI,90)}A90 90 0 0 1 ${P(0,90)}Z`);for(const[r0,r1]of[[90,180],[180,258]])for(let i=0;i<8;i++)f(`M${P(sp[i],r0)}L${P(sp[i],r1)}A${r1} ${r1} 0 0 1 ${P(sp[i+1],r1)}L${P(sp[i+1],r0)}A${r0} ${r0} 0 0 0 ${P(sp[i],r0)}Z`)}")
# p5 per-floor windows, door panes single
p.R("fm(Array.from({length:6},(_,q)=>{const r=q>>1,i=q&1;return box(x+10+i*(w/2-4),y+12+r*34,w/2-16,22,r?1:8)}))}","for(let r=0;r<3;r++)fm([0,1].map(i=>box(x+10+i*(w/2-4),y+12+r*34,w/2-16,22,r?1:8)))}")
p.R("for(const[a,b]of[[212,242],[588,558]])fm(Array.from({length:4},(_,i)=>poly(a,76+i*96,b,60+i*98,b,142+i*98,a,154+i*96)));","for(const[a,b]of[[212,242],[588,558]])for(let i=0;i<4;i++)f(poly(a,76+i*96,b,60+i*98,b,142+i*98,a,154+i*96));")
# p6 town windows per row, cobbles rows, flowers individually
p.R("fm(Array.from({length:4},(_,q)=>{const r=q>>1,i=q&1;return box(x+w*.16+i*w*.44,y+14+r*40,w*.24,26,r?2:9)}))}","for(let r=0;r<2;r++)fm([0,1].map(i=>box(x+w*.16+i*w*.44,y+14+r*40,w*.24,26,r?2:9)))}")
p.R("cobbles(0,482,800,118,6,16,0);","cobbles(0,482,800,118,6,16,0,1);")
p.R("const px=x+34+i*50,P=[];f(`M${px-16} 330h32l-4 38h-24Z`);for(let j=0;j<3;j++){const bx=px-12+j*12,by=292+(j%2)*-10+(i%2)*6;k(line(px,334,bx,by),1);P.push(...petals(bx,by,10,5+(i+j)%3))}fm(P);",
    "const px=x+34+i*50;f(`M${px-16} 330h32l-4 38h-24Z`);for(let j=0;j<3;j++){const bx=px-12+j*12,by=292+(j%2)*-10+(i%2)*6;k(line(px,334,bx,by),1);bloom(bx,by,10,5+(i+j)%3)}")
# p7 windows per floor
p.R("const W=[];for(let r=0;r<Math.floor(h/34);r++)for(let i=0;i<2;i++)W.push(box(x+w*.15+i*w*.45,y+9+r*32,w*.25,19,(t+r)%2?7:1));fm(W)};",
    "for(let r=0;r<Math.floor(h/34);r++)fm([0,1].map(i=>box(x+w*.15+i*w*.45,y+9+r*32,w*.25,19,(t+r)%2?7:1)))};")
# p8 pavers per row, noren blooms
p.R("{const A=[],B=[];for(let r=0,y=408;r<8;r++){const h=12+r*4.4,w=232+(y-398)*2.8,c=5;for(let i=0;i<c;i++)(r%2?B:A).push(box(400-w/2+i*w/c+4+(r%2)*6,y,w/c-10,h-5,5));y+=h}fm(A);fm(B)}",
    "for(let r=0,y=408;r<8;r++){const h=12+r*4.4,w=232+(y-398)*2.8,c=5;fm(Array.from({length:c},(_,i)=>box(400-w/2+i*w/c+4+(r%2)*6,y,w/c-10,h-5,5)));y+=h}")
p.R("km(petals(X(68+i*43),364,11,5+i),.8)}","bloom(X(68+i*43),364,11,5+i)}")
# p9 windows per row
p.R("fm(Array.from({length:6},(_,q)=>{const r=q>>1,c=q&1;return box(x+w*.16+c*w*.43,y+16+r*36,w*.25,22,r?2:10)}))})","for(let r=0;r<3;r++)fm([0,1].map(c=>box(x+w*.16+c*w*.43,y+16+r*36,w*.25,22,r?2:10)))})")
# p10 rows
p.R("fm(Array.from({length:16},(_,i)=>box(i*50,0,50,26,3)));","for(let j=0;j<4;j++)fm([0,1,2,3].map(i=>box((j*4+i)*50,0,50,26,3)));")
p.R("fm(Array.from({length:10},(_,i)=>box(i*80+6,372,68,98,4)));","for(let j=0;j<5;j++)fm([0,1].map(i=>box((j*2+i)*80+6,372,68,98,4)));")
p.R("fm(Array.from({length:68},(_,q)=>[q%17,q/17|0]).filter(([i,r])=>(i+r)%2==0).map(([i,r])=>box(i*50,502+r*25,50,25)));",
    "for(let r=0;r<4;r++)fm(Array.from({length:17},(_,i)=>i).filter(i=>(i+r)%2==0).map(i=>box(i*50,502+r*25,50,25)));")
# p12 wallpaper rows
p.R("{const A=[],B=[];for(let y=0;y<420;y+=70)for(let x=-5;x<800;x+=70){(((x+5)/70+y/70)&1?A:B).push(poly(x+35,y+6,x+64,y+35,x+35,y+64,x+6,y+35));ink(ell(x+35,y+35,3))}fm(A);fm(B)}",
    "for(let y=0;y<420;y+=70){const A=[],B=[];for(let x=-5;x<800;x+=70){(((x+5)/70)&1?A:B).push(poly(x+35,y+6,x+64,y+35,x+35,y+64,x+6,y+35));ink(ell(x+35,y+35,3))}fm(A);fm(B)}")
p.save()
