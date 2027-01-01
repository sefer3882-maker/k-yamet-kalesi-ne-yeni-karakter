# Kale Ovası kalesi seçenekleri: python kale.py <klasör> <1|2|3|4> [örnek sayısı | blend | oyun]
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
TAS=lambda c='#b8aea0':mat(c,0,.85,kenar=.5,kir=.35,derin=.35)
TAH=lambda c='#7a5230':mat(c,0,.75,kenar=.4,kir=.4);DEM=lambda:mat('#3a3c44',.7,.45);ISIK=lambda:mat('#ffc24a',isik=3.2)
def tugla(f,n,c,rs,b=(.17,.05,.085)):   # yüzeye gömülü, hafif çıkık taşlar; f(rs)->(x,y,z,dönüş)
    Y=[]
    for i in range(n):
        for _ in range(12):
            x,y,z,a=f(rs)
            if all(abs(z-q[2])>.1 or math.hypot(x-q[0],y-q[1])>.22 for q in Y): break
        else: continue
        Y.append((x,y,z));kutu(x,y,z,b[0]*rs.uniform(.7,1.15),b[1],b[2]*rs.uniform(.85,1.1),TAS(rs.choice(c)),.018,(0,0,a))
def kemer(x,y,z,w,h,m,d=.1,sivri=0,rot=0):   # kemerli açıklık levhası
    P=[(-w/2,0)]+[(-w/2*cos(t*pi/2/6)**(1 if not sivri else .8),h-w/2*(1+sivri)+w/2*(1+sivri)*sin(t*pi/2/6)) for t in range(6)]+[(0,h)]+[(w/2*cos(t*pi/2/6)**(1 if not sivri else .8),h-w/2*(1+sivri)+w/2*(1+sivri)*sin(t*pi/2/6)) for t in range(5,-1,-1)]+[(w/2,0)]
    levha(P,d,m,(x,y,z),(0,0,rot),.015)
def pencere(x,y,z,w=.13,h=.3,rot=0,c='#8a8074',sv=0): kemer(x,y,z-.03,w*1.55,h*1.25,TAS(c),.07,sv,rot);kemer(x+.025*sin(rot),y-.025*cos(rot),z,w,h,ISIK(),.07,sv,rot);kutu(x+.07*sin(rot),y-.07*cos(rot),z+h*.45,.02,.02,h*.9,DEM(),.004,(0,0,rot))
def kule(x,y,r,h,c,ck,rs,n=36,alt=1.12,tas=26,sek=0,mazgal=1,dr=1.16):
    m=TAS(c);dondur([(0,0),(r*alt,0),(r*alt,.08),(r*1.03,.3),(r,.5),(r*.97,h-.16),(r*dr,h-.02),(r*dr,h+.12),(r*dr*.86,h+.12),(r*dr*.86,h+.02),(0,h+.02)],m,(x,y,0),n=sek or n,sub=0 if sek else 1)
    def f(q): a=q.uniform(-1.25,1.25);z=q.uniform(.14,h-.3);R=r*(1.0 if z>.45 else 1.05)*.985;return x+R*sin(a),y-R*cos(a),z,a
    tugla(f,tas,ck,rs)
    if mazgal:
        for i in range(10): a=2*pi*(i+.5)/10;kutu(x+r*dr*.94*sin(a),y-r*dr*.94*cos(a),h+.19,r*.36,.085,.16,m,.025,(0,0,a))
def kiremit(x,y,z,r,h,c,c2,n=14,kat=6,ic=.0,sek=0):   # kat kat kiremitli külah
    for k in range(kat):
        t=k/kat;t2=(k+1)/kat;R=lambda u:r*((1-u)**(1+ic));dondur([(R(t)*1.06,z+h*t-.035),(R(t)*1.07,z+h*t),(max(.01,R(t2)),z+h*t2+.01)],mat(c if k%2 else c2,0,.6,kenar=.45,kir=.3),(x,y,0),n=sek or n*2,sub=0,dil=(lambda a,zz:1+.022*cos(a*n)) if not sek else None)
def bayrak(x,y,z,c,h=.55,w=.5,ters=1,sus=None):
    uzuv((x,y,z),(x,y,z+h),.018,.014,TAH('#4a3220'));top(x,y,z+h+.03,.035,ALT());kumas(lambda u,v:(x+ters*w*u,y+.05*sin(u*5+.5),z+h-.02-.26*v*(1-.45*u)-.05*u+.03*sin(u*5)),10,4,kum(c),.02)
def sur(x0,x1,y,h,c,ck,rs,kal=.3,tas=18,dis=7):
    m=TAS(c);w=x1-x0;cx=(x0+x1)/2;kutu(cx,y,h/2,w,kal,h,m,.03);kutu(cx,y,.06,w,kal+.1,.14,m,.03);kutu(cx,y-.02,h-.02,w,kal+.1,.07,m,.02);tugla(lambda q:(q.uniform(x0+.1,x1-.1),y-kal/2+.005,q.uniform(.18,h-.14),0),tas,ck,rs)
    for i in range(dis): kutu(x0+w*(i+.5)/dis,y-kal/2+.03,h+.1,w/dis*.58,.12,.2,m,.025)
def kapi(y,w,h,c,sivri=0,izgara=1):
    kemer(0,y,0,w*1.42,h*1.2,TAS(c),.16,sivri)
    kemer(0,y-.05,0,w,h,mat('#1a100a',0,.9,kenar=0),.1,sivri)
    if izgara:
        for i in range(5): x=(i-2)*w*.19;hh=h*.97-abs(x)*.55;kutu(x,y-.12,hh/2+.06,.045,.04,hh-.06,TAH(),.01);[top(x,y-.15,z,.02,DEM()) for z in(.18,.45)]
        for z in(.18,.45,.68): kutu(0,y-.115,z,w*.96 if z<.6 else w*.7,.035,.045,DEM(),.01)
def mesale(x,y,z): uzuv((x,y,z-.12),(x,y-.05,z+.05),.02,.028,TAH('#4a3220'));top(x,y-.05,z+.1,.055,mat('#ff7a1a',isik=5),(1,1,1.5));top(x,y-.06,z+.12,.032,mat('#ffe27a',isik=7),(1,1,1.6))
def taslar(rs,c,n=12,gen=1.75):
    for i in range(n): x=rs.uniform(-gen,gen);abs(x)>.5 and top(x,-.75-rs.uniform(0,.3)+.16*abs(x),.03,rs.uniform(.05,.12),TAS(rs.choice(c)),(1.2,1,.7),(0,0,rs.uniform(0,3)))
def cim(rs,n=20,gen=1.8):
    for i in range(n):
        x=rs.uniform(-gen,gen);y=-.72+.1*abs(x)-rs.uniform(0,.25)
        if abs(x)>.45: [kil([(x+.02*j,y,0),(x+.05*j,y-.02,.09),(x+.1*j,y-.03,.13+.03*rs.random())],[.018,.014,.003],mat(rs.choice(['#5f8f3a','#4a7a32']),0,.8)) for j in(-1,0,1)]
def yol(c): [top((i%3-1)*.24+.05*(i%2),-.85-.16*(i//3),0,.12,TAS(c),(1,.7,.25)) for i in range(6)]
def k1(rs):   # kızıl kuleler
    c='#b9afa1';ck=['#a2988a','#cabfae','#958b7e'];kat=('#c22d1e','#d8402a')
    kutu(0,.35,1.15,1.25,.95,2.3,TAS(c),.05);tugla(lambda q:(q.uniform(-.55,.55),-.125,q.uniform(1.2,2.1),0),9,ck,rs)
    kutu(0,.35,2.27,1.4,1.1,.09,TAS(c),.02);[kutu(-.56+.28*i,-.14,2.4,.17,.13,.2,TAS(c),.025) for i in range(5)]
    sur(-1.2,1.2,-.2,1.2,c,ck,rs,tas=14,dis=8);kapi(-.38,.62,.78,'#8d8376')
    for s in(-1,1): kule(s*1.28,-.25,.42,1.95,c,ck,rs,mazgal=0);kiremit(s*1.28,-.25,2.12,.56,1.0,*kat);bayrak(s*1.28,-.25,3.08,'#f0b12c',ters=1);pencere(s*1.28,-.67,1.25);pencere(s*.27,-.135,1.6)
    kutu(0,.35,2.3,.01,.01,.01,TAS(c));kule(0,.45,.34,2.95,c,ck,rs,tas=6,mazgal=0);kiremit(0,.45,3.1,.46,.75,*kat);bayrak(0,.45,3.82,'#f0b12c',.45,.42);pencere(0,.11,2.55,.12,.24)
    for s in(-1,1): mesale(s*.56,-.42,.75);None
    kumas(lambda u,v:(-.13+.26*u,-.16-.015*sin(v*5),2.05-.62*v-(.1*(1-abs(2*u-1)) if v>.9 else 0)),6,8,kum('#2452b8'),.02);top(0,-.19,1.78,.07,ALT(),(1,.4,1))
    taslar(rs,ck);cim(rs);yol('#9a8f80')
def k2(rs):   # Selçuklu kalesi: kümbet çatılar, sivri kemerli taç kapı
    c='#d2b385';ck=['#bd9c6c','#e2c79c','#b08f60'];t=mat('#17a09a',0,.3,kenar=.4,kir=.15);a=ALT();kat=('#128c88','#1fb0a8')
    kutu(0,.35,1.0,1.5,.95,2.0,TAS(c),.05);sur(-1.2,1.2,-.2,1.15,c,ck,rs,tas=14,dis=9)
    dondur([(.5,0),(.5,.55),(.46,.6),(.58,.66),(.58,.72)],TAS(c),(0,.35,2.0),n=8,sub=0,kal=.06);kiremit(0,.35,2.7,.64,1.0,*kat,sek=8,kat=5);top(0,.35,3.76,.06,a);uzuv((0,.35,3.78),(0,.35,3.95),.022,.018,a);levha([(.1*(1 if i%2 else .48)*sin(i*pi/8),.1*(1 if i%2 else .48)*cos(i*pi/8)) for i in range(16)],.03,a,(0,.35,4.03),bev=.006);[pencere(.48*sin(q),.35-.48*cos(q),2.12,.12,.32,q,sv=.3) for q in(-.785,0,.785)]
    for s in(-1,1):
        kule(s*1.3,-.25,.42,1.9,c,ck,rs,sek=8,mazgal=0,tas=14,dr=1.2);kiremit(s*1.3,-.25,2.02,.55,1.05,*kat,sek=8,kat=5);top(s*1.3,-.25,3.12,.05,a);bayrak(s*1.3,-.25,3.1,'#c4211a',.42,.44);pencere(s*1.3,-.65,1.15,.13,.34,sv=.3);halka(s*1.3,-.25,1.68,.43,.035,t,n=8,rot=(0,0,pi/8));halka(s*1.3,-.25,.62,.43,.03,t,n=8,rot=(0,0,pi/8))
        mesale(s*.66,-.5,.7)
    # taç kapı
    kutu(0,-.36,.85,1.06,.32,1.7,TAS('#e0c496'),.03);kutu(0,-.4,1.72,1.16,.4,.1,TAS('#e0c496'),.02)
    for s in(-1,1): kutu(s*.45,-.535,.82,.09,.03,1.5,t,.01);[kutu(s*.45,-.555,.2+.22*i,.05,.02,.05,a,.008,(0,.785,0)) for i in range(7)]
    kutu(0,-.535,1.56,.98,.03,.1,t,.01)
    for q in(0,pi/4): kutu(0,-.54-.006*(q>0),1.32,.21,.03,.21,mat('#ffc038',.5,.36,derin=.8),.008,(0,q,0))
    top(0,-.57,1.32,.075,mat('#c4211a',0,.3),(1,.5,1));kapi(-.52,.5,.98,'#c9aa78',.5)
    [kutu(-.5+.25*i,-.5,1.84,.13,.12,.16,TAS('#e0c496'),.02) for i in range(5)]
    taslar(rs,ck);cim(rs,14);yol('#b89c70')
def k3(rs):   # taş hisar: köşeli, ağır, ahşap galerili
    c='#8f949c';ck=['#7b8088','#a3a8b0','#6e737c'];ah='#70482a'
    kutu(0,.4,1.4,1.5,1.0,2.8,TAS(c),.05);tugla(lambda q:(q.uniform(-.65,.65),-.1,q.uniform(1.25,2.3),0),14,ck,rs)
    kutu(0,.33,2.62,1.72,1.2,.5,TAH(ah),.03);[kutu(-.8+.2*i,-.28,2.62,.03,.03,.5,TAH('#4a2f1a'),.005) for i in range(9)];[kutu(-.6+.4*i,-.285,2.66,.12,.03,.17,ISIK(),.01) for i in range(4)];[uzuv((x,-.1,2.1),(x,-.26,2.4),.04,.04,TAH('#4a2f1a')) for x in(-.7,-.25,.25,.7)]
    for s in(-1,1): kumas(lambda u,v:((u-.5)*1.9,.33+s*.7*v,3.4-.58*v),10,5,TAH('#5a3a20'),.05);s<0 and [[kutu((i-4.5)*.197+(.05 if k%2 else -.05),.33-.1-.125*k,3.35-.1*k,.18,.19,.045,TAH(rs.choice(['#a86a3a','#8f5630','#b97c48'])),.015,(.68,rs.uniform(-.03,.03),0)) for i in range(10)] for k in range(6)];None
    uzuv((-1.0,.33,3.43),(1.0,.33,3.43),.05,.05,TAH('#4a2f1a'));bayrak(.0,.33,3.45,'#c4211a',.6,.6)
    sur(-1.2,1.2,-.25,1.25,c,ck,rs,.36,16,7);kapi(-.45,.66,.82,'#6e737c')
    for s in(-1,1):
        kutu(s*1.32,-.25,1.0,.82,.82,2.0,TAS(c),.05);kutu(s*1.32,-.25,.1,.94,.94,.22,TAS(c),.04);tugla(lambda q:(s*1.32+q.uniform(-.32,.32),-.665,q.uniform(.3,1.75),0),13,ck,rs)
        kutu(s*1.32,-.25,1.98,.94,.94,.1,TAS(c),.02);[kutu(s*1.32-.38+.253*i,-.69,2.13,.15,.13,.22,TAS(c),.025) for i in range(4)];[kutu(s*1.32+q*.4,-.69+.3*i,2.13,.13,.15,.22,TAS(c),.025) for q in(-1,1) for i in(1,2)]
        pencere(s*1.32,-.665,1.15,.1,.36);mesale(s*.58,-.5,.85);mesale(s*1.32,-.3,2.2)
        # mancınık ve kalkanlar
        for i in(-1,1): 
            with grup(s*1.32+i*.2,-.7,.72,r=(pi/2,0,0),o=.3): dondur([(0,.13),(.25,.1),(.42,.03),(.45,0)],mat('#b02318' if i<0 else '#2452b8',0,.5),n=24);halka(0,0,0,.45,.05,CEL(),n=24)
    kumas(lambda u,v:(-.2+.4*u,-.14-.015*sin(v*5),2.28-.72*v-(.12*(1-abs(2*u-1)) if v>.9 else 0)),6,8,kum('#b02318'),.02);levha([(-.1,0),(.1,0),(.13,.17),(.055,.09),(0,.2),(-.055,.09),(-.13,.17)],.03,mat('#ffc038',.5,.36,derin=.8),(0,-.19,1.82))
    taslar(rs,ck,16);cim(rs,12);yol('#7b8088')
def k4(rs):   # masal kalesi: mavi sivri kuleler, sarmaşık
    c='#d8d0c0';ck=['#c2b9a8','#e8e0d0','#b5ab99'];kat=('#2450a0','#3468c0')
    kutu(0,.35,1.0,1.5,.9,2.0,TAS(c),.05);sur(-1.2,1.2,-.2,1.1,c,ck,rs,tas=12,dis=8);kapi(-.38,.6,.78,'#a89e8c')
    for x,y,r,h,rr,hh in((-1.3,-.25,.38,1.75,.52,1.15),(1.3,-.25,.38,2.05,.52,1.25),(-.55,.2,.27,2.5,.38,.95),(.62,.3,.24,2.25,.35,.85),(.05,.45,.36,2.9,.5,1.25)):
        kule(x,y,r,h,c,ck,rs,tas=int(r*40),mazgal=0);kiremit(x,y,h+.16,rr,hh,*kat,ic=.35);top(x,y,h+hh+.17,.045,ALT());pencere(x,y-r,h-.62,.12,.28,c='#a89e8c',sv=.3)
    bayrak(.05,.45,4.3,'#f0b12c',.35,.42);bayrak(1.3,-.25,3.45,'#c4211a',.35,.4);bayrak(-1.3,-.25,3.05,'#c4211a',.35,.4)
    halka(0,-.17,1.62,.2,.035,ALT(),(pi/2,0,0),n=28);top(0,-.15,1.62,.19,mat('#4ab8ff',isik=.9),(1,.25,1));[uzuv((0,-.2,1.62),(.19*sin(i*pi/3),-.2,1.62+.19*cos(i*pi/3)),.012,.012,ALT()) for i in range(6)]
    for s,x0,z1 in((-1,-1.3,1.25),(1,.75,.95)):
        for i in range(46): z=rs.uniform(.05,z1);x=x0+rs.gauss(0,.13+.1*(1-z/z1));y=(-.25-.39*max(.2,1-((x-x0)/.4)**2)**.5) if s<0 else -.38;top(x,y-.02,z,rs.uniform(.045,.085),mat(rs.choice(['#4f9a3a','#3a7a2c','#6ab84a']),0,.7),(1,.5,.9))
        [top(x0+rs.gauss(0,.15),(-.66 if s<0 else -.43),rs.uniform(.2,z1*.9),.035,mat('#ff8ab0',0,.5)) for _ in range(6)]
    for s in(-1,1): mesale(s*.55,-.42,.72)
    taslar(rs,ck,8);cim(rs,26);yol('#c2b9a8')
T={'1':k1,'2':k2,'3':k3,'4':k4}
def kamera(px):   # kaleyi kareye sığdır
    sahne(px);s=bpy.context.scene;o=s.camera;o.data.ortho_scale=5.4;a=.4;m=V((0,0,2.18));o.location=m+V((0,-cos(a),sin(a)))*20
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None
    with grup(r=(0,0,0)): T[NO](random.Random(7))
    if ORN=='blend': kamera(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,'kale-%s.blend'%NO)),compress=True);sys.exit()
    if ORN=='oyun': kamera(480);bpy.context.scene.cycles.samples=80;bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),'kale%s.png'%NO);bpy.ops.render.render(write_still=True);sys.exit()
    kamera(700);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),'k%s.png'%NO);bpy.ops.render.render(write_still=True)
