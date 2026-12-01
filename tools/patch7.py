from lib import P
p=P('new.html')
p.R("const stars=list=>fm(list.map(([x,y,r])=>starD(x,y,r)));               // a whole sky of stars, one tap",
    "const stars=list=>{fm(list.filter(a=>a[2]<9).map(a=>starD(...a)));list.filter(a=>a[2]>=9).forEach(a=>f(starD(...a)))};   // small stars share one tap, big ones are their own")
# p11 medium: windows and pavers stay separate
p.R("k(box(wx-2,wy+28,(w-14)/3-5,5,2),.8)}fm(Wr)}","k(box(wx-2,wy+28,(w-14)/3-5,5,2),.8)}Wr.forEach(d=>f(d))}")
p.R("{const A=[],B=[];for(let r=0;r<3;r++)for(let i=0;i<11;i++)((i+r)&1?A:B).push(box(i*80-(r%2)*40+3,494+r*36,74,30,12));fm(A);fm(B)}","for(let r=0;r<3;r++)for(let i=0;i<11;i++)f(box(i*80-(r%2)*40+3,494+r*36,74,30,12));")
# p12 hard: floor diamonds separate, plus a globe on the shelf
p.R("fm(Array.from({length:20},(_,i)=>poly(i*40,565,i*40+20,540,i*40+40,565,i*40+20,590)));","for(let i=0;i<20;i++)f(poly(i*40,565,i*40+20,540,i*40+40,565,i*40+20,590));")
p.R("cat(404,400,.8,1);lumi(300,578,.85,1);","cat(404,400,.8,1);lumi(300,578,.85,1);globe(450,290,.9);")
# focal objects
p.R("cat(716,552,1.1,1);lumi(425,580,.9,1);","cat(716,552,1.1,1);lumi(425,580,.9,1);\n fruitBasket(40,594,1);balloons(790,566,.85);{const t=bookstack(330,596,46,3);cup(330,t,9)}")
p.R("lumi(666,462,.68,1);","lumi(666,462,.68,1);\n fruitBasket(285,598,.8);suitcases(525,598,.8);picture(14,112,72,64,2);picture(714,112,72,64,0);")
p.R("lumi(430,562,1,-1);","lumi(430,562,1,-1);\n fruitBasket(520,596,.85);picture(20,132,90,70,0);picture(696,40,84,64,1);vine(14,24,12,12);vine(786,24,9,12);")
p.R("monstera(572,476,66);pot(572,524,52,48,2);lumi(190,580,.85,-1);","monstera(572,476,66);pot(572,524,52,48,2);lumi(190,580,.85,-1);\n suitcases(690,598,.7);fruitBasket(75,598,.75);")
p.R("lumi(215,590,.85,-1);","lumi(215,590,.85,-1);\n fruitBasket(490,598,.9);balloons(785,476,.9);kite(560,50,.55);")
p.R("cat(630,522,1,-1);lumi(724,442,.65,1);","cat(630,522,1,-1);lumi(724,442,.65,1);\n kite(390,60,.7);lifebuoy(470,555,24);boat(300,566,28,1);boat(40,570,24,-1);")
p.R("lumi(450,566,1,1);","lumi(450,566,1,1);\n fruitBasket(60,596,.9);cakeStand(520,598,.9);birdcage(190,498,.8);vase(300,594,.8,3);")
p.R("lumi(370,578,.9,1);","lumi(370,578,.9,1);\n kite(300,50,.8);vase(565,598,.9,3);{const t=bookstack(60,598,70,4);cup(60,t,9)}pot(330,420,32,26,2);fern(330,394,34,5);pot(650,420,34,28,1);fern(650,392,36,5);")
p.R("cat(122,590,1,1);lumi(300,578,1,1);","cat(122,590,1,1);lumi(300,578,1,1);\n picture(30,282,70,58,0);picture(115,282,70,58,1);picture(230,282,80,58,2);picture(330,282,70,58,0);fruitBasket(40,598,.8);suitcases(760,598,.7);")
p.save()
