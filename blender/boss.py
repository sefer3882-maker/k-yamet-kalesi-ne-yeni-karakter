# Kale Ovası bossları: python boss.py <klasör> <krA,krB,kdA,kdB> [örnek sayısı | blend | oyun]
# krA şişman kral, krB zırhlı ölü hükümdar, kdA koçbaşı taşıyan dev, kdB kuşatma golemi
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, dalga as DL
from dalga import *
TASM=lambda c='#7c828c':mat(c,0,.85,kenar=.5,kir=.4,derin=.45);KUT=lambda c='#7a4e2a':mat(c,0,.75,kenar=.5,kir=.5,derin=.45);KOYU=lambda:mat('#3a3f49',.65,.45,kenar=.6,kir=.35)
def tac(r,z,n=8,h=.26,m=None,tas='#d8202f',yy=.95,y=0,c=1):   # sivri uçlu taç
    m=m or ALT();dondur([(r,-.07),(r*1.02,.0),(r*1.05,.1)],m,(0,y,z),(1,yy,1),kal=.05,n=32);[halka(0,y,z+q,r*1.03,.03,m,s=(1,yy,1)) for q in(-.07,.07)]
    for i in range(n):
        a=2*pi*i/n;H=h*(1.35 if i==0 else 1 if i%2==0 else .72)
        with grup(r*1.05*sin(a),y-yy*r*1.05*cos(a),z+.08,r=(0,0,a)): levha([(-.1,0),(.1,0),(.05,H*.55),(0,H),(-.05,H*.55)],.045,m,(0,0,0),(.16,0,0));top(0,-.05,H+.03,.042,m)
        i%2==0 and top(r*1.09*sin(a),y-yy*r*1.09*cos(a),z,.055,mat(tas if i%4==0 else '#2f8ae0',0,.15,isik=.5))
def cubbe(m,ic,s,uz=1.15,w0=.5,w1=.95,z0=1.24,y0=.28,n=6):   # yere kadar inen yırtık pelerin
    kumas(lambda u,v:((u-.5)*2*(w0+(w1-w0)*v),y0+.42*v-.5*(abs(u-.5)*2)**2*(.75-.2*v)+.05*sin(u*13)*v+.05*s*v,z0-uz*v+(.13*(abs((u*n)%1-.5)*2) if v>.92 else 0)),30,8,m,.05)
    kumas(lambda u,v:((u-.5)*2*(w0+(w1-w0)*v)*.96,y0-.06+.42*v-.5*(abs(u-.5)*2)**2*(.75-.2*v)+.05*sin(u*13)*v+.05*s*v,z0-.02-uz*.97*v),24,6,ic,.03)
def as_kurk(z,r,k,y=0,yy=.85): kurk(z,r,k,20,y=y,c='#efe6d2');[top((r+k*.6)*sin(a),y-yy*(r+k*.6)*cos(a),z+.02+.03*(i%2),.03,mat('#1c1614',0,.9),(1,.7,1.4)) for i,a in enumerate([-2.5+.56*j for j in range(10)])]
def asa(): # kafataslı kral asası, ucu +z
    a=ALT();uzuv((0,0,-.75),(0,0,.72),.045,.04,KUT('#5a3420'));[halka(0,0,z,.055,.025,a,n=14) for z in(-.7,-.2,.25,.7)];top(0,0,-.78,.07,a)
    with grup(0,0,.98,o=.62): top(0,0,0,.42,KEM(),(.95,.95,1));[top(q*.16,-.34,0,.12,IC(),(1,.5,1)) for q in(-1,1)];[top(q*.16,-.39,0,.07,mat('#7dff5a',isik=5),(1,.5,1)) for q in(-1,1)];kutu(0,-.25,-.4,.34,.25,.16,KEM(),.04);[kutu(x,-.385,-.4,.02,.02,.14,IC(),.004) for x in(-.08,0,.08)]
    for i in range(5): a_=2*pi*i/5;kil([(.06*cos(a_),.06*sin(a_),.72),(.24*cos(a_),.24*sin(a_),.82),(.27*cos(a_),.27*sin(a_),1.05)],[.04,.035,.005],a)
def krA(s,p):   # şişman zombi kral
    t=ten('#8fbf6a');g=kum('#6b2f7a');v=p=='v';al=ALT()
    bacaklar(t,kum('#3a1a44'),mat('#5a2f1c',0,.6),s,'d' if abs(s)<.5 else '1',1.2,.27)
    with grup(0,0,.03*abs(s),r=(.04 if not v else -.05,0,.07*s)):
        cubbe(g,kum('#3a1a44'),s,w0=.62,w1=1.1,z0=1.3,y0=.42)
        dondur([(0,.48),(.44,.5),(.62,.64),(.68,.86),(.6,1.08),(.46,1.24),(.2,1.34)],g,s=(1,.84,1),n=36);top(0,-.33,.86,.44,t,(1.08,.72,.95));top(0,-.655,.8,.035,IC(),(1,.5,1.2));dikis(.2,-.6,.98,.26,(.2,.4,.4))
        for q in(-1,1): kumas(lambda u,w:(q*(.16+.36*sin(w*pi*.85)+.1*u),-.42-.24*sin(w*pi)*(1-.15*u)+.04*u,1.26-.72*w),4,10,al,.05)
        halka(0,0,.58,.62,.06,DERI(),s=(1,.86,1));top(0,-.56,.57,.13,al,(1.2,.5,1));top(0,-.62,.57,.06,mat('#d8202f',0,.15,isik=.5),(1,.6,1));yirtik(g,.58,.24,.5,.1,n=9,s=s)
        as_kurk(1.24,.43,.13);halka(0,-.06,1.12,.4,.035,al,(.5,0,0));top(0,-.47,.98,.1,al,(1,.5,1))
        k=1.25
        if not v: kol2(t,g,1,(.88,-.15,.98),(.86,-.58,1.0),(.08,-.1,1),asa,k=k,g=.56)
        else: kol2(t,g,1,(.95,-.15,1.3),(.9,-.5,1.72),(.1,-.35,1),asa,k=k,g=.56)
        kol2(t,g,-1,(-.9,-.1,.95),(-.72,-.6,.84) if not v else (-.95,-.6,1.35),(0,0,1),k=k,g=.56)
        with grup(0,-.08,.02,r=(-.1,0,.02),o=1.0):
            kafa(t,gen=1.16);top(0,-.14,1.2,.33,t,(1.1,.95,.5));gz(-.17,-.38,1.53,.09,'#ffd21a');gz(.175,-.38,1.53,.07,'#ffd21a');agiz(1.3,.21,.1,6,-.35);top(0,-.44,1.44,.07,t,(1.2,.8,.8))
            [kil([(q*.03,-.47,1.385),(q*.2,-.47,1.36),(q*.34,-.4,1.44)],[.035,.045,.006],mat('#d8d4c4',0,.9)) for q in(-1,1)];[kil([(q*.08,-.41,1.69),(q*.18,-.42,1.7),(q*.29,-.36,1.63)],[.035,.045,.02],mat('#d8d4c4',0,.9)) for q in(-1,1)]
            for q in(-1,1): top(q*.48,.02,1.5,.1,t,(.5,.8,1.2));halka(q*.52,-.02,1.38,.05,.016,al,(pi/2,0,pi/2),n=14)
            with grup(0,.02,1.86,r=(-.05,.1,0)): dondur([(.3,0),(.33,.12),(.2,.24),(0,.27)],kum('#9a2436'),n=24);tac(.38,0)
def kilicB():   # kralın iki elli kılıcı, ucu +z
    c=PAS('#9aa4b0');levha([(-.12,.16),(.12,.16),(.13,.9),(.17,.98),(.11,1.1),(.1,1.42),(0,1.72),(-.1,1.42),(-.08,1.2),(-.13,1.1)],.05,c,bev=.02);levha([(-.03,.2),(.03,.2),(.02,1.3),(-.02,1.3)],.07,mat('#7dff5a',isik=2.2),bev=.005)
    a=ALT();kutu(0,0,.12,.56,.11,.1,a,.03);[top(q*.3,0,.12,.08,a) for q in(-1,1)];uzuv((0,0,.1),(0,0,-.34),.045,.045,KDER());top(0,0,-.38,.085,a);top(0,-.07,.12,.06,mat('#d8202f',0,.15,isik=.5))
def krB(s,p):   # zırhlı ölü hükümdar
    t=ten('#8fae86');g=kum('#5a2468');z=KOYU();al=mat('#c9973a',.65,.38);v=p=='v';bacaklar(t,z,z,s,'d' if abs(s)<.5 else '1',1.08,.2)
    [top(q*(.22),-.14+.17*q*s,.42,.13,z,(1,1,.9)) for q in(-1,1)]
    with grup(0,0,.06+.03*abs(s),r=(.08,0,.08*s)):
        cubbe(g,kum('#2c1236'),s,w0=.5,w1=.98,z0=1.3,y0=.32,n=8)
        dondur([(0,.56),(.34,.56),(.36,.68),(.42,.84),(.5,1.02),(.48,1.16),(.3,1.28),(.14,1.34)],z,s=(1,.78,1),n=34);[kil([(q*.06,-.37,.72),(q*.3,-.36,.98),(q*.16,-.3,1.22)],[.02,.032,.02],al) for q in(-1,1)];top(0,-.41,1.02,.1,mat('#7dff5a',isik=2.6),(1,.5,1.2));halka(0,-.4,1.02,.12,.03,al,(pi/2,0,0),n=20)
        halka(0,0,.68,.4,.05,al,s=(1,.82,1));yirtik(g,.68,.4,.38,.12,n=9,s=s);levha([(-.13,0),(.13,0),(.1,-.38),(0,-.48),(-.1,-.38)],.04,g,(0,-.37,.68),(-.1,0,0))
        for q in(-1,1):
            with grup(q*.52,0,1.18,r=(0,q*.45,0)):
                dondur([(.3,-.08),(.29,.07),(.2,.18),(0,.22)],z,kal=.03,n=26);halka(0,0,-.07,.3,.03,al,n=26);[dondur([(.065,0),(.04,.12),(0,.3)],KEM(),(.13*(i-1)*q,-.02,.18-.03*abs(i-1)),rot=(0,q*.28*(i-1),0),n=12) for i in range(3)]
        if not v: kol2(t,z,1,(.74,-.2,.98),(.58,-.62,1.02),(.16,-.05,1),kilicB,k=1.1,g=.5);kol2(t,z,-1,(-.78,-.1,.96),(-.66,-.52,.92),(0,0,1),k=1.1,g=.5)
        else: kol2(t,z,1,(.62,-.36,1.2),(.22,-.8,1.16),(.62,-.9,-.12),kilicB,k=1.1,g=.5);kol2(t,z,-1,(-.8,-.2,1.2),(-.72,-.5,1.6),(0,0,1),k=1.1,g=.5)
        sb=mat('#cfd2cc',0,.9)
        with grup(0,-.05,.04,r=(-.1,0,.02)):
            kafa(t,gen=.94);[top(q*.155,-.33,1.53,.13,IC(),(1,.55,1)) for q in(-1,1)];[top(q*.155,-.4,1.53,.06,mat('#7dff5a',isik=6),(1,.5,1)) for q in(-1,1)];top(0,-.415,1.42,.045,IC(),(1,.5,.9));agiz(1.29,.16,.08)
            [kil([(x,-.35+.5*x*x,1.2),(x*1.25,-.4,1.02),(x*.7,-.42,.76+abs(x)*.6)],[.055,.06,.006],sb) for x in(-.24,-.16,-.08,0,.08,.16,.24)];[kil([(.4*sin(a),.03-.3*cos(a),1.74),(.5*sin(a),.06-.34*cos(a),1.46),(.55*sin(a)+.03*(i%2),.1-.34*cos(a),1.08-.07*(i%3))],[.07,.07,.008],sb) for i,a in enumerate([-2.9+.48*j for j in range(13)]) if abs(a)>1.0]
            dondur([(.44,-.06),(.42,.1),(.28,.24),(0,.3)],sb,(0,.03,1.72),n=26);tac(.43,1.8,n=10,h=.4,m=al,tas='#7dff5a')
def boynuz(r=.27,m=None,kal=.13,o=1,tur=1.2):   # kıvrık koç boynuzu: kökü (0,0,0), arkaya, aşağı, öne döner; x dışa
    m=m or mat('#cdbb92',0,.6,kenar=.5,kir=.45);P=[];R=[]
    for i in range(22):
        u=i/21;a=-.35+u*tur*2*pi;rr=r*(1-.45*u);P.append(V((.02+.14*min(1,u*4)+.2*u*o,rr*sin(a),rr*cos(a))));R.append(kal*(1-.88*u))
    c=P[0].copy();P=[tuple(q-c) for q in P];kil(P,R,m);top(0,0,0,kal*1.02,m)
    for i in range(1,17): halka(*P[i],R[i]*.98,.016,mat('#8f7d58',0,.8),tuple((V(P[i+1])-V(P[i])).to_track_quat('Z','Y').to_euler()),n=14)
def kockafa(m,bm,g='#ff7a1a'):   # koç kafası: burnu -y
    dondur([(0,-.5),(.15,-.48),(.2,-.36),(.24,-.12),(.32,.1),(.31,.3),(.18,.42),(0,.45)],m,(0,-.05,0),rot=(-pi/2,0,0),s=(1,1,1),n=26);kutu(0,-.2,.2,.14,.55,.1,m,.04,(.2,0,0))
    for q in(-1,1):
        top(q*.22,-.12,.13,.085,IC(),(.7,1.1,.9));top(q*.25,-.14,.13,.05,mat(g,isik=5),(.7,1,.9));top(q*.08,-.53,.04,.035,IC())
        with grup(q*.14,.1,.3,mx=Matrix.Diagonal((q,1,1))): boynuz(m=bm)
def kdA(s,p):   # koçbaşını kucaklamış dev
    t=ten('#9a8a62');v=p=='v';bacaklar(t,kum('#4a3626'),mat('#33231a',0,.7),s,'d' if abs(s)<.5 else '1',1.3,.3);d=DERI();dm=KOYU()
    with grup(0,0,.03*abs(s),r=(.14 if not v else .24,0,.07*s)):
        dondur([(0,.5),(.44,.52),(.52,.7),(.6,.95),(.66,1.16),(.56,1.36),(.3,1.48),(0,1.5)],t,s=(1,.82,1),n=34);yirtik(mat('#4a3022',0,.7),.72,.36,.52,.1,n=9,s=s);halka(0,0,.68,.55,.07,d,s=(1,.84,1));top(0,-.48,.68,.14,dm,(1.1,.5,1));percin(.56,.68,12,PAS(),.84,.03)
        kurk(1.36,.42,.17,20);zincir([(-.5,-.3,1.3),(-.15,-.56,1.0),(.4,-.46,.74)],.075,dm);dikis(.24,-.5,1.12,.28,(.1,.4,.9));dikis(-.28,-.5,.86,.2,(.1,-.4,-.3))
        with grup(-.62,0,1.32,r=(0,-.5,0)): dondur([(.33,-.1),(.31,.07),(.2,.19),(0,.23)],dm,kal=.03,n=26);[dondur([(.06,0),(0,.2)],PAS(),(.15*(i-1),0,.19-.03*abs(i-1)),rot=(0,.3*(i-1),0),n=8) for i in range(3)]
        D=V((.9,-.55,.2)) if not v else V((.42,-1,.06));C=V((.02,-.78,.84)) if not v else V((.42,-.72,1.0));X=D.normalized()   # koçbaşı: gövdenin önünde, vururken ileri
        with grup(*C,mx=D.to_track_quat('-Y','Z').to_matrix()):
            uzuv((0,1.0,0),(0,-.62,0),.235,.245,KUT());[halka(0,y,0,.25,.04,dm,(pi/2,0,0),n=24) for y in(.86,.5,-.02,-.56)];top(0,1.0,0,.23,mat('#c9a06a',0,.8,kenar=.2),(1,.12,1));[halka(0,1.03,0,q_,.012,KUT(),(pi/2,0,0),n=20) for q_ in(.07,.15)]
            [top(.262*sin(a),y,.262*cos(a),.03,PAS()) for y in(.86,-.56) for a in(-2.1,-1.4,-.7,0,.7,1.4)]
            with grup(0,-.78,.02,o=1.12): kockafa(mat('#545b67',.65,.42,kenar=.6,kir=.3),None)
        for q,u in((1,.16),(-1,-.72)):   # eller kütüğü altından kavrar
            e=C+X*u+V((0,-.06,-.2));kol2(t,None,q,(q*.98,-.22,.98) if not v else (q*.9,-.35,1.05),tuple(e),(q*.3,0,1),k=1.6,g=.62)
        halka(-.93,-.33,.92,.2,.06,dm,(.5,.9,0),n=20)
        with grup(0,-.3,.16,r=(-.2,0,.02),o=.9):
            kafa(t,gen=1.06);top(0,-.2,1.25,.3,t,(1.15,1,.6));gz(-.155,-.38,1.52,.07,'#ff8a1a');gz(.155,-.38,1.52,.07,'#ff8a1a');agiz(1.3,.19,.08,5,-.42);[dondur([(.05,0),(.035,.1),(0,.2)],DIS(),(q*.16,-.5,1.29),rot=(.15,0,0),n=10) for q in(-1,1)];top(0,-.43,1.43,.075,t,(1.2,.8,.8))
            dondur([(.45,-.1),(.45,.08),(.38,.27),(.2,.4),(0,.45)],dm,(0,.02,1.66),kal=.03,n=30);halka(0,.02,1.58,.455,.035,PAS(),n=30);kutu(0,-.45,1.56,.09,.05,.3,dm,.02);percin(.47,1.62,10,PAS(),1,.022)
            for q in(-1,1):
                with grup(q*.36,.05,1.84,mx=Matrix.Diagonal((q,1,1))): boynuz(.2,kal=.1,tur=.8)
def kdB(s,p):   # kuşatma golemi: kütük gövde, koç kafa, çivili yumruk
    k=KUT();dm=KOYU();v=p=='v';o_=mat('#ff8a1a',isik=4)
    for q in(-1,1):   # bacak
        a=q*s;kl=max(0,-a)*.14 if abs(s)>.5 and not v else 0;y=.02+.28*a;uzuv((q*.3,0,.72),(q*.34,y,.2+kl),.19,.2,k);halka(q*.33,y*.6,.4+kl*.6,.205,.035,dm,n=20);dondur([(.28,-.12),(.29,.0),(.2,.12),(0,.14)],TASM(),(q*.34,y-.06,.13+kl),(1,1.25,1),n=12,sub=0)
    with grup(0,0,.03*abs(s),r=(.1 if not v else .2,0,.07*s)):
        for i in range(9):   # kütükler
            a=-pi+2*pi*i/9;h=1.34+.07*((i*5)%3-1);uzuv((.34*sin(a),-.27*cos(a),.6),(.44*sin(a),-.35*cos(a),h),.19,.2,KUT(['#7a4e2a','#8a5a30','#6a4324'][i%3]));top(.44*sin(a),-.35*cos(a),h,.19,mat('#c9a06a',0,.8,kenar=.2),(1,1,.25))
        top(0,0,1.0,.45,mat('#241510',0,.9),(1,.8,1));halka(0,0,.74,.56,.06,dm,s=(1,.84,1));halka(0,0,1.22,.64,.06,dm,s=(1,.84,1));percin(.62,.74,12,PAS(),.84,.035);percin(.7,1.22,14,PAS(),.84,.035)
        dondur([(0,-.06),(.24,-.06),(.25,0),(.19,.04)],dm,(0,-.56,.98),rot=(pi/2,0,0),n=24);top(0,-.58,.98,.17,mat('#ff7a1a',isik=3.2),(1,.35,1));[kutu(x,-.66,.98,.035,.04,.34,dm,.01) for x in(-.09,0,.09)]
        for x,y,z in((.38,.1,1.44),(-.34,.16,1.46),(-.2,-.12,1.45)): top(x,y,z,.14,mat('#5a7a34',0,.8),(1.3,1.1,.5))
        for q in(-1,1):   # kollar
            o=(q*.62,0,1.2);d=(q*1.0,-.12,.98) if not v else (q*.98,-.15,1.38);e=(q*.96,-.5,.62) if not v else (q*.62,-.72,1.5);top(*o,.27,TASM());uzuv(o,d,.15,.15,k);top(*d,.17,dm);uzuv(d,e,.17,.19,k);V_=V(e)-V(d);f=V(e)+V_.normalized()*.12
            with grup(*f,mx=yon(V_)):
                halka(0,0,-.16,.2,.04,dm,n=20);kutu(0,0,.06,.46,.42,.4,TASM('#8a9098'),.09);[dondur([(.075,0),(.05,.08),(0,.2)],PAS('#c3ccd6'),(x,y,.25),n=10) for x in(-.12,.12) for y in(-.1,.1)];halka(0,0,.06,.27,.035,dm,s=(1,.95,1),n=4)
        with grup(0,-.42,1.52,r=(.3 if not v else .5,0,0),o=1.16): kockafa(mat('#545b67',.65,.42,kenar=.6,kir=.3),None)
L3=dict(krA=krA,krB=krB,kdA=kdA,kdB=kdB);OL={'krB':.88}   # kareye sığma ölçüsü
def kur(no,poz):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.35,'y':1,'v':-.5,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW),o=OL.get(no,.92)): L3[no](s,poz)
if __name__=='__main__':
    for no in NO.split(','):
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':
            for poz in(sys.argv[4] if len(sys.argv)>4 else 'd1234vb'):
                kur(no,'d' if poz=='b' else poz);sahne(440 if poz=='b' else 300);bpy.context.scene.cycles.samples=48;bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else '0'+poz)+'.png');bpy.ops.render.render(write_still=True)
            continue
        for poz,px in(('d',640),('v',400)): kur(no,poz);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+'.png');bpy.ops.render.render(write_still=True)
