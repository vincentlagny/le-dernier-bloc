"""Manual tracing of the front faces in Fig. 19c, Lipa, Tarque, Pelà & Goicolea (2024).
https://doi.org/10.1016/j.engfailanal.2024.108254 • CC BY-NC 4.0
https://creativecommons.org/licenses/by-nc/4.0/
Local coordinates on the figure (image 1397 x 476, crop from 735,18 at 145%).
Shared vertices, straightened baseline and approximate affine correction.
"""
raw={}
def stone(i,*points):raw[i]=points
def base(x):return x,514+(x-44)*76/769
A=(42,463);B=(124,443);C=(148,445);D=(219,449);E=(298,454);F=(308,454);G=(371,437);H=(436,440);I=(476,471);J=(563,496);K=(623,490);L=(693,484);M=(767,498);N=(810,502)
stone(1,A,B,C,base(144),base(44))
stone(2,C,D,base(219),base(144))
stone(3,D,E,base(303),base(219))
stone(4,E,F,G,H,I,base(465),base(303))
stone(5,I,J,base(562),base(465))
stone(6,J,K,L,M,(769,570),base(762),base(562))
stone(7,(769,570),(812,575),base(813),base(762))
stone(8,M,N,(812,575),(769,570))
P=(36,337);Q=(64,339);R=(123,344);S=(174,286);T=(216,244);U=(244,248);V=(288,277);W=(372,337);X=(384,343);Y=(446,370);Z=(469,350)
aa=(521,358);ab=(609,399);ac=(658,380);ad=(691,398);ae=(738,358);af=(778,362);ag=(806,376)
stone(9,P,Q,R,B,A)
stone(10,R,S,T,U,V,W,G,F,E,D,C,B)
stone(11,W,X,Y,H,G)
stone(12,Y,Z,aa,ab,K,J,I,H)
stone(13,ab,ac,ad,L,K)
stone(14,ad,ae,af,ag,N,M,L)
ba=(28,197);bb=(66,205);bc=(89,210);bd=(65,259);be=(317,244);bf=(349,246);bg=(373,266);bh=(456,266);bi=(471,270);bj=(521,282);bk=(563,286);bl=(617,292);bm=(645,298);bn=(678,296);bo=(705,306);bp=(758,301);bq=(778,300);br=(804,295)
stone(15,ba,bb,bd,Q,P)
stone(16,bb,bc,T,S,bd)
stone(17,bd,S,R,Q)
stone(18,V,be,bf,bg,X,W)
stone(19,bg,bh,bi,Z,Y,X)
stone(20,bi,bj,aa,Z)
stone(21,bj,bk,bl,bm,ac,ab,aa)
stone(22,bm,bn,bo,ae,ad,ac)
stone(23,bo,bp,bq,af,ae)
stone(24,bq,br,ag,af)
ca=(23,108);cb=(92,120);cc=(106,123);cd=(202,134);ce=(214,134);cf=(233,180);cg=(244,187);ch=(309,178);ci=(337,174);cj=(352,173);ck=(399,173);cl=(454,185);cm=(486,189);cn=(551,199);co=(563,200);cp=(602,202);cq=(647,189);cr=(670,196);cs=(745,212);ct=(803,224)
stone(25,ca,cb,bc,bb,ba)
stone(26,cb,cc,cd,ce,cf,cg,U,T,bc)
stone(27,cg,ch,be,V,U)
stone(28,ch,ci,cj,bf,be)
stone(29,cj,ck,cl,bh,bg,bf)
stone(30,cl,cm,cn,bk,bj,bi,bh)
stone(31,cn,co,cp,bl,bk)
stone(32,cp,cq,cr,bn,bm,bl)
stone(33,cr,cs,bp,bo,bn)
stone(34,cs,ct,br,bq,bp)
da=(320,116);db=(363,107);dc=(397,114);dd=(492,86);de=(559,93)
stone(35,cc,(118,21),(181,30),(200,54),cd)
stone(36,ce,(246,123),da,ci,ch,cg,cf)
stone(37,da,db,dc,ck,cj,ci)
stone(38,dc,(400,68),dd,cm,cl,ck)
stone(39,dd,de,co,cn,cm)
stone(40,de,(631,104),cq,cp,co)

def trace(shear=.04):
 # Base from (44,514) to (813,590). Height to the top of block 35.
 def project(x,y):
  v=(y-514-(x-44)*76/769)/(1-shear*76/769)
  h=(x-44-shear*v)/769
  return round(8640*h,2),round(4000+4000*v/((493+74*76/769)/(1-shear*76/769)),2)
 return {i:[project(*p) for p in pts] for i,pts in raw.items()}
