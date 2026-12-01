from lib import P
p=P('new.html')
# ---- page 9 Rooftop
p.R("for(const[x,y,r]of[[60,60,12],[130,130,9],[210,50,14],[300,110,8],[390,45,11],[480,150,9],[520,60,13],[750,50,9],[740,200,11],[45,200,8]])star(x,y,r);","stars([[60,60,12],[130,130,9],[210,50,14],[300,110,8],[390,45,11],[480,150,9],[520,60,13],[750,50,9],[740,200,11],[45,200,8]]);")
p.R("f(ell(620,92,12));f(ell(662,130,9));f(ell(655,86,6));","k(ell(620,92,12),.9);k(ell(662,130,9),.9);k(ell(655,86,6),.9);")
p.R("for(let r=0;r<3;r++)for(let c=0;c<2;c++)f(box(x+w*.16+c*w*.43,y+16+r*36,w*.25,22,r?2:10))})","fm(Array.from({length:6},(_,q)=>{const r=q>>1,c=q&1;return box(x+w*.16+c*w*.43,y+16+r*36,w*.25,22,r?2:10)}))})")
p.R("f(box(0,420,800,20,3));for(let r=0;r<2;r++)for(let i=-1;i<10;i++)f(box(Math.max(0,i*90+(r%2)*45),440+r*28,Math.min(90,800-Math.max(0,i*90+(r%2)*45)),28,3));","f(box(0,420,800,20,3));bricks(0,440,800,56,28,90,3);")
p.R("f(box(0,496,800,104));for(let i=0;i<9;i++)f(poly(i*100-40,600,i*100+10,496,i*100+110,496,i*100+60,600));","f(box(0,496,800,104));fm([0,2,4,6,8].map(i=>poly(i*100-40,600,i*100+10,496,i*100+110,496,i*100+60,600)));")
p.R("for(let i=1;i<16;i++){const t=i/16,","{const G=[[],[],[]];for(let i=1;i<16;i++){const t=i/16,")
p.R("f(leaf(x,y,PI/2,24,9));f(box(x-4,y-4,8,7,2))}","G[i%3].push(leaf(x,y,PI/2,24,9));ink(box(x-4,y-4,8,7,2))}G.forEach(fm)}")
p.R("f(poly(118,522,132,522,124,566,112,566));f(poly(230,522,244,522,250,566,238,566));","fm([poly(118,522,132,522,124,566,112,566),poly(230,522,244,522,250,566,238,566)]);")
# ---- page 10 Side B
p.R("for(let i=0;i<16;i++)f(box(i*50,0,50,26,3));","fm(Array.from({length:16},(_,i)=>box(i*50,0,50,26,3)));")
p.R("f(box(x,y,80,90,2));f(box(x+7,y+7,66,76));","f(box(x,y,80,90,2));k(box(x+7,y+7,66,76),.9);")
p.R("f(ell(x+54,y+24,8))}","k(ell(x+54,y+24,8),.9)}")
p.R("for(let j=0;j<4;j++)f(box(x+13+j*14,y+16+(j%2)*12,11,56-(j%2)*12,3))","fm([0,1,2,3].map(j=>box(x+13+j*14,y+16+(j%2)*12,11,56-(j%2)*12,3)))")
p.R("for(let i=0;i<8;i++)f(arch(560+i*24,262,16,28));","fm(Array.from({length:8},(_,i)=>arch(560+i*24,262,16,28)));")
p.R("for(let i=0;i<3;i++)f(`M${570+i*58} 312q14-9 28 0t28 0q-14 11-28 4t-28-4Z`);","fm([0,1,2].map(i=>`M${570+i*58} 312q14-9 28 0t28 0q-14 11-28 4t-28-4Z`));")
p.R("for(let i=0;i<3;i++)tulip(564+i*12,290+(i%2)*8,8);","tulips([0,1,2].map(i=>[564+i*12,290+(i%2)*8,8]));")
p.R("for(let i=0;i<10;i++)f(box(i*80+6,372,68,98,4));","fm(Array.from({length:10},(_,i)=>box(i*80+6,372,68,98,4)));")
p.R("for(let i=0;i<7;i++)f(box(x+8+i*19,392+(i*7)%18,17,66,2));f(box(x,436,150,66,4));f(box(x+10,448,130,14,2));f(box(x+10,474,130,14,2));",
    "fm(Array.from({length:7},(_,i)=>box(x+8+i*19,392+(i*7)%18,17,66,2)));f(box(x,436,150,66,4));k(box(x+10,448,130,14,2),.9);k(box(x+10,474,130,14,2),.9);")
p.R("f(box(0,502,800,98));for(let r=0;r<4;r++)for(let i=0;i<17;i++)if((i+r)%2==0)f(box(i*50,502+r*25,50,25));",
    "f(box(0,502,800,98));fm(Array.from({length:68},(_,q)=>[q%17,q/17|0]).filter(([i,r])=>(i+r)%2==0).map(([i,r])=>box(i*50,502+r*25,50,25)));")
p.R("f(ell(612+i*52,485,4))}","ink(ell(612+i*52,485,3))}")
p.R("{f(ell(x,y,7,5));f(poly(x+5,y,x+5,y-22,x+16,y-17,x+8,y-17,x+8,y))}","{ink(ell(x,y,7,5));ink(poly(x+5,y,x+5,y-22,x+16,y-17,x+8,y-17,x+8,y))}")
p.R("f(ell(x,560-i*6,9,4))}","k(ell(x,560-i*6,9,4),.9)}")
# ---- page 11 Winter Tram
p.R("for(let r=0;r<5;r++)for(let c=0;c<3;c++){const wx=x+10+c*(w-14)/3,wy=y+22+r*44;if(wy<390){f(box(wx,wy,(w-14)/3-9,28,(r+i)%2?2:9));f(box(wx-2,wy+28,(w-14)/3-5,5,2))}}",
    "for(let r=0;r<5;r++){const wy=y+22+r*44;if(wy>=390)continue;const Wr=[];for(let c=0;c<3;c++){const wx=x+10+c*(w-14)/3;Wr.push(box(wx,wy,(w-14)/3-9,28,(r+i)%2?2:9));k(box(wx-2,wy+28,(w-14)/3-5,5,2),.8)}fm(Wr)}")
p.R("for(let i=0;i<9;i++)f(ell(246+i*39,384,9));","for(let i=0;i<9;i++)ink(ell(246+i*39,384,5));")
p.R("f(ell(x,428,13));f(ell(x,428,4))}","f(ell(x,428,13));ink(ell(x,428,4))}")
p.R("for(let i=0;i<20;i++)f(box(i*42+6,462,26,12,2));","fm(Array.from({length:20},(_,i)=>box(i*42+6,462,26,12,2)));")
p.R("for(let r=0;r<3;r++)for(let i=0;i<11;i++)f(box(i*80-(r%2)*40+3,494+r*36,74,30,12));","{const A=[],B=[];for(let r=0;r<3;r++)for(let i=0;i<11;i++)((i+r)&1?A:B).push(box(i*80-(r%2)*40+3,494+r*36,74,30,12));fm(A);fm(B)}")
p.R("for(let i=0;i<46;i++){const x=rnd(15,785),y=rnd(20,240);if(i%3)f(ell(x,y,rnd(3,5)));else star(x,y,7)}","{const S=[];for(let i=0;i<46;i++){const x=rnd(15,785),y=rnd(20,240);if(i%3)ink(ell(x,y,rnd(3,5)));else S.push([x,y,7])}stars(S)}")
p.R("for(let i=0;i<7;i++)f(`M${20+i*26} 314h26a13 12 0 0 1-26 0Z`);","fm(Array.from({length:7},(_,i)=>`M${20+i*26} 314h26a13 12 0 0 1-26 0Z`));")
p.R("for(const[x,y]of[[700,316],[676,326],[736,254],[782,284],[760,380],[722,300]])f(leaf(x,y,rnd(0,6),20,8));","fm([[700,316],[676,326],[736,254],[782,284],[760,380],[722,300]].map(([x,y])=>leaf(x,y,rnd(0,6),20,8)));")
p.R("f(box(626,260,10,270,3));f(box(612,524,38,14,4));","fm([box(626,260,10,270,3),box(612,524,38,14,4)]);")
# ---- page 12 Clockmaker
p.R("for(let y=0;y<420;y+=70)for(let x=-5;x<800;x+=70){f(poly(x+35,y+6,x+64,y+35,x+35,y+64,x+6,y+35));f(ell(x+35,y+35,9))}",
    "{const A=[],B=[];for(let y=0;y<420;y+=70)for(let x=-5;x<800;x+=70){(((x+5)/70+y/70)&1?A:B).push(poly(x+35,y+6,x+64,y+35,x+35,y+64,x+6,y+35));ink(ell(x+35,y+35,3))}fm(A);fm(B)}")
a=p.t.index("const gear=(x,y,r,t)=>{");b=p.t.index(" // grandfather clock")
p.t=p.t[:a]+r'''const gear=(x,y,r,t)=>{const T=[];for(let i=0;i<t;i++){const a=i*2*PI/t;T.push(poly(...at(x,y,a-.13,r*.95),...at(x,y,a-.08,r*1.2),...at(x,y,a+.08,r*1.2),...at(x,y,a+.13,r*.95)))}T.push(ell(x,y,r));fm(T);
  if(r>=14){f(ell(x,y,r*.72));fm(Array.from({length:6},(_,i)=>leaf(x,y,i*PI/3,r*.68,r*.15)))}if(r>=22)f(ell(x,y,r*.2));else ink(ell(x,y,Math.max(2,r*.2)))};
 const clock=(x,y,r)=>{f(ell(x,y,r+12));if(r>=20)for(let i=0;i<16;i++)ink(ell(...at(x,y,i*PI/8,r+6),2));f(ell(x,y,r));f(ell(x,y,r*.78));km(Array.from({length:12},(_,i)=>leaf(...at(x,y,i*PI/6,r*.8),i*PI/6,r*.17,r*.055)),.8);
  if(r>=30){f(leaf(x,y,-PI/2,r*.62,r*.09));f(leaf(x,y,.35,r*.46,r*.1))}else{ink(leaf(x,y,-PI/2,r*.62,r*.09));ink(leaf(x,y,.35,r*.46,r*.1))}ink(ell(x,y,Math.max(2,r*.08)))};
'''+p.t[b:]
p.R("f(ell(x,y+50,11));f(ell(x,y+50,4))}","f(ell(x,y+50,11));ink(ell(x,y+50,4))}")
p.R("for(let i=0;i<3;i++){f(box(82+i*22,230,10,80+i*14,5))}","fm([0,1,2].map(i=>box(82+i*22,230,10,80+i*14,5)));")
p.R("f(ell(271+i*112,465,7))}","ink(ell(271+i*112,465,5))}")
p.R("f(box(0,530,800,70));for(let i=0;i<20;i++)f(poly(i*40,565,i*40+20,540,i*40+40,565,i*40+20,590));","f(box(0,530,800,70));fm(Array.from({length:20},(_,i)=>poly(i*40,565,i*40+20,540,i*40+40,565,i*40+20,590)));")
p.save()
