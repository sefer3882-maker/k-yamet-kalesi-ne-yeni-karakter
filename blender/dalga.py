# Dalga düşmanları: python dalga.py <klasör> <safA,safB,mizA,mizB,kesA,kesB,humA,humB,sicA,sicB> [örnek sayısı | blend | oyun]
# Renkleri oyunda haritaya göre boyanır: DER (deri, maske 1), BEZ (bez, maske 2)
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, dusman0 as D0_
from dusman0 import *
DER='#86a878';BEZ='#8a2f1f';KURK='#6b5138';b_=lambda:kum(BEZ);t_=lambda:ten(DER)
PIRINC=lambda:mat('#c9973a',.6,.4)
def kurk(z,r,k,n=22,c=KURK,y=0,s=.95):   # tüylü halka
    m=mat(c,0,.9);halka(0,y,z,r,k,m,s=(1,s,1))
    for i in range(n): a=2*pi*i/n;kil([((r)*sin(a),y-s*r*cos(a),z+.02),((r+k*1.1)*sin(a),y-s*(r+k*1.1)*cos(a),z-.01),((r+k*1.35)*sin(a+.06),y-s*(r+k*1.35)*cos(a+.06),z-.09-.03*(i%3))],[.05,.045,.006],m)
def govde(s,t,g,pan='#4a4038',ayak='#3a2617',k=1,etek=.24): bacaklar(t,kum(pan),mat(ayak,0,.7),s,'d' if abs(s)<.5 else '1',k)
def zyuz(t,w=.15,c='#ffd21a',z=1.52): gz(-.155,-.37,z,.085,c);gz(.155,-.37,z,.085,c);agiz(1.28,w,.08);top(0,-.415,1.42,.045,IC(),(1,.5,.8))
def mizrak(L0,L1,ren=None):   # ucu +z
    uzuv((0,0,-L0),(0,0,L1),.032,.03,TAHT('#7a5230'));levha([(0,0),(.1,.1),(.065,.22),(0,.46),(-.065,.22),(-.1,.1)],.035,PAS('#c3ccd6'),(0,0,L1-.02));halka(0,0,L1-.03,.045,.022,PIRINC(),n=14)
    if ren: [kil([(0,0,L1-.08),(.1*cos(i*2.1),.1*sin(i*2.1),L1-.16),(.11*cos(i*2.1),.11*sin(i*2.1),L1-.42)],[.03,.045,.006],mat(ren,0,.85)) for i in range(5)]
def satir(): uzuv((0,0,-.12),(0,0,.26),.032,.032,KDER());levha([(-.03,.18),(.06,.18),(.2,.3),(.24,.62),(.1,.56),(-.03,.5)],.035,PAS('#c3ccd6'))
def kulah(c,z=1.66,h=.62):   # kürk kenarlı sivri miğfer
    dondur([(.44,-.05),(.44,.1),(.35,.3),(.19,.46),(.06,h),(0,h+.08)],c,(0,.03,z),kal=.03,n=30)
KIRIK=0   # 1: kalkanı kırılmış hali
def safA(s,p):   # yuvarlak kalkan
    t,g=t_(),b_();bacaklar(t,kum('#4a4038'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.08,0,.1*s)):
        gvd(g);yirtik(g,.74,.27,.38,.1,s=s);halka(0,0,.7,.4,.035,DERI(),s=(1,.8,1));v=p=='v'
        kol2(t,g,1,(.68,-.1,.95),(.6,-.45,1.0) if not v else (.5,-.75,1.15),(.25,-.15,1) if not v else (.3,-1,.3),satir);kol2(t,g,-1,(-.7,-.1,.95),(-.5,-.45,.9),(0,0,1))
        if not KIRIK:
            with grup(-.33,-.7 if not v else -.62,.86,r=(-.05,0,-.4)):
                dondur([(0,.15),(.25,.13),(.45,.07),(.57,0)],g,rot=(pi/2,0,0),kal=.05,n=36);halka(0,0,0,.57,.045,PIRINC(),(pi/2,0,0),n=36);top(0,-.15,0,.15,PIRINC(),(1,.7,1))
                for i in range(8): a=i*pi/4;top(.4*sin(a),-.1,.4*cos(a),.04,PIRINC());i%2 or uzuv((.17*sin(a),-.15,.17*cos(a)),(.52*sin(a),-.045,.52*cos(a)),.022,.02,PIRINC())
        with grup(0,-.03,0,r=(-.14,0,.02)): kafa(t);zyuz(t,z=1.5);kulah(mat('#4b4340',.5,.6,kir=.6));kurk(1.66,.42,.07,y=.03);top(0,.03,2.36,.05,PIRINC());[levha([(0,0),(.07,.14),(0,.34),(-.05,.14)],.02,g,(0,.03,2.34),(0,.5,0))]
def safB(s,p):   # iskelet, boydan kalkan
    iskbacak(s,p);g=b_()
    with grup(0,0,.03*abs(s),r=(.08,0,.1*s)):
        iskgov();yirtik(g,.76,.34,.28,.13,n=8,s=s);halka(0,0,.74,.29,.04,DERI(),s=(1,.8,1));v=p=='v'
        for q in(-1,1):
            with grup(q*.42,0,1.12,r=(0,q*.4,0)): dondur([(.22,-.05),(.2,.07),(.11,.14),(0,.16)],PAS('#7c828c'),kal=.02,n=22)
        iskkol(1,(.66,-.1,.95),(.6,-.45,1.0) if not v else (.5,-.75,1.15),(.25,-.15,1) if not v else (.3,-1,.3),satir);iskkol(-1,(-.66,-.1,.95),(-.45,-.45,.95),(0,0,1))
        with grup(-.32,-.7 if not v else -.62,.9,r=(-.05,0,-.42)):
            P=[(-.42,.62),(-.2,.7),(0,.72),(.2,.7),(.42,.62),(.42,-.1),(.3,-.48),(0,-.8),(-.3,-.48),(-.42,-.1)];levha(P,.07,PAS('#6e737c'),bev=.02);levha([(a*.86,c*.89) for a,c in P],.06,g,(0,-.03,0),bev=.015)
            [kutu(q*.17,-.06,zz-.02,.44,.03,.085,PIRINC(),.01,(0,q*.55,0)) for q in(-1,1) for zz in(-.12,-.34)];top(0,-.07,.22,.13,KEM(),(1,.5,1.05));[top(x,-.13,.24,.035,IC(),(1,.5,1)) for x in(-.05,.05)]
        with grup(0,-.03,0,r=(-.12,0,.02)): kafatasi();c=PAS('#7c828c');dondur([(.62,-.03),(.56,.03),(.44,.06),(.41,.2),(.28,.36),(0,.43)],c,(0,.03,1.68),kal=.03,n=34);percin(.44,1.78,10,PIRINC(),1,.02)
def mizA(s,p):   # zombi akıncı, tüylü mızrak
    t,g=t_(),b_();d=mat('#6a4426',0,.65,kenar=.4);v=p=='v';bacaklar(t,kum('#54463a'),mat('#2e1d12',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.12 if not v else .3,0,.1*s)):
        gvd(d);yirtik(g,.76,.3,.38,.11,s=s);halka(0,0,.72,.4,.045,g,s=(1,.8,1));kurk(1.2,.3,.09,18);kil([(-.33,-.24,1.16),(0,-.36,.95),(.3,-.3,.76)],[.04]*3,KDER())
        if v: kol2(t,d,1,(.66,-.15,.9),(.52,-.6,.92),(.0,-1,.12),lambda:mizrak(.8,.95,BEZ));kol2(t,d,-1,(-.6,-.3,.95),(-.05,-.72,.9),(.3,0,1))
        else: kol2(t,d,1,(.68,-.12,.98),(.62,-.5,1.02),(.14,-.25,1),lambda:mizrak(.85,1.15,BEZ));kol2(t,d,-1,(-.68,-.05,.9),(-.56,-.36,.72),(0,0,1))
        with grup(0,-.04,0,r=(-.16 if not v else -.3,0,.02)):
            kafa(t);zyuz(t);dondur([(.43,-.05),(.44,.1),(.4,.25),(.28,.42),(.1,.52),(0,.54)],g,(0,.04,1.68),n=30);kurk(1.68,.42,.085,y=.03);[kil([(q*.17,-.41,1.37),(q*.28,-.42,1.33),(q*.36,-.38,1.2)],[.035,.035,.005],mat('#2a2018',0,.85)) for q in(-1,1)]
def mizB(s,p):   # iskelet akıncı, boynuzlu miğfer
    iskbacak(s,p);g=b_();v=p=='v'
    with grup(0,0,.03*abs(s),r=(.1 if not v else .28,0,.1*s)):
        iskgov();yirtik(g,.76,.34,.28,.13,n=8,s=s);halka(0,0,.74,.29,.04,DERI(),s=(1,.8,1))
        kumas(lambda u,w:((u-.5)*(.75+.35*w),.26+.3*w+.05*sin(u*9),1.2-.95*w-(.12*(abs((u*5)%1-.5)*2) if w>.9 else 0)),16,6,g,.03);halka(0,.02,1.2,.27,.05,g,s=(1,.9,1))
        if v: iskkol(1,(.62,-.15,.9),(.5,-.6,.92),(0,-1,.12),lambda:mizrak(.8,.95));iskkol(-1,(-.56,-.3,.95),(-.05,-.72,.9),(.3,0,1))
        else: iskkol(1,(.64,-.12,.98),(.6,-.5,1.02),(.14,-.25,1),lambda:mizrak(.85,1.15));iskkol(-1,(-.62,-.05,.9),(-.52,-.34,.74),(0,0,1))
        with grup(0,-.04,0,r=(-.16 if not v else -.3,0,.02)):
            kafatasi();c=PAS('#7c828c');dondur([(.45,-.02),(.455,.1),(.38,.28),(.22,.41),(0,.45)],c,(0,.03,1.62),kal=.03,n=32);halka(0,.03,1.63,.455,.035,PIRINC(),n=32)
            for q in(-1,1): kil([(q*.4,.03,1.74),(q*.62,.02,1.8),(q*.74,-.02,2.02),(q*.66,-.04,2.24)],[.1,.085,.055,.006],KEM());halka(q*.43,.03,1.75,.09,.03,PIRINC(),(0,pi/2,0),n=16)
def arbalet(ger=0):   # ok ileri -y
    m=TAHT('#7a4a26');kutu(0,-.1,0,.09,.95,.1,m,.02);kutu(0,.36,-.05,.08,.22,.18,m,.03);P=[(.52*sin(a),-.5+.3*(1-cos(a)),.03) for a in(-1.35,-.9,-.45,0,.45,.9,1.35)];kil(P,[.02,.035,.045,.05,.045,.035,.02],PAS('#8c95a2'));y=.02 if ger else -.2
    [uzuv(P[i],(0,y,.07),.01,.01,mat('#efe6d0')) for i in(0,-1)];uzuv((0,y,.08),(0,-.72,.08),.018,.018,TAHT('#c9a06a'));dondur([(.05,0),(.035,.05),(0,.16)],PAS('#c3ccd6'),(0,-.7,.08),rot=(pi/2,0,0),n=8);kil([(0,-.55,0),(0,-.68,-.08),(0,-.6,-.16)],[.02]*3,PAS('#8c95a2'))
def kesA(s,p):   # zombi, arbalet, geniş demir şapka
    t,g=t_(),b_();v=p=='v';bacaklar(t,kum('#4a4038'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s)):
        gvd(g);yirtik(g,.74,.25,.38,.09,s=s);halka(0,0,.7,.4,.04,DERI(),s=(1,.8,1));dondur([(.42,1.0),(.46,1.1),(.38,1.22),(.2,1.3)],mat('#6a4426',0,.65),s=(1,.8,1),kal=.03)
        z=.92 if not v else 1.12;kol2(t,g,1,(.62,-.2,.9),(.3,-.42,z-.02),(-.5,0,1));kol2(t,g,-1,(-.6,-.3,.88),(-.04,-.8,z-.06),(.6,0,1))
        with grup(.13,-.62,z+.04,r=(.06 if not v else 0,0,.05 if not v else -.05),o=1.12): arbalet(1)
        okluk(5)
        with grup(0,-.03,0,r=(-.14,0,.02)): kafa(t);zyuz(t);dondur([(.68,-.06),(.6,.02),(.45,.07),(.42,.22),(.3,.36),(0,.42)],PAS('#8c95a2'),(0,.03,1.68),kal=.03,n=36);halka(0,.03,1.77,.44,.035,g,n=32)
def kesB(s,p):   # peçeli okçu, uzun yay
    t,g=t_(),b_();v=p=='v';bacaklar(t,g,mat('#3a2617',0,.7),s,p);kr=kum('#d8c8a0')
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s-.1)):
        gvd(kr);yirtik(kr,.74,.36,.38,.12,n=9,s=s);halka(0,0,.72,.4,.06,g,s=(1,.8,1));kil([(.12,-.36,.7),(.16,-.42,.5),(.14,-.42,.34)],[.07,.07,.02],g);okluk(5);kil([(-.33,-.24,1.18),(0,-.37,.95),(.3,-.26,.76)],[.035]*3,DERI())
        kol2(t,kr,1,(.62,-.3,1.02),(.5,-.72,1.08),(0,0,1));kol2(t,kr,-1,(-.66,-.05,1.0),(-.2,-.42 if not v else -.14,1.1),(0,0,1))
        with grup(.34,-.7,1.1,r=(0,0,-.18),o=1.2): yay('#8a5a2e')
        with grup(0,-.03,0,r=(-.12,0,.05)):
            kafa(t);gz(-.155,-.375,1.55,.09,'#ffd21a');gz(.155,-.375,1.55,.09,'#ffd21a');kumas(lambda u,w:((.44+.02*w)*sin((u-.5)*2.9),-(.44+.03*w)*cos((u-.5)*2.9)+.03,1.43-.36*w-(.1*(1-abs(2*u-1)) if w>.9 else 0)),14,5,g,.03)
            for i,(z,r,k) in enumerate(((1.72,.4,.1),(1.83,.38,.11),(1.94,.3,.11),(2.03,.17,.1))): halka(0,.03,z,r,k,g if i%2==0 else kr,(.08*(-1)**i,.06*(-1)**i,0),n=30)
            top(0,.03,2.02,.16,g);top(0,-.44,1.83,.07,PIRINC(),(1,.5,1));kil([(.3,.3,1.75),(.42,.42,1.55),(.4,.5,1.2)],[.07,.08,.02],g)
def humbara(r=.19): top(0,0,0,r,mat('#2b2f38',.55,.35,kir=.1));dondur([(.07,0),(.07,.05),(0,.05)],GRI(),(0,0,r*.95),n=14);fitil([(0,0,r+.04),(.04,0,r+.12),(.1,0,r+.16)],.02)
def humA(s,p):   # tombul, keçe börk
    t,g=t_(),b_();v=p=='v';bacaklar(t,kum('#4a4038'),mat('#3a2617',0,.7),s,p,1.1,.2)
    with grup(0,0,.03*abs(s),r=(.02,0,.1*s)):
        gvd(g,1.14,.07);top(0,-.12,.86,.37,t,(1.05,.85,.8));[kil([(q*.3,-.24,1.18),(q*.4,-.34,.95),(q*.36,-.34,.68)],[.07,.07,.06],g) for q in(-1,1)];halka(0,-.02,.66,.45,.045,DERI(),s=(1,.85,1));[top(.45*sin(a),-.42*cos(a),.6,.1,mat('#2b2f38',.55,.35)) for a in(-.9,-.45,0,.45,.9)]
        if v: kol2(t,g,1,(.66,-.35,1.15),(.5,-.85,1.25),(0,-1,.4),None,1.08,.5)
        else: kol2(t,g,1,(.76,-.1,1.2),(.74,-.3,1.62),(0,0,1),lambda:None,1.08,.5);None
        if not v:
            with grup(.74,-.33,1.85): humbara(.21)
        kol2(t,g,-1,(-.74,-.1,.95),(-.6,-.45,.85),(0,0,1),None,1.08,.5)
        with grup(0,-.03,0,r=(-.1,0,.02)):
            kafa(t,gen=1.05);zyuz(t,.19);k=mat('#e6dcc4',0,.8,doku='kumas');dondur([(.42,0),(.4,.2),(.36,.42),(.33,.55),(.2,.62),(0,.63)],k,(0,.03,1.68),n=30);halka(0,.03,1.72,.43,.055,g,n=32);kumas(lambda u,w:((u-.5)*.62,.3+.22*w,2.26-.75*w+.05*sin(u*pi)),6,6,k,.04);levha([(-.05,0),(.05,0),(.04,.3),(0,.36),(-.04,.3)],.03,PIRINC(),(0,-.43,1.74),(.08,0,0))
            [kil([(q*.05,-.43,1.36),(q*.2,-.44,1.33),(q*.32,-.38,1.4)],[.045,.045,.006],mat('#2a2018',0,.85)) for q in(-1,1)]
def humB(s,p):   # kukuletalı, sırtında humbara sepeti
    t,g=t_(),b_();v=p=='v';bacaklar(t,kum('#4a4038'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.14,0,.1*s)):
        gvd(kum('#6b5a48'));yirtik(g,.76,.28,.38,.1,s=s);halka(0,0,.72,.4,.04,DERI(),s=(1,.8,1));[kil([(q*.22,-.2,1.24),(q*.29,-.34,1.0),(q*.26,-.3,.76)],[.035]*3,DERI()) for q in(-1,1)]
        with grup(0,.5,.72,r=(-.1,0,0)):
            m=TAHT('#b08850');dondur([(0,0),(.3,0),(.38,.3),(.42,.62)],m,kal=.04,n=26,dil=lambda a,z:1+.03*cos(a*13));[halka(0,0,z,r,.035,TAHT('#8a6434'),n=26) for z,r in((.05,.31),(.33,.39),(.62,.42))]
            for x,y,z in((-.2,-.1,.72),(.2,-.05,.74),(0,.18,.74),(.0,.3,.84)): 
                with grup(x,y,z): humbara(.19) if z>1 else top(0,0,0,.2,mat('#2b2f38',.55,.35))
        if v: kol2(t,g,1,(.6,-.4,1.1),(.42,-.88,1.15),(0,-1,.3))
        else:
            kol2(t,g,1,(.68,-.2,.95),(.56,-.6,1.06),(.2,0,1))
            with grup(.56,-.64,1.29): humbara(.2)
        kol2(t,g,-1,(-.66,-.1,.92),(-.48,-.46,.84),(0,0,1))
        with grup(0,-.05,0,r=(-.18,0,.03)): kafa(t);gz(-.15,-.37,1.53,.09,'#ffd21a');gz(.155,-.37,1.53,.09,'#ffd21a');agiz(1.29,.16,.08);top(0,-.415,1.42,.045,IC(),(1,.5,.8));kukul(BEZ)
TUY='#8a7a66';GOZ='#ff5a3a'
def sican(s,p,cur):
    f=mat(TUY,0,.85,kenar=.3,kir=.35);pm=mat('#d99a8c',0,.5,kir=.2);v=p=='v';e=mat(GOZ,isik=4.5);zp=.06*abs(s)*(p in '1234')
    for q in(-1,1):
        for on in(0,1):   # bacaklar
            a=(s*(1 if on else -1)*(1 if p in '1234' else .3))+(q*.12);y=(-.42 if on else .5);o=V((q*.24,y,.42));e2=V((q*.3,y-.32*a-.05,.07+(.1*max(0,a) if p in '1234' else 0)))
            if v and on: e2=V((q*.3,-.95,.62))
            uzuv(o,(o+e2)/2+V((q*.04,.07,0)),.15 if not on else .11,.08,f);uzuv((o+e2)/2+V((q*.04,.07,0)),e2,.07,.05,pm);top(*e2,.075,pm,(1,1.6,.6));[kil([(e2.x+i*.035,e2.y-.06,e2.z),(e2.x+i*.05,e2.y-.16,e2.z-.02)],[.02,.004],pm) for i in(-1,0,1)]
    with grup(0,0,zp,r=(-.28 if v else .04*s,0,0)):
        dondur([(0,-.7),(.2,-.62),(.36,-.4),(.45,-.05),(.52,.28),(.46,.6),(.26,.8),(0,.86)],f,(0,.08,.64),rot=(-pi/2,0,0),s=(1,1,1),n=26)
        kil([(0,.84,.55),(.1,1.1,.34),(-.1,1.35,.4+.05*s),(.12,1.55,.72)],[.11,.08,.055,.012],pm)
        with grup(0,-.62,.86,r=(-.05 if not v else .1,0,0),o=1.4):
            top(0,0,.06,.34,f,(.95,1.05,.92));uzuv((0,-.18,.03),(0,-.5,-.05),.22,.1,f);top(0,-.58,-.02,.06,mat('#c4564e',0,.3))
            for q in(-1,1):
                dondur([(0,0),(.13,.02),(.19,.07)],f,(q*.24,.08,.3),rot=(1.1,q*.5,q*.3),kal=.04,n=18);dondur([(0,0),(.1,.015),(.14,.05)],pm,(q*.245,.055,.305),rot=(1.1,q*.5,q*.3),kal=.02,n=18)
                top(q*.17,-.25,.14,.13,IC(),(1,.7,1));top(q*.18,-.295,.145,.095,e,(1,.7,1));top(q*.2,-.35,.14,.035,SIY(),(1,.6,1));[kil([(q*.07,-.46,-.05),(q*.25,-.5,-.02+.05*j),(q*.38,-.46,-.02+.1*j)],[.008,.007,.002],mat('#efe6d0')) for j in(-1,0,1)]
            top(0,-.4,-.16,.11,IC(),(1,1.4,.6+.5*v));[kutu(x,-.52,-.16,.05,.03,.15,DIS(),.012) for x in(-.03,.03)];v and [dondur([(.02,0),(0,.07)],DIS(),(x,-.5,-.25),n=8) for x in(-.05,.05)]
            if cur: b=KEM();top(-.13,-.16,.17,.24,b,(.85,.95,.85));top(-.19,-.33,.15,.125,IC(),(1,.7,1));top(-.2,-.38,.15,.07,e,(1,.7,1))
        if cur:
            b=KEM();top(-.37,.22,.68,.27,IC(),(.5,1.25,.95))
            for i in range(4): kil([(-.3,.02+.14*i,.98),(-.54,.02+.14*i,.7),(-.42,.02+.14*i,.42)],[.035,.045,.03],b)
            for i in range(6): dondur([(.05,0),(.035,.06),(0,.15)],b,(0,-.2+.18*i,1.07+.08*sin(i*.6)-.05*(i>3)),rot=(-.35,0,0),s=(1.3,1.3,1.3),n=10)
            [top(x,y,z,.05,mat('#9fd04a',0,.25)) for x,y,z in((-.4,-.2,.82),(-.25,.72,.9),(-.45,.66,.6))]
        else:
            for i in range(9): a=i*2.4;kil([(.16*sin(a),-.2+.12*i,1.06+.07*sin(i*.45)),(.17*sin(a),-.06+.12*i,1.14+.06*sin(i*.45)),(.18*sin(a),.12+.12*i,1.1+.04*sin(i*.45))],[.07,.05,.004],f)
sicA=lambda s,p:sican(s,p,0);sicB=lambda s,p:sican(s,p,1)
L=dict(safA=safA,safB=safB,mizA=mizA,mizB=mizB,kesA=kesA,kesB=kesB,humA=humA,humB=humB,sicA=sicA,sicB=sicB)
def kur(no,poz):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.35,'y':1,'v':-.5,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW if no[:3]!='sic' else 1.0)): L[no](s,poz)
if __name__=='__main__':
    Q.BOL={DER:1,TUY:1,BEZ:2,GOZ:2}
    for no in NO.split(','):
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':
            for KIRIK,poz in [(0,k) for k in 'd1234vb']+([(1,k) for k in 'd1234v'] if no=='safA' else []):
                kur(no,'d' if poz=='b' else poz);sahne(440 if poz=='b' else 144);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else str(KIRIK)+poz))
                for e in('','_m'):
                    if e: Q.maske()
                    bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
            continue
        for poz,px in(('d',560),('v',300)): kur(no,poz);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+'.png');bpy.ops.render.render(write_still=True)
