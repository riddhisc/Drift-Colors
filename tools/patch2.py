from lib import P
p=P('new.html')
# --- helper tweaks
p.R("if(r>=11)f(ell(x,y,r*.32));else k(ell(x,y,r*.3),.8)","if(r>=24)f(ell(x,y,r*.32));else k(ell(x,y,r*.3),.8)")
p.R("function cobbles(x,y,w,h,rows,cols){const A=[],B=[],cw=w/cols,rh=h/rows;f(box(x,y,w,h));","function cobbles(x,y,w,h,rows,cols,base=1){const A=[],B=[],cw=w/cols,rh=h/rows;if(base)f(box(x,y,w,h));")
i=p.t.index("function tiles(");j=p.t.index("\n",p.t.index("fm(A)}",i))
p.t=p.t[:i].rstrip('\n')+p.t[j:]
# --- page 1: The Corner Cafe
p.R("for(let r=0;r<3;r++)for(let i=0;i<19-r;i++){const px=150+r*13+i*26,py=84-r*18;f(`M${px} ${py-18}h26v8a13 10 0 0 1-26 0Z`)}",
    "for(let r=0;r<3;r++){const T=[];for(let i=0;i<19-r;i++){const px=150+r*13+i*26,py=84-r*18;T.push(`M${px} ${py-18}h26v8a13 10 0 0 1-26 0Z`)}fm(T)}")
p.R("f(box(0,500,800,18));f(box(0,518,800,82));\n for(let r=0;r<3;r++)for(let i=0;i<13;i++){const x=i*66-(r%2)*33+4;f(box(x,523+r*26,60,21,9))}","f(box(0,500,800,18));cobbles(0,518,800,82,3,12);")
p.R("windowPane(710,160+i*105,48,68,1,i==0?1:0)","windowPane(710,160+i*105,48,68,0,i==0?1:0)")
p.R("for(let i=0;i<4;i++)f(box(x+10+i*34,356,28,22,2));","fm([0,1,2,3].map(i=>box(x+10+i*34,356,28,22,2)));")
p.R("for(let i=0;i<4;i++){f(box(170+i*37,478,31,16,2));f(box(490+i*37,478,31,16,2))}","for(const x of[170,490])km([0,1,2,3].map(i=>box(x+i*37,478,31,16,2)),.9);")
p.R("f(ell(202,440,30,6));f(box(199,440,6,20));","f(ell(202,440,30,6));k(line(202,440,202,460),3);")
p.R("for(const x of[250,550])bloom(x,270,5,5);","for(const x of[250,550])km(petals(x,270,5,5),.8);")
p.R("for(const x of[20,45,770,330])lf(x,596,-PI/2+rnd(-.8,.8),22,7);","km([20,45,770,330].map(x=>leaf(x,596,-PI/2+rnd(-.8,.8),22,7)),.9);")
p.R("tulip(188,484,7);tulip(198,480,7);","tulips([[188,484,7],[198,480,7]]);")
p.R("f(box(556,6,28,38));f(box(550,2,40,9,2));","fm([box(556,6,28,38),box(550,2,40,9,2)]);")
p.R("f(ell(437,460,4));","ink(ell(437,460,4));")
# --- page 2: After Closing
a=p.t.index(" // chunky books: one shape per book");b=p.t.index("c+=bw}};",a)+len("c+=bw}};")
p.t=p.t[:a]+p.t[b:]
p.R("tomes(","books(",5)
p.R("star(362,112,8);star(392,80,6);star(470,160,6);","stars([[362,112,8],[392,80,6],[470,160,6]]);")
p.R("f(box(169.5,y+78,5,12));f(ell(172,y+90,13,3.5));f(ell(172,y+54,20));","ink(box(169.5,y+78,5,12));ink(ell(172,y+90,13,3.5));f(ell(172,y+54,20));")
p.R("for(let i=0;i<8;i++){const a=i*2*PI/8+.2;f(leaf(420+Math.cos(a)*175,545+Math.sin(a)*32,a,24,7))}","fm(Array.from({length:8},(_,i)=>{const a=i*2*PI/8+.2;return leaf(420+Math.cos(a)*175,545+Math.sin(a)*32,a,24,7)}));")
# --- page 3: Night Train
p.R("for(let i=0;i<17;i++){f(box(i*50,0,25,420))}","fm(Array.from({length:17},(_,i)=>box(i*50,0,25,420)));")
p.R("for(const[a,b,r]of[[210,120,9],[262,98,6],[340,130,8],[430,100,6],[600,200,7],[240,175,5],[470,175,5]])star(a,b,r);","stars([[210,120,9],[262,98,6],[340,130,8],[430,100,6],[600,200,7],[240,175,5],[470,175,5]]);")
p.R("for(let i=0;i<7;i++){const x=190+i*18+rnd(0,6),h=rnd(26,44);f(poly(x-11,316,x,316-h,x+11,316));f(poly(x-8,316-h*.45,x,316-h*1.25,x+8,316-h*.45))}",
    "{const A=[],B=[];for(let i=0;i<7;i++){const x=190+i*18+rnd(0,6),h=rnd(26,44);(i%2?B:A).push(poly(x-11,316,x,316-h,x+11,316),poly(x-8,316-h*.45,x,316-h*1.25,x+8,316-h*.45))}fm(A);fm(B)}")
p.R("f(box(x+9,y+7,9,10,3))}","k(box(x+9,y+7,9,10,3),.9)}")
p.R("for(let i=0;i<4;i++)f(ell(x+38+i*48,454,4));","for(let i=0;i<4;i++)ink(ell(x+38+i*48,454,3));")
p.R("for(let i=0;i<16;i++)f(poly(i*52,579,i*52+26,563,i*52+52,579,i*52+26,595));","fm(Array.from({length:16},(_,i)=>poly(i*52,579,i*52+26,563,i*52+52,579,i*52+26,595)));")
p.R("f(ell(x,203,9));f(box(x-5,214,10,26,3));f(ell(x,244,15,7))}","f(ell(x,203,9));fm([box(x-5,214,10,26,3),ell(x,244,15,7)])}")
p.R("tulip(740,308,8);tulip(758,318,8);","tulips([[740,308,8],[758,318,8]]);")
p.R("f(box(8,52,92,46,8));f(box(24,52,12,46));f(box(72,52,12,46));","f(box(8,52,92,46,8));km([box(24,52,12,46),box(72,52,12,46)],.9);")
p.R("bloom(X(145),254,7,6)}","km(petals(X(145),254,7,6),.8)}")
p.R("f(box(312,446,14,12));","k(box(312,446,14,12),.9);")
p.save()
