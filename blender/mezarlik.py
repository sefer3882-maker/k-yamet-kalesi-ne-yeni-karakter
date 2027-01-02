# Lanetli Mezarlık: python mezarlik.py <klasör> <adlar|dus|sus|zem> [örnek sayısı | oyun]
# düşmanlar: misk mhort mkaz mcag mlah yarasa   süsler: mezC tabA mumA kayM agaM   zemin: zemM
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, esya as ES_, dusman0 as D0_
from esya import *
from dusman0 import kol2,iskkol,iskbacak,iskgov,kafatasi,kukul,ten,bacaklar,gvd,yirtik,gz,agiz,kafa,eller,kollar,IC,DIS,dikis
KEM=D0_.KEM;PAS=D0_.PAS;TAHT=D0_.TAHT;DEM=KL.DEM;isk_=lambda c,g=4:mat(c,isik=g)
def kafatas(x,y,z,o,g=None,r=(0,0,0)):   # küçük süs kafatası
    with grup(x,y,z,r=r,o=o):
        b=KEM();top(0,0,.03,.15,b,(1,1.05,.95));kutu(0,-.1,-.08,.14,.1,.08,b,.02);[top(q*.055,-.135,.02,.04,mat('#1a100a',0,.9),(1,.6,1)) for q in(-1,1)];g and [top(q*.055,-.16,.02,.018,isk_(g,7)) for q in(-1,1)]
# ---- düşmanlar ----
def pasli():   # paslı kısa kılıç, ucu +z
    levha([(-.06,.12),(.06,.12),(.07,.45),(.05,.52),(.075,.6),(.06,.8),(0,1.0),(-.07,.82),(-.065,.5)],.03,PAS('#a8988c'));kutu(0,0,.11,.3,.07,.06,PAS('#8a6a3a'),.02);uzuv((0,0,.08),(0,0,-.16),.035,.035,KDER());top(0,0,-.2,.055,PAS('#8a6a3a'))
def misk(s,p):   # topraktan kalkan iskelet
    iskbacak(s,p);k=kum('#6a5590')
    with grup(0,0,.03*abs(s),r=(.08,0,.1*s)):
        iskgov();yirtik(k,.74,.36,.27,.13,n=8,s=s);halka(0,0,.72,.28,.04,DERI(),s=(1,.8,1));yirtik(k,1.25,.26,.3,.17,n=8,den=.2,yr=.85);halka(0,0,1.24,.27,.055,k,s=(1,.85,1))
        v=p=='v';iskkol(1,(.62,-.25,1.0),(.56,-.66,1.3 if v else .96),(.25,-.25,1) if v else (.2,-.9,.55),pasli);y=-.05*s*2;iskkol(-1,(-.6,-.3+y,1.0),(-.42,-.72+y,1.16),(0,-.6,.8))
        with grup(0,-.03,0,r=(-.12,.08,-.05)):
            kafatasi(g='#7a14ff');kil([(.12,-.33,1.95),(.18,-.37,1.84),(.13,-.41,1.76),(.2,-.4,1.68)],[.006,.016,.016,.006],IC());[top(x,y,z,r,mat('#5a4636',0,.9,kir=.5),(1.3,1,.5)) for x,y,z,r in((.3,.05,1.9,.08),)]
def mhort(s,p):   # yırtık kefenli hayalet, ayakları yok
    f={'d':0,'1':0,'2':1.57,'3':3.14,'4':4.71,'v':.8}[p];m=mat('#d3e4fb',0,.55,kenar=.5,kir=.1,derin=.5);k2=mat('#a9c0ea',0,.6,kenar=.4,kir=.1,derin=.45);b=.05*sin(f);v=p=='v'
    with grup(0,-.05,.12+b,r=(.1,0,0)):
        def go(ek,uz,n,fz):
            def fn(u,w): a=2*pi*u;dz=uz*(1+.2*(abs((u*n)%1-.5)*4-1)*w);r=.25+ek+.26*w-.1*w*w+.03*w*sin(6*a+fz);return (r*sin(a)+.16*w*w*sin(f+fz+1),-r*.85*cos(a)+.14*w*w,1.25-dz*w)
            return fn
        kumas(go(0,1.0,7,0),70,9,k2,.03,0);kumas(go(.05,.72,9,1),72,8,m,.035,0);kumas(go(.1,.34,11,2),77,5,m,.035,0)
        for q in(-1,1):
            y=-.06*sin(f)*q;d=(q*.62,-.3+y,1.1+(.2 if v else 0));e=(q*.56,-.74+y,1.12+(.3 if v else .04));uzuv((q*.34,0,1.1),d,.13,.13,m);uzuv(d,e,.12,.15,m,.12)
            with grup(*e): kumas(lambda u,w:(.15*sin(2*pi*u),-.02-.1*cos(2*pi*u),.02-(.2+.12*(abs((u*5)%1-.5)*4-1))*w),30,3,m,.03,0)
            with grup(*e,mx=yon(V((0,-.5,.5 if v else -.15)),V((0,0,-1)))): eller(k2,k=.85)
        halka(0,0,.86,.44,.045,DEM(),(.14,.1,0),(1,.86,1));[halka(.1+.1*i,-.38+.03*i,.82-.05*i,.055,.02,DEM(),(pi/2*(i%2),.5,0),n=14) for i in range(3)];kutu(.38,-.36,.6,.13,.07,.15,DEM(),.03)
        with grup(0,-.04,0,r=(-.14,0,.06*sin(f))):
            dondur([(0,-.3),(.3,-.26),(.4,-.08),(.44,.1),(.41,.28),(.28,.42),(.12,.52),(0,.56)],m,(0,0,1.5),(1,.95,1),n=30);kil([(0,.0,1.8),(.02,.16,2.12),(.1,.36,2.14),(.14,.5,1.98)],[.24,.15,.08,.008],m)
            for q in(-1,1): top(q*.16,-.33,1.56,.13,IC(),(.85,.5,1.25),(0,q*.2,0));top(q*.155,-.385,1.55,.052,isk_('#58e0ff',7),(1,.5,1.1))
            top(0,-.34,1.28,.13,IC(),(1,.5,1.6 if v else 1.2));[dondur([(.022,0),(0,.07)],DIS(),(x,-.4,1.35),rot=(pi,0,0),n=8) for x in(-.05,.05)]
def kurek():   # ucu +z
    uzuv((0,0,-.75),(0,0,.5),.032,.032,TAHT('#8a5f38'));uzuv((-.13,0,-.78),(.13,0,-.78),.035,.035,TAHT('#6a4526'));levha([(-.15,.45),(.15,.45),(.18,.55),(.17,.8),(.09,.97),(0,1.03),(-.09,.97),(-.17,.8),(-.18,.55)],.035,PAS('#9aa0a8'));uzuv((0,-.01,.4),(0,-.02,.68),.045,.03,PAS('#7a7f88'));top(.03,-.03,.9,.1,mat('#4a3626',0,.95,kir=.5),(1.1,.3,.7))
def mkaz(s,p):   # mezar kazıcı: geniş şapka, palto, kürek, fener
    t=ten('#9fae86');g=kum('#6b5136');kc=kum('#4b3826');bacaklar(t,kum('#3a3340'),mat('#33231a',0,.7),s,p)
    with grup(0,0,.03*abs(s)-.02,r=(.16,0,.1*s)):
        gvd(g,1.04,.04);yirtik(kc,.95,.56,.42,.1,n=8,den=.12,s=s);halka(0,0,.72,.42,.04,DERI(),s=(1,.8,1));kutu(0,-.36,.72,.13,.05,.12,PAS(),.02);yirtik(kum('#7a3a4a'),1.28,.2,.27,.14,n=7,yr=.85);halka(0,0,1.25,.27,.07,kum('#7a3a4a'),s=(1,.85,1))
        v=p=='v';kol2(t,g,1,(.62,-.28,1.02),(.46,-.66,1.22 if v else .98),(-.1,-.3,1) if v else (-.55,-.25,1),kurek);kol2(t,g,-1,(-.6,-.3,.95),(-.26,-.7,.98) if v else (-.12,-.62,1.16),(-.5,-.2,1))
        with grup(-.44,-.2,.5): kutu(0,0,0,.14,.14,.18,isk_('#ffb84a',3.5),.02);[kutu(0,0,z,.18,.18,.035,DEM(),.01) for z in(-.11,.11)];[kutu(q*.07,-.07,0,.018,.018,.2,DEM(),.004) for q in(-1,1)];halka(0,0,.17,.05,.014,DEM(),(pi/2,0,0),n=12)
        with grup(0,-.07,-.02,r=(-.2,.08,-.04)):
            kafa(t);gz(-.155,-.37,1.52,.08,'#ffd21a');gz(.155,-.37,1.52,.065,'#ffd21a');agiz(1.27,.16,.08);top(0,-.42,1.42,.055,t,(1,1,.9));kil([(0,-.35,1.16),(.02,-.38,1.0),(.0,-.32,.86)],[.09,.07,.01],mat('#b9b3a4',0,.85));[kil([(q*.16,-.33,1.2),(q*.17,-.36,1.06),(q*.12,-.33,.96)],[.06,.045,.006],mat('#a39d8f',0,.85)) for q in(-1,1)]
            h=kum('#3a2c22');dondur([(.72,-.03),(.74,.0),(.46,.05),(.42,.06),(.4,.34),(.34,.42),(0,.4)],h,(0,.03,1.7),(1,.95,1),(.08,.05,0),kal=.03,n=36,dil=lambda a,z:1+.045*sin(3*a+1));halka(0,.03,1.79,.43,.035,kum('#7a3a4a'),(.08,.05,0));kil([(.3,.0,1.86),(.42,.05,2.02),(.5,.14,2.2)],[.015,.04,.005],mat('#22202a'))
def asa_cag():   # kafataslı asa, yeşil alev
    kil([(0,0,-.95),(.03,0,-.3),(-.02,0,.3),(0,0,.62)],[.034,.036,.036,.04],TAHT('#4a3244'));[kil([(0,0,.5),(q*.16,0,.6),(q*.2,0,.8),(q*.1,0,.98)],[.04,.04,.03,.006],TAHT('#4a3244')) for q in(-1,1)]
    kafatas(0,-.02,.76,1.05,'#7dff5a');kil([(0,.02,.9),(-.03,.02,1.05),(.03,.02,1.28)],[.1,.08,.004],isk_('#3fd24a',1.6));kil([(0,-.05,.9),(.01,-.05,1.0),(-.01,-.05,1.14)],[.06,.045,.004],isk_('#c8ff8a',2.4))
def mcag(s,p):   # ölü çağıran: mor cübbe, kafatası yüz
    c=kum('#5b3a86');c2=kum('#3c2560');a=ALT();iskbacak(s*.7,p)
    with grup(0,0,.03*abs(s),r=(.07,0,.1*s-.05)):
        pelerin(c2,a,s,1.08,.5);gvd(c);etek(c,a,.72,.56,.38,.2,8,s);halka(0,0,.72,.4,.045,a,s=(1,.8,1));kafatas(0,-.37,.72,.62);kumas(lambda u,w:(-.1+.2*u,-.36-.07*w-.02*sin(w*5),.62-.46*w-(.07*(1-abs(2*u-1)) if w>.9 else 0)),5,8,c2,.025)
        for i in range(7): A=-1+2*i/6;top(.33*sin(A),-.3*cos(A)-.03,1.06-.1*cos(A),.045,KEM(),(1,.8,1.2))
        v=p=='v';kol2(KEM(),c,1,(.62,-.25,1.04),(.6,-.62,1.24 if v else 1.05),(.05,-.1,1),asa_cag);d=(-.62,-.28,1.04);e=(-.5,-.68,1.28 if v else 1.1);iskkol(-1,d,e,(0,-.4,.8));uzuv((-.44,0,1.08),d,.14,.15,c);uzuv(d,V(d).lerp(V(e),.6),.14,.17,c)
        E=(e[0],e[1]-.02,e[2]+.16);kil([E,(E[0]-.04,E[1],E[2]+.16),(E[0]+.04,E[1],E[2]+.42)],[.12,.1,.004],isk_('#3fd24a',1.6));kil([(E[0],E[1]-.08,E[2]),(E[0],E[1]-.08,E[2]+.1),(E[0]-.01,E[1]-.08,E[2]+.26)],[.07,.055,.004],isk_('#c8ff8a',2.4))
        with grup(0,-.03,0,r=(-.12,0,.04)): kafatasi(g='#7dff5a');kukul('#4a2f74');[kil([(q*.36,.02,1.86),(q*.55,.0,1.96),(q*.56,-.04,2.2)],[.07,.055,.005],KEM()) for q in(-1,1)];levha([(0,.11),(.07,0),(0,-.11),(-.07,0)],.05,a,(0,-.28,1.98),(-.45,0,0),.01);top(0,-.31,1.98,.035,isk_('#7dff5a',4))
def lahit(w=.5,h=1.25):   # tabut kapağı kalkan
    P=lambda k:[(-w*.3*k,h*.5*k),(w*.3*k,h*.5*k),(w*.5*k,h*.22*k),(w*.34*k,-h*.5*k),(-w*.34*k,-h*.5*k),(-w*.5*k,h*.22*k)]
    a=ALT();levha(P(1.12),.07,a,bev=.02);levha(P(.98),.07,mat('#4a2f6b',0,.5,kenar=.4),(0,-.035,0),bev=.015);levha([(x*.62,z*.72) for x,z in P(.98)],.03,a,(0,-.07,0),bev=.01);levha([(x*.54,z*.67) for x,z in P(.98)],.03,mat('#36204f',0,.5,kenar=.4),(0,-.085,0),bev=.01);kafatas(0,-.13,.2,.95,'#7a14ff');[kil([(0,-.11,-.12),(q*.13,-.11,-.02),(q*.19,-.11,.1)],[.022,.022,.004],a) for q in(-1,1)];uzuv((0,-.11,.02),(0,-.11,-.38),.025,.02,a);[percin_(q*w*.42,-.07,z) for q in(-1,1) for z in(.28,.0,-.3)]
def percin_(x,y,z): top(x*(1 if z>-.2 else .78),y,z,.028,ALT())
def asa_lah():
    uzuv((0,0,-.95),(0,0,.62),.03,.03,ALT());halka(0,0,.84,.2,.035,ALT(),(pi/2,0,0));top(0,-.01,.84,.1,isk_('#8a28ff',2.4));[dondur([(.035,0),(0,.13)],ALT(),(.22*cos(q),0,.84+.22*sin(q)),rot=(0,pi/2-q,0),n=8) for q in [i*pi/4 for i in range(8)]]
def mlah(s,p):   # lahit rahibi: sivri külah, altın maske, lahit kalkan
    k=kum('#d9cfe6');a=ALT();m=kum('#4a2f6b');bacaklar(ten('#b9a9c8'),k,mat('#4a3322',0,.6),s*.7,p)
    with grup(0,0,.03*abs(s),r=(.07,0,.1*s-.05)):
        gvd(k,1.05);etek(k,a,.74,.56,.4,.19,9,s);halka(0,0,.72,.42,.05,a,s=(1,.8,1));yirtik(m,1.3,.24,.3,.2,n=14,den=.03,yr=.85);halka(0,0,1.07,.49,.025,a,s=(1,.85,1));kumas(lambda u,w:(.02+.22*u,-.4-.09*w-.02*sin(w*5),.68-.5*w),5,8,m,.025)
        v=p=='v';kol2(ten('#b9a9c8'),k,1,(.64,-.22,1.04),(.66,-.58,1.2 if v else 1.02),(.06,-.05,1),asa_lah);kol2(ten('#b9a9c8'),k,-1,(-.6,-.28,1.0),(-.34,-.62,.9),(0,0,1))
        with grup(-.3 if not v else -.2,-.82 if not v else -.92,.78,r=(.05,0,-.3)): lahit()
        with grup(0,-.03,0,r=(-.12,0,.04)):
            kafa(a);[(top(q*.155,-.35,1.55,.09,IC(),(1.25,.5,.75),(0,q*-.25,0)),top(q*.155,-.395,1.55,.04,isk_('#7a14ff',6),(1.3,.5,.9)),kil([(q*.05,-.41,1.68),(q*.17,-.4,1.72),(q*.3,-.3,1.66)],[.02,.028,.006],a)) for q in(-1,1)];kil([(0,-.4,1.62),(0,-.46,1.46),(0,-.42,1.42)],[.03,.05,.02],a);kutu(0,-.375,1.3,.2,.05,.025,IC(),.008)
            dondur([(.46,-.26),(.5,-.05),(.47,.14),(.42,.2)],m,(0,.05,1.58),kal=.05,a0=.85,a1=2*pi-.85,n=30);halka(0,.03,1.76,.43,.05,a);KL_=[(-.4,0),(.4,0),(.47,.3),(.3,.56),(0,.86),(-.3,.56),(-.47,.3)];[(levha([(x*1.06,z*1.05) for x,z in KL_],.1,a,(0,y,1.78),(e,0,0),.03),levha([(x*.9,.03+z*.9) for x,z in KL_],.12,k,(0,y-.02*q,1.78),(e,0,0),.03)) for y,e,q in((.2,.12,-1),(-.18,-.12,1))];levha([(.15*(1 if i%2 else .5)*sin(i*pi/6),.15*(1 if i%2 else .5)*cos(i*pi/6)) for i in range(12)],.04,a,(0,-.3,2.13),(-.12,0,0),.006);top(0,-.33,2.13,.055,isk_('#9030ff',2.5));top(0,-.42,1.77,.05,isk_('#9030ff',2.5))
def baston():
    uzuv((0,0,-.9),(0,0,.42),.028,.03,TAHT('#4a2f22'));kil([(0,0,.4),(0,-.02,.58),(-.02,-.14,.66),(-.02,-.24,.58)],[.04,.045,.04,.01],ALT())
def mveb(s,p):   # veba doktoru: gaga maske, geniş şapka, yeşil şişe
    k=mat('#2b2a33',0,.55,kenar=.55,kir=.2);k2=mat('#3a3844',0,.55,kenar=.55);kem=mat('#e6dfc8',0,.55,kenar=.35,kir=.25);bacaklar(k,kum('#25242c'),mat('#1c1714',0,.5),s*.8,p)
    with grup(0,0,.03*abs(s),r=(.09,0,.1*s)):
        gvd(k2);etek(k,None,.74,.5,.4,.16,7,s);halka(0,0,.72,.41,.045,DERI(),s=(1,.8,1));kutu(0,-.36,.72,.14,.05,.12,ALT(),.02);yirtik(k,1.32,.3,.27,.25,n=13,den=.04,yr=.85);[uzuv((x,-.4,.62),(x,-.4,.76),.035,.03,mat(c,isik=1.4)) for x,c in((-.2,'#58d83a'),(.22,'#d8402a'))]
        v=p=='v';kol2(k,k2,1,(.62,-.25,1.02),(.56,-.66,1.18 if v else 1.0),(.05,-.05,1),baston);d=(-.6,-.3,1.02);e=(-.44,-.7,1.3 if v else 1.08);kol2(k,k2,-1,d,e,(0,0,1));dondur([(0,0),(.1,.01),(.15,.1),(.12,.2),(.045,.26),(.045,.34),(0,.34)],mat('#62e03a',0,.1,isik=1.1),(e[0],e[1]-.06,e[2]+.06),n=22);uzuv((e[0],e[1]-.06,e[2]+.38),(e[0],e[1]-.06,e[2]+.46),.045,.05,TAHT('#a87a44'))
        with grup(0,-.03,0,r=(-.08,.02,-.03)):
            dondur([(0,-.36),(.24,-.3),(.38,-.1),(.43,.1),(.4,.28),(0,.44)],k,(0,.02,1.5),n=28);dondur([(0,-.3),(.2,-.26),(.32,-.1),(.34,.08),(.3,.2),(0,.3)],kem,(0,-.1,1.52),n=28)
            kil([(0,-.3,1.5),(0,-.56,1.44),(0,-.8,1.3),(0,-.95,1.12)],[.2,.15,.085,.012],kem);[top(q*.06,-.72,1.38,.018,IC()) for q in(-1,1)];kil([(-.1,-.48,1.36),(0,-.8,1.2),(0,-.93,1.11)],[.012,.012,.004],IC())
            for q in(-1,1): halka(q*.17,-.39,1.62,.1,.03,ALT(),(pi/2-.1,0,q*.35),n=22);top(q*.17,-.385,1.62,.088,mat('#ff3a1a',0,.05,isik=1.5),(1,.5,1));top(q*.17-.03,-.43,1.65,.022,mat('#ffffff',isik=3))
            h=mat('#26252e',0,.6,kenar=.6);dondur([(.7,-.02),(.72,.01),(.44,.05),(.4,.08),(.37,.5),(.33,.55),(0,.55)],h,(0,.05,1.82),(1,.95,1),(-.06,.04,0),kal=.03,n=36);halka(0,.05,1.92,.42,.04,DERI(),(-.06,.04,0));kutu(.0,-.36,1.95,.12,.04,.11,ALT(),.015)
def mvam(s,p):   # vampir: dik yakalı, kızıl astarlı pelerin
    t=mat('#e4d8e2',0,.5,kenar=.2,kir=.08,derin=.5);k=kum('#26181f');kz=kum('#a01626');a=ALT();bacaklar(k,kum('#1f161c'),mat('#16100f',0,.35),s,p);v=p=='v'
    with grup(0,0,.03*abs(s),r=(.1,0,.1*s)):
        gvd(k);kumas(lambda u,w:(-.1+.2*u,-.37-.03*sin(w*3),1.16-.4*w),4,6,mat('#efe9ee',0,.6),.03);halka(0,0,.72,.39,.04,kz,s=(1,.8,1));kutu(0,-.34,.72,.12,.05,.1,a,.02);top(0,-.38,1.16,.07,isk_('#ff1a2a',2.4));halka(0,-.36,1.16,.08,.022,a,(pi/2,0,0),n=18)
        def pel(o): return lambda u,w:((u-.5)*2*(.44+.34*w)*o,.27+.1*w+.28*w**1.5+.035*w*sin(u*pi*7)+(.02 if o==1 else -.02)-.34*abs((u-.5)*2)**3*(1-.4*w),1.28-1.14*w*(1-.1*abs(sin(u*pi*4))*(w>.9))+.0)
        kumas(pel(1),30,12,kum('#1d1419'),.03);kumas(pel(.97),30,12,kz,.02)
        for q in(-1,1): levha([(0,0),(.3,.05),(.42,.62),(.16,.4)],.04,kz,(q*.16,.12,1.18),(.1,0,pi if q<0 else 0) if 0 else (.15,0,0) if q>0 else (.15,0,pi),.015)
        for q in(-1,1):
            y=-.05*s*2*q;d=(q*.62,-.28+y,1.1+(.1 if v else 0));e=(q*.48,-.68+y,1.32+(.12 if v else 0));uzuv((q*.44,0,1.08),d,.13,.1,k);uzuv(d,e,.1,.1,k,.1);top(*e,.1,mat('#efe9ee',0,.6))
            with grup(*e,mx=yon(V((0,-.6,.5)),V((0,0,-1)))): eller(t,k=.92)
        with grup(0,-.05,0,r=(-.14,.06,-.03)):
            kafa(t,gen=.96);h=mat('#17131c',0,.25,kenar=.7);dondur([(.435,.12),(.45,.25),(.36,.42),(.16,.52),(0,.54)],h,(0,.045,1.5),kal=.03,n=30);levha([(-.22,.18),(.22,.18),(0,-.06)],.05,h,(0,-.37,1.74),(-.3,0,0),.015)
            for q in(-1,1): gz(q*.155,-.37,1.54,.07,'#ff2a1a',6);kil([(q*.05,-.42,1.62),(q*.16,-.41,1.69),(q*.3,-.31,1.72)],[.02,.03,.008],h);dondur([(.07,0),(.05,.12),(0,.28)],t,(q*.41,.03,1.52),rot=(0,q*.75,0),s=(1,.5,1),n=12);dondur([(.03,0),(0,.13)],mat('#ffffff',0,.3),(q*.08,-.385,1.33),rot=(pi,0,0),n=8)
            top(0,-.37,1.33,1,IC(),(.14,.06,.035));top(0,-.42,1.45,.045,t,(.9,1,1.2));kil([(.1,-.4,1.28),(.11,-.4,1.22)],[.014,.016],mat('#c00f1a',0,.15))
def mkok(s,p):   # kara okçu: siyah başlık, kor gözler
    t=mat('#4c4854',0,.6,kenar=.3);g=kum('#2f2e3a');gm=mat('#59606e',.7,.4);bacaklar(t,kum('#25242c'),mat('#1a1518',0,.5),s,p)
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s-.1)):
        pelerin(kum('#8a1f2a'),None or gm,s,.95,.42);gvd(g);yirtik(g,.74,.34,.38,.11,n=8,s=s);halka(0,0,.7,.39,.04,DERI(),s=(1,.8,1));okluk_(5);kil([(-.33,-.24,1.18),(0,-.38,.92),(.32,-.26,.72)],[.035,.035,.035],DERI());[omuz_(q,gm) for q in(-1,1)]
        v=p=='v';kol2(t,g,1,(.62,-.3,1.02),(.5,-.72,1.08),(0,0,1));kol2(t,g,-1,(-.66,-.05,1.0),(-.2,-.42 if not v else -.16,1.1),(0,0,1))
        with grup(.34,-.7,1.08,r=(0,0,-.18)): D0_.yay('#3a2a30')
        with grup(0,-.03,0,r=(-.12,0,.05)):
            dondur([(0,-.36),(.24,-.3),(.36,-.1),(.4,.1),(.3,.35),(0,.44)],mat('#15121a',0,.9,kenar=0),(0,.03,1.5),n=28);[(top(q*.15,-.35,1.55,.075,isk_('#ff3a14',5),(1.3,.5,.7),(0,q*.35,0))) for q in(-1,1)];dondur([(.37,-.34),(.4,-.2),(.4,-.06)],kum('#8a1f2a'),(0,.0,1.5),kal=.04,a0=-1.3,a1=1.3,n=24);kukul('#2b2a36')
def omuz_(q,m): dondur([(0,.2),(.15,.17),(.23,.05),(.24,-.03)],m,(q*.47,0,1.08),rot=(0,q*.4,0),kal=.03,n=22);halka(q*.5,0,1.08,.235,.018,ALT(),(0,q*.4,0),n=22)
okluk_=lambda n: D0_.okluk(n)
def yarasa_(f,N=6):   # kanat çırpan yarasa
    T=2*pi*f/N;k=sin(T);g=mat('#5b3f74',0,.75,kenar=.5);kn=mat('#8a4a78',0,.7,kenar=.4)
    with grup(0,0,1.0-.1*k):
        top(0,0,0,.26,g,(1,.95,1.05));top(0,-.1,-.05,.17,mat('#b894b0',0,.8),(1,.8,1.1))
        for q in(-1,1):
            dondur([(.11,0),(.09,.13),(0,.32)],g,(q*.15,0,.18),(1,.5,1),(0,q*.25,0),n=14);dondur([(.06,0),(.05,.1),(0,.22)],kn,(q*.155,-.045,.19),(1,.4,1),(0,q*.25,0),n=12);top(q*.1,-.22,.06,.07,mat('#ffd21a',isik=3.5),(1,.5,1));top(q*.1,-.26,.06,.026,SIY());dondur([(.022,0),(0,.09)],DIS(),(q*.05,-.23,-.06),rot=(pi,0,0),n=8);top(q*.08,-.02,-.3,.05,g)
            z=lambda u:(.62*k*u+.18*sin(u*pi)*(1-.5*k));U=lambda u,w:(q*(.14+1.02*u),.05+.06*sin(u*6),.12+z(u)-(.52*(1-.35*u))*w*(1-.32*abs(sin(u*pi*3))*w))
            kumas(U,18,6,kn,.02);kil([U(u,0) for u in(0,.35,.7,1)],[.05,.045,.035,.012],g);[kil([U(u,0),U(u,.5),U(u,.98)],[.022,.018,.008],g) for u in(.333,.667)]
DUS=dict(misk=misk,mhort=mhort,mkaz=mkaz,mcag=mcag,mlah=mlah,mveb=mveb,mvam=mvam,mkok=mkok)
def dkur(no,poz):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.35,'y':1,'v':-.5,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW)): DUS[no](s,poz)
# ---- süsler ----
MT=lambda c='#8d86a4':TAS(c);OTM=('#6a5a86','#54477a')
def mumm(x,y,h,r,tz=0): uzuv((x,y,tz),(x,y,tz+h),r*1.1,r*.95,mat('#efe2c4',0,.5));[kil([(x+r*.9*sin(a),y-r*.9*cos(a),tz+h),(x+r*1.15*sin(a),y-r*1.15*cos(a),tz+h*.75),(x+r*1.1*sin(a),y-r*1.1*cos(a),tz+h*.5)],[.03,.028,.012],mat('#f6ecd4',0,.45)) for a in(-.9,.5)];uzuv((x,y,tz+h),(x,y,tz+h+.06),.01,.008,SIY())
def mezC(rs):   # gotik haç mezar
    kutu(0,.05,.09,1.15,.62,.18,MT('#6f6889'),.04);kutu(0,.05,.25,.9,.46,.16,MT(),.035);kutu(0,.05,.82,.24,.2,1.1,MT(),.03);kutu(0,.05,1.02,.86,.18,.22,MT(),.03);halka(0,.05,1.02,.3,.055,MT('#a49dba'),(pi/2,0,0),n=34);[kutu(x,.05,z,w,.22,h,MT('#a49dba'),.03) for x,z,w,h in((0,1.4,.34,.1),(-.44,1.02,.1,.3),(.44,1.02,.1,.3))]
    top(0,-.07,1.02,.08,isk_('#8a28ff',2.4));kutu(0,-.06,.6,.03,.02,.3,IC(),.004);kafatas(.34,-.3,.36,1.05);kil([(-.5,-.2,.1),(-.3,-.26,.5),(-.12,-.12,.8),(-.2,-.1,1.05)],[.03,.028,.022,.006],mat('#4a3a5a',0,.9));kil([(-.42,-.26,.12),(-.2,-.28,.36),(.1,-.2,.44)],[.026,.022,.005],mat('#4a3a5a',0,.9));mumm(-.36,-.38,.2,.06);top(-.36,-.38,.3,.04,isk_('#ffc24a',6),(1,1,1.8))
    [ot(x,y,rs,OTM) for x,y in((-.68,-.25),(.66,-.3),(.05,-.45))]
def tabA(rs):   # aralık duran tabut, içinden bakan iskelet
    w=TAHT('#7a4a34');P=lambda k:[(-.24*k,.95*k),(.24*k,.95*k),(.42*k,.42*k),(.27*k,-.9*k),(-.27*k,-.9*k),(-.42*k,.42*k)]
    with grup(-.06,.18,.98,r=(-.2,.06,0)):
        levha(P(1.06),.3,TAHT('#5f3826'),bev=.02);levha(P(.9),.3,mat('#1c1020',0,.95,kenar=0),(0,-.03,0),bev=.01)
        with grup(0,-.2,.38,o=.95,r=(.1,0,.1)): kafatas(0,0,.08,1.45,'#7a14ff');[kil([(-.2,.05,-.25-.1*i),(0,-.05,-.27-.1*i),(.2,.05,-.25-.1*i)],[.018,.028,.018],KEM()) for i in range(3)]
        for i in range(4): top(-.33+.03*i,-.2,.12-.06*i,.032,KEM(),(1.6,1,.8))
    with grup(.3,-.16,.9,r=(-.12,.13,.42)):
        levha(P(1.06),.09,w,bev=.02);[kutu(0,-.05,z,.5 if z>0 else .52,.03,.06,DEM(),.01) for z in(.6,-.5)];kutu(0,-.055,.28,.07,.03,.6,ALT(),.012);kutu(0,-.055,.38,.32,.03,.07,ALT(),.012);[percin_(q*.2,-.07,z) for q in(-1,1) for z in(.6,-.5)]
    [top(x,y,.02,r,mat('#3c2f4a',0,.95,kir=.5),(1.6,1,.5)) for x,y,r in((-.5,-.2,.2),(.1,-.45,.16),(.62,-.3,.18))];[ot(x,y,rs,OTM) for x,y in((-.75,-.3),(.8,-.35))];uzuv((-.62,-.48,.05),(-.36,-.52,.05),.03,.03,KEM())
MUML=[(-.3,-.1,.5,.1),(.02,.1,.78,.11),(.3,-.06,.4,.1),(-.05,-.32,.28,.09)]
def mumA(rs):   # kafatası ve mum öbeği (alevler oyunda)
    dondur([(0,0),(.62,0),(.64,.05),(.56,.1),(0,.11)],MT('#6f6889'),n=14,dil=lambda a,z:1+.06*sin(5*a));[mumm(x,y,h,r,.08) for x,y,h,r in MUML];kafatas(.36,-.36,.24,1.2,r=(0,0,.25));top(0,0,.11,.3,mat('#efe2c4',0,.5),(1.3,1,.15));[ot(x,y,rs,OTM) for x,y in((-.6,-.3),(.72,-.2))]
def kayM(rs):   # morumsu kaya, ametist
    tas1(-.12,.1,.5,.68,'#7f789a',rs,(1.0,.8,1.0));tas1(.52,-.12,.26,.4,'#6a6386',rs);tas1(-.62,-.25,.16,.26,'#8f88aa',rs)
    for x,y,z,h,a,b in((.2,-.38,.06,.52,.35,.1),(.06,-.44,.04,.36,-.2,.15),(.34,-.42,.02,.34,.75,.1)):
        dondur([(0,0),(.09,.02),(.1,h*.7),(0,h)],mat('#a050f0',0,.12,isik=0,kenar=.9,kir=.02,derin=.6),(x,y,z),rot=(b,a,0),n=6,sub=0)
    kafatas(-.38,-.5,.12,1.0,r=(.1,-.2,-.3));[ot(x,y,rs,OTM) for x,y in((-.8,-.3),(.72,-.45),(0,-.62))]
def agaM(rs):   # kuru, kara ağaç: kuzgun, mor fener
    m=GOV('#4c4058');kil([(0,0,0),(-.1,0,.5),(.08,0,1.0),(-.03,0,1.5)],[.27,.18,.17,.12],m);kok(rs,.25,7,'#4c4058')
    D=[((-.02,0,1.3),(-.4,-.05,1.6),(-.72,-.05,1.9),(-.95,-.02,2.4)),((-.0,0,1.4),(.25,-.06,1.85),(.5,-.04,2.15),(.45,0,2.75)),((-.02,0,1.45),(-.12,.05,2.0),(-.02,.02,2.45),(-.2,0,2.95)),((.06,0,1.05),(.45,-.08,1.35),(.8,-.08,1.4),(1.05,-.05,1.85)),((-.05,0,.95),(-.4,-.08,1.2),(-.66,-.08,1.15),(-.85,-.02,1.4)),((-.72,-.05,1.9),(-.55,-.04,2.2),(-.6,0,2.5),(-.45,0,2.75)),((.5,-.04,2.15),(.75,-.03,2.25),(.85,0,2.5),(1.02,0,2.6)),((-.4,-.05,1.6),(-.7,-.08,1.62),(-.98,-.05,1.85),(-1.08,0,1.8)),((.8,-.08,1.4),(.98,-.1,1.35),(1.1,-.08,1.2),(1.14,-.05,1.05))]
    for i,P in enumerate(D): w=(.1,.1,.08,.08,.065,.04,.04,.04,.035)[i];kil(P,[w,w*.7,w*.45,.006],m)
    for q in(-1,1): top(.03+q*.085,-.17,.98,.058,mat('#120a18',0,.9),(1.15,.5,1),(0,q*.6,0));top(.03+q*.085,-.2,.98,.02,isk_('#7a14ff',5))
    kil([(-.1,-.15,.68),(-.03,-.18,.77),(.04,-.19,.7),(.1,-.18,.78),(.16,-.15,.7)],[.012,.032,.034,.032,.012],mat('#120a18',0,.9))
    L=(.8,-.1);uzuv((L[0],L[1],1.38),(L[0],L[1],1.16),.008,.008,DEM());kutu(L[0],L[1],1.03,.14,.14,.2,isk_('#8a28ff',3),.02);[kutu(L[0],L[1],z,.18,.18,.035,DEM(),.01) for z in(.92,1.14)];dondur([(.1,0),(0,.08)],DEM(),(L[0],L[1],1.15),n=4,sub=0)
    kz=mat('#241f33',0,.45,kenar=.6)   # kuzgun
    with grup(-.66,-.12,1.98,r=(0,0,-.2)): top(0,0,.1,.13,kz,(1.35,.8,.9),(0,.45,0));top(-.14,-.02,.25,.09,kz);dondur([(.035,0),(0,.13)],mat('#c89a3a',0,.4),(-.21,-.03,.25),rot=(0,-pi/2,0),n=8);kil([(.08,.02,.08),(.24,.03,-.04),(.36,.03,-.12)],[.08,.06,.02],kz);top(-.17,-.1,.28,.022,isk_('#ffd21a',6))
    [kil([(x,-.06,z),(x+.03,-.08,z-.16),(x-.02,-.07,z-.3-.1*rs.random())],[.03,.022,.005],mat('#6f5a92',0,.9)) for x,z in((-.42,1.6),(-.56,1.74),(.3,1.5),(.5,1.36),(-.55,1.16),(.36,1.95))]
    [ot(x,y,rs,OTM) for x,y in((-.55,-.3),(.5,-.32))];kafatas(.3,-.42,.12,.95,r=(0,.2,.3))
SUS=dict(mezC=mezC,tabA=tabA,mumA=mumA,kayM=kayM,agaM=agaM)
# ---- zemin: kenarları birleşen mor mezarlık toprağı ----
CES=None
def zeminM(rs,gec=0):
    H=KR/sin(EG);gec or ag([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],toprak('#2a2142','#372c54','#4a3d6c',1.2));P=lambda:(rs.uniform(-KR/2,KR/2),rs.uniform(-H/2,H/2))
    def sar(x,y,f):
        ken=abs(x)>KR/2-.62 or abs(y)>H/2-.75
        if ken==(gec==0): sar_(x,y,f)
    for i in range(40): x,y=P();k=rs.uniform(.8,1.3);s=rs.random();sar(x,y,lambda X,Y:ot(X,Y,random.Random(s),('#5d4f80','#4c4270','#73639a'),k))
    for i in range(16): x,y=P();r=rs.uniform(.04,.1);s=rs.random();sar(x,y,lambda X,Y:top(X,Y,.01,r,TAS(['#7d7696','#68618a'][s>.5]),(1.25,1,.6),(0,0,s*3)))
    b=mat('#d8ceb0',0,.7,kenar=.3,kir=.3,derin=.3)
    for i in range(3): x,y=P();a=rs.uniform(0,3);sar(x,y,lambda X,Y:(uzuv((X-.13*cos(a),Y-.13*sin(a),.04),(X+.13*cos(a),Y+.13*sin(a),.04),.028,.028,b),[top(X+q*.15*cos(a)+w*.035*sin(a),Y+q*.15*sin(a)-w*.035*cos(a),.045,.042,b) for q in(-1,1) for w in(-1,1)]))
    if gec:
        x,y=P();kafatas(x*.7,y*.7,.08,.8,r=(-.35,0,rs.uniform(-.6,.6)))
        for i in range(3):   # toprağa gömülü mezar kapağı, kırık taş
            x,y=P();x*=.72;y*=.72;a=rs.uniform(-.5,.5)
            if i==0:
                with grup(x,y,0,r=(0,0,a)): top(0,0,-.05,.5,toprak('#241c38','#30264a','#3e3260',2),(.85,1.3,.28));kutu(0,-.02,.1,.42,.8,.05,TAS('#6a6386'),.03,(.05,.06,0));kutu(0,.12,.135,.05,.34,.02,TAS('#4a4466'),.004,(.05,.06,0));kutu(0,.18,.14,.2,.05,.02,TAS('#4a4466'),.004,(.05,.06,0))
            else: kutu(x,y,.05,.26,.2,.1,TAS('#7d7696'),.03,(.2,.1,a*3));kutu(x+.24,y-.1,.03,.14,.12,.07,TAS('#68618a'),.02,(0,.2,a))
        for i in range(2):   # parlayan mor mantarlar
            x,y=P();x*=.75;y*=.75;[(uzuv((x+a,y+e,0),(x+a,y+e,.1*o),.018,.016,mat('#d8c8e8',0,.6)),top(x+a,y+e,.11*o,.055*o,mat('#8f5fc4',0,.5),(1,1,.6))) for a,e,o in((0,0,1.2),(.13,.05,.9),(-.1,.1,.8))]
        for i in range(2):   # çatlak
            x,y=P();x*=.7;y*=.7;a=rs.uniform(0,3);L=[V((x+.17*j*cos(a)+rs.uniform(-.1,.1),y+.17*j*sin(a)+rs.uniform(-.1,.1),0)) for j in range(-3,4)];ck=mat('#150e24',0,1,kenar=0);[uzuv(p,q,.016*(1-abs(j-2.5)/3.4),.016*(1-abs(j-1.5)/3.4),ck) for j,(p,q) in enumerate(zip(L,L[1:]))];[uzuv(L[j],L[j]+V((.2*cos(a+d),.2*sin(a+d),0)),.011,.002,ck) for j,d in((2,1.0),(4,-.9))]
def yolM(rs,dik=0):   # eğri taş döşeli yol
    e_=sin(EG);KK=lambda x,y:(y*e_,x/e_) if dik else (x,y);w=lambda x,f:.06*sin(x/KR*2*pi*3+f)+.04*sin(x/KR*2*pi*7+2*f);n=90;g=1.05
    v=[(-4.5+9*i/n,y,z) for y,z in((-g,-.02),(-g+.16,.03),(0,.05),(g-.16,.03),(g,-.02)) for i in range(n+1)];v=[(x,y+(w(x,1) if y<0 else w(x,4) if y>0 else 0),z) for x,y,z in v];v=[(*KK(x,y),z) for x,y,z in v];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(4) for i in range(n)];ag(v,f,toprak('#231b36','#2f2547','#3c3058',2))
    def sx(x,f): [f(x+i*KR) for i in(-1,0,1) if abs(x+i*KR)<KR/2+.5]
    for j in range(5):
        for i in range(13):
            x=-KR/2+KR*(i+.5*(j%2))/13;y=-.78+.39*j+rs.uniform(-.03,.03);s=rs.random();a=rs.uniform(-.12,.12);rs.random()<.86 and sx(x,lambda X:kutu(*KK(X,y),.04,*((.33*e_,.43/e_) if dik else (.43,.33)),.09,TAS(['#665f80','#756d90','#575071'][int(s*3)]),.045,(0,0,a)))
    for i in range(24): x=rs.uniform(-3.2,3.2);q=rs.choice([-1,1]);y=q*1.05+w(x,1 if q<0 else 4);s=rs.random();sx(x,lambda X:ot(*KK(X,y),random.Random(s),('#5d4f80','#4c4270'),.9))
if __name__=='__main__':
    L=[n for q in NO.split(',') for n in({'dus':[*DUS,'yarasa'],'sus':[*SUS],'zem':['zemM']}.get(q,[q]))];oy=ORN=='oyun';s_=lambda a:bpy.context.scene.cycles.__setattr__('samples',int(ORN) if ORN.isdigit() else a);TH=int(os.environ.get('TH','0'))
    _c=ciz
    def ciz(f): TH and (setattr(bpy.context.scene.render,'threads_mode','FIXED'),setattr(bpy.context.scene.render,'threads',TH));_c(f)
    for no in L:
        if no in DUS:
            for poz in((sys.argv[4] if len(sys.argv)>4 else 'd1234vb') if oy else 'dv'): dkur(no,'d' if poz=='b' else poz);sahne((440 if poz=='b' else 144) if oy else 300);s_(48);ciz(no+('_b' if poz=='b' else '_0'+poz))
        elif no=='yarasa':
            for f in range(6 if oy else 2):
                bas()
                with grup(r=(0,0,.3)): yarasa_(f if oy else f*3)
                sahne(96 if oy else 300);s=bpy.context.scene;s.camera.data.ortho_scale=2.9;a=.3;s.camera.location=V((0,0,1.0))+V((0,-cos(a),sin(a)))*20;s.camera.rotation_euler=(pi/2-a,0,0);s_(40);ciz('yarasa_%d'%f)
        elif no in SUS: bas();SUS[no](random.Random(4));sahne((160 if no in('kayM','mumA') else 232) if oy else 300);s_(96);ciz(no)
        else:
            for k in(sys.argv[4] if len(sys.argv)>4 else 'abcyd' if oy else 'ay'):
                bas()
                if k in 'yd': yolM(random.Random(5),k=='d');kus(*((160,480) if k=='d' else (480,160)))
                else: zeminM(random.Random(11));zeminM(random.Random(70+ord(k)),1);kus(480)
                s_(64);ciz('zemM_'+k)
