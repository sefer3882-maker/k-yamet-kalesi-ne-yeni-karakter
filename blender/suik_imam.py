# Suikastçı ve İmam: python suik_imam.py <klasör> <suiA,suiB,suiC,suiD,suiE,imaA,imaB> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
from dusman0 import kol2,kukul,TAHT
from okcu_buyucu import bacaklar,entari,yildiz
EV=0;GEC='#43434f';KGE='#2c2c37';YES='#2e7d62';KRE='#ece7d5';BY=.13
def hancer(egri=0,L=.6):   # bıçak z yönünde; evrimleşince mor ışık
    c=mat('#ff2c3c',isik=1.5) if EV else BIC();n=10;v=[];f=[]
    for i in range(n+1):
        t=i/n;z=.1+L*t;ox=egri*t*t;w=max(.004,.075*(1+.25*sin(t*pi))*(1 if t<.55 else (1-t)/.45));v+=[(ox-w,0,z),(ox,-.03,z),(ox+w,0,z),(ox,.03,z)]
    for i in range(n):
        for j in range(4): a=i*4+j;b=i*4+(j+1)%4;f.append((a,b,b+4,a+4))
    f+=[(0,1,2,3),tuple(range(n*4,n*4+4))];ag(v,f,c,0,.004)
    uzuv((-.15,0,.09),(.15,0,.09),.032,.032,ALT());[top(q*.16,0,.09,.04,ALT()) for q in(-1,1)];uzuv((0,0,.08),(0,0,-.17),.042,.04,KDER());top(0,0,-.2,.058,ALT());top(0,-.045,-.2,.03,mat('#c4211a',0,.1,kenar=0))
def cift(kolm,eld,p,egri,L=.6):   # iki elde iki hançer
    h=lambda:hancer(egri,L);g=lambda:hancer(-egri,L)
    if p!='v': kol2(eld,kolm,1,(.68,-.12,.98),(.62,-.5,1.02),(.35,-.5,.8),h,k=1);kol2(eld,kolm,-1,(-.7,-.1,.96),(-.56,-.5,.94),(-.5,-.45,.75),g,k=1)
    else: kol2(eld,kolm,1,(.62,-.42,1.14),(.5,-.84,1.16),(.25,-1,.12),h,k=1);kol2(eld,kolm,-1,(-.74,.02,1.2),(-.74,-.3,1.48),(-.35,-.35,1),g,k=1)
def suiA(s,p):   # gölge: kukuleta, maske, yırtık pelerin
    g=kum(GEC);k=kum(KGE);d=mat('#3a3038',0,.6,kenar=.4);kumas(lambda u,v:((u-.5)*2*(.42+.36*v)+.05*s*v,.3+.34*v**1.4+.05*v*sin(u*19),1.25-.98*v-(.2*(abs((u*5)%1-.5)*2) if v>.9 else 0)),40,12,k,.05);govde(g)
    for q in(-1,1): kil([(q*.38,-.16,1.2),(q*.05,-.41,.96),(-q*.34,-.28,.74)],[.045]*3,d)
    top(0,-.43,.97,.075,ALT(),(1,.5,1));top(0,-.465,.97,.04,mat('#b06bff',0,.1,isik=1));etek(g,None,.7,.24,.42,.1,6,s);dondur([(.43,.6),(.47,.62),(.475,.68),(.47,.74),(.43,.76)],kum('#a51f2a'),s=(1,.84,1),n=32);kumas(lambda u,v:(-.24+.1*(u-.5)-.06*v,-.4-.08*v,.66-.42*v),2,8,kum('#a51f2a'),.03)
    for x in(.08,.17,.26): 
        with grup(x,-.41+x*.25,.64,r=(0,0,.3)): uzuv((0,0,.13),(0,0,0),.028,.026,mat('#a51f2a',0,.6));levha([(-.045,0),(.045,0),(.035,-.15),(0,-.25),(-.035,-.15)],.03,BIC())
    for q in(-1,1):
        with grup(q*.45,0,1.16,r=(0,q*.5,0)): dondur([(.2,-.06),(.19,.05),(.11,.12),(0,.14)],d,kal=.03,n=22);halka(0,0,-.05,.2,.014,ALT(),n=20)
    cift(g,d,p,.05)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        yuz('#e0b48c');[kil([(q*.05,-.425,1.645),(q*.16,-.415,1.7),(q*.28,-.34,1.765)],[.036,.045,.012],mat('#14101a',0,.7)) for q in(-1,1)];kumas(lambda u,v:(.395*sin(-1.45+2.9*u),-.38*cos(-1.45+2.9*u)*(1-.05*v)-.045,1.53-.34*v),24,6,kum('#5a5a6a'),.04);kil([(-.3,-.3,1.5),(0,-.445,1.47),(.3,-.3,1.5)],[.02,.03,.02],kum('#5a5a6a'))
        kukul(GEC,1.58)
def suiB(s,p):   # çöl haşhaşisi: siyah sarık, peçe, kızıl kuşak, eğri hançer
    g=kum(GEC);k=kum(KGE);al=ALT();kz=kum('#b3202a')
    govde(k);etek(k,al,.72,.46,.42,.16,8,s)
    for q in(-1,1): kumas(lambda u,w:(q*(.1+.26*u+.1*w),-.36-.17*w+.16*u*u,1.24-.94*w),5,12,g,.04);kumas(lambda u,w:(q*(.08+.035*u+.1*w),-.375-.17*w,1.24-.94*w),2,12,al,.028)
    kumas(lambda u,v:((u-.5)*2*(.42+.2*v)+.05*s*v,.3+.2*v**1.4+.04*v*sin(u*17),1.25-.9*v),30,10,g,.05)
    for z,r_ in((.64,.1),(.71,-.08),(.77,.06)): halka(0,0,z,.43,.055,kz,(0,r_,0),s=(1,.86,1),n=30)
    for x,L in((-.25,.46),(-.16,.36)): kumas(lambda u,v:(x+.1*(u-.5)-.07*v+.04*s*v,-.42-.1*v,.66-L*v),2,8,kz,.03)
    with grup(.12,-.47,.7,r=(0,.7,.1)): dondur([(0,-.2),(.05,-.17),(.06,.1),(.065,.12)],al,s=(1,.6,1),n=14);uzuv((0,0,.12),(0,0,.24),.035,.045,KDER());top(0,0,.26,.05,al)
    cift(g,KDER(),p,.2,.68);[halka(q*.6,-.42,.99,.115,.025,al,(1.2,0,0),n=18) for q in ((1,-1) if p!='v' else ())]
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        yuz('#14101a');kumas(lambda u,v:((.4-.1*v)*sin(-1.5+3*u),-(.39-.02*v)*cos(-1.5+3*u)-.045,1.53-(.44+.12*cos(-1.5+3*u))*v),28,8,kz,.035);[top(.4*sin(a),-.39*cos(a)-.06,1.52,.026,al) for a in [-1.2+.3*i for i in range(9)]]
        for i in range(4): halka(0,.02,1.79+.085*i,.41-.05*max(0,i-1),.085,g if i%2 else k,(.14*(-1)**i,.2*(-1)**i,0),n=32)
        top(0,.03,2.02,.29,k,(1,1,.6));top(0,-.43,1.92,.075,al,(1,.5,1.25));top(0,-.465,1.92,.042,mat('#d8202f',0,.12,isik=.7),(1,.6,1.3))
        kumas(lambda u,v:(-.34-.22*v+.13*(u-.5),.18+.16*v+.05*sin(v*6),1.82-.72*v),3,10,g,.035);kil([(0,-.42,2.0),(.05,-.36,2.2),(.14,-.24,2.34)],[.03,.055,.008],mat('#5a1420',0,.8))
def kuyruk(m,P,w,s=0,dal=.06):   # rüzgârda uçan kumaş şeridi: P merkez çizgisi
    n=len(P)-1
    def fn(u,v):
        t=min(v*n,n-1e-6);i=int(t);g=t-i;a=V(P[i]);b=V(P[i+1]);p=a+(b-a)*(g*g*(3-2*g)*.5+g*.5);W=w*(1+.35*v);return (p.x+.05*s*v,p.y,p.z+(u-.5)*W+dal*v*sin(v*9+u*1.5))
    kumas(fn,5,18,m,.035)
def sac(m,z=1.58,dik=1,arka=1):   # saç kabuğu ve dik tutamlar
    dondur([(.415,-.1),(.425,.08),(.37,.27),(.22,.41),(0,.46)],m,(0,.05,z),(1,1,1),n=30,a0=.95,a1=2*pi-.95,kal=.05);dondur([(.43,.12),(.37,.29),(.22,.42),(0,.47)],m,(0,.04,z),(1,1,1),n=30)
    for x,y,Z,dx,dy,dz in((-.22,-.3,1.84,-.1,-.16,-.13),(-.07,-.35,1.88,-.03,-.15,-.16),(.09,-.35,1.88,.05,-.14,-.14),(.24,-.28,1.84,.12,-.14,-.14)): kil([(x*.8,y*.6,Z+.06),(x+dx*.4,y+dy*.55,Z+.02),(x+dx,y+dy*.8,Z+dz)],[.1,.1,.01],m)
    if dik:
        for x,y,Z,dx,dy,dz in((-.2,-.05,1.93,-.2,.3,.24),(-.06,-.1,1.97,-.08,.34,.36),(.1,-.1,1.97,.04,.36,.3),(.24,-.02,1.92,.16,.32,.2),(-.08,.18,1.96,-.14,.42,.22),(.14,.2,1.95,.1,.44,.18),(-.34,.1,1.78,-.3,.26,.1),(.34,.1,1.78,.2,.16,.1),(-.1,.3,1.9,-.08,.3,.16),(.14,.3,1.88,.1,.3,.14),(-.32,.22,1.55,-.18,.2,-.04),(.32,.22,1.55,.18,.2,-.04)): kil([(x,y,Z),(x+dx*.5,y+dy*.4,Z+dz*.62),(x+dx,y+dy,Z+dz)],[.17,.13,.008],m)
def suiC(s,p):   # kızıl atkılı genç: dağınık saç, uçuşan uzun atkı
    g=kum(GEC);k=kum(KGE);kz=kum('#d0242c');d=mat('#5a4030',0,.6,kenar=.45);govde(g);etek(k,None,.7,.26,.42,.12,6,s)
    for q in(-1,1): kil([(q*.36,-.18,1.18),(q*.04,-.41,.95),(-q*.34,-.29,.74)],[.04]*3,d)
    top(0,-.42,.95,.075,BIC(),(1,.5,1));kemer(d,lambda:(kutu(0,-.38,.68,.15,.05,.14,BIC(),.03),kutu(-.27,-.33,.6,.16,.11,.16,d,.04),kutu(.28,-.33,.6,.14,.1,.15,d,.04)))
    for i,z in enumerate((1.2,1.28,1.34)): halka(0,.01,z,.3-.02*i,.085,kz,(.1*(-1)**i,.12*(-1)**i,0),s=(1,.95,1),n=28)
    w=.1 if p=='v' else 0;kuyruk(kz,[(-.12,.26,1.3),(-.5,.5,1.34+w),(-.9,.66,1.2+w),(-1.3,.8,1.3+w*2)],.2,s);kuyruk(kz,[(-.1,.28,1.24),(-.42,.52,1.1),(-.76,.66,.92+w),(-1.06,.76,.9+w*2)],.17,s,.05)
    cift(g,d,p,.06,.62);[halka(q*.58,-.36,1.0,.118,.03,kz,(1.1,0,0),n=18) for q in((1,-1) if p!='v' else ())]
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        sc=mat('#2a1c1a',0,.5);yuz('#e0b48c');[kil([(q*.05,-.42,1.64),(q*.16,-.41,1.69),(q*.27,-.335,1.74)],[.03,.038,.01],sc) for q in(-1,1)];kil([(-.05,-.37,1.36),(.03,-.385,1.355),(.11,-.365,1.385)],[.012,.016,.006],mat('#6a2a20',0,.5));kil([(.2,-.372,1.56),(.235,-.34,1.44)],[.012,.008],mat('#b0503a',0,.6));sac(sc)
        dondur([(.432,-.04),(.445,0),(.432,.04)],kz,(0,.0,1.81),(1,1,1),kal=.02,n=32,a0=-1.9,a1=1.9)
def tuy(x,y,z,r,L,m,w=.07): levha([(0,0),(w,-L*.35),(w*.75,-L*.75),(0,-L),(-w*.75,-L*.75),(-w,-L*.35)],.025,m,(x,y,z),r,.01)
def suiD(s,p):   # karga: gagalı maske, tüylü pelerin
    g=kum(GEC);k=kum(KGE);al=ALT();d=mat('#3a3038',0,.6,kenar=.4);tm=kum('#5b3f8c');govde(k);etek(g,None,.7,.3,.42,.12,6,s)
    for j,(z,R,L) in enumerate(((.98,.6,.62),(1.1,.53,.5),(1.2,.44,.38))):
        for i in range(13):
            a=.62+(2*pi-1.24)*i/12;tuy(R*sin(a)*.95+.04*s*(j==0),-R*.85*cos(a)+.05,z,(-.34*cos(a)*-1 if 0 else .3*cos(a),.0,a),L,g if (i+j)%2 else tm,.1)
    for i in range(9): a=-1.1+.275*i;tuy(.34*sin(a),-.3*cos(a)-.03,1.26,(-.25,0,a),.26,g if i%2 else tm,.075)
    top(0,-.43,.98,.085,al,(1,.5,1));top(0,-.475,.98,.05,mat('#ffb52a',0,.1,isik=1.4));kemer(d,lambda:(kutu(0,-.38,.68,.17,.05,.15,al,.03),))
    for x in(-.25,.27): kil([(x,-.36,.66),(x*1.1,-.42,.5)],[.05,.045],d)
    cift(k,d,p,.24,.66)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        yuz('#14101a');kukul(GEC,1.58);m=mat('#4a3c34',0,.55,kenar=.5)
        dondur([(.0,-.4),(.2,-.37),(.33,-.24),(.392,0),(.38,.14),(.3,.3),(0,.38)],m,(0,-.03,1.58),(1,.97,1),n=28,a0=-1.3,a1=1.3);kil([(0,-.34,1.55),(0,-.56,1.53),(0,-.8,1.44),(0,-.98,1.29)],[.19,.145,.085,.012],m,(1,1,1));[halka(0,y,z,r_,.014,al,(1.45,0,0),n=18) for y,z,r_ in((-.56,1.53,.145),)]
        kil([(0,-.5,1.45),(0,-.72,1.38),(0,-.88,1.28)],[.03,.03,.01],mat('#1a1210'))
        for q in(-1,1): halka(q*.165,-.385,1.64,.1,.026,al,(pi/2,0,q*.4),n=20);top(q*.165,-.375,1.64,.088,mat('#ffb52a',isik=2.2),(1,.45,1))
def suiE(s,p):   # örgülü kadın suikastçı: yarım peçe, sikkeli alın bağı, uzun örgü
    g=kum(GEC);k=kum(KGE);al=ALT();mr=kum('#7a2f8f');d=mat('#3a3038',0,.6,kenar=.4)
    govde(g);etek(k,al,.7,.34,.41,.17,7,s);kumas(lambda u,v:((u-.5)*2*(.3+.16*v)+.05*s*v,.3+.24*v**1.4,1.2-.62*v),20,8,mr,.04)
    for q in(-1,1): kumas(lambda u,w:(q*(.02+.04*u+.13*(1-w)**2),-.4+.1*(1-w)**2-.02*u,1.24-.52*w),3,8,al,.025)
    dondur([(.43,.6),(.47,.62),(.475,.68),(.47,.74),(.43,.76)],mr,s=(1,.84,1),n=32);[top(.455*sin(a),-.4*cos(a),.6,.032,al,(1,.5,1)) for a in [-1.1+.22*i for i in range(11)]];kumas(lambda u,v:(-.22+.1*(u-.5)-.08*v,-.4-.09*v,.66-.42*v),2,8,mr,.03)
    for q in(-1,1):
        with grup(q*.44,0,1.17,r=(0,q*.5,0)): dondur([(.18,-.06),(.17,.05),(.1,.11),(0,.13)],d,kal=.03,n=22);halka(0,0,-.05,.18,.016,al,n=20)
    cift(g,d,p,.16,.64);w=.14 if p=='v' else 0
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        sc=mat('#4a1f16',0,.42,kenar=.3);yuz('#e0b48c');[kil([(q*.06,-.425,1.66),(q*.17,-.41,1.71),(q*.29,-.33,1.72)],[.018,.026,.006],sc) for q in(-1,1)];[kil([(q*.2,-.395,1.6),(q*.27,-.36,1.62),(q*.315,-.31,1.67)],[.018,.016,.004],mat('#14101a')) for q in(-1,1)]
        kumas(lambda u,v:((.395-.07*v)*sin(-1.4+2.8*u),-(.385-.02*v)*cos(-1.4+2.8*u)-.045,1.515-(.2+.16*cos(-1.4+2.8*u))*v),26,7,mr,.03);[top(.4*sin(a),-.385*cos(a)-.055,1.505,.02,al) for a in [-1.2+.24*i for i in range(11)]]
        sac(sc,1.58,0);[kil([(q*.36,-.16,1.78),(q*.42,-.22,1.5),(q*.37,-.26,1.22)],[.07,.065,.01],sc) for q in(-1,1)]
        dondur([(.44,-.035),(.452,0),(.44,.035)],mr,(0,.02,1.83),(1,1.02,1),kal=.02,n=32,a0=-1.7,a1=1.7);[top(.45*sin(a),-.46*cos(a)+.02,1.79,.036,al,(1,.45,1)) for a in [-1+.25*i for i in range(9)]];top(0,-.455,1.87,.05,mat('#c86bff',0,.1,isik=1.1),(1,.6,1.2))
        P=[(-.06,.42,1.78),(-.2,.56,1.6),(-.38,.64,1.36+w*.5),(-.55,.68,1.1+w),(-.72,.7,.84+w*1.8),(-.86,.72,.62+w*2.6)];n=13
        for i in range(n):
            t=i/(n-1)*(len(P)-1);j=min(int(t),len(P)-2);c=V(P[j]).lerp(V(P[j+1]),t-j);top(c.x+.035*(-1)**i,c.y,c.z,.125-.055*i/n,sc,(1.05,1,.85),(0,.5*(-1)**i,0))
        halka(-.06,.44,1.74,.1,.03,al,(.9,0,0),n=18);e=P[-1];halka(e[0],e[1],e[2],.07,.022,al,(.3,.6,0),n=16);kil([e,(e[0]-.1,e[1]+.02,e[2]-.2)],[.075,.01],sc)
def tespih(r,uz,n,eg=(0,0,0),puskul=1):   # iri taneli tespih, halkası aşağı sarkar
    m=mat('#ffb91f',isik=1.25) if EV else mat('#c4641a',0,.2,kenar=.3);b=.052 if not EV else .06
    with grup(r=eg):
        for i in range(n): a=2*pi*i/n;top(r*sin(a),0,-uz+uz*cos(a),b,ALT() if i%8==4 else m)
        if puskul: uzuv((0,0,-2*uz-.02),(0,0,-2*uz-.14),.04,.03,ALT());[uzuv((0,0,-2*uz-.12),(.07*sin(i*1.05),.07*cos(i*1.05),-2*uz-.32),.02,.016,kum('#2e9a6a')) for i in range(6)]
def sarik(renk,z0,kat,r=.43,tepe=None):
    b=mat(renk,0,.85)
    for i in range(kat): halka(0,.02,z0+.085*i,r-.045*max(0,i-1),.085,b,(.13*(-1)**i,.2*(-1)**i,0),n=32)
def cubbe(ic,dis,s,al):   # önü açık uzun cübbe
    kumas(lambda u,v:((u-.5)*2*(.44+.36*v)+.05*s*v,.3+.3*v**1.4+.04*v*sin(u*17),1.25-1.08*v),30,10,dis,.05);govde(ic);entari(ic,None,s)
    for q in(-1,1): kumas(lambda u,w:(q*(.13+.25*u+.12*w),-.36-.2*w+.17*u*u,1.24-1.06*w),6,14,dis,.045);kumas(lambda u,w:(q*(.11+.045*u+.12*w),-.375-.2*w,1.24-1.06*w),2,14,al,.03)
def imaA(s,p):   # ak sakallı hoca: kırmızı fesli sarık, iri tespih
    m=kum(YES);ic=kum(KRE);al=ALT();v=p=='v';cubbe(ic,m,s,al);dondur([(.43,.64),(.465,.66),(.465,.76),(.43,.78)],kum('#a5322a'),s=(1,.84,1),n=32);top(0,-.41,.71,.065,al,(1.1,.5,1));[top(0,-.4-.0*z,z,.026,al) for z in(.86,.95,1.04)]
    if not v:
        kol2(TEN(),m,1,(.7,-.12,1.0),(.66,-.52,1.12),(0,-.2,1),k=1)
        with grup(.68,-.64,1.16,r=(0,0,-.5)): tespih(.15,.25,20)
        kol2(TEN(),m,-1,(-.66,-.14,.96),(-.36,-.52,.98),(.3,0,1),k=1)
    else:
        kol2(TEN(),m,1,(.66,-.3,1.18),(.56,-.74,1.3),(.1,-.8,.5),k=1)
        with grup(.56,-.84,1.3,r=(0,0,-.3)): tespih(.17,.27,20,(-.1,-1.15,0))
        kol2(TEN(),m,-1,(-.74,-.12,1.16),(-.66,-.46,1.42),(0,0,1),k=1)
    with grup(0,-.02,.03,r=(-.1,0,.02)):
        bz=mat('#f2eee2',0,.85);yuz('#e8e4d6');[kil([(q*.01,-.4,1.42),(q*.13,-.43,1.41),(q*.25,-.38,1.36),(q*.32,-.34,1.26)],[.045,.06,.045,.008],bz) for q in(-1,1)]
        for i in range(9): t=(i-4)/4;kil([(.35*t,-.27+.14*t*t,1.46),(.33*t,-.39+.11*t*t,1.27),(.2*t,-.44+.05*t*t,1.08+.1*abs(t)),(.09*t,-.44,.92+.2*abs(t))],[.08,.095,.07,.008],bz)
        dondur([(.3,0),(.29,.2),(.27,.34),(.2,.38),(0,.39)],kum('#a5322a'),(0,.03,2.0),n=32);sarik('#f7f2e4',1.77,4);top(0,.03,2.4,.035,al)
def kandil():   # el feneri; halkası yukarıda
    al=ALT();halka(0,0,-.03,.055,.014,al,(pi/2,0,0),n=16);uzuv((0,0,-.08),(0,0,-.14),.014,.014,al);dondur([(.03,0),(.05,-.05),(.14,-.13),(.145,-.16)],al,(0,0,-.1),n=18,kal=.015);dondur([(.1,0),(.125,-.1),(.1,-.22)],mat('#ffc04a',isik=2.4),(0,0,-.27),n=18);top(0,0,-.38,.09,mat('#fff0a8',isik=4),(1,1,1.1))
    [kil([(.125*cos(a),.125*sin(a),-.26),(.15*cos(a),.15*sin(a),-.38),(.125*cos(a),.125*sin(a),-.5)],[.013]*3,al) for a in [i*pi/2+.4 for i in range(4)]];dondur([(0,-.06),(.06,-.05),(.14,0),(.14,.03),(0,.03)],al,(0,0,-.52),n=18)
def imaB(s,p):   # genç imam: ucu sarkan sarık, kandil ve tespih
    m=kum(YES);ic=kum(KRE);al=ALT();v=p=='v';cubbe(ic,m,s,al)
    for q in(-1,1): kumas(lambda u,w:(q*(.2+.1*u+.02*w),-.37-.05*w+.1*u,1.22-.5*w),3,8,kum('#1f5a46'),.035)
    dondur([(.43,.64),(.465,.66),(.465,.76),(.43,.78)],kum('#c8862a'),s=(1,.84,1),n=32);top(0,-.41,.71,.065,al,(1.1,.5,1))
    if not v:
        kol2(TEN(),m,1,(.7,-.12,1.0),(.66,-.52,1.16),(0,-.2,1),k=1)
        with grup(.68,-.64,1.2,r=(0,0,-.5)): tespih(.15,.25,20)
        kol2(TEN(),m,-1,(-.7,-.14,1.04),(-.62,-.5,1.2),(0,0,1),k=1);L=(-.63,-.6,1.14)
    else:
        kol2(TEN(),m,1,(.66,-.3,1.18),(.56,-.74,1.3),(.1,-.8,.5),k=1)
        with grup(.56,-.84,1.3,r=(0,0,-.3)): tespih(.17,.27,20,(-.1,-1.15,0))
        kol2(TEN(),m,-1,(-.74,-.1,1.14),(-.7,-.44,1.44),(0,0,1),k=1);L=(-.71,-.54,1.38)
    with grup(*L): kandil()
    with grup(0,-.02,.03,r=(-.1,0,.02)):
        sk=mat('#2a1c14',0,.75);yuz('#2a1c14','#2a1c14',ince=.6)
        for i in range(9): t=(i-4)/4;kil([(.355*t,-.25+.16*t*t,1.47),(.33*t,-.345+.12*t*t,1.33),(.2*t,-.37+.05*t*t,1.2+.08*abs(t))],[.055,.07,.008],sk)
        sarik('#f7f2e4',1.79,3);top(0,.03,1.98,.33,mat('#f7f2e4',0,.85),(1,1,.62));dondur([(.26,0),(.23,.12),(.1,.2),(0,.21)],m,(0,.03,2.08),n=28);halka(0,.03,2.1,.25,.018,al,n=28)
        kumas(lambda u,v:(-.36-.12*v+.17*(u-.5),.1+.12*v+.04*sin(v*6),1.84-.78*v),3,10,mat('#f7f2e4',0,.85),.035)
L11=dict(suiA=suiA,suiB=suiB,suiC=suiC,suiD=suiD,suiE=suiE,imaA=imaA,imaB=imaB)
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];im=no[:3]=='ima';eg=.12 if not im else 0
    with grup(r=(0,0,YAW)):
        bacaklar(kum('#d8d0b8' if im else '#24242c'),mat('#4a2c1a' if im else '#3a2a30',0,.6,kenar=.4),s,poz,im)
        with grup(0,-.07 if poz=='v' else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else 0),r=(.1+eg if poz=='v' else .03+eg*.5,0,-.16 if poz=='v' else 0)): L11[no](s,poz)
if __name__=='__main__':
    Q.BOL={GEC:1,KGE:2,YES:1,KRE:2}
    for no in NO.split(','):
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':
            for ev,poz in [(e,k) for e in(0,1) for k in(sys.argv[4] if len(sys.argv)>4 else 'd1234vb') if not(e and k=='b')]:
                kur(no,'d' if poz=='b' else poz,ev);sahne(440 if poz=='b' else 144);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else str(ev)+poz))
                for e in('','_m'):
                    if e: Q.maske()
                    bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
            continue
        for poz,ev,px in(('d',0,560),('v',0,340),('d',1,340)): kur(no,poz,ev);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+('e' if ev else '')+'.png');bpy.ops.render.render(write_still=True)
