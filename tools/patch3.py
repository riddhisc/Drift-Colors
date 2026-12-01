from lib import P
p=P('new.html')
# --- page 4: Glasshouse
p.R("for(const x0 of[0,670])for(let r=0;r<17;r++)for(let i=-1;i<3;i++){const a=Math.max(x0,x0+i*54+(r%2)*27),b=Math.min(x0+130,x0+i*54+(r%2)*27+54);if(b>a+4)f(box(a,12+r*28,b-a,28,3))}",
    "for(const x0 of[0,670])bricks(x0,12,130,476,28,54);")
p.R("f(box(0,464,800,136));for(let r=0;r<4;r++)for(let i=0;i<11;i++){const x=i*80-(r%2)*40,y=466+r*34;f(poly(x,y+17,x+40,y,x+80,y+17,x+40,y+34))}",
    "f(box(0,464,800,136));fm(Array.from({length:44},(_,q)=>{const r=q/11|0,i=q%11,x=i*80-(r%2)*40,y=466+r*34;return poly(x,y+17,x+40,y,x+80,y+17,x+40,y+34)}));")
p.R("for(let i=0;i<8;i++){const x=142+i*64.5;f(box(x+3,288,58.5,108));f(box(x+3,400,58.5,64))}",
    "fm(Array.from({length:8},(_,i)=>box(145+i*64.5,288,58.5,108)));fm(Array.from({length:8},(_,i)=>box(145+i*64.5,400,58.5,64)));")
p.R("for(let i=0;i<8;i++)f(leaf(400,282,i*PI/4,42,11));","fm(Array.from({length:8},(_,i)=>leaf(400,282,i*PI/4,42,11)));")
p.R("{for(const d of[-1,1]){f(leaf(x,y,-PI/2+d*1.0,s*1.5,s*.6));f(leaf(x,y,PI/2-d*.9,s,s*.45));f(ell(x+d*s*.75,y-s*.5,s*.2))}f(ell(x,y,s*.18,s*.65));",
    "{fm([-1,1].flatMap(d=>[leaf(x,y,-PI/2+d*1.0,s*1.5,s*.6),leaf(x,y,PI/2-d*.9,s,s*.45)]));ink(ell(x,y,s*.18,s*.65));")
p.R("for(let i=0;i<9;i++)f(box(340+i*25,374,14,62,6));","fm(Array.from({length:9},(_,i)=>box(340+i*25,374,14,62,6)));")
p.R("f(box(263,276,18,46,9));f(box(247,292,12,20,6));f(box(285,284,12,22,6));","fm([box(263,276,18,46,9),box(247,292,12,20,6),box(285,284,12,22,6)]);")
p.R("{f(box(x-22,390,44,40,10));f(box(x-14,382,28,10,3));f(box(x-14,402,28,16,3))}","{f(box(x-22,390,44,40,10));k(box(x-14,382,28,10,3),.9);k(box(x-14,402,28,16,3),.9)}")
p.R("for(let i=0;i<9;i++)f(leaf(rnd(340,600),rnd(520,590),rnd(0,6),14,5));","km(Array.from({length:9},()=>leaf(rnd(340,600),rnd(520,590),rnd(0,6),14,5)),.8);")
p.R("for(const x of[322,562])f(`M${x} 452h16l6 56h-10l-4-34-6 34h-10Z`);f(box(316,400,24,34,8));f(box(560,400,24,34,8));",
    "fm([322,562].map(x=>`M${x} 452h16l6 56h-10l-4-34-6 34h-10Z`));fm([box(316,400,24,34,8),box(560,400,24,34,8)]);")
# --- page 5: Apartment 4B
p.R("f(leaf(x,y,-PI/2,18,6));","k(leaf(x,y,-PI/2,18,6),.7);")
p.R("for(const[x,y,w]of roofs){f(box(x,y,w,340-y+40));f(poly(x,y,x+w*.2,y-30,x+w*.8,y-30,x+w,y));f(box(x+w*.62,y-46,10,20));for(let r=0;r<3;r++)for(let i=0;i<2;i++)f(box(x+10+i*(w/2-4),y+12+r*34,w/2-16,22,r?1:8))}",
    "for(const[x,y,w]of roofs){f(box(x,y,w,340-y+40));fm([poly(x,y,x+w*.2,y-30,x+w*.8,y-30,x+w,y),box(x+w*.62,y-46,10,20)]);fm(Array.from({length:6},(_,q)=>{const r=q>>1,i=q&1;return box(x+10+i*(w/2-4),y+12+r*34,w/2-16,22,r?1:8)}))}")
p.R("for(let i=0;i<4;i++){f(poly(212,76+i*96,242,60+i*98,242,142+i*98,212,154+i*96));f(poly(588,76+i*96,558,60+i*98,558,142+i*98,588,154+i*96))}",
    "for(const[a,b]of[[212,242],[588,558]])fm(Array.from({length:4},(_,i)=>poly(a,76+i*96,b,60+i*98,b,142+i*98,a,154+i*96)));")
p.R("for(let i=0;i<7;i++)f(poly(224+i*56,544,248+i*56,526,272+i*56,544,248+i*56,562));","fm(Array.from({length:7},(_,i)=>poly(224+i*56,544,248+i*56,526,272+i*56,544,248+i*56,562)));")
p.R("{f(box(x,y,w,h,2));f(box(x+w*.4,y,w*.2,h*.4));f(box(x-4,y-8,w+8,11,2));","{f(box(x,y,w,h,2));f(box(x-4,y-8,w+8,11,2));k(box(x+w*.4,y,w*.2,h*.4),.9);")
p.R("f(ell(716,420,8));f(ell(746,420,8));","ink(ell(716,420,8));ink(ell(746,420,8));")
p.R("for(const x of[640,700,760])f(ell(x,210,6));","for(const x of[640,700,760])ink(ell(x,210,5));")
p.R("for(let i=0;i<3;i++)f(ell(648,240+i*28,3));","for(let i=0;i<3;i++)ink(ell(648,240+i*28,2.5));")
p.R("f(ell(524,548,34,15));f(ell(524,548,12,5));f(ell(524,548,3,1.5));","f(ell(524,548,34,15));k(ell(524,548,12,5),.9);ink(ell(524,548,3,1.5));")
# --- page 6: Market
p.R("for(const[x,y,w]of T){f(box(x,y,w,330-y));f(poly(x-4,y,x+w/2,y-34,x+w+4,y));for(let r=0;r<2;r++)for(let i=0;i<2;i++)f(box(x+w*.16+i*w*.44,y+14+r*40,w*.24,26,r?2:9))}",
    "for(const[x,y,w]of T){f(box(x,y,w,330-y));f(poly(x-4,y,x+w/2,y-34,x+w+4,y));fm(Array.from({length:4},(_,q)=>{const r=q>>1,i=q&1;return box(x+w*.16+i*w*.44,y+14+r*40,w*.24,26,r?2:9)}))}")
p.R("for(let i=0;i<26;i++){const a=i*2.4,r=8+i*2.6;lf(x+Math.cos(a)*r*.9,170+Math.sin(a)*r*.7,a,26,11)}",
    "for(const q of[0,1])foliage(Array.from({length:13},(_,j)=>{const i=j*2+q,a=i*2.4,r=8+i*2.6;return[x+Math.cos(a)*r*.9,170+Math.sin(a)*r*.7,a,26,11]}));")
# stall: rewrite the whole function
a=p.t.index("const stall=(x,kind)=>{");b=p.t.index("stall(40,0);")
stall=r'''const stall=(x,kind)=>{k(`M${x+8} 230V470M${x+212} 230V470`,4);f(box(x+14,262,192,130));
  awning(x,196,220,50,8);f(poly(x+13,196,x+110,162,x+207,196));ink(ell(x+110,160,6));
  if(kind==0){for(let i=0;i<4;i++){const px=x+34+i*50,P=[];f(`M${px-16} 330h32l-4 38h-24Z`);for(let j=0;j<3;j++){const bx=px-12+j*12,by=292+(j%2)*-10+(i%2)*6;k(line(px,334,bx,by),1);P.push(...petals(bx,by,10,5+(i+j)%3))}fm(P);km([leaf(px,332,-PI+.6,20,6),leaf(px,332,-.6,20,6)],.9)}lantern(x+60,262,10,12);lantern(x+160,262,10,12)}
  if(kind==1){for(let r=0;r<2;r++){k(line(x+22,304+r*46,x+198,304+r*46),5);for(let i=0;i<5;i++){const px=x+42+i*34;if((i+r)%3==0){f(box(px-13,272+r*46,26,28,6));k(box(px-10,266+r*46,20,8,2),.9);k(box(px-8,282+r*46,16,10),.9)}else if((i+r)%3==1){teapot(px-3,300+r*46,11)}else{cup(px,300+r*46,11,0)}}}fm(Array.from({length:6},(_,i)=>leaf(x+34+i*31,252,PI/2,26,6)))}
  if(kind==2){for(let i=0;i<4;i++){const px=x+34+i*50;f(`M${px-18} 282Q${px} 262 ${px+18} 282Q${px} 300 ${px-18} 282Z`);k(`M${px-8} 276l5 12M${px+1} 274l5 13M${px+9} 276l3 9`,.9)}fm(Array.from({length:5},(_,i)=>box(x+34+i*38-6,310,12,50,6)));km(Array.from({length:5},(_,i)=>`M${x+34+i*38-3} 320l6 6M${x+34+i*38-3} 334l6 6`),.8);f(ell(x+60,376,22,13));f(ell(x+160,376,22,13));f(ell(x+110,378,16,12))}
  f(box(x,392,220,16,3));f(box(x+8,408,204,70));fm(Array.from({length:6},(_,i)=>`M${x+8+i*34} 408h34v24a17 14 0 0 1-34 0Z`))};
 '''
p.t=p.t[:a]+stall+p.t[b:]
p.R("for(let r=0;r<6;r++){const y=482+r*20;for(let i=0;i<17;i++)f(ell(i*50+(r%2)*25,y+8,22,8))}","cobbles(0,482,800,118,6,16,0);")
a=p.t.index("const crate=(x,y,t)=>{");b=p.t.index("crate(48,500,0);")
p.t=p.t[:a]+r'''const crate=(x,y,t)=>{const Fr=[];for(let r=0;r<2;r++)for(let i=0;i<4-r;i++){const px=x+14+i*22+r*11,py=y-7-r*16;Fr.push(ell(px,py,11,t?9:11));if(t)k(leaf(px,py-8,-1,11,4),.8);else k(`M${px} ${py-11}q2-4 5-5`,1)}fm(Fr);f(box(x,y,94,40,3));k(box(x+6,y+8,82,9),.9);k(box(x+6,y+23,82,9),.9)};
 '''+p.t[b:]
p.R("f(ell(x,540,6))}","ink(ell(x,540,5))}")
# --- page 7: Harbour
p.R("const H=(x,y,w,h,t)=>{f(box(x,y,w,h));if(t%2)f(poly(x-4,y,x+w/2,y-w*.45,x+w+4,y));else{f(poly(x-4,y,x+6,y-18,x+w-6,y-18,x+w+4,y));f(box(x+w*.65,y-32,8,16))}for(let r=0;r<Math.floor(h/34);r++)for(let i=0;i<2;i++)f(box(x+w*.15+i*w*.45,y+9+r*32,w*.25,19,(t+r)%2?7:1));};",
    "const H=(x,y,w,h,t)=>{f(box(x,y,w,h));if(t%2)f(poly(x-4,y,x+w/2,y-w*.45,x+w+4,y));else fm([poly(x-4,y,x+6,y-18,x+w-6,y-18,x+w+4,y),box(x+w*.65,y-32,8,16)]);const W=[];for(let r=0;r<Math.floor(h/34);r++)for(let i=0;i<2;i++)W.push(box(x+w*.15+i*w*.45,y+9+r*32,w*.25,19,(t+r)%2?7:1));fm(W)};")
p.R("for(const[x,y]of[[20,296],[130,330],[240,340],[350,330],[470,340],[580,350],[320,350]])for(let i=0;i<3;i++){f(leaf(x+i*9,y+30,-PI/2+(i-1)*.2,44-Math.abs(i-1)*12,8))}",
    "{const G=[[],[]];[[20,296],[130,330],[240,340],[350,330],[470,340],[580,350],[320,350]].forEach(([x,y],q)=>{for(let i=0;i<3;i++)G[q%2].push(leaf(x+i*9,y+30,-PI/2+(i-1)*.2,44-Math.abs(i-1)*12,8))});G.forEach(fm)}")
p.R("f(box(0,366,800,24));for(let i=0;i<20;i++)f(arch(i*40+8,370,24,20));","f(box(0,366,800,24));fm(Array.from({length:20},(_,i)=>arch(i*40+8,370,24,20)));")
p.R("for(let r=0;r<7;r++)for(let i=0;i<9;i++){const x=i*98+(r%2)*49-20+rnd(-8,8),y=404+r*28;f(`M${n(x)} ${y}q18-11 36 0t36 0q-18 13-36 5t-36-5Z`)}",
    "for(let r=0;r<7;r++){const W=[];for(let i=0;i<9;i++){const x=i*98+(r%2)*49-20+rnd(-8,8),y=404+r*28;W.push(`M${n(x)} ${y}q18-11 36 0t36 0q-18 13-36 5t-36-5Z`)}fm(W)}")
p.R("f(poly(x,y-s*2.1,x+16,y-s*2.2,x,y-s*2.32));","ink(poly(x,y-s*2.1,x+16,y-s*2.2,x,y-s*2.32));")
p.R("f(poly(x-s*1.24,y,x+s*1.2,y,x+s*1.05,y+s*.18,x-s*1.14,y+s*.18));for(let i=-1;i<2;i++)f(ell(x+i*s*.5,y+s*.32,s*.07))};",
    "k(poly(x-s*1.24,y,x+s*1.2,y,x+s*1.05,y+s*.18,x-s*1.14,y+s*.18),.9);for(let i=-1;i<2;i++)ink(ell(x+i*s*.5,y+s*.32,s*.07))};")
p.R("for(const x of[566,650,740]){f(box(x,550,18,50,4));f(ell(x+9,550,9,4))}","for(const x of[566,650,740])fm([box(x,550,18,50,4),ell(x+9,550,9,4)]);")
p.R("f(ell(748,507,7));","ink(ell(748,507,7));")
# --- page 8: Lantern Alley
p.R("for(const[x,y,r]of[[300,50,8],[330,150,6],[480,40,7],[520,130,5],[355,215,6],[440,200,8]])star(x,y,r);","stars([[300,50,8],[330,150,6],[480,40,7],[520,130,5],[355,215,6],[440,200,8]]);")
p.R("f(ell(382,80,10));f(ell(420,108,7));","k(ell(382,80,10),.9);k(ell(420,108,7),.9);")
p.R("for(let i=0;i<3;i++)f(box(344+i*40,316,32,52,3));","fm([0,1,2].map(i=>box(344+i*40,316,32,52,3)));")
p.R("for(let r=0,y=408;r<8;r++){const h=12+r*4.4,w=232+(y-398)*2.8,c=5;for(let i=0;i<c;i++)f(box(400-w/2+i*w/c+4+(r%2)*6,y,w/c-10,h-5,5));y+=h}",
    "{const A=[],B=[];for(let r=0,y=408;r<8;r++){const h=12+r*4.4,w=232+(y-398)*2.8,c=5;for(let i=0;i<c;i++)(r%2?B:A).push(box(400-w/2+i*w/c+4+(r%2)*6,y,w/c-10,h-5,5));y+=h}fm(A);fm(B)}")
p.R("for(let i=0;i<9;i++){const a=i/9,b=(i+.9)/9;f(`M${X(296*a)}","fm(Array.from({length:9},(_,i)=>{const a=i/9,b=(i+.9)/9;return `M${X(296*a)}")
p.R("${n(y1+t+(y2+16-y1-t)*a)}Z`)}};","${n(y1+t+(y2+16-y1-t)*a)}Z`}))};")
p.R("B(x+5,y+5,w-10,h-10);for(let i=1;i<3;i++)","k(box(d>0?x+5:800-x-w+5,y+5,w-10,h-10),.9);for(let i=1;i<3;i++)")
p.R("bloom(X(68+i*43),364,11,5+i)}","km(petals(X(68+i*43),364,11,5+i),.8)}")
p.R("B(207,337,42,66);","k(box(d>0?207:800-207-42,337,42,66),.9);")
p.R("{const x=70+i*28;f(box(x,452,20,46,7));f(box(x+6,438,8,16,2));f(box(x+3,466,14,16,2))}","{const x=70+i*28;f(box(x,452,20,46,7));k(box(x+6,438,8,16,2),.9);k(box(x+3,466,14,16,2),.9)}")
p.R("{for(let i=0;i<5;i++)f(box(x-5,530-(i+1)*h/5,10,h/5,3));for(let i=1;i<5;i++){lf(x,530-i*h/5,-PI+.7,34,6);if(i%2)lf(x,530-i*h/5,-.6,30,6)}}",
    "{f(box(x-7,530-h,14,h,4));km([1,2,3,4].map(i=>line(x-7,530-i*h/5,x+7,530-i*h/5)),1.2);foliage([1,2,3,4].flatMap(i=>{const y=530-i*h/5;return i%2?[[x,y,-PI+.7,34,6],[x,y,-.6,30,6]]:[[x,y,-PI+.7,34,6]]}))}")
p.R("f(box(560,486,150,16,4));f(box(572,502,14,40));f(box(684,502,14,40));cat(600,486,1,1);f(ell(662,482,26,6));for(let i=0;i<3;i++){f(ell(646+i*16,474,9,8))}",
    "fm([box(560,486,150,16,4),box(572,502,14,40),box(684,502,14,40)]);cat(600,486,1,1);f(ell(662,482,26,6));fm([0,1,2].map(i=>ell(646+i*16,474,9,8)));")
p.R("f(ell(367,570,5));","ink(ell(367,570,5));")
p.R("{f(ell(x,y,4.5));k(`M${x-10} ${y}h-4","{ink(ell(x,y,4.5));k(`M${x-10} ${y}h-4")
p.save()
