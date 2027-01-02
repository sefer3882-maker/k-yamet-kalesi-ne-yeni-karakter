# Yoldaşlar ve yardımcılar: python yoldas.py <klasör> <koy,mez,odu,ask,ker,dem,bal,soy,mad,sif,nis,isk,kur> [örnek sayısı | oyun] [pozlar]
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, simya_yeni as SY
from sovalye2 import *
from dusman0 import kol2,kukul,TAHT,PAS,KEM,iskkol,iskgov,iskbacak,kafatasi,yay,okluk,zincir,fitil
from dalga import kurk,mizrak
from okcu_buyucu import bacaklar,entari
from suik_imam import sac,kandil
from zombi import yirtik,DIS
from altili import sivri_,kuru
EV=0;BY=.13
DEM=lambda:mat('#aab4c0',.75,.32);KDEM=lambda:mat('#565d68',.7,.4);PIR=lambda:mat('#c9a04a',.7,.32)
# ---- aletler: sap z, uç yukarı ----
def a_yaba():
    th=TAHT('#9a6a3a');uzuv((0,0,-.95),(0,0,.66),.034,.034,th);d=DEM();kutu(0,0,.68,.36,.06,.06,d,.02)
    for x in(-.16,0,.16): kil([(x,0,.68),(x*1.05,-.03,.86),(x*1.0,0,1.16)],[.03,.03,.006],d)
def a_kurek():
    uzuv((0,0,-.95),(0,0,.64),.036,.036,TAHT('#7a5230'));d=DEM();levha([(-.15,.62),(.15,.62),(.18,.86),(.12,1.06),(0,1.18),(-.12,1.06),(-.18,.86)],.04,d,bev=.015);levha([(-.03,.62),(.03,.62),(.02,1.02),(-.02,1.02)],.07,KDEM(),bev=.01);halka(0,0,.6,.045,.02,KDEM(),n=14)
def a_balta():
    uzuv((0,0,-.55),(0,0,.62),.042,.045,TAHT('#8a5a30'));levha([(.03,.32),(.2,.26),(.36,.1),(.42,.34),(.4,.6),(.3,.74),(.18,.56),(.03,.54)],.08,DEM(),bev=.025);levha([(.36,.12),(.43,.34),(.41,.6),(.31,.74),(.38,.56),(.395,.34)],.05,mat('#eef4fa',.5,.15),bev=.006);kutu(-.03,0,.43,.16,.13,.22,KDEM(),.03)
def a_cekic():
    uzuv((0,0,-.45),(0,0,.5),.042,.042,TAHT('#7a4a26'));kutu(0,0,.55,.5,.24,.24,KDEM(),.045);[kutu(q*.25,0,.55,.05,.27,.27,DEM(),.02) for q in(-1,1)];halka(0,0,.4,.055,.022,PIR(),n=14)
def a_hancer(): Q.kilic(.62,.085,.13,tas='#2f9a9a')
def a_asa():
    kil([(0,0,-.95),(.03,0,-.3),(-.02,0,.3),(.06,0,.66),(.0,0,.92),(-.14,0,.86),(-.12,0,.72)],[.036,.042,.04,.045,.04,.03,.01],TAHT('#8a6238'));top(-.03,-.03,.76,.1,mat('#7dffa0',isik=1.8));top(-.03,-.09,.76,.05,mat('#eafff0',isik=3))
    for a in(.4,2.2,4.4): levha([(0,0),(.07,.07),(.05,.18),(0,.25),(-.05,.16),(-.05,.06)],.02,mat('#5fae4a',0,.6),(.05*cos(a),.05*sin(a),.56),(.5*sin(a),.6*cos(a),a),.004)
def a_ag(ac=0):   # balık ağı: elden sarkar, atarken açılır
    m=mat('#efe6cf',0,.8);g=.34 if not ac else .62;L=.8 if not ac else .72;fn=lambda u,w:((u-.5)*2*g*(.25+.75*w),-.08*cos((u-.5)*3)*(1+w),-.06-L*w+.07*sin(u*9)*w)
    for i in range(8): kil([fn(i/7,w/4) for w in range(5)],[.014]*5,m)
    for j in range(1,6): kil([fn(i/10,j/5) for i in range(11)],[.013]*11,m)
    for i in range(6): top(*fn(i/5,1.02),.045,KDEM())
def a_dinamit():
    r=mat('#c8321f',0,.55)
    for x,y in((-.06,0),(.06,0),(0,-.1)): uzuv((x,y,-.16),(x,y,.3),.062,.062,r);uzuv((x,y,.3),(x,y,.315),.045,.045,mat('#f0e0c0'))
    halka(0,-.03,.08,.125,.022,KDER(),n=18);fitil([(0,-.03,.32),(.03,-.03,.44),(.12,-.04,.5),(.16,-.04,.44)],.016)
# ---- giysiler ve yüz ----
def sapka(c,r=.64,h=.28,bant='#6a3a20',y=.02,egik=0,ince=0):   # geniş kenarlı şapka
    m=c if not isinstance(c,str) else mat(c,0,.8,kenar=.4)
    with grup(0,y,1.76,r=(.06,egik,0)):
        dondur([(.36,.03),(r*.8,-.0),(r,.02),(r*.99,.05),(r*.75,.05),(.38,.1)],m,n=40);dondur([(.41,.02),(.405,h*.5),(.34,h),(.14,h+.06),(0,h+.07)],m,n=32);dondur([(.418,.04),(.42,.08),(.41,.14)],mat(bant,0,.7),n=32,kal=.025)
        if ince: [halka(0,0,.045,r*(.62+.1*i),.012,mat('#b8862f',0,.8),n=40) for i in range(4)];[halka(0,0,.14+.05*i,.408-.02*i*i,.012,mat('#b8862f',0,.8),n=32) for i in range(1,4)]
def sakal_(c,uz=.0,gen=1):
    m=mat(c,0,.7,kenar=.25);dondur([(0,-.36-uz),(.1,-.3-uz*.9),(.24*gen,-.12-uz*.3),(.3*gen,.02),(.27*gen,.1),(.1,.1)],m,(0,-.16,1.38),(1,.82,1),n=26,dil=lambda a,z:1+.045*cos(a*9))
    [kil([(x*gen,-.33+.9*x*x,1.4),(x*gen*.8,-.43+.6*x*x-.0,1.22-uz*.4),(x*gen*.3,-.36,1.04-uz+abs(x)*.5)],[.05,.05,.008],m) for x in(-.24,-.12,0,.12,.24)]
def onluk(m,ken=None,z0=1.16,z1=.3,w0=.3,w1=.46): kumas(lambda u,w:((u-.5)*(w0*2*(1-w)+w1*2*w),-.405-.09*w**1.2+.42*((u-.5)*(1+.5*w))**2,z0-(z0-z1)*w),8,14,m,.04);ken and kumas(lambda u,w:((u-.5)*(w0*2),-.42+.42*(u-.5)**2,z0+.01-.05*w),8,1,ken,.045)
def govdeli(c,s,ken=None,uz=.36,kem=KDER): t=kum(c);govde(t);etek(t,ken,.72,uz,.42,.14,8,s);kemer(kem(),lambda:kutu(0,-.385,.68,.16,.05,.15,PIR(),.03));return t
def kollar(t,eld,v,yo=None,sol=None):   # sağ elde alet; dönüş: (yer, açı)
    if not v: kol2(eld,t,1,(.7,-.12,.98),(.66,-.5,1.02),(0,0,1),k=1);kol2(eld,t,-1,*(sol or ((-.7,-.1,.98),(-.58,-.46,.86))),(0,0,1),k=1);return (.68,-.56,1.08),(.06,.08,0)
    kol2(eld,t,1,(.72,-.32,1.2),(.6,-.72,1.3),(0,-.5,1),k=1);kol2(eld,t,-1,(-.72,-.2,1.06),(-.6,-.54,1.16),(0,0,1),k=1);return (.6,-.78,1.34),(.62,.62,0)
def al(F,f):   # EV: kurtarılmamış esir, eli boş
    if EV: return
    with grup(*F[0],r=F[1]): f()
def bas_(f):
    with grup(0,-.02,.02,r=(-.1,0,.02)): f()
# ---- kişiler ----
def koy(s,p):   # hasır şapkalı köylü
    t=govdeli('#c9a468',s);y=kum('#7a5230');[kumas(lambda u,w:(q*(.1+.24*u),-.4+.3*(.1+.24*u)**2*3-.0*w,1.24-.56*w),4,8,y,.04) for q in(-1,1)];kil([(-.2,-.3,1.28),(0,-.43,1.17),(.2,-.3,1.28)],[.06,.075,.06],mat('#b8352a',0,.8));al(kollar(t,TEN(),p=='v'),a_yaba)
    def b(): yuz('#6a3f1e','#6a3f1e',ince=.8);[kil([(q*.37,-.08,1.66),(q*.42,-.06,1.5),(q*.38,-.1,1.38)],[.07,.07,.01],mat('#6a3f1e',0,.6)) for q in(-1,1)];sapka('#e6bf66',.68,.26,'#b8352a',ince=1);kil([(.05,-.42,1.4),(.2,-.58,1.42),(.34,-.68,1.5)],[.014,.012,.01],mat('#e6d06a',0,.7))
    bas_(b)
def mez(s,p):   # kara şapkalı mezarcı, belinde fener
    t=govdeli('#4a4754',s,uz=.44);k=kum('#33303c');kumas(lambda u,w:((u-.5)*2*(.46+.24*w)+.05*s*w,.28+.3*w**1.4+.04*w*sin(u*17),1.26-.94*w),30,10,k,.05);dondur([(.28,1.18),(.44,1.16),(.46,1.24),(.34,1.36)],k,s=(1,.86,1),kal=.04,n=30);al(kollar(t,mat('#6a4a30',0,.7),p=='v'),a_kurek)
    with grup(-.5,-.36,.72,o=.72): kandil()
    def b(): yuz('#8a8478','#8a8478',ince=.8);sakal_('#8a8478',.1);[kil([(q*.37,-.06,1.7),(q*.44,-.04,1.5),(q*.42,-.06,1.3)],[.07,.08,.01],mat('#8a8478',0,.7)) for q in(-1,1)];sapka('#3a3743',.62,.36,'#7a6a48',egik=.06)
    bas_(b)
def odu(s,p):   # kızıl sakallı oduncu
    t=govdeli('#b83a2c',s);c=mat('#5a1712',0,.9);[kumas(lambda u,w:(x*(1-.1*w)+.05*(u-.5),-.385+.55*x*x-.02*sin(w*3),1.24-.52*w),1,10,c,.02) for x in(-.3,-.15,0,.15,.3)];[halka(0,0,z,r,.02,c,s=(1,.79,1),n=36) for z,r in((1.12,.475),(.98,.475),(.84,.445))]
    for q in(-1,1): kil([(q*.24,.24,1.2),(q*.26,-.26,1.24),(q*.24,-.4,1.0),(q*.2,-.37,.7)],[.045]*4,KDER())
    with grup(0,.42,1.0,r=(0,pi/2,0)): [(uzuv((x,y,-.42),(x,y,.42),.11,.11,TAHT('#7a5230')),[dondur([(0,0),(.1,0),(.1,.02),(0,.02)],mat('#e0b67a',0,.7),(x,y,z),n=16,sub=0) for z in(-.47,.46)]) for x,y in((-.1,0),(.12,.02),(0,.17))]
    al(kollar(t,TEN(),p=='v'),a_balta)
    def b(): yuz('#a8481e','#a8481e');sakal_('#a8481e',.16,1.1);m=kum('#3f5a3a');dondur([(.42,-.04),(.44,.06),(.42,.2),(.3,.36),(.1,.44),(0,.45)],m,(0,.04,1.72),n=34,kal=.04);dondur([(.43,-.06),(.475,-.02),(.47,.07),(.43,.1)],kum('#5a7a50'),(0,.04,1.74),n=36,kal=.04);top(0,.04,2.2,.09,mat('#e8e0cc',0,.95))
    bas_(b)
def ask(s,p):   # demir şapkalı asker
    govde(mat('#98a3b0',.75,.4,doku='zincir'));t=kum('#3f639c');etek(t,ALT(),.74,.44,.42,.15,8,s);onluk(t,None,1.22,.66,.27,.34);[kumas(lambda u,w:((u-.5)*.54,.36+.02*w,1.22-.56*w),6,8,t,.04)];kemer(KDER(),lambda:kutu(0,-.44,.68,.16,.05,.15,PIR(),.03));levha([(.15*(1 if i%2 else .48)*sin(i*pi/8),.15*(1 if i%2 else .48)*cos(i*pi/8)) for i in range(16)],.03,ALT(),(0,-.46,.99),(0,0,0),.006)
    z=mat('#98a3b0',.75,.4,doku='zincir');v=p=='v';F=kollar(z,mat('#6a4224',0,.6),v,sol=((-.68,-.16,1.0),(-.5,-.5,1.0)));al((F[0],(F[1][0]*1.25,F[1][1],0)),lambda:mizrak(.95,.9,'#3f639c'))
    with grup(-.55,-.62 if not v else -.66,1.0 if not v else 1.16,r=(-.05,0,-.35),o=.62): Q.kalkan_yuvarlak(.5,t,lambda:None)
    def b(): yuz('#4a2c18','#4a2c18',ince=.8);d=DEM();dondur([(.4,-.3),(.43,-.1),(.42,.12)],z,(0,.06,1.6),n=34,kal=.03,a0=.95,a1=2*pi-.95);dondur([(.34,.0),(.56,-.05),(.6,-.03),(.58,.02),(.44,.07),(.42,.2),(.3,.36),(.1,.45),(0,.46)],d,(0,.02,1.76),n=40);halka(0,.02,1.83,.44,.022,PIR(),n=36);percin(.435,1.83,10,PIR());top(0,.02,2.24,.05,PIR())
    bas_(b)
def ker(s,p):   # sarıklı, peçeli kervancı
    t=govdeli('#2f8f8c',s,ALT(),.5);onluk(kum('#e6d3a4'),None,1.2,.66,.1,.13);k=kum('#d9a441');kil([(-.4,-.14,1.2),(-.1,-.43,1.0),(.3,-.36,.74)],[.06,.07,.06],k);F=kollar(t,mat('#c98f63',0,.55),p=='v');al((F[0],(F[1][0]+.35,F[1][1],0)),a_hancer)
    with grup(-.42,.3,.9): dondur([(0,0),(.2,.0),(.25,.14),(.2,.3),(.1,.36),(.14,.44)],kum('#a87a4a'),n=22);halka(0,0,.36,.1,.022,KDER(),n=16)
    def b():
        M.pop('#ffc79c',None);yuz('#241409');w=kum('#efe4c8');kumas(lambda u,w_:(.4*sin((u-.5)*2.5)*(1.02-.1*w_),-.42*cos((u-.5)*2.5)*(1.02-.25*w_)-.01,1.5-.34*w_),16,7,k,.045)
        for i in range(5): halka(0,.03,1.78+.075*i,.4-.022*i*i*.6,.085,w,(.16*(-1)**i,.1*(-1)**i,0),(1,.96,1),n=34)
        dondur([(.34,-.06),(.3,.06),(.18,.15),(0,.19)],w,(0,.03,2.08),n=26);top(0,.03,2.28,.05,k);top(0,-.44,1.9,.06,mat('#e8203a',0,.1,isik=.5),(1,.6,1.2));halka(0,-.44,1.9,.07,.016,ALT(),(pi/2,0,0),n=18);kil([(.3,.3,1.8),(.42,.4,1.5),(.38,.4,1.16)],[.08,.1,.02],w)
    bas_(b)
def dem(s,p):   # kel kafalı, kara sakallı demirci
    t=govdeli('#8a7058',s);d=mat('#5a3620',0,.6,kenar=.5);onluk(d,PIR(),1.16,.34,.26,.42);[kil([(q*.24,-.37,1.14),(q*.22,-.2,1.3),(q*.14,.1,1.34)],[.035]*3,d) for q in(-1,1)];kutu(.2,-.48,.62,.16,.05,.15,mat('#472a18',0,.7),.02);al(kollar(None,TEN(),p=='v'),a_cekic);[halka(q*(.66 if q>0 else .58)*(1 if p!='v' else .98),-.44 if p!='v' else -.6,(1.02 if q>0 else .9) if p!='v' else (1.26 if q>0 else 1.13),.1,.03,d,(pi/2-.3,0,0),n=18) for q in(-1,1)]
    def b(): yuz('#1f130c','#1f130c');sakal_('#1f130c',.06);dondur([(.38,-.03),(.392,.02),(.38,.07)],mat('#a8352a',0,.75),(0,.02,1.76),n=34,kal=.035);[kil([(q*.06+.1,.38,1.78),(q*.16+.1,.52,1.62),(q*.2+.1,.54,1.44)],[.05,.05,.01],mat('#a8352a',0,.75)) for q in(-1,1)];halka(.4,-.02,1.43,.05,.014,ALT(),(pi/2,0,pi/2),n=16)
    bas_(b)
def bal(s,p):   # balıkçı: sarı muşamba şapka, belinde balık
    t=govdeli('#3f82b0',s);c=mat('#f0ead8',0,.85);[halka(0,0,z,r,.024,c,s=(1,.79,1),n=36) for z,r in((1.14,.472),(1.0,.478),(.86,.45))];v=p=='v';F=kollar(t,TEN(),v);al((F[0] if not v else (.56,-.9,1.42),(.0,0,.0) if not v else (-.75,0,0)),lambda:a_ag(v))
    with grup(-.46,-.38,.62,r=(0,.15,.4)): b=mat('#8fb4c8',.45,.3,kenar=.5);dondur([(0,-.34),(.07,-.28),(.13,-.1),(.11,.1),(.04,.24),(0,.26)],b,s=(1,.6,1),n=20);levha([(0,.2),(.13,.38),(0,.33),(-.13,.38)],.03,b,bev=.005);top(-.03,-.075,-.2,.03,SIY());uzuv((0,0,-.3),(0,0,.0),.01,.01,b)
    def b(): yuz('#d8d0c0','#d8d0c0',ince=.8);sakal_('#d8d0c0',.04);m=mat('#e0a82a',0,.35,kenar=.4);dondur([(.4,.04),(.6,-.06),(.62,-.03),(.44,.1),(.42,.22),(.3,.38),(.1,.45),(0,.46)],m,(0,.04,1.74),n=40,rot=(.1,0,0));halka(0,.04,1.86,.435,.02,mat('#a8741a',0,.5),n=36)
    bas_(b)
def soy(s,p):   # soylu: tüylü şapka, fırfırlı yaka, tüfek
    t=govdeli('#7a35a8',s,ALT(),.42);kumas(lambda u,w:((u-.5)*2*(.45+.3*w)+.06*s*w,.3+.3*w**1.4+.04*w*sin(u*17),1.25-.9*w),30,10,kum('#4a1f70'),.05);f=mat('#f7f2e4',0,.8)
    for i in range(18): a=i*2*pi/18;top(.36*sin(a),-.32*cos(a),1.27+.02*(i%2),.085,f,(1,1,.7))
    [top(0,-.42,z,.032,ALT()) for z in(1.1,.98,.86)];v=p=='v';e=mat('#f0e6d0',0,.7)
    if not v:
        kol2(e,t,1,(.72,-.1,.98),(.62,-.48,1.02),(0,0,1),k=1);kol2(e,t,-1,(-.72,-.1,.96),(-.5,-.38,.78),(0,0,1),k=1)
        with grup(.64,-.5,1.06,r=(.12,.16,-.2)): EV or SY.tufek()
    else:
        kol2(e,t,1,(.74,-.16,1.14),(.4,-.5,1.22),(0,-1,0),k=1);kol2(e,t,-1,(-.52,-.5,1.06),(.2,-.92,1.2),(0,0,1),k=1)
        with grup(.36,-.48,1.24,r=(pi/2,0,.12),o=.95): SY.tufek(1)
    def b(): yuz('#5a3418','#5a3418',ince=.7);kil([(0,-.38,1.3),(0,-.41,1.22),(0,-.38,1.12)],[.06,.045,.006],mat('#5a3418'));[kil([(q*.36,-.06,1.72),(q*.44,-.04,1.52),(q*.4,-.06,1.32)],[.09,.1,.02],mat('#5a3418',0,.6)) for q in(-1,1)];sapka(kum('#5a2686'),.58,.3,'#ffc038',egik=-.1);kil([(.3,-.16,1.94),(.56,-.02,2.28),(.5,.3,2.5),(.24,.5,2.38)],[.03,.11,.1,.01],mat('#f7f2e4',0,.85));top(.28,-.3,1.9,.055,mat('#e8203a',0,.1,isik=.5))
    bas_(b)
def mad(s,p):   # madenci: mumlu miğfer, sırtında kazma
    t=govdeli('#d09238',s);k=mat('#4a3a2c',0,.7);[kil([(q*.22,-.36,1.14),(q*.24,-.1,1.32),(q*.2,.3,1.14)],[.045]*3,k) for q in(-1,1)];onluk(k,None,1.02,.62,.24,.3)
    with grup(0,.44,1.1,r=(0,.7,0)): uzuv((0,0,-.75),(0,0,.66),.04,.04,TAHT('#8a5a30'));kil([(-.5,0,.5),(-.25,0,.68),(0,0,.72),(.25,0,.68),(.5,0,.5)],[.008,.05,.065,.05,.008],DEM())
    F=kollar(t,mat('#5a4030',0,.7),p=='v');al((F[0],(F[1][0]*.5,0,0)),a_dinamit)
    def b():
        yuz('#3a2a1e','#3a2a1e');sakal_('#3a2a1e',-.04);d=mat('#8a929e',.6,.42);dondur([(.38,-.02),(.52,-.04),(.53,.0),(.43,.04),(.42,.18),(.32,.34),(.12,.42),(0,.43)],d,(0,.03,1.76),n=38);kutu(0,-.44,1.9,.16,.06,.12,PIR(),.02);uzuv((0,-.5,1.93),(0,-.5,2.1),.05,.045,mat('#f6ecd2',0,.5));top(0,-.5,2.2,.06,mat('#ff9a2a',isik=4),(1,1,1.8));top(0,-.53,2.18,.032,mat('#fff3b0',isik=6),(1,1,1.7));[top(x,-.36,z,.05,mat('#5a4030',0,.9),(1,.25,.7)) for x,z in((.24,1.46),(-.2,1.72))]
    bas_(b)
def sif(s,p):   # ak başörtülü şifacı, şifalı otlar
    b=kum('#f2efe6');g=kum('#3fa06c');govde(b);entari(b,g,s);onluk(g,ALT(),1.1,.28,.24,.34);levha([(0,-.14),(.1,-.03),(.11,.07),(0,.17),(-.11,.07),(-.1,-.03)],.03,mat('#d8f5c0',0,.6),(0,-.46,.95),(0,.35,0),.006);kemer(KDER(),lambda:None);v=p=='v';F=kollar(b,TEN(),v);al((F[0] if not v else (.62,-.7,1.42),(F[1][0]*.35,.05,0)),a_asa)
    with grup(-.5,-.3,.66): dondur([(0,0),(.17,0),(.2,.12),(.16,.24)],TAHT('#b07a44'),n=20,kal=.02);[levha([(0,0),(.06,.08),(0,.22),(-.06,.08)],.02,mat('#5fae4a',0,.6),(.08*cos(a),.08*sin(a),.18),(.4*sin(a),.5*cos(a),a),.004) for a in(0,1.3,2.6,3.9,5.2)];[top(.09*cos(a),.07*sin(a)-.06,.26,.05,mat(c,0,.5)) for a,c in((1,'#e85a8a'),(3,'#ffd24a'),(5,'#b46cff'))]
    def h(): yuz('#7a4a24');[kil([(q*.2,-.395,1.6),(q*.27,-.36,1.62),(q*.315,-.31,1.66)],[.014,.013,.004],mat('#2a1712')) for q in(-1,1)];kil([(-.07,-.378,1.375),(0,-.392,1.355),(.07,-.378,1.375)],[.01,.02,.01],mat('#c8584a',0,.4));[kil([(q*.02,-.36,1.84),(q*.2,-.37,1.8),(q*.33,-.28,1.64)],[.07,.08,.02],mat('#7a4a24',0,.5)) for q in(-1,1)];dondur([(.43,-.42),(.46,-.3),(.445,-.1),(.45,.06),(.42,.28),(.28,.44),(.1,.52),(0,.53)],b,(0,.06,1.6),n=40,kal=.045,a0=.8,a1=2*pi-.8);dondur([(.445,.2),(.42,.29),(.28,.445),(.1,.525),(0,.535)],b,(0,.05,1.6),n=40,kal=.03);dondur([(.452,-.03),(.468,0),(.452,.03)],g,(0,.045,1.83),n=40,kal=.02,a0=-1.5,a1=1.5);kumas(lambda u,w:((u-.5)*2*(.36+.1*w),.3+.2*w,1.5-.5*w),12,6,b,.04)
    bas_(h)
def nis(s,p):   # yeşil kukuletalı nişancı
    t=govdeli('#3f7a45',s,uz=.34);kil([(-.35,-.2,1.2),(0,-.42,.96),(.34,-.28,.74)],[.04]*3,KDER());okluk(5);v=p=='v';d=mat('#6a4224',0,.6);kol2(d,t,1,(.64,-.3,1.02),(.5,-.72,1.08),(0,0,1),k=1);kol2(d,t,-1,(-.68,-.05,1.02),(-.2,-.44 if not v else -.16,1.1),(0,0,1),k=1)
    with grup(.34,-.7,1.08,r=(0,0,-.18)): EV or yay('#8a5a30')
    def b(): yuz('#5a3418','#5a3418',ince=.7);sakal_('#5a3418',-.1,.9);kukul('#2f5e38',1.6);kil([(.34,-.16,1.96),(.5,-.04,2.3),(.42,.14,2.5)],[.05,.06,.006],mat('#d23a3a',0,.8))
    bas_(b)
def isk(s,p):   # ruh ordusu iskeleti
    iskbacak(s,p);m=mat('#7a4ab0' if EV else '#6a5a80',0,.85);v=p=='v'
    with grup(0,0,.03*abs(s),r=(.06,0,.1*s-.05)):
        iskgov();yirtik(kum('#5a2f90' if EV else '#5a4a6a'),.74,.34,.27,.13,n=8,s=s);halka(0,0,.72,.28,.04,KDER(),s=(1,.8,1));kil([(-.34,-.1,1.2),(0,-.3,1.14),(.34,-.1,1.2),(.3,.2,1.2)],[.07,.08,.07,.05],m)
        if not v: iskkol(1,(.64,-.1,.9),(.62,-.46,1.0),(0,0,1));iskkol(-1,(-.64,-.1,.9),(-.56,-.44,.9),(0,0,1));F=(.64,-.52,1.04);R=(.15,.15,0)
        else: iskkol(1,(.68,-.3,1.2),(.56,-.68,1.28),(0,-.6,.8));iskkol(-1,(-.66,-.2,1.0),(-.6,-.5,1.1),(0,0,1));F=(.56,-.74,1.32);R=(.6,.75,0)
        with grup(*F,r=R): d=mat('#c98fff',.3,.25,isik=.9) if EV else PAS('#a8a2b0');levha([(-.055,.1),(.055,.1),(.085,.5),(.07,.84),(0,1.0),(-.06,.8),(-.04,.5)],.05,d,bev=.015);kutu(0,0,.1,.3,.07,.06,KDEM() if not EV else PIR(),.02);uzuv((0,0,-.16),(0,0,.08),.036,.036,KDER());top(0,0,-.2,.055,KDEM())
        if EV: [sivri_(q*.42,0,1.18,(q*.7,0,1),.07,.34,mat('#c98fff',isik=.9)) for q in(-1,1)]
        with grup(0,-.03,0,r=(-.12,0,.05)):
            kafatasi(1.52,'#c070ff')
            if EV: [kil([(.12*cos(a)*2,-.1+.1*sin(a)*2,1.9),(.13*cos(a)*2,.1*sin(a)*2,2.1),(.05*cos(a),.1,2.36+.05*(i%2))],[.1,.08,.005],mat('#a860ff' if i%2 else '#c98fff',isik=1.4)) for i,a in enumerate((.3,1.5,2.7,3.9,5.1))]
def kur_(s,p):   # avcı bacının kurdu
    f=mat('#7d7a84',0,.9,kenar=.4,kir=.25);ac=mat('#d6d2ca',0,.95);v=p=='v';yur=p in '1234';zp=.05*abs(s)*yur
    for q in(-1,1):
        for on in(0,1):
            a=s*(1 if on else -1)*q*(1 if yur else .15);y=-.44 if on else .5;o=V((q*.2,y,.56));e=V((q*.23,y-.34*a,.09+.1*max(0,a)*yur))
            if v: e=V((q*.25,y-(.34 if on else -.3),.3 if on else .09))
            m=(o+e)/2+V((q*.02,.07 if on else .13,.02));uzuv(o,m,.15,.085,f);uzuv(m,e,.085,.06,f);top(e.x,e.y-.05,e.z-.02,.085,ac,(1,1.45,.65));[kil([(e.x+i*.04,e.y-.14,e.z-.03),(e.x+i*.045,e.y-.21,e.z-.06)],[.016,.003],SIY()) for i in(-1,0,1)]
    with grup(0,0,zp,r=(.16 if v else .04*s*yur,0,0)):
        dondur([(0,-.72),(.2,-.64),(.34,-.36),(.33,0),(.28,.34),(.27,.56),(.14,.72),(0,.76)],f,(0,.02,.74),rot=(-pi/2,0,0),n=26);dondur([(0,-.5),(.2,-.36),(.22,0),(.16,.34),(0,.5)],ac,(0,-.02,.6),rot=(-pi/2,0,0),n=20)
        for i in range(16): a=(i%4-1.5)*.5;y=-.56+.13*(i//4);kil([(.26*sin(a),y,.98+.1*cos(a)),(.33*sin(a),y+.12,1.1+.1*cos(a)),(.3*sin(a),y+.3,1.04+.08*cos(a))],[.13,.1,.006],f)
        kil([(0,.66,.84),(.05,.92,.92),(.12,1.18,1.06+.06*s),(.1,1.36,1.28+.08*s)],[.09,.16,.16,.01],f);top(.1,1.3,1.22+.08*s,.08,ac,(1,1,1.4))
        with grup(0,-.72,1.12,r=(.1 if not v else -.05,0,0),o=1.2):
            top(0,0,.05,.3,f,(1,1,.95));[kil([(q*.2,-.02,.02),(q*.33,.04,-.06),(q*.34,.1,-.2)],[.13,.1,.006],ac) for q in(-1,1)];uzuv((0,-.16,0),(0,-.46,-.04),.17,.1,f);top(0,-.3,-.07,.12,ac,(1,1.5,.55));top(0,-.57,.02,.055,SIY(),(1.1,.8,.8))
            if v: uzuv((0,-.14,-.16),(0,-.42,-.25),.1,.065,ac);top(0,-.32,-.12,.1,mat('#a8282f',0,.4),(1,1.4,.4));[dondur([(.022,0),(0,-.1 if q else .09)],DIS(),(x,-.5 if q else -.44,-.07 if q else -.2),n=8) for x in(-.06,.06) for q in(0,1)]
            for q in(-1,1): dondur([(.12,0),(.085,.15),(0,.32)],f,(q*.17,.04,.24),(1,.55,1),(-.05,q*.22,0),n=14);dondur([(.07,0),(.045,.12),(0,.22)],mat('#c98f86',0,.8),(q*.168,-.03,.26),(1,.4,1),(-.05,q*.22,0),n=12);top(q*.13,-.25,.09,.07,SIY(),(1,.6,.8));top(q*.13,-.285,.095,.048,mat('#ffc42a',isik=1.8),(1,.6,.85));kil([(q*.04,-.3,.14),(q*.13,-.29,.18),(q*.24,-.2,.22)],[.02,.03,.006],mat('#3a383f'))
        halka(0,-.58,1.0,.24,.045,mat('#a8352a',0,.7),(.9,0,0),n=24);top(0,-.78,.86,.055,ALT())
L=dict(koy=koy,mez=mez,odu=odu,ask=ask,ker=ker,dem=dem,bal=bal,soy=soy,mad=mad,sif=sif,nis=nis,isk=isk,kur=kur_)
PAN=dict(koy='#6a5138',mez='#2a2832',odu='#4a3a28',ask='#3a4050',ker='#e0cfa4',dem='#3a2e26',bal='#8a7a5a',soy='#3a2456',mad='#4a4650',sif='#d8d4c8',nis='#5a4630');CIZ=dict(soy='#4a2c1a',sif='#8a5a34',bal='#4a3a2a')
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];v=poz=='v'
    with grup(r=(0,0,YAW if no!='kur' else 1.0)):
        if no in('isk','kur'): L[no](s,poz);return
        bacaklar(kum(PAN[no]),mat(CIZ.get(no,'#3a2617'),0,.6,kenar=.4),s,poz,no=='sif')
        with grup(0,-.05 if v else 0,BY+(.055*abs(s) if poz in '1234' else 0),r=(.08 if v else .03,0,-.12 if v else 0)): L[no](s,poz)
if __name__=='__main__':
    for no in NO.split(','):
        if ORN=='oyun':
            for ev,poz in [(e,k) for e in((0,1) if no!='kur' else (0,)) for k in(sys.argv[4] if len(sys.argv)>4 else 'd1234v')]: kur(no,poz,ev);sahne(144);bpy.context.scene.cycles.samples=48;bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+str(ev)+poz+'.png');bpy.ops.render.render(write_still=True)
            continue
        for poz,ev,px in(('d',0,400),('v',0,260),('1',1,260)): kur(no,poz,ev);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+('e' if ev else '')+'.png');bpy.ops.render.render(write_still=True)
