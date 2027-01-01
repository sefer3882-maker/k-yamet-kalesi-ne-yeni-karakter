# Kale Ovası düşmanları: python dusman0.py <klasör> <okA,okB,kalA,kalB,barA,barB,zinA,zinB> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, zombi as ZM
from zombi import *
PAS=lambda c='#8f7f74':mat(c,.6,.5,kir=.5);TAHT=lambda c='#8a5f38':mat(c,0,.75,kenar=.4,kir=.4);KEM=lambda:mat('#e6dcbf',0,.6,kenar=.3,kir=.25,derin=.3);GRI=lambda:mat('#4a4f58',.75,.42)
def kol2(t,kolm,q,d,e,yo,f=None,k=1,g=.46,pence=0):   # dirsek d, el e, silah yönü yo
    o=V((q*g,0,1.06));d=V(d);e=V(e);uzuv(o,d,.13*k,.1*k,kolm or t);uzuv(o+(d-o)*.8,e,.095*k,.085*k,t,.105*k);kolm and uzuv(o+(d-o)*.5,o+(d-o)*1.12,.125*k,.135*k,kolm)
    with grup(*e,mx=yon(yo)):
        top(0,0,0,.115*k,t,(1,1,.95))
        for i in range(4): top(.02,-.085*k,.07-.046*i,.038*k,t,(1.5,.9,.75))
        f and f()
def iskkol(q,d,e,yo,f=None):
    b=KEM();o=V((q*.4,0,1.08));d=V(d);e=V(e);uzuv(o,d,.07,.06,b,.045);uzuv(d,e,.06,.055,b,.04);top(*o,.095,b);top(*d,.075,b)
    with grup(*e,mx=yon(yo)):
        top(0,0,0,.085,b);[top(.02,-.065,.06-.04*i,.03,b,(1.6,.9,.75)) for i in range(4)];f and f()
def yay(c='#7a4a26',c2=None):   # ok ileri -y
    m=TAHT(c);P=[(0,.34-.42*cos(a)-.02,.74*sin(a)) for a in (-1.25,-.9,-.5,-.15,.15,.5,.9,1.25)];kil(P,[.022,.036,.046,.05,.05,.046,.036,.022],m);e=.34-.42*cos(1.25)-.02;z=.74*sin(1.25)
    [uzuv((0,e,s*z),(0,.3,.0),.009,.009,mat('#efe6d0')) for s in(-1,1)];uzuv((0,.32,0),(0,-.42,0),.018,.018,TAHT('#c9a06a'));dondur([(.05,0),(.035,.05),(0,.16)],PAS('#c3ccd6'),(0,-.42,0),rot=(pi/2,0,0),n=8);[levha([(0,0),(.07,.03),(.07,.15),(0,.13)],.012,mat('#c4211a'),(0,.3,0),(pi/2,a,0)) for a in(0,2.1,4.2)];halka(0,-.1,0,.05,.018,DERI(),n=14)
def okluk(n=4):
    with grup(.2,.34,.98,r=(-.1,.42,0)):
        dondur([(0,-.34),(.1,-.34),(.13,.28),(.1,.28)],DERI(),n=18);halka(0,0,.27,.13,.022,KDER(),n=18)
        for i in range(n): a=i*1.7;x,y=.05*cos(a),.05*sin(a);uzuv((x,y,.1),(x*1.4,y*1.4,.44),.013,.013,TAHT('#c9a06a'));[levha([(0,0),(.05,.03),(.05,.15),(0,.12)],.012,mat('#c4211a' if i%2 else '#efe6d0'),(x*1.4,y*1.4,.36),(0,0,b)) for b in(0,2.1,4.2)]
def gogus(t,s,p,bez,pan,ayak,egim=.12): bacaklar(t,pan,ayak,s,p)
def kafatasi(z=1.52,g='#ff5a1a'):
    b=KEM();dondur([(0,-.2),(.24,-.17),(.34,-.04),(.43,.08),(.43,.24),(.33,.4),(.16,.47),(0,.49)],b,(0,0,z),(1,.95,1),n=28)
    for s in(-1,1): top(s*.155,-.345,z+.03,.115,IC(),(1,.5,1.05));top(s*.155,-.39,z+.03,.05,mat(g,isik=6),(1,.5,1))
    kil([(0,-.41,z-.1),(0,-.42,z-.03)],[.045,.01],IC());dondur([(0,-.16),(.17,-.14),(.24,-.04),(.25,.03),(.22,.03)],b,(0,-.09,z-.26),(1,1,1),n=20)
    for i in range(6): x=(i-2.5)*.065;kutu(x,-.325+.5*x*x,z-.2,.05,.05,.1,DIS(),.012)
    for i in range(5): x=(i-2)*.065;kutu(x,-.32+.5*x*x,z-.285,.045,.04,.06,DIS(),.01)
def iskgov():
    b=KEM();uzuv((0,.02,.6),(0,.02,1.3),.06,.055,b);top(0,0,.64,.19,b,(1.15,.75,.6));IC_=mat('#1a1210',0,.9,kenar=0);top(0,.02,.98,.25,IC_,(1,.72,1))
    for i in range(4):
        z=1.14-.1*i;r=.29-.018*i
        for s in(-1,1): kil([(0,.16,z+.06),(s*r,.03,z+.03),(s*r*.82,-.2,z-.02),(s*.05,-.26,z)],[.024,.034,.032,.026],b)
    kutu(0,-.265,1.0,.08,.04,.38,b,.02);kil([(-.4,0,1.14),(0,-.16,1.2),(.4,0,1.14)],[.035,.03,.035],b)
def iskbacak(s,p):
    b=KEM()
    for q in(-1,1):
        a=q*s;y=.02+.34*a;kl=max(0,-a)*.16 if p not in 'dv' else 0;d=(q*.19,y*.5-.1,.38+kl*.5);e=(q*.21,y,.12+kl);uzuv((q*.15,0,.62),d,.065,.06,b,.045);uzuv(d,e,.06,.05,b,.04);top(*d,.085,b);top(e[0],e[1]-.1,e[2]-.04,.09,b,(1,1.7,.6));[top(e[0]+(i-1)*.055,e[1]-.25,e[2]-.06,.035,b) for i in range(3)]
def kukul(c,z=1.5):
    m=kum(c);dondur([(.34,-.42),(.43,-.3),(.475,-.05),(.475,.15),(.42,.34),(.27,.49),(0,.56)],m,(0,.05,z),(1,1,1),kal=.05,a0=.72,a1=2*pi-.72,n=34);kil([(0,.1,z+.52),(0,.34,z+.56),(0,.6,z+.36)],[.16,.11,.02],m);kil([(-.3,-.31,z-.24),(-.37,-.3,z+.1),(-.28,-.27,z+.37),(0,-.24,z+.53),(.28,-.27,z+.37),(.37,-.3,z+.1),(.3,-.31,z-.24)],[.05,.06,.062,.065,.062,.06,.05],m);yirtik(m,1.27,.3,.33,.16,n=9,yr=.85)
def okA(s,p):
    t=ten('#8fa08c');g=kum('#3f6a3c');bacaklar(t,kum('#4a3c30'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s-.1)):
        gvd(g);yirtik(g,.72,.28,.38,.1,s=s);halka(0,0,.7,.39,.035,DERI(),s=(1,.8,1));okluk();kil([(-.33,-.22,1.18),(0,-.36,.92),(.32,-.24,.7)],[.035,.035,.035],DERI())
        v=p=='v';kol2(t,g,1,(.62,-.3,1.02),(.5,-.72,1.08),(0,0,1),None);kol2(t,g,-1,(-.66,-.05,1.0),(-.2,-.42 if not v else -.16,1.1),(0,0,1))
        with grup(.34,-.7,1.08,r=(0,0,-.18)): yay()
        with grup(0,-.03,0,r=(-.12,0,.05)): kafa(t);gz(-.15,-.37,1.53,.08,'#ffd21a');gz(.155,-.37,1.53,.08,'#ffd21a');agiz(1.29,.14,.07);top(0,-.415,1.42,.045,IC(),(1,.5,.8));kukul('#35592f')
def okB(s,p):
    iskbacak(s,p);d=mat('#8a4a26',0,.65,kenar=.45)
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s-.1)):
        iskgov();yirtik(kum('#7a2f22'),.74,.34,.27,.13,n=8,s=s);halka(0,0,.72,.28,.04,DERI(),s=(1,.8,1));okluk(5);kil([(-.33,-.24,1.18),(0,-.33,.92),(.3,-.22,.74)],[.035,.035,.035],DERI())
        iskkol(1,(.6,-.3,1.02),(.5,-.72,1.08),(0,0,1));iskkol(-1,(-.64,-.05,1.0),(-.2,-.42 if p!='v' else -.16,1.1),(0,0,1))
        with grup(.34,-.7,1.08,r=(0,0,-.18)): yay('#5a3a22')
        with grup(0,-.03,0,r=(-.12,0,.05)):
            kafatasi();dondur([(.455,-.03),(.455,.1),(.38,.3),(.22,.42),(0,.46)],d,(0,.03,1.62),kal=.03,n=32);halka(0,.03,1.62,.46,.035,kum('#c9b48a'));[levha([(0,0),(.08,.2),(0,.48),(-.05,.2)],.03,mat('#c4211a' if i else '#efe6d0'),(.38,.1+.08*i,1.75),(-.3,.4+.25*i,0)) for i in(0,1)]
def kalkanT(w,h,ren,n=4,siv=0):   # tahta kalkan
    for i in range(n): x=(i-(n-1)/2)*w/n;H=h*(1-.16*abs(2*x/w)**2);kutu(x,.03*abs(x)*4,0,w/n*.95,.07,H,TAHT(ren[i%len(ren)]),.02)
    m=PAS('#6e737c')
    for z in(-.3,.3): kutu(0,-.045,z*h,w*1.02,.03,.08,m,.012);[top((i-1.5)*w*.28,-.07,z*h,.028,CEL()) for i in range(4)]
    dondur([(.17,0),(.15,.06),(.07,.11),(0,.12)],m,(0,-.04,0),rot=(pi/2,0,0),n=22)
def paslimig():
    ps=PAS();dondur([(.44,0),(.45,.1),(.42,.25),(.32,.38),(.17,.47),(0,.51)],ps,(0,.03,1.58),kal=.03,n=32);halka(0,.03,1.6,.45,.032,mat('#9a5a2c',.4,.7,kir=.5),n=32);kutu(0,-.45,1.5,.07,.05,.26,ps,.02);percin(.47,1.6,12,CEL(),1,.018)
def kalA(s,p):
    t=ten('#86a878');g=ZIN();bacaklar(t,kum('#4a4038'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.1,0,.1*s)):
        gvd(g);yirtik(kum('#55606c'),.95,.5,.41,.07,s=s);halka(0,0,.7,.41,.035,DERI(),s=(1,.8,1));v=p=='v'
        kol2(t,g,1,(.68,-.1,.95),(.62,-.45,1.0) if not v else (.5,-.75,1.15),(.3,-.1,1) if not v else (.3,-1,.3),lambda:(kutu(0,0,.05,.05,.05,.4,KDER(),.015),kutu(0,0,.2,.26,.08,.05,PAS(),.015),levha([(-.06,.22),(.06,.22),(.05,.6),(.08,.66),(.02,.85),(-.05,.8)],.04,PAS('#b9aea2'))))
        kol2(t,g,-1,(-.7,-.1,.95),(-.5,-.45,.9),(0,0,1))
        with grup(-.34,-.74 if not v else -.68,.84,r=(-.05,0,-.42)): kalkanT(.86,1.12,['#8a5f38','#a0713f','#7a5230'],5)
        with grup(0,-.03,0,r=(-.16,0,.02)): kafa(t);gz(-.155,-.385,1.5,.08,'#ffd21a');gz(.155,-.385,1.5,.08,'#ffd21a');agiz(1.28,.15,.07);paslimig()
def kalB(s,p):
    t=ten('#9aa890');g=PAS('#7c828c');bacaklar(t,ZIN(),mat('#2e2a2a',0,.6),s,p)
    with grup(0,0,.03*abs(s),r=(.08,0,.1*s)):
        gvd(g);yirtik(kum('#6a2030'),.72,.3,.39,.1,s=s);halka(0,0,.7,.4,.035,DERI(),s=(1,.8,1));v=p=='v'
        kol2(t,g,1,(.68,-.1,.95),(.62,-.45,1.0) if not v else (.5,-.75,1.15),(.3,-.1,1) if not v else (.3,-1,.3),lambda:(uzuv((0,0,-.25),(0,0,.55),.035,.035,TAHT()),top(0,0,.62,.13,GRI()),[dondur([(.035,0),(0,.12)],GRI(),(0,0,.62),rot=(a,b,0),n=8) for a,b in((0,0),(1.57,0),(0,1.57),(0,-1.57),(.8,.8),(.8,-.8))]))
        kol2(t,g,-1,(-.7,-.1,.95),(-.5,-.45,.9),(0,0,1))
        for q in(-1,1):
            with grup(q*.47,0,1.1,r=(0,q*.4,0)): dondur([(.24,-.05),(.22,.07),(.12,.15),(0,.17)],g,kal=.02,n=22);dondur([(.05,0),(0,.2)],GRI(),(0,0,.14),n=8)
        if not KIRIK:
          with grup(-.36,-.62 if not v else -.55,.86,r=(-.05,0,-.42)):
            kutu(0,0,0,.84,.07,1.12,GRI(),.06);kutu(0,-.03,0,.7,.05,.98,PAS('#8a5a3a'),.04)
            for x in(-.24,.24):
                for z in(-.36,0,.36): dondur([(.07,0),(.05,.05),(0,.2)],CEL(),(x,-.05,z),rot=(pi/2,0,0),n=12)
            top(0,-.06,.05,.17,KEM(),(1,.5,1.05));[top(x,-.14,.07,.045,IC(),(1,.5,1)) for x in(-.065,.065)];[kutu(x,-.12,-.13,.035,.05,.07,KEM(),.01) for x in(-.05,0,.05)]
        with grup(0,-.03,0,r=(-.12,0,.02)):
            c=PAS('#7c828c');dondur([(.4,-.4),(.43,-.2),(.45,.1),(.42,.3),(.28,.42),(0,.46)],c,(0,0,1.58),kal=.03,n=32);[dondur([(.46,-.045),(.46,.045)],IC(),(0,0,1.62),kal=.02,a0=min(q*.12,q*.75),a1=max(q*.12,q*.75),n=10) for q in(-1,1)];[top(.45*sin(q*.4),-.45*cos(.4)-.02,1.62,.045,mat('#ff3a1a',isik=6),(1.4,.4,.8)) for q in(-1,1)];kutu(0,-.46,1.48,.07,.04,.5,c,.02)
            [top(.445*sin(a),-.45*cos(a),1.4-.07*j,.02,IC()) for a in(-.5,-.3,.3,.5) for j in range(3)];dondur([(.05,0),(0,.24)],GRI(),(0,0,2.02),n=10)
def fitil(P,w=.02): kil(P,[w]*len(P),kum('#d8c8a0'));x,y,z=P[-1];top(x,y,z,.05,mat('#ffe27a',isik=8));top(x,y,z+.04,.075,mat('#ff7a1a',isik=3),(1,1,1.2));[top(x+a,y+b,z+c,.02,mat('#ffc24a',isik=8)) for a,b,c in((.11,0,.06),(-.09,-.04,.1),(.03,-.08,.15))]
def varil(r,h):
    dondur([(0,0),(r*.82,0),(r*.95,h*.25),(r,h*.5),(r*.95,h*.75),(r*.82,h),(0,h)],TAHT('#a0622e'),n=26,dil=lambda a,z:1+.02*abs(cos(a*6.5)));[halka(0,0,z*h,r*q,.03,GRI(),n=26) for z,q in((.12,.9),(.36,.99),(.64,.99),(.88,.9))]
def barA(s,p):   # sırtında barut fıçısı
    t=ten('#7f9a5c');g=kum('#9a3322');bacaklar(t,kum('#3a2e2a'),mat('#2a1c14',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.16,0,.1*s)):
        gvd(g);yirtik(g,.72,.2,.37,.08,s=s);halka(0,0,.7,.38,.035,DERI(),s=(1,.8,1));[kil([(q*.2,-.2,1.24),(q*.27,-.33,1.0),(q*.25,-.3,.74)],[.035]*3,DERI()) for q in(-1,1)];kaburga(x=-.02,z=.9);kollar(t,g,s,poz=p)
        with grup(.02,.5,.68,r=(-.1,.1,0),o=1.15): varil(.36,.86);fitil([(.1,0,.86),(.2,-.05,1.0),(.3,0,1.12),(.38,-.04,1.1)]);top(0,-.36,.45,.1,KEM(),(1,.4,1))
        with grup(0,-.05,0,r=(-.2,0,-.02)):
            kafa(t);gz(-.155,-.37,1.52,.095,'#ffd21a',6);gz(.155,-.37,1.52,.07,'#ffd21a',6);agiz(1.28,.2,.1,6);top(0,-.415,1.42,.045,IC(),(1,.5,.8));halka(0,0,1.71,.425,.05,kum('#c4211a'),(.05,0,0));kumas(lambda u,v:(.34+.28*v,.25+.14*v,1.72-.1*u-.12*v+.04*sin(v*6)),2,6,kum('#c4211a'),.025)
            [top(x,y,z,r,mat('#2a211c',0,.9),(1,.5,.8)) for x,y,z,r in((.26,-.31,1.38,.07),(-.3,-.2,1.3,.08),(.05,-.3,1.84,.07))]
def barB(s,p):   # elinde kocaman bomba
    t=ten('#8a9a8c');g=mat('#6a4426',0,.65,kenar=.4);bacaklar(t,kum('#5a4a3a'),mat('#2a1c14',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.02,0,.1*s)):
        gvd(t);dondur([(.38,.62),(.4,.78),(.43,.95),(.445,1.07),(.38,1.19)],g,s=(1,.78,1),kal=.03);yirtik(g,.72,.2,.38,.08,n=7,s=s);halka(0,0,.7,.4,.035,DERI(),s=(1,.8,1))
        v=p=='v';y=-.6;zz=.98 if not v else 1.3
        kol2(t,g,1,(.62,-.25,.86),(.34,y,zz-.12),(-.3,0,1));kol2(t,g,-1,(-.62,-.25,.86),(-.34,y,zz-.12),(.3,0,1))
        with grup(0,y-.06,zz,r=(0,.25,0)): top(0,0,0,.33,mat('#2b2f38',.55,.35,kir=.1));dondur([(.1,0),(.1,.07),(0,.07)],GRI(),(0,0,.31),n=18);fitil([(0,0,.36),(.05,0,.48),(.15,0,.52),(.22,-.03,.47)],.024);top(0,-.31,.0,.14,KEM(),(1,.35,1));[top(x,-.35,.02,.04,IC(),(1,.5,1)) for x in(-.055,.055)];[kutu(x,-.34,-.13,.03,.04,.05,KEM(),.008) for x in(-.04,0,.04)]
        [top(q*.27,-.22,.64,.1,mat('#2b2f38',.55,.35)) for q in(-1,1)]
        with grup(0,.0,.04,r=(-.16,0,.02)):
            kafa(t);agiz(1.28,.19,.09,6);top(0,-.415,1.41,.045,IC(),(1,.5,.8))
            for q in(-1,1): halka(q*.165,-.4,1.53,.115,.035,PAS('#b08a4a'),(pi/2,0,q*.25),n=22);top(q*.165,-.385,1.53,.1,mat('#ff9a2a',isik=2.2),(1,.4,1))
            dondur([(.43,-.05),(.445,.1),(.4,.28),(.26,.42),(0,.48)],g,(0,.02,1.62),kal=.03,n=30,a0=.0);[kil([(q*.4,0,1.6),(q*.43,-.03,1.42),(q*.37,-.06,1.28)],[.06,.06,.03],g) for q in(-1,1)]
def zincir(P,r=.055,m=None):
    m=m or CEL();P=[V(q) for q in P];U=[];
    for a,b in zip(P,P[1:]):
        n=max(1,round((b-a).length/(r*1.45)));U+=[(a+(b-a)*((i+.5)/n),b-a) for i in range(n)]
    for i,(c,d) in enumerate(U):
        with grup(*c,mx=yon(d)): halka(0,0,0,r,r*.3,m,(pi/2,0,0) if i%2 else (pi/2,0,pi/2),(1,1.35,1),n=14)
def kancaC():
    m=PAS('#aab2bc');kil([(0,0,.06),(0,0,-.12),(.02,0,-.28),(.14,0,-.36),(.25,0,-.26),(.25,0,-.14)],[.04,.045,.05,.045,.035,.005],m);halka(0,0,.08,.06,.022,m,(pi/2,0,0),n=14)
def zinA(s,p):   # demir maskeli, kancalı
    t=ten('#8fa08c');g=kum('#3c3a46');bacaklar(t,g,mat('#241c18',0,.7),s,p,1.05)
    with grup(0,0,.03*abs(s),r=(.1,0,.1*s)):
        gvd(t,1.08);yirtik(mat('#4a3022',0,.7),.74,.36,.4,.1,n=9,s=s);halka(0,0,.72,.41,.04,DERI(),s=(1,.8,1));zincir([(-.36,-.2,1.2),(-.08,-.4,.98),(.3,-.34,.74)],.06);zincir([(.36,-.2,1.2),(.08,-.4,.98),(-.3,-.34,.74)],.06);top(0,-.43,.98,.09,GRI(),(1,.5,1));v=p=='v'
        kol2(t,None,1,(.7,-.15,1.0),(.6,-.55,1.2) if not v else (.42,-.85,1.18),(0,0,1),k=1.12);kol2(t,None,-1,(-.72,-.05,.9),(-.6,-.4,.78),(0,0,1),k=1.12);[halka(*c,.12,.04,GRI(),r_,n=18) for c,r_ in(((.62,-.48,1.16),(1.2,0,0)),((-.63,-.33,.8),(1.2,0,0)))]
        H=(.62,-.58,1.1) if not v else (.46,-1.0,1.16)
        if v: zincir([H,(.5,-1.35,1.12)],.055)
        else: zincir([H,(.66,-.62,.8)],.055)
        with grup(*((.66,-.62,.72) if not v else (.5,-1.42,1.12)),r=(0 if not v else 1.5,0,0),o=1.15): kancaC()
        zincir([(-.6,-.42,.72),(-.55,-.5,.4),(-.3,-.52,.22)],.05)
        with grup(0,-.03,0,r=(-.14,0,.02)):
            kafa(t);m=GRI();dondur([(.2,-.36),(.33,-.26),(.43,-.05),(.455,.12),(.42,.28)],m,(0,-.02,1.54),kal=.035,a0=-1.3,a1=1.3,n=26)
            [top(q*.17,-.435,1.6,.075,IC(),(1.2,.4,.75)) for q in(-1,1)];[top(q*.17,-.455,1.6,.045,mat('#ff3a1a',isik=6),(1.3,.4,.8)) for q in(-1,1)];[kutu(x,-.44+.6*x*x,1.32,.03,.03,.17,IC(),.008) for x in(-.13,-.065,0,.065,.13)];kutu(0,-.47,1.66,.06,.05,.4,PAS('#8a919c'),.02)
            for z in(1.5,1.72): halka(0,.02,z,.44,.028,DERI(),n=28)
def zinB(s,p):   # zindan mahkûmu, güllesi
    t=ten('#9aa67c');g=kum('#c2b28a');bacaklar(t,g,None,s,p)
    with grup(0,0,.03*abs(s),r=(.1,0,.1*s)):
        gvd(g);yirtik(g,.74,.34,.37,.1,n=9,s=s);[halka(0,0,z,.385+.03*(z>.85),.05,kum('#5a4a42'),s=(1,.8,.7)) for z in(.64,.84,1.04)];halka(0,0,1.27,.25,.055,GRI(),s=(1,.9,1));v=p=='v'
        kol2(t,None,1,(.7,-.15,1.05),(.6,-.5,1.3) if not v else (.42,-.85,1.2),(0,0,1));kol2(t,None,-1,(-.68,-.1,.92),(-.5,-.5,.86),(0,0,1));[halka(*c,.115,.045,GRI(),(1.2,0,0),n=18) for c in((.61,-.44,1.26),(-.53,-.43,.88))]
        zincir([(-.5,-.52,.84),(-.1,-.62,.62),(.3,-.62,.78),(.58,-.52,1.2)],.05);G=(.78,-.55,.62) if not v else (.5,-1.4,1.12);zincir([(.6,-.54,1.24),G],.055)
        with grup(*G): top(0,0,0,.24,mat('#3a3f48',.6,.4));[dondur([(.05,0),(0,.13)],CEL(),tuple(V(d)*.22),rot=tuple(V(d).to_track_quat('Z','Y').to_euler()),n=8) for d in((1,0,0),(-1,0,0),(0,-1,0),(0,0,-1),(.7,-.7,0),(-.7,-.7,0),(0,-.7,.7),(0,-.7,-.7))]
        with grup(0,-.03,0,r=(-.16,0,.02)):
            kafa(t);gz(-.155,-.37,1.52,.06,'#ffd21a');gz(.16,-.37,1.54,.09,'#ffd21a');agiz(1.27,.17,.1,5);top(0,-.415,1.42,.045,IC(),(1,.5,.8));m=mat('#5a4a3a',0,.85)
            [kil([(.38*sin(a),.06-.2*cos(a),1.84),(.47*sin(a),.06-.25*cos(a),1.62),(.5*sin(a)+.03*(i%2),.08-.27*cos(a),1.28-.08*(i%3))],[.07,.07,.008],m) for i,a in enumerate([-2.9+.48*j for j in range(13)]) if abs(a)>.75];top(0,.08,1.74,.41,m,(1,.95,.62))
            [kil([(x,-.3,1.16),(x*1.1,-.33,1.02),(x*.8,-.3,.86+.04*(i%2))],[.055,.05,.006],m) for i,x in enumerate((-.2,-.1,0,.1,.2))]
KIRIK=0   # 1: kalkanı kırılmış hali
D0=dict(okA=okA,okB=okB,kalA=kalA,kalB=kalB,barA=barA,barB=barB,zinA=zinA,zinB=zinB)
def kur(no,poz):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.35,'y':1,'v':-.5,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW)): D0[no](s,poz)
if __name__=='__main__':
    for no in NO.split(','):
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':   # ikinci satır: kalkansız
            for ev in range(2 if no[:3]=='kal' else 1):
                KIRIK=ev
                for poz in 'd1234v'+('' if ev else 'b'):
                    kur(no,'d' if poz=='b' else poz);sahne(440 if poz=='b' else 144);bpy.context.scene.cycles.samples=48;bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else str(ev)+poz)+'.png');bpy.ops.render.render(write_still=True)
            continue
        for poz,px in(('d',560),('v',300)): kur(no,poz);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+'.png');bpy.ops.render.render(write_still=True)
