# Haritadaki özel yerler: python yer.py <klasör> <kuyA,kuyB,sunA,sunB,kamA,kamB,defA,defB> [örnek sayısı | blend | oyun]
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from esya import *
import esya as ES_, boss as BS
from boss import TASM,KUT,KOYU,boynuz,tac
from dusman0 import KEM,zincir,PAS,IC
from zombi import yama
from dalga import kurk
OT=('#6a6a3a','#56603a');SU=lambda:mat('#2aa6e0',.1,.12,isik=.55);TUR_=lambda:mat('#1fa39a',.1,.35,kenar=.5)
def otlar(rs,L): [ot(x,y,rs,OT) for x,y in L]
def tasduvar(r0,r1,z0,z1,n,kat,rs,c='#8a9098',yy=1):   # halka taş duvar
    for k in range(kat):
        for i in range(n):
            a=2*pi*(i+.5*(k%2))/n;r=r0+(r1-r0)*(k+.5)/kat;h=(z1-z0)/kat
            kutu(r*sin(a),-yy*r*cos(a),z0+h*(k+.5),2*pi*r/n*.94,.2,h*.93,TASM(rs.choice([c,'#7a8088','#969ca4'])),.045,(0,0,a))
def kiremit(w,h,egim,c,rs,n=6,kat=4,z=0,y=0):   # iki yüzlü çatının bir yüzü: x boyunca w
    for k in range(kat):
        for i in range(n): u=(k+.5)/kat;kutu((i-(n-1)/2)*w/n+(.03 if k%2 else -.03),y-h*u*cos(egim),z-h*u*sin(egim)+.02*(kat-k)*.3,w/n*.95,h/kat*1.15,.05,mat(rs.choice(c),0,.6,kenar=.45),.02,(egim,0,0))
def kuyA(rs):   # kiremit çatılı taş kuyu
    tasduvar(.66,.62,.0,.52,11,3,rs);halka(0,0,.53,.64,.09,TASM('#a4aab2'),n=34);dondur([(0,.36),(.58,.36)],SU(),n=34);halka(.1,-.1,.37,.22,.012,mat('#d8f4ff',isik=1),n=24)
    for q in(-1,1): uzuv((q*.72,0,.0),(q*.7,0,1.5),.075,.065,KUT());uzuv((q*.7,0,1.15),(q*.44,0,1.52),.04,.04,KUT());halka(q*.71,0,.5,.1,.03,DEM(),n=16)
    uzuv((-.84,0,1.12),(.9,0,1.12),.055,.055,KUT('#8a5a30'));halka(0,0,1.12,.085,.03,kum('#c9b48a'),(0,pi/2,0),n=18);halka(.07,0,1.12,.085,.03,kum('#c9b48a'),(0,pi/2,0),n=18);uzuv((.92,0,1.12),(.92,-.2,1.0),.03,.03,DEM());uzuv((.92,-.2,1.0),(1.06,-.2,1.0),.03,.035,KUT())
    uzuv((0,-.09,1.1),(0,-.09,.92),.014,.014,kum('#c9b48a'))
    with grup(0,-.09,.66): dondur([(0,0),(.13,0),(.165,.2),(.145,.2),(.12,.03)],KUT('#9a6a3a'),n=20);[halka(0,0,z,.14+.14*z,.014,DEM(),n=20) for z in(.04,.16)];halka(0,0,.2,.15,.014,DEM(),(pi/2,0,0),n=20)
    kiremit(1.95,.72,.75,['#b8472f','#a83c28','#c45a3a'],rs,7,4,1.98,.0)
    with grup(r=(0,0,pi)): kiremit(1.95,.72,.75,['#a83c28','#8f3222'],rs,7,4,1.98,.0)
    uzuv((-1.0,0,2.0),(1.0,0,2.0),.06,.06,mat('#8f3222',0,.6));otlar(rs,[(-.75,-.45),(.7,-.5),(.1,-.78)])
def kuyB(rs):   # Selçuklu çeşmesi: turkuaz kümbet, sivri kemer, akan su
    t=TASM('#c9ae82');d=TASM('#b3966a');kutu(0,.1,.1,1.5,1.05,.2,d,.05);kutu(0,.18,.85,1.2,.74,1.35,t,.05);kutu(0,.18,1.56,1.34,.86,.12,d,.03);kutu(0,.18,1.66,1.2,.74,.1,TUR_(),.02)
    P=[(-.34,0),(-.34,.55),(-.24,.8),(0,1.0),(.24,.8),(.34,.55),(.34,0)];levha([(a*1.28,c*1.12) for a,c in P],.06,TUR_(),(0,-.2,.24),bev=.015);levha(P,.07,mat('#4a3c2c',0,.9),(0,-.215,.26),bev=.01)
    P8=[(.16*(1 if i%2 else .55)*sin(i*pi/8),.16*(1 if i%2 else .55)*cos(i*pi/8)) for i in range(16)];levha(P8,.05,ALT(),(0,-.25,.92),bev=.01);[levha([(a*.62,c*.62) for a,c in P8],.04,ALT(),(q*.5,-.2,1.28),bev=.008) for q in(-1,1)]
    dondur([(0,0),(.46,0),(.5,.1),(.44,.3),(.24,.5),(.08,.62),(0,.72)],TUR_(),(0,.18,1.7),n=36,dil=lambda a,z:1+.035*cos(a*12));top(0,.18,2.44,.06,ALT());uzuv((0,.18,2.4),(0,.18,2.62),.02,.008,ALT())
    uzuv((0,-.25,.66),(0,-.38,.66),.05,.045,ALT());kil([(0,-.38,.64),(0,-.46,.56),(0,-.49,.3)],[.04,.045,.06],mat('#9fe2ff',0,.1,isik=1.1));kutu(0,-.6,.16,1.1,.56,.32,t,.05);kutu(0,-.6,.325,.9,.38,.03,SU(),.01);[halka(0,-.55,.345,r,.01,mat('#d8f4ff',isik=1.2),s=(1,.6,1),n=20) for r in(.1,.18)]
    with grup(.68,-.62,0): dondur([(0,0),(.13,0),(.19,.14),(.15,.3),(.07,.38),(.1,.46)],mat('#b5713a',0,.6),n=22);halka(.17,0,.3,.07,.02,mat('#b5713a',0,.6),(pi/2,0,0),n=14)
    otlar(rs,[(-.8,-.5),(.9,-.2)])
def mum(x,y,z,h,r=.055,g=1): uzuv((x,y,z),(x,y,z+h),r,r*.92,mat('#efe2c4',0,.5));g and (top(x,y,z+h+.085,.042,mat('#ff8a1a',isik=4),(1,1,1.8)),top(x,y-.02,z+h+.075,.024,mat('#ffe890',isik=6),(1,1,1.7)))
def gunes(x,y,z,r,m,kal=.04): levha([(r*(1 if i%2 else .6)*sin(i*pi/8),r*(1 if i%2 else .6)*cos(i*pi/8)) for i in range(16)],kal,m,(x,y,z),bev=.01);top(x,y-.02,z,r*.42,m,(1,.4,1))
def sunA(rs):   # mumlu taş sunak, kızıl örtü, parlayan kadeh
    t=TASM('#a69c88');kutu(0,0,.08,1.75,1.0,.16,TASM('#8a8170'),.05);kutu(0,0,.45,1.3,.66,.62,t,.05);kutu(0,0,.83,1.6,.86,.16,TASM('#b8ae98'),.05);[kutu(q*.58,-.35,.46,.16,.06,.56,TASM('#8a8170'),.02) for q in(-1,1)]
    k=kum('#a8202c');kutu(0,0,.925,.62,.9,.03,k,.01);kumas(lambda u,v:((u-.5)*.62,-.455-.03*sin(v*3),.93-.52*v-(.1*(1-abs(u-.5)*2) if v>.9 else 0)),8,6,k,.03);gunes(0,-.5,.66,.15,ALT());
    a=ALT();dondur([(0,0),(.13,0),(.12,.03),(.035,.07),(.035,.2),(.12,.28),(.17,.42),(.15,.42),(.1,.3)],a,(0,-.05,.94),n=24);top(0,-.05,1.35,.13,mat('#ffc53a',isik=2),(1,1,.4));[dondur([(0,0),(.022,.03),(0,.09)],mat('#ffe27a',isik=3),(x,-.05,z),n=6,sub=0) for x,z in((0,1.5),(-.11,1.62),(.1,1.7))]
    for x,y,h in((-.66,-.2,.3),(-.5,.12,.48),(-.38,-.25,.18),(.64,-.2,.26),(.5,.12,.5),(.4,-.28,.16)): mum(x,y,.91,h)
    for x,y,h in((-.8,-.55,.2),(.82,-.5,.26)): mum(x,y,0,h,.065)
    otlar(rs,[(-.95,-.2),(.98,-.15)])
def sunB(rs):   # taşa saplı kutsal kılıç, rünlü dikilitaşlar
    kutu(0,0,.06,1.5,1.1,.12,TASM('#767c86'),.05);dondur([(.52,0),(.56,.14),(.44,.36),(.3,.5),(0,.54)],TASM('#8a9098'),(0,0,.1),(1,.85,1),n=11,sub=0);isi=mat('#ffe27a',isik=3.2)
    with grup(0,-.05,.5,r=(0,.06,0)): c=CEL();levha([(-.1,0),(.1,0),(.09,.95),(-.09,.95)],.045,c,bev=.015);levha([(-.025,.05),(.025,.05),(.025,.9),(-.025,.9)],.06,isi,bev=.005);a=ALT();kutu(0,0,1.0,.56,.1,.1,a,.03);[top(q*.29,0,1.0,.08,a) for q in(-1,1)];uzuv((0,0,1.0),(0,0,1.32),.05,.05,KDER());top(0,0,1.38,.09,a);gunes(0,-.07,1.0,.1,a)
    for i in range(7): a_=i*.9-2.7;kil([(0,-.05,.66),(.2*sin(a_),-.3*abs(cos(a_)),.58),(.42*sin(a_),-.42*abs(cos(a_)),.36)],[.02,.014,.004],isi)
    for q,h,rz in((-1,1.15,.1),(1,.9,-.12)):
        with grup(q*.82,.2,0,r=(0,rz,0)): levha([(-.18,0),(.18,0),(.16,h*.85),(.04,h),(-.12,h*.9)],.24,TASM('#7d838d'),bev=.04);[kutu(x,-.14,z,w,.02,.035,isi,.006,(0,r_,0)) for x,z,w,r_ in((0,h*.25,.16,.6),(0,h*.25,.16,-.6),(0,h*.5,.18,0),(-.04,h*.62,.13,1.2),(.03,h*.72,.13,-.9))]
    top(-.45,-.45,.1,.12,mat('#5f8f3a',0,.8),(1.5,1,.4));mum(.5,-.5,.1,.18);mum(.62,-.42,.1,.28);otlar(rs,[(-.9,-.35),(.95,-.3),(0,-.72)])
def flama(x,y,z,h,c='#a8202c'):   # kurukafalı sancak
    uzuv((x,y,z),(x,y,z+h),.035,.03,KUT());uzuv((x-.3,y,z+h-.12),(x+.3,y,z+h-.12),.025,.025,KUT());kumas(lambda u,v:(x+(u-.5)*.52,y-.04-.04*sin(v*5+u*3),z+h-.14-.66*v+(.14*(abs((u*3)%1-.5)*2) if v>.9 else 0)),10,7,kum(c),.025);top(x,y-.11,z+h-.4,.1,KEM(),(1,.4,.95));kutu(x,y-.12,z+h-.51,.1,.04,.06,KEM(),.01);[top(x+q*.04,y-.15,z+h-.4,.028,IC(),(1,.5,1)) for q in(-1,1)];top(x,y,z+h+.03,.05,DEM())
def ates(x,y,rs,o=1):
    with grup(x,y,0,o=o):
        for i in range(8): a=i*pi/4;tas1(.26*sin(a),-.24*cos(a),.05,.085,'#6c7078',rs)
        for i in range(4): a=i*.8;uzuv((.2*cos(a),.2*sin(a),.06),(-.1*cos(a),-.1*sin(a),.2),.045,.04,KUT('#4a2f1c'))
        for a_,h,r in((0,.5,.13),(-.1,.34,.09),(.1,.38,.09)): dondur([(0,0),(r,.08),(r*.85,h*.4),(r*.35,h*.75),(0,h)],mat('#ff6a14',isik=3),(a_,-.02,.12),n=14);
        dondur([(0,0),(.07,.06),(.05,.18),(0,.3)],mat('#ffe27a',isik=6),(0,-.12,.13),n=12)
def kamA(rs):   # yırtık kara çadır
    k=kum('#3c3348');k2=kum('#8a1f2b')
    def yuz_(u,v,q): x=(u-.5)*1.9*v;return (x,(-.62*v if q<0 else .62*v),1.62*(1-v)**1.05+.03*sin(u*11)*v)
    for q in(-1,1): kumas(lambda u,v:yuz_(u,v,q) if not(q<0 and abs(u-.5)<.0) else yuz_(u,v,q),22,10,k,.035)
    for q in(-1,1): kumas(lambda u,v:(q*.95*v+.0*u,(u-.5)*1.24*v,1.62*(1-v)),8,8,k,.035);uzuv((q*.0,-.02,1.56),(q*.18,-.04,1.86),.035,.03,KUT())
    levha([(-.3,0),(.3,0),(.06,.92),(-.06,.92)],.03,mat('#0e0a12',0,1,kenar=0),(0,-.64,.02),(-.38,0,0));[kumas(lambda u,v:(q*(.05+.26*v+.13*u*v),-.14-.55*v-.07*u,1.02*(1-v)+.03),4,7,k2,.03) for q in(-1,1)]
    kumas(lambda u,v:((u-.5)*1.92,-.66-.01*v,.03+.13*(1-v)),16,2,k2,.03);[yama([(-.1,-.1),(.1,-.08),(.09,.1),(-.1,.09)],kum('#6b5f78'),y,z,x) for x,y,z in((.5,-.5,.34),(-.52,-.44,.5))];[uzuv((q*.95,-.66,.0),(q*1.05,-.78,.16),.025,.03,KUT()) for q in(-1,1)]
    flama(-.98,-.15,0,1.75);ates(.72,-.86,rs,.95);b=KEM();top(-.52,-.92,.11,.12,b,(1,1,.9));[top(-.52+q*.045,-1.03,.11,.03,IC()) for q in(-1,1)];kil([(-.28,-.98,.04),(-.08,-.94,.05)],[.035,.035],b);otlar(rs,[(-1.05,-.5),(1.08,-.3)])
def kamB(rs):   # kemikli savaş otağı
    k=kum('#5c2a2e');d=kum('#3a2430');dondur([(.82,0),(.86,.5),(.84,.72)],k,(0,.05,0),(1,.86,1),n=36,kal=.03);dondur([(.92,.68),(.72,1.0),(.36,1.3),(.1,1.46),(0,1.5)],d,(0,.05,0),(1,.86,1),n=36,dil=lambda a,z:1+.025*cos(a*14));kurk(.72,.85,.09,26,y=.05,s=.86);halka(0,.05,.3,.86,.035,mat('#c9973a',.5,.4),s=(1,.86,1),n=36)
    P=[(-.26,0),(-.26,.5),(0,.74),(.26,.5),(.26,0)];levha([(a*1.25,c*1.1) for a,c in P],.06,mat('#c9973a',.5,.4),(0,-.7,.02),bev=.015);levha(P,.07,mat('#0e0a12',0,1,kenar=0),(0,-.72,.02),bev=.01)
    b=KEM()
    for q in(-1,1): kil([(q*.5,-.72,.0),(q*.62,-.8,.55),(q*.46,-.82,1.0),(q*.16,-.82,1.22)],[.09,.085,.06,.012],b)
    with grup(0,-.4,1.52,o=.82): top(0,0,0,.3,b,(1,.95,.95));kutu(0,-.16,-.27,.24,.22,.14,b,.03);[top(q*.115,-.25,-.0,.085,IC(),(1,.5,1)) for q in(-1,1)];[top(q*.115,-.285,-.0,.045,mat('#ff4a1a',isik=5),(1,.5,1)) for q in(-1,1)];[kil([(q*.24,0,.12),(q*.5,0,.2),(q*.6,-.04,.5)],[.09,.07,.008],b) for q in(-1,1)]
    for q in(-1,1):   # meşale
        uzuv((q*1.0,-.62,0),(q*1.0,-.62,.8),.035,.035,KUT());dondur([(.06,0),(.12,.14)],DEM(),(q*1.0,-.62,.76),kal=.02,n=14);dondur([(0,0),(.1,.1),(.07,.25),(0,.46)],mat('#ff6a14',isik=3),(q*1.0,-.62,.84),n=14);top(q*1.0,-.7,.98,.05,mat('#ffe27a',isik=6),(1,1,1.8))
    [uzuv((x,-.98,0),(x+.06*(-1)**i,-1.1,.38),.045,.006,KUT()) for i,x in enumerate((-.66,-.48,.5,.68))];otlar(rs,[(-1.1,-.2),(1.12,-.25)])
def cukur(rx,ry,y=-.1):   # kazılmış çukur ve toprak
    dondur([(rx*.86,.015),(rx,.1),(rx*1.16,.07),(rx*1.34,0)],mat('#5f432a',0,.95,kenar=.2),(0,y,0),(1,ry/rx,1),n=34,dil=lambda a,z:1+.05*sin(a*5));dondur([(0,.02),(rx*.9,.03)],mat('#1e130b',0,1,kenar=0),(0,y,0),(1,ry/rx,1),n=30)
def kurek(x,y,rz=.2):
    with grup(x,y,0,r=(.18,rz,0)): uzuv((0,0,.2),(0,0,1.2),.035,.033,KUT('#9a6a3a'));kutu(0,0,1.24,.22,.05,.06,KUT('#9a6a3a'),.02);levha([(-.15,.3),(.15,.3),(.15,.05),(0,-.08),(-.15,.05)],.03,PAS('#9aa4b0'),bev=.01)
def paralar(rs,L): [dondur([(0,0),(.075,0),(.075,.028),(0,.028)],ALT(),(x,y,z),rot=(rs.uniform(-.4,.4),rs.uniform(-.4,.4),0),n=14,sub=0) for x,y,z in L]
def defA(rs):   # yarı gömülü sandık, kürek
    cukur(.78,.52)
    with grup(.0,.02,-.16,r=(.1,-.16,.2),o=.92): ES_.sandik(rs,TH('#8a4a24'),ALK(),ac=.9)
    for i in range(9): a=i*.7;top(.72*cos(a),-.1+.48*sin(a),.06,rs.uniform(.08,.15),mat(rs.choice(['#5f432a','#6b4a2e']),0,.95),(1.2,1,.7))
    kurek(.98,-.1,.22);paralar(rs,[(-.62,-.6,.05),(-.4,-.72,.02),(.3,-.72,.03),(.52,-.62,.05),(-.8,-.45,.08),(.05,-.66,.08)]);dondur([(0,-.09),(.085,0),(.055,.05),(0,.05)],mat('#e8304a',.1,.12,isik=.4),(-.2,-.66,.1),rot=(.4,.4,0),n=6,sub=0);otlar(rs,[(-1.05,-.3),(1.05,-.5)])
def defB(rs):   # kazı yeri: küpler, kazma, fener
    cukur(.84,.56);km=lambda c:mat(c,0,.6,kenar=.45,kir=.4)
    for x,y,rx,ry,o,c in((-.2,0,-.1,-.25,1.25,'#b5713a'),(.34,.06,.05,.35,1.0,'#a86432')):
        with grup(x,y,.02,r=(rx,ry,0),o=o): dondur([(0,0),(.14,0),(.28,.22),(.3,.42),(.2,.6),(.11,.68),(.12,.76),(.17,.8)],km(c),n=28);[halka(0,0,z,r,.02,TUR_(),n=28) for z,r in((.3,.3),(.5,.265))];[halka(q*.2,0,.66,.1,.024,km(c),(pi/2,0,0),n=16) for q in(-1,1)];[dondur([(0,0),(.07,0),(.07,.025),(0,.025)],ALT(),(.07*cos(i*1.3),.07*sin(i*1.3),.77+.02*(i%3)),rot=(.5*sin(i),.5*cos(i),0),n=12,sub=0) for i in range(8)]
    for i in range(10): a=i*.63;top(.8*cos(a),-.1+.52*sin(a),.06,rs.uniform(.08,.16),mat(rs.choice(['#5f432a','#6b4a2e']),0,.95),(1.2,1,.7))
    with grup(.9,-.25,0,r=(.1,-.35,0)): uzuv((0,0,.0),(0,0,.95),.04,.036,KUT('#9a6a3a'));kil([(-.42,0,.8),(-.2,0,.92),(0,0,.96),(.2,0,.92),(.42,0,.8)],[.008,.045,.06,.045,.008],PAS('#9aa4b0'))
    with grup(-.9,-.35,0): uzuv((0,0,0),(0,0,.95),.035,.03,KUT());uzuv((0,0,.92),(.24,-.04,.96),.022,.02,KUT());kutu(.22,-.04,.72,.16,.16,.22,mat('#ffd23a',isik=3),.03);[kutu(.22,-.04,z,.2,.2,.035,DEM(),.01) for z in(.6,.84)];halka(.22,-.04,.89,.04,.012,DEM(),(pi/2,0,0),n=12)
    paralar(rs,[(-.5,-.62,.04),(-.3,-.74,.02),(.2,-.7,.05),(.42,-.66,.05),(0,-.74,.02),(.62,-.5,.08)]);otlar(rs,[(-1.1,-.1),(1.1,-.5)])
LY=dict(kuyA=kuyA,kuyB=kuyB,sunA=sunA,sunB=sunB,kamA=kamA,kamB=kamB,defA=defA,defB=defB)
def kur(no):
    bas()
    with grup(r=(0,0,.3)): LY[no](random.Random(4))
    if no=='defA': bpy.ops.mesh.primitive_plane_add(size=12);bpy.context.object.is_holdout=True   # toprağın altında kalanı gizler
if __name__=='__main__':
    for no in NO.split(','):
        kur(no)
        if ORN=='blend': sahne(700);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        sahne(232 if ORN=='oyun' else 460);bpy.context.scene.cycles.samples=int(ORN) if ORN.isdigit() else 96;ciz(no)
