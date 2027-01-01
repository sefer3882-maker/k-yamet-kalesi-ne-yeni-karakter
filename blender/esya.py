# Fıçı, mezar, çalı, sandık ve yerdeki eşyalar: python esya.py <klasör> <adlar> [örnek sayısı | blend | oyun]
# adlar: ficA ficB mezA mezB cal sanA sanB bosA bosB ve eşyalar tas altin kese but elma elmas miknatis kum simsek bomba kalp (sonuna A ya da B)
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, doga as DG
from doga import *
from dusman0 import fitil
DEM=KL.DEM;AL=lambda:mat('#ffc038',.75,.28);ALK=lambda:mat('#c8862a',.7,.35);TH=lambda c='#8a5a30':mat(c,0,.7,kenar=.5,kir=.45)
CAM=lambda c,g=.0:mat(c,0,.12,isik=g) if g else mat(c,.1,.12,kenar=.7,kir=.05,derin=.5)
OT=('#6a6a3a','#56603a')
def fici(rs,c='#9a6030',bag=None):
    r,h=.5,1.25;dondur([(0,0),(r*.8,0),(r*.94,h*.22),(r,h*.5),(r*.94,h*.78),(r*.8,h),(r*.72,h),(r*.7,h-.07),(0,h-.07)],TH(c),n=32,dil=lambda a,z:1-.035*(abs(cos(a*7))<.16))
    for z,q in((.1,.89),(.3,.985),(.7,.985),(.9,.89)): halka(0,0,z*h,r*q,.035,bag or DEM(),n=32);[top(r*q*sin(a)*1.06,-r*q*cos(a)*1.06,z*h,.028,bag or DEM()) for a in(-.9,0,.9)]
def ficA(rs):   # erzak fıçısı: musluk, kupa, çuval
    fici(rs);uzuv((0,-.5,.42),(0,-.68,.42),.05,.045,ALK());uzuv((0,-.64,.42),(0,-.64,.56),.022,.022,ALK());kutu(0,-.64,.58,.13,.035,.035,ALK(),.01)
    with grup(.62,-.32,0): dondur([(0,0),(.15,0),(.16,.2),(.155,.28),(.13,.28),(.13,.1)],TH('#b07a44'),n=20);halka(0,0,.07,.155,.016,DEM(),n=20);halka(.18,0,.15,.075,.022,TH('#b07a44'),(pi/2,0,0),n=14);[top(.07*cos(i*1.6),.07*sin(i*1.6),.3,.08,mat('#fff3dc',0,.6)) for i in range(4)];top(0,0,.33,.07,mat('#fff3dc',0,.6))
    with grup(-.62,-.22,0): dondur([(0,0),(.24,.0),(.3,.14),(.24,.34),(.11,.42),(.15,.5)],kum('#c9b184'),n=22);halka(0,0,.42,.11,.025,mat('#7a5a34',0,.8),n=16);levha([(-.07,0),(.07,0),(.07,.12),(-.07,.12)],.02,kum('#a8432a'),(0,-.29,.12))
    top(.05,0,1.24,.0,DEM());[ot(x,y,rs,OT) for x,y in((-.25,-.62),(.35,-.62))]
def ficB(rs):   # barut fıçısı: kırmızı kuşak, kurukafa, fitil, gülleler
    fici(rs,'#7a4526');dondur([(.512,.46),(.522,.62),(.512,.78)],mat('#a8281a',0,.6),n=32,kal=.02);b=mat('#efe6cf',0,.6,derin=.5);top(0,-.53,.66,.13,b,(1,.35,.95));kutu(0,-.55,.54,.12,.05,.07,b,.015);[top(q*.05,-.575,.66,.034,mat('#120a08',0,.9),(1,.5,1)) for q in(-1,1)]
    dondur([(.14,0),(.12,.06),(0,.07)],DEM(),(0,0,1.18),n=18);fitil([(0,0,1.22),(.05,-.03,1.4),(.17,-.05,1.45),(.25,-.05,1.36)],.028)
    for x,y,z in((.62,-.3,.17),(.86,-.05,.17),(.74,-.17,.44)): top(x,y,z,.175,mat('#2f333c',.6,.35))
    kumas(lambda u,v:(-.72+.34*u,-.42-.3*v+.03*sin(u*7),.02+.012*sin(v*9)),5,5,kum('#6a5a40'),.02);[top(-.6+.09*i,-.5-.06*(i%2),.05,.045,mat('#2a2622',0,.9),(1,1,.6)) for i in range(4)];[ot(x,y,rs,OT) for x,y in((-.35,-.6),(.3,-.62))]
def mtas(rs,c,P,kal=.24,**k): return levha(P,kal,TAS(c),bev=.045,**k)
def mezA(rs):   # taş mezar, hilalsiz düz kabartma, çiçekli
    mtas(rs,'#8f949c',[(-.42,0),(.42,0),(.42,.85),(.34,1.08),(.18,1.22),(0,1.27),(-.18,1.22),(-.34,1.08),(-.42,.85)],yer=(0,.05,.08),rot=(-.05,.04,0));kutu(0,0,.08,1.1,.46,.18,TAS('#7b8088'),.04)
    k=mat('#4f545c',0,.9,kenar=.1);[levha([(.17*(1 if i%2 else .48)*sin(i*pi/8),.17*(1 if i%2 else .48)*cos(i*pi/8)) for i in range(16)],.03,k,(.03,-.09,1.03),(-.05,.04,0),.006)]
    for i,w in enumerate((.5,.42,.48)): kutu(.02,-.085,.72-.13*i,w,.02,.04,k,.01)
    for i in range(16): x=rs.uniform(-.42,.0);top(x,-.08+rs.uniform(-.03,.1),1.28-1.0*abs(x)**2.2-rs.uniform(0,.13),rs.uniform(.05,.09),YP(rs.choice(['#5f8f3a','#4f7d34'])),(1.2,.8,.5))
    dondur([(.5,0),(.44,.08),(.2,.13),(0,.14)],mat('#4a3626',0,.95),(0,-.42,-.01),(1,.62,1),n=26)
    for x,c in((-.16,'#d8404a'),(0,'#f0d8e0'),(.15,'#d8404a')): uzuv((x,-.46,.1),(x*1.1,-.56,.3),.013,.013,YP('#4a7a32'));[top(x*1.1+.05*cos(i*1.257),-.57,.32+.05*sin(i*1.257),.036,mat(c,0,.5)) for i in range(5)];top(x*1.1,-.6,.32,.03,mat('#f0b12c',0,.5))
    [ot(x,y,rs,OT) for x,y in((-.58,-.3),(.58,-.28))]
def mezB(rs):   # kırık, eğik mezar: topraktan çıkan el, mum
    P=[(-.4,0),(.4,0),(.4,.7),(.3,.78),(.24,.7),(.12,.98),(.02,.93),(-.1,1.18),(-.28,1.08),(-.4,.84)];mtas(rs,'#7f838c',P,yer=(0,.08,.04),rot=(-.08,-.13,0));kutu(0,.04,.06,1.0,.42,.14,TAS('#6c7078'),.04,(0,-.05,0));tas1(.55,-.2,.1,.2,'#7f838c',rs)
    k=mat('#40444c',0,.9,kenar=.1);kil([(.05,-.085,.9),(-.06,-.09,.72),(.06,-.09,.55),(-.04,-.09,.36)],[.008,.022,.018,.005],k);[top(-.08+q*.075,-.075,.66,.042,k,(1,.4,1.15)) for q in(-1,1)]
    dondur([(.56,0),(.48,.1),(.22,.17),(0,.16)],mat('#3c2c20',0,.95),(0,-.42,-.01),(1,.62,1),n=26);t=mat('#8fae7a',0,.6,kenar=.25,kir=.3,derin=.45)
    uzuv((.1,-.45,.05),(.14,-.5,.42),.085,.07,t);top(.14,-.5,.5,.1,t,(1.05,.7,1.1));[kil([(.14+x,-.52,.56),(.14+x*1.7,-.56,.7),(.14+x*1.9,-.64,.78)],[.033,.03,.02],t) for x in(-.07,-.022,.026,.075)];kil([(.06,-.5,.46),(-.02,-.55,.52),(-.03,-.6,.6)],[.033,.03,.02],t);[top(.1+.17*cos(i),-.45+.1*sin(i),.14,.05,mat('#3c2c20',0,.95)) for i in range(7)]
    for x,y,h in((-.52,-.3,.3),(-.38,-.42,.2)): uzuv((x,y,0),(x,y,h),.06,.055,mat('#efe2c4',0,.5));top(x,y,h+.1,.045,mat('#ff8a1a',isik=4),(1,1,1.7));top(x,y-.02,h+.09,.026,mat('#ffe890',isik=6),(1,1,1.7))
    [ot(x,y,rs,OT) for x,y in((-.62,-.1),(.66,-.35))]
def cal(rs):   # böğürtlenli diken çalısı
    for i in range(15):
        a=-1.5+3.0*i/14;R=rs.uniform(.5,.75);z=.25+.5*cos(a)*rs.uniform(.8,1.1);kil([(0,0,0),(R*.5*sin(a),-.12*cos(i),z*.9),(R*sin(a),-.2*cos(i*2),z)],[.05,.035,.006],GOV('#5a4030'))
    for i in range(46):
        a=rs.uniform(-1.5,1.5);R=rs.uniform(.15,.72);top(R*sin(a),-.3+rs.uniform(-.1,.35),.16+.5*cos(a)*R/.72*rs.uniform(.7,1.2),rs.uniform(.1,.16),YP(rs.choice(['#4f6a34','#62803c','#7a8a40'])),(1.25,.6,.75),(0,rs.uniform(-.8,.8),0))
    for i in range(9): a=rs.uniform(-1.3,1.3);R=rs.uniform(.2,.65);x,z=R*sin(a),.2+.42*cos(a)*R/.7;[top(x+.035*cos(k*2.1),-.45,z+.035*sin(k*2.1),.042,mat('#a8283a',0,.25)) for k in range(3)]
    [ot(x,y,rs,OT) for x,y in((-.6,-.35),(.6,-.35),(0,-.5))]
def sandik(rs,t,d,parla=0,kuru=0,ac=0):   # t tahta, d demir
    w,h,e=1.3,.56,.86;kutu(0,0,h/2+.06,w,e,h,t,.04);[kutu(0,-e/2-.005,.06+h*(i+.5)/3,w*.98,.02,.02,mat('#2a1a10',0,.9,kenar=0),.004) for i in(0,1)]
    with grup(0,e/2,h+.07,r=(-ac,0,0)):
        n=16;P=[(-e/2-e/2*cos(i*pi/n),.38*sin(i*pi/n)) for i in range(n+1)];v=[(x,y,z) for x in(-w/2,w/2) for y,z in P];k=n+1;ag(v,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+1,i+1+k,i+k) for i in range(n)]+[(0,k,2*k-1,n)],t,0,.03)
        for x in(-w*.36,w*.36): kil([(x,-e/2-(e/2+.015)*cos(i*pi/8),.395*sin(i*pi/8)) for i in range(9)],[.05]*9,d)
        kutu(0,-e-.0,.03,w*1.03,.05,.08,d,.015);levha([(-.13,-.16),(.13,-.16),(.16,.02),(.1,.14),(-.1,.14),(-.16,.02)],.06,d,(0,-e-.035,.03),bev=.015)
        if kuru: b=mat('#efe6cf',0,.6,derin=.5);top(0,-e-.1,.06,.17,b,(1,.5,.95));kutu(0,-e-.12,-.1,.15,.07,.09,b,.02);[top(q*.065,-e-.17,.06,.045,mat('#ff3a1a',isik=4),(1,.5,1)) for q in(-1,1)];[kil([(q*.14,-e-.05,.16),(q*.3,-e-.06,.26),(q*.36,-e-.08,.44)],[.06,.045,.006],b) for q in(-1,1)]
        else: top(0,-e-.08,.0,.05,mat('#1a100a',0,.9),(1,.4,1));kutu(0,-e-.08,-.06,.035,.03,.09,mat('#1a100a',0,.9),.008)
    for x in(-w*.36,w*.36): kutu(x,-e/2-.02,h/2+.06,.1,.05,h,d,.015);[top(x,-e/2-.055,z,.026,d) for z in(.16,.48)]
    for x in(-w/2,w/2): kutu(x,-e/2,h/2+.06,.1,.1,h*1.02,d,.02);halka(x*1.06,0,.4,.11,.028,d,(0,pi/2,0),n=16)
    if ac:
        kutu(0,0,h+.04,w*.88,e*.8,.06,mat('#ffd24a',isik=1.6),.01)
        for i in range(60): x=rs.uniform(-.52,.52);y=rs.uniform(-.34,.2);dondur([(0,-.014),(.085,-.014),(.085,.014),(0,.014)],AL(),(x,y,h+.1+.16*(1-(x/.6)**2)*rs.random()),rot=(rs.uniform(-.7,.7),rs.uniform(-.7,.7),0),n=14,sub=0)
        for x,c in((-.3,'#e8304a'),(.05,'#3aa0f0'),(.34,'#3ac070')): dondur([(0,-.09),(.08,.0),(.055,.05),(0,.05)],CAM(c),(x,-.28,h+.25),rot=(.4,.3*x,0),n=6,sub=0)
def sanA(rs): sandik(rs,TH('#9a5f2e'),DEM());[ot(x,y,rs,OT) for x,y in((-.72,-.45),(.74,-.42))]
def sanB(rs): sandik(rs,TH('#8a4a24'),ALK(),ac=.85);[dondur([(0,0),(.085,0),(.085,.03),(0,.03)],AL(),(x,y,.01),n=14,sub=0) for x,y in((-.5,-.62),(-.3,-.72),(.55,-.6),(.4,-.72))]
def bosA(rs): sandik(rs,mat('#9a2030',0,.55,kenar=.4),AL(),kuru=1);[ot(x,y,rs,OT) for x,y in((-.72,-.45),(.74,-.42))]
def bosB(rs):   # obsidyen sandık, mor ışık
    sandik(rs,mat('#3a3048',.2,.4,kenar=.7),mat('#8a68c8',.6,.3),kuru=1)
    for x,z,h,a in((-.78,0,.5,-.4),(-.92,0,.3,-.7),(.8,0,.44,.45),(.95,0,.28,.8)): dondur([(.1,0),(.11,h*.6),(0,h)],mat('#a860ff',isik=1.1),(x,-.2,z),rot=(0,a,0),n=6,sub=0)
# --- yerdeki eşyalar: A parlak ve oyuncak gibi, B eskitilmiş ortaçağ. merkez (0,0,1.0)
def para(x,y,z,r,m,rot=(pi/2,0,0),yaz=1):
    with grup(x,y,z,r=rot): dondur([(0,-.06*r/.4),(r*.96,-.06*r/.4),(r,0),(r*.96,.06*r/.4),(0,.06*r/.4)],m,n=30,sub=0);halka(0,0,.06*r/.4,r*.82,r*.06,m,n=28);yaz and levha([(r*.5*(1 if i%2 else .45)*sin(i*pi/5),r*.5*(1 if i%2 else .45)*cos(i*pi/5)) for i in range(10)],r*.2,ALK() if m.name[:7]=='#ffc038' else AL(),(0,0,r*.15),(-pi/2,0,0),.01)
def e_tas(B,rs):
    if not B: dondur([(0,-.62),(.4,-.05),(.28,.22),(0,.22)],CAM('#ffb81f'),(0,0,1),n=8,sub=0);[dondur([(0,0),(.07,.09),(0,.2)],mat('#fff6c0',isik=3),(x,-.4,z),n=4,sub=0) for x,z in((.28,1.25),)]
    else: [dondur([(r,0),(r*1.1,h*.7),(0,h)],CAM('#ffae1a'),(x,0,.55),rot=(0,a,0),n=6,sub=0) for x,r,h,a in((0,.19,1.0,0),(-.2,.13,.62,-.4),(.2,.14,.7,.38))];tas1(0,0,.5,.3,'#6c7078',rs,(1.3,.9,.6))
def e_altin(B,rs):
    m=AL() if not B else mat('#d8a040',.7,.42,kir=.4);[para(x,y,z,.34,m,(r,0,0) if r<1 else (r,0,.3*x),yaz=r>1) for x,y,z,r in((-.2,.1,.62,.1),(-.17,.1,.74,-.06),(-.22,.1,.86,.05),(.3,0,.62,.08),(.28,0,.74,-.05),(.1,-.35,.95,1.25))]
def e_kese(B,rs):
    c=kum('#b8452a') if not B else mat('#8a5a34',0,.7,kenar=.4,kir=.4);dondur([(0,0),(.36,.0),(.5,.22),(.42,.55),(.16,.76),(.26,.95),(.2,.96),(.1,.8)],c,(0,0,.45),n=28,dil=lambda a,z:1+.03*cos(a*9));halka(0,0,1.2,.17,.045,AL() if not B else mat('#c9a46a',0,.8),n=20);para(0,-.5,.82,.2,AL());B and [para(x,-.45,.5,.15,AL(),(.3,0,0),0) for x in(-.4,.42)]
def e_but(B,rs):
    with grup(0,0,1,r=(0,.75,0)):
        b=mat('#f3ead6',0,.5);uzuv((0,0,-.15),(0,0,-.66),.075,.07,b);[top(q*.07,0,-.72,.09,b) for q in(-1,1)];m=mat('#b8622a' if not B else '#8a4520',0,.35,kenar=.4,kir=.35);dondur([(.1,-.3),(.2,-.18),(.36,.08),(.4,.3),(.3,.52),(.12,.62),(0,.63)],m,s=(1,.85,1),n=26);[kil([(-.25+.0*i,-.24,.12+.16*i),(0,-.35,.18+.16*i),(.25,-.24,.12+.16*i)],[.01,.022,.01],mat('#6a2f14',0,.6)) for i in range(3)] if B else top(-.12,-.3,.34,.09,mat('#e8a060',0,.3),(1,.3,1.5))
def e_elma(B,rs):
    c='#d8281f' if not B else '#9fb03a';dondur([(0,-.36),(.12,-.42),(.3,-.33),(.44,-.05),(.43,.2),(.28,.36),(.1,.33),(0,.25)],mat(c,0,.22,kenar=.3,kir=.1,derin=.5),(0,0,1),n=30);uzuv((0,0,1.25),(.05,0,1.55),.03,.025,GOV());levha([(0,0),(.12,.1),(.28,.1),(.38,.0),(.24,-.07),(.1,-.06)],.03,YP('#5fa03a'),(.04,-.02,1.42),(0,-.3,0),sub=1);not B and top(-.18,-.34,1.16,.07,mat('#ffb0a0',0,.2),(1,.3,1.5))
    if B: top(.2,-.36,1.02,.11,mat('#f0e6b8',0,.6),(1,.35,1));[top(x,-.33,z,.035,mat('#6a4a1a',0,.7),(1,.4,1)) for x,z in((-.2,.9),(-.12,1.15),(-.3,1.05))]
def e_elmas(B,rs):
    if not B: dondur([(0,-.6),(.52,.1),(.34,.34),(0,.34)],CAM('#3ab8f5'),(0,0,1.05),n=8,sub=0);dondur([(0,0),(.07,.1),(0,.22)],mat('#ffffff',isik=3),(.3,-.45,1.3),n=4,sub=0)
    else: dondur([(0,-.5),(.38,.06),(.26,.28),(0,.28)],CAM('#2f9ae0'),(0,-.05,1.1),n=8,sub=0);halka(0,0,1.16,.4,.06,ALK(),n=28);[uzuv((.4*sin(a),-.4*cos(a),1.16),(.16*sin(a),-.16*cos(a),.62),.035,.03,ALK()) for a in(-.9,.9,2.4,-2.4)];top(0,0,.58,.08,ALK())
def e_miknatis(B,rs):
    r=mat('#d8281f',.1,.3) if not B else mat('#6c717a',.7,.45,kir=.4);P=[(.34*cos(a),0,1.1+.34*sin(a)) for a in [pi*i/8 for i in range(9)]];kil([(.34,0,.62)]+P+[(-.34,0,.62)],[.15]*11,r);[uzuv((q*.34,0,.6),(q*.34,0,.42),.15,.15,CEL() if not B else mat('#b8281f',.1,.4)) for q in(-1,1)];[kil([(x,-.1,.37),(x+.06,-.1,.3),(x-.05,-.1,.25),(x+.02,-.1,.17)],[.005,.026,.026,.004],mat('#3ab8ff',isik=1.2)) for x in(-.34,.34)]
def e_kum(B,rs):
    f=AL() if not B else TH('#8a5a30');[dondur([(0,-.05),(.36,-.05),(.38,0),(.36,.05),(0,.05)],f,(0,0,z),n=26) for z in(.42,1.58)];[uzuv((.3*sin(a),-.3*cos(a),.45),(.3*sin(a),-.3*cos(a),1.55),.032,.032,f) for a in(-2.2,2.2,-.95,.95)];s=mat('#f0c860' if not B else '#d8b070',0,.7,isik=.7);dondur([(.0,0),(.24,0),(.22,.14),(.06,.3),(0,.32)],s,(0,0,.49),n=22);dondur([(0,0),(.03,.02),(.2,.3),(.21,.36),(0,.37)],s,(0,0,1.03),n=22);c=mat('#bfe4f0',0,.1,kenar=.8);[halka(0,0,z,r,.014,c,n=24) for z,r in((.55,.25),(1.0,.05),(1.48,.25))];[kil([(.26*sin(a),-.26*cos(a),.5),(.25*sin(a),-.25*cos(a),.74),(.045*sin(a),-.045*cos(a),1),(.25*sin(a),-.25*cos(a),1.26),(.26*sin(a),-.26*cos(a),1.5)],[.012]*5,c) for a in(-.5,.5)]
def e_simsek(B,rs):
    P=[(.12,.66),(-.36,-.06),(-.06,-.06),(-.16,-.66),(.38,.14),(.06,.14),(.3,.66)]
    if not B: levha(P,.2,mat('#ffcf1f',.1,.3,kenar=.6,derin=.5),(0,0,1),bev=.05)
    else: dondur([(0,0),(.2,0),(.3,.14),(.3,.34),(.12,.52),(.1,.72),(.13,.74)],CAM('#ffb01f'),(0,0,.5),n=26);uzuv((0,0,1.2),(0,0,1.34),.09,.1,TH('#a87a44'));levha([(a*.5,c*.5) for a,c in P],.06,mat('#fff3a0',isik=2.5),(0,-.34,.78),bev=.01);halka(0,0,1.03,.12,.03,ALK(),n=18)
def e_bomba(B,rs):
    top(0,0,.9,.46,mat('#2b2f3a',.55,.28,kir=.1));dondur([(.16,0),(.16,.12),(0,.12)],GRI_(),(.16,-.02,1.28),rot=(0,.35,0),n=20);fitil([(.2,-.02,1.36),(.28,-.02,1.52),(.44,-.02,1.56),(.52,-.02,1.46)],.032);top(-.16,-.38,1.08,.08,mat('#aab4c6',.2,.2),(1,.3,1.3))
    if B: b=mat('#efe6cf',0,.6,derin=.5);top(0,-.42,.88,.2,b,(1,.35,.95));kutu(0,-.44,.69,.18,.07,.1,b,.02);[top(q*.08,-.49,.88,.055,mat('#120a08',0,.9),(1,.5,1)) for q in(-1,1)]
GRI_=lambda:mat('#5a5f6a',.7,.4)
def e_kalp(B,rs):
    def kalp(o,y,m,k=.3): P=[(o*.032*16*sin(t)**3,o*.032*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in [2*pi*i/40 for i in range(40)]];levha(P,k,m,(0,y,1.02),bev=.09*o)
    if not B: kalp(1,0,mat('#e8263f',0,.25,kenar=.35,derin=.5),.34);top(-.24,-.2,1.2,.075,mat('#ffc0c8',0,.2),(1,.3,1.4),(0,.5,0))
    else: dondur([(0,0),(.26,0),(.42,.2),(.4,.44),(.14,.68),(.12,.86),(.17,.88)],CAM('#d81f3a'),(0,0,.45),n=28);uzuv((0,0,1.3),(0,0,1.44),.1,.11,TH('#a87a44'));halka(0,0,1.14,.15,.03,ALK(),n=18);B and [levha([(.011*16*sin(t)**3,.011*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in [2*pi*i/30 for i in range(30)]],.05,mat('#ffd8dc',0,.4),(0,-.43,.76),bev=.01)]
ES=['tas','altin','kese','but','elma','elmas','miknatis','kum','simsek','bomba','kalp']
L2=dict(ficA=ficA,ficB=ficB,mezA=mezA,mezB=mezB,cal=cal,sanA=sanA,sanB=sanB,bosA=bosA,bosB=bosB)
def kur(no):
    bas();rs=random.Random(4)
    if no in L2:
        with grup(r=(0,0,.35 if no[:3] in('san','bos') else 0)): L2[no](rs)
    else:
        with grup(r=(0,0,.25)): globals()['e_'+no[:-1]](no[-1]=='B',rs)
def esahne(px): sahne(px);bpy.context.scene.camera.data.ortho_scale=1.75;a=.4;m=V((0,0,.98));bpy.context.scene.camera.location=m+V((0,-cos(a),sin(a)))*20
if __name__=='__main__':
    for no in [n for q in NO.split(',') for n in([e+q[-1] for e in ES] if q in('esA','esB') else [q])]:
        kur(no);e=no not in L2
        if ORN=='blend': (esahne if e else sahne)(700);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        (esahne if e else sahne)((96 if e else 216) if ORN=='oyun' else 200 if e else 460);bpy.context.scene.cycles.samples=int(ORN) if ORN.isdigit() else 96;ciz(no)
