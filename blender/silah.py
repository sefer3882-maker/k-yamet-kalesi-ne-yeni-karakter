# Uçan silahlar: python silah.py <klasör> <ad+A|B,...> [örnek sayısı | oyun]   ör: okA,topuzB ya da sA / sB (hepsi)
# Hepsi sağa (+x) bakar, merkez (0,0,.98). A dövme demir ve ahşap, B altın işlemeli ve büyülü
import sys,os,random
from math import sqrt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import esya as E
from esya import *
DD=lambda:mat('#aab6c2',.75,.3,kenar=.7,kir=.2);KR=lambda:mat('#3d4450',.7,.38,kenar=.6);DERI=lambda:mat('#5a3620',0,.8,kenar=.3)
TAS_=lambda c:mat(c,0,.12,isik=.5);ISK=lambda c,g=2.2:mat(c,isik=g);TUY=lambda c:mat(c,0,.75,kenar=.4)
ENI=lambda:grup(0,0,.98,r=(0,pi/2,0))   # z ekseni sağa bakar
def iki(P,kal,m,**k): return levha(P,kal,m,**k)
def w_ok(B):
    with ENI():
        uzuv((0,0,-.6),(0,0,.5),.045,.045,mat('#7a2030',0,.5) if B else TH('#a8743e'));u=ALK() if B else DD()
        levha([(-.15,.38),(0,.5),(.15,.38),(.0,.84)],.07,mat('#ffe9a0',.3,.2,isik=.8) if B else u,bev=.02);halka(0,0,.44,.055,.022,AL() if B else DERI(),n=16)
        for a in(0,pi/2):
            for q in(-1,1): levha([(q*.03,-.34),(q*.19,-.5),(q*.19,-.78),(q*.03,-.62)],.03,TUY('#f2c23a' if B else '#e9e2d0') if a else TUY('#d23a3a' if B else '#b8392e'),rot=(0,0,a+.35),bev=.006)
        B and [halka(0,0,z,.05,.02,AL(),n=16) for z in(-.28,.2)]
def w_hancer(B):
    with grup(-.14,0,.98,r=(0,pi/2,0)):
        n=10;L=.86;P=[(.15*(1-.1*i/n if i<7 else (1-i/n)*3.0*.93),.02+L*i/n) for i in range(n+1)];P=[(max(a,.004),z) for a,z in P];Q=P+[(-a,z) for a,z in P[::-1]]
        levha(Q,.075,mat('#d8ecff',.5,.2,isik=.25) if B else DD(),bev=.03);kutu(0,-.045,.33,.03,.02,.5,ISK('#5ad0ff',2.5) if B else mat('#7f8c9a',.7,.3),.005)
        g=AL() if B else ALK();kil([(-.3,0,.1),(-.16,0,-.01),(0,0,0),(.16,0,-.01),(.3,0,.1)],[.05,.05,.07,.05,.05],g);uzuv((0,0,0),(0,0,-.42),.06,.055,mat('#20407a',0,.5) if B else DERI());[halka(0,0,-.1-.09*i,.06,.016,g,n=14) for i in range(4)];top(0,0,-.5,.1,g);B and [top(0,-.08,0,.06,TAS_('#e8203a')),top(0,-.08,-.5,.05,TAS_('#e8203a'))]
def w_balta(B):
    with grup(0,0,.98,r=(0,.35,0)):
        uzuv((0,0,-.78),(0,0,.66),.055,.06,mat('#3a2030',0,.5) if B else TH('#8a5a30'));m=mat('#c8d8ea',.6,.2,isik=.1) if B else DD();g=AL() if B else KR()
        for q in((1,-1) if B else(1,)): levha([(q*.05,.3),(q*.2,.24),(q*.46,-.0),(q*.58,.2),(q*.61,.42),(q*.56,.64),(q*.42,.84),(q*.2,.58),(q*.05,.52)],.1,m,bev=.035);levha([(q*.5,.04),(q*.6,.2),(q*.64,.42),(q*.59,.66),(q*.45,.84),(q*.55,.62),(q*.57,.42),(q*.54,.22)],.05,ISK('#ff5a2a',1.6) if B else mat('#eef4fa',.5,.15),bev=.008)
        kutu(0,0,.41,.19,.17,.3,g,.03);[halka(0,0,z,.065,.02,g,n=16) for z in(-.7,-.1,.16)];top(0,0,-.8,.085,g)
        if B: top(0,-.11,.41,.07,TAS_('#ff3a2a'))
        else: dondur([(.07,0),(.085,.06),(0,.24)],g,(-.09,0,.41),rot=(0,-pi/2,0),n=12);[halka(0,0,-.55+.07*i,.06,.022,DERI(),n=14) for i in range(5)]
def w_hilal(B):   # dönen hançer: üç ağızlı çark
    with grup(0,0,.98):
        m=mat('#d8ecff',.5,.2,isik=.2) if B else DD();g=AL() if B else KR()
        for k in range(3):
            a=k*2*pi/3;c,s=cos(a),sin(a);P=[(.08,.1),(.3,.2),(.52,.1),(.74,-.2),(.6,-.06),(.42,.0),(.24,-.04),(.1,-.1)];R=lambda L:[(x*c-z*s,x*s+z*c) for x,z in L];levha(R(P),.08,m,bev=.025);levha(R([(.3,.2),(.52,.1),(.74,-.2),(.54,.14),(.32,.25)]),.05,ISK('#5ad0ff') if B else mat('#f2f7fc',.5,.15),bev=.006)
        dondur([(0,-.1),(.15,-.1),(.19,0),(.15,.1),(0,.1)],g,rot=(pi/2,0,0),n=24);top(0,-.1,0,.085,TAS_('#e8203a') if B else ALK())
def w_mizrak(B):
    with ENI():
        uzuv((0,0,-.84),(0,0,.42),.033,.036,mat('#6a1f2c',0,.5) if B else TH('#9a6434'));g=AL() if B else KR();halka(0,0,.42,.045,.025,g,n=16);dondur([(.05,0),(.065,.06),(.035,.12)],g,(0,0,.38),n=16)
        levha([(0,.86),(.09,.64),(.07,.52),(.025,.48),(-.025,.48),(-.07,.52),(-.09,.64)],.05,mat('#ffe9a0',.3,.2,isik=.9) if B else DD(),bev=.018)
        if B: [kil([(q*.03,0,.46),(q*.16,0,.5),(q*.17,0,.66)],[.025,.025,.005],g) for q in(-1,1)];[halka(0,0,z,.038,.016,g,n=14) for z in(-.8,-.5,-.1,.2)]
        else: [kil([(.03*cos(a),.03*sin(a),.38),(.1*cos(a),.1*sin(a),.26),(.07*cos(a),.07*sin(a),.12)],[.03,.03,.005],TUY('#b8281f')) for a in(0,1.3,2.5,3.8,5)];[halka(0,0,z,.038,.016,DERI(),n=14) for z in(-.3,-.26,-.22)]
def w_buz(B):
    b=mat('#8fdcff',.0,.08,isik=.35,kenar=1,derin=.3);h=mat('#e8faff',0,.1,isik=.8)
    with ENI():
        if B:
            dondur([(0,-.72),(.12,-.3),(.24,.1),(.14,.5),(0,.84)],b,n=6,sub=0);[dondur([(0,-.3),(.1,0),(0,.42)],h,(.2*cos(a),.2*sin(a),-.18),rot=(-.5*sin(a),.5*cos(a),0),n=5,sub=0) for a in(.3,1.9,3.4,5)];halka(0,0,.1,.25,.03,AL(),n=28)
        else:
            for x,y,r,L,o,k in((0,0,.16,1.0,0,b),(.14,-.05,.1,.66,-.16,h),(-.15,-.04,.1,.6,-.2,b),(.03,-.17,.08,.5,-.1,h)): dondur([(0,-L*.55),(r*.7,-L*.4),(r,0),(r*.7,L*.4),(0,L*.78)],k,(x,y,o),n=6,sub=0)
def w_topuz(B):
    m=mat('#6a2430',.5,.32,kenar=.6) if B else KR();d=AL() if B else DD();rs=random.Random(2)
    with grup(0,0,.98):
        top(0,0,0,.44,m)
        for i in range(22):
            z=1-2*(i+.5)/22;a=i*2.39996;r=sqrt(1-z*z);n=V((r*cos(a),r*sin(a),z))
            if n.y<.35:
                with grup(*(n*.41),mx=yon(n)): dondur([(.1,0),(.085,.06),(0,.33)],d,n=10,sub=0)
        halka(0,-.02,0,.445,.035,ISK('#ff7a2a',1.8) if B else DD(),(.25,.5,0),n=36)
def w_zincir(B):
    with ENI(): [halka(0,0,-.56+.28*i,.12,.045,AL() if B else DD(),(pi/2,0,0) if i%2 else (pi/2,0,pi/2),(1,1,1.55) if 0 else (1,1.5,1),n=20) for i in range(5)]
def w_tespih(B):
    with grup(0,0,.98):
        if B: top(0,0,0,.44,mat('#1f9a78',0,.15,isik=.25,derin=.4));halka(0,0,0,.45,.05,AL(),(.2,0,0),n=32);levha([(.2*(1 if i%2 else .5)*sin(i*pi/8),.2*(1 if i%2 else .5)*cos(i*pi/8)) for i in range(16)],.05,ISK('#fff0a0',1.8),(0,-.43,.05),(-.1,0,0),.006);[dondur([(.13,-.07),(.16,0),(.13,.07),(0,.07)],AL(),(q*.45,0,0),rot=(0,q*pi/2,0),n=18) for q in(-1,1)]
        else: top(0,0,0,.44,mat('#b5762f',0,.22,kenar=.3,kir=.25));[halka(0,0,z,r,.02,mat('#6a3c16',0,.5),n=32) for z,r in((.16,.41),(-.16,.41))];top(-.15,-.36,.2,.07,mat('#ffe2b0',0,.2,isik=.3),(1.3,.3,.8))
def w_sise(B):
    with grup(0,0,.9,r=(0,.35,0)):
        c=CAM('#7fe03a',.55)
        if B: dondur([(0,-.44),(.2,-.44),(.42,-.1),(.3,.14),(.13,.28),(.12,.46),(.17,.5)],c,n=8,sub=0);halka(0,0,-.1,.41,.035,AL(),n=30);[uzuv((.41*sin(a),-.41*cos(a),-.1),(.19*sin(a),-.19*cos(a),-.45),.028,.03,AL()) for a in(-1,0,1)];top(0,0,.58,.13,AL());top(0,-.12,.6,.05,TAS_('#e8203a'))
        else: dondur([(0,-.42),(.28,-.42),(.43,-.2),(.4,.04),(.17,.24),(.13,.46),(.18,.5)],c,n=28);uzuv((0,0,.44),(0,0,.6),.11,.12,TH('#a87a44'));halka(0,0,.29,.16,.035,mat('#c9a46a',0,.8),n=20);b=mat('#efe6cf',0,.6,derin=.5);top(0,-.43,-.1,.13,b,(1,.3,.95));[top(q*.05,-.475,-.1,.035,mat('#120a08',0,.9),(1,.5,1)) for q in(-1,1)]
def w_tuzak(B):   # ayı kapanı, açık
    m=AL() if B else KR();d=mat('#d8ecff',.5,.2) if B else DD()
    with grup(0,0,.85,r=(.35,0,0)):
        halka(0,0,0,.62,.06,m,s=(1,.9,1),n=40)
        for i in range(16): a=i*pi/8+.2;dondur([(.085,0),(.06,.1),(0,.3)],d,(.62*cos(a),.56*sin(a),.02),rot=(.35*sin(a),-.35*cos(a),0),n=6,sub=0)
        dondur([(0,0),(.24,0),(.24,.05),(0,.07)],ISK('#ff4a3a',1.4) if B else mat('#9a2a20',.3,.5),n=24);[uzuv((q*.24,0,.02),(q*.6,0,.02),.04,.04,m) for q in(-1,1)];[kutu(q*.66,0,.03,.16,.24,.14,m,.03) for q in(-1,1)]
def w_gulle(B):
    rs=random.Random(5)
    with grup(0,0,.98):
        if B: top(0,0,0,.45,mat('#3a3040',.1,.6,kenar=.5));[kil([(.45*sin(a)*cos(e),-.45*cos(a)*cos(e),.45*sin(e)),(.46*sin(a+.25)*cos(e+.2),-.46*cos(a+.25)*cos(e+.2),.46*sin(e+.2)),(.46*sin(a+.35)*cos(e+.55),-.46*cos(a+.35)*cos(e+.55),.46*sin(e+.55))],[.012,.035,.01],ISK('#ff8a2a',3)) for a,e in((-.8,-.5),(-.2,.1),(.3,-.7),(.6,.2),(-.9,.3))]
        else: tas1(0,0,-.2,.47,'#8a8f98',rs,(1,1,.95))
def w_ates(B):   # kor ve geriye savrulan alev
    a=['#ff5a1a','#ff8a1f','#ffc23a','#fff3b8'] if not B else ['#d8201a','#ff5a1a','#ffb02a','#fff8d0'];rs=random.Random(3)
    with grup(0,0,.98):
        for i in range(11):
            y=i*2*pi/11;r=.24;u=rs.uniform(.6,.98);c=a[0] if i%2 else a[1];kil([(.16,r*.8*cos(y),r*sin(y)),(-.16,r*1.2*cos(y),r*1.25*sin(y)),(-.5,r*.75*cos(y+.4),r*.8*sin(y+.4)),(-u+.12,r*.3*cos(y+.7),r*.45*sin(y+.7))],[.12,.17,.1,.005],mat(c,0,.6,isik=1.1))
        for i in range(6): y=i*pi/3;kil([(.2,-.3+.02*i,.1*sin(y)),(-.1,-.34,.17*sin(y)),(-.5,-.22,.12*sin(y+.6))],[.09,.1,.005],mat(a[2],0,.6,isik=1.5))
        top(.2,0,0,.34,mat(a[1],0,.5,isik=1.3));top(.25,-.2,.02,.22,ISK(a[3],2.4))
def w_kilic(B):   # Selçuklu kılıcı, sol uçta kabza
    with grup(-.53,0,.98,r=(0,pi/2,0)): Q.kilic(1.24,.13,.12,tas='#e8203a' if B else '#1fa0a0');B and levha([(.13,.25),(.16,.25),(.19,.7),(.2,1.1),(.14,1.3),(.15,.9),(.13,.5)],.04,ISK('#ffd24a',2),bev=.006)
def w_kursun(B):
    with grup(0,0,.98): top(0,0,0,.42,AL() if B else KR());B and halka(0,0,0,.43,.04,ISK('#ff8a2a',2),(.3,.3,0))
SL=['ok','hancer','balta','hilal','mizrak','buz','topuz','zincir','tespih','sise','tuzak','gulle','ates','kilic','kursun']
PX=dict(kilic=176,ok=128,mizrak=176,balta=128,ates=128,topuz=112,zincir=72,tespih=72,kursun=56)
if __name__=='__main__':
    for no in [n for q in NO.split(',') for n in([e+q[-1] for e in SL] if q in('sA','sB') else [q])]:
        bas();globals()['w_'+no[:-1]](no[-1]=='B');esahne(PX.get(no[:-1],104) if ORN=='oyun' else 220);bpy.context.scene.cycles.samples=int(ORN) if ORN.isdigit() else 96;ciz(no)
