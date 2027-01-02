# Kara Şövalye (kamp bossu ve kahraman): python kara.py <klasör> <karA,karB> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
from dusman0 import kol2,TAHT
from dalga import kurk
EV=0;SIY='#3d3d4c';KAN='#8a1f2b';BY=.13
ZR=lambda:mat(SIY,.72,.34);KOY=lambda:mat('#1c1c26',.5,.45);KIZ=lambda i=3:mat('#ff2a3a',isik=i);DEM=lambda:mat('#8f95a6',.75,.3)
def yirtikpel(s,uz=1.18):   # eteği lime lime kızıl pelerin
    def fn(u,v):
        a=(u-.5)*2;w=.46+.42*v;y=.16*abs(sin(u*pi*5.5+.4))+.07*abs(sin(u*pi*13));return (a*w+.06*s*v,.3+.05*(1-a*a)+.4*v**1.4+.05*v*sin(u*19),1.27-(uz-y*1.5)*v)
    kumas(fn,64,14,kum(KAN),.045)
def sivri(x,y,z,d,r,L,m): d=V(d);d.normalize();kil([(x,y,z),tuple(V((x,y,z))+d*L*.55),tuple(V((x,y,z))+d*L)],[r,r*.6,.004],m)
def ucdis(sus=None):   # üç dişli kara mızrak; ucu +z
    p=mat('#ff3a6e',isik=1.7) if EV else mat('#a65cff',isik=1.3);d=DEM()
    uzuv((0,0,-1.15),(0,0,.82),.036,.036,KOY());[halka(0,0,z,.042,.014,ALT() if EV else d,n=14) for z in(-.9,-.3,.3,.6)];sivri(0,0,-1.13,(0,0,-1),.05,.2,d)
    top(0,0,.86,.085,d);top(0,-.075,.86,.05,KIZ(2.2) if not EV else p)
    levha([(-.045,0),(.045,0),(.1,.2),(.07,.36),(0,.66),(-.07,.36),(-.1,.2)],.045,p if EV else d,(0,0,.9));levha([(-.018,.04),(.018,.04),(.03,.2),(0,.5),(-.03,.2)],.062,p,(0,0,.9))
    for q in(-1,1): kil([(0,0,.9),(q*.17,0,.95),(q*.25,0,1.1),(q*.22,0,1.34)],[.045,.05,.045,.004],p if EV else d)
    sus and sus()
def tut(ust,alt,eld,p,sus=None):
    if p!='v':
        kol2(eld,ust,1,(.72,-.1,.98),(.68,-.46,1.0),(0,0,1),k=1.05)
        with grup(.7,-.52,1.16,r=(.05,.06,0)): ucdis(sus)
        kol2(eld,ust,-1,(-.74,-.08,.96),(-.64,-.42,.84),(0,0,1),k=1.05)
    else:
        kol2(eld,ust,1,(.66,-.2,1.14),(.5,-.62,1.16),(0,-1,0),k=1.05);kol2(eld,ust,-1,(-.66,-.34,1.06),(.02,-.6,1.04),(0,0,1),k=1.05)
        with grup(.42,-.66,1.16,r=(pi/2,0,.42),o=.95): ucdis(sus)
def gogus(z):
    govde(ZR());k=KOY()
    for i in range(3): dondur([(.44-.01*i,-.06),(.465-.01*i,-.03),(.46-.01*i,.05)],ZR(),(0,0,.84-.1*i),(1,.84,1),kal=.025,n=32)
    sekil(lambda X,Z:(X,-.4+.72*X*X,Z),[(0,.84),(.13,.95),(.25,1.16),(.12,1.2),(0,1.1),(-.12,1.2),(-.25,1.16),(-.13,.95)],z,.04)
def karA(s,p):   # ölüm şövalyesi: boynuzlu kapalı miğfer, dikenli omuzluk
    al=DEM();yirtikpel(s);gogus(KOY());top(0,-.43,1.03,.08,al,(1,.5,1));top(0,-.47,1.03,.05,KIZ())
    for i in range(7): a=-1.35+.45*i;levha([(-.13,0),(.13,0),(.12,-.28),(0,-.4),(-.12,-.28)],.045,ZR(),(.45*sin(a),-.38*cos(a),.68),(.2*cos(a)*-1,0,a),.02);top(.47*sin(a),-.41*cos(a)-.01,.63,.025,al)
    dondur([(.43,.62),(.475,.64),(.475,.73),(.43,.75)],KOY(),s=(1,.86,1),n=32);top(0,-.43,.68,.09,al,(1.1,.5,1));[top(q*.035,-.475,.69,.02,KIZ(2)) for q in(-1,1)]
    for q in(-1,1):
        omuzluk((q*.47,0,1.16),q,ZR(),al,3,.26);[sivri(q*(.55+.06*i),-.1+.16*i,1.34-.05*i,(q*.55,-.1+.15*i,1),.065,.36-.05*i,al) for i in range(3)]
    tut(ZR(),None,KOY(),p)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        top(0,0,1.56,.36,mat('#0b0a10',0,.9))
        dondur([(.33,-.42),(.42,-.3),(.455,-.1),(.455,.12),(.41,.32),(.27,.46),(.1,.53),(0,.54)],ZR(),(0,.02,1.58),(1,1,1),n=40,kal=.05,a0=.52,a1=2*pi-.52)
        dondur([(.462,.2),(.43,.31),(.29,.455),(.11,.535),(0,.545)],ZR(),(0,.02,1.58),(1,1,1),n=40,kal=.05)
        levha([(-.25,-.42),(0,-.52),(.25,-.42),(.24,-.06),(.05,-.1),(-.05,-.1),(-.24,-.06)],.06,ZR(),(0,-.37,1.58),(-.06,0,0),.02);levha([(-.25,.07),(-.05,.03),(-.035,-.12),(.035,-.12),(.05,.03),(.25,.07),(.24,.3),(0,.42),(-.24,.3)],.06,ZR(),(0,-.365,1.6),(-.12,0,0),.02)
        [kutu(q*.1,-.415,1.3-.07*i,.07,.02,.022,mat('#0b0a10'),.004,(0,q*.25,0)) for q in(-1,1) for i in range(3)]
        for q in(-1,1): kil([(q*.04,-.36,1.55),(q*.14,-.37,1.575),(q*.25,-.32,1.63)],[.02,.046,.01],KIZ(4.5))
        for q in(-1,1): kil([(q*.36,0,1.82),(q*.6,-.03,1.92),(q*.72,-.08,2.14),(q*.64,-.16,2.4)],[.11,.09,.065,.006],mat('#d8ccb0',0,.55));halka(q*.42,0,1.845,.11,.024,al,(0,q*1.15,0),n=18)
        levha([(-.02,0),(.02,0),(.05,.3),(0,.46),(-.05,.3)],.05,al,(0,-.36,1.9),(-.35,0,0));dondur([(.46,-.02),(.475,.01),(.46,.04)],al,(0,.02,1.82),n=36,kal=.015,a0=.7,a1=2*pi-.7)
def karB(s,p):   # kara sipahi: sivri miğfer, örme zırh peçe, kurt postu, tuğ
    al=mat('#c9a04a',.7,.32);yirtikpel(s,1.05);z=ZR();govde(KOY());k=KOY()
    for i in range(6):
        h=.72+.085*i;R=.43+.045*sin(min(1,(i+1)/5)*pi*.6);n=20
        for j in range(n):
            a=2*pi*(j+.5*(i%2))/n
            with grup(R*sin(a),-R*.8*cos(a),h,r=(0,0,a)): levha([(-.06,-.055),(0,-.07),(.06,-.055),(.06,.055),(-.06,.055)],.03,z if i%3 else al,rot=(-.16,0,0),bev=.01)
    etek(kum(KAN),al,.7,.42,.43,.14,7,s);[levha([(-.12,0),(.12,0),(.14,-.3),(0,-.36),(-.14,-.3)],.04,z,(.46*sin(a),-.39*cos(a),.68),(-.22*cos(a),0,a),.02) for a in(-1.25,-.75,.75,1.25)]
    dondur([(.43,.62),(.48,.64),(.48,.74),(.43,.76)],kum('#20202a'),s=(1,.86,1),n=32);top(0,-.43,.69,.095,al,(1.1,.5,1));top(0,-.475,.69,.052,KIZ(2))
    kt=mat('#4a3c38',0,.95)
    for a in [.95+(2*pi-1.9)*i/25 for i in range(26)]: i=int(a*9);kil([(.3*sin(a),-.24*cos(a)+.05,1.28),(.46*sin(a),-.36*cos(a)+.04,1.26),(.6*sin(a),-.47*cos(a)+.04,1.06-.05*(i%3))],[.06,.1,.008],kt)
    def tug(): [kil([(0,0,.78),(.1*cos(i*.9),.1*sin(i*.9),.7),(.13*cos(i*.9)+.02*s,.13*sin(i*.9),.34-.03*(i%2))],[.03,.05,.006],kum(KAN)) for i in range(7)]
    tut(z,None,KOY(),p,tug)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        top(0,0,1.56,.37,mat('#0b0a10',0,.9));[kil([(q*.05,-.37,1.575),(q*.15,-.375,1.6),(q*.26,-.315,1.655)],[.02,.05,.01],KIZ(4.5)) for q in(-1,1)]
        zi=mat('#5a5d6c',.7,.4)
        for i in range(8):   # örme zırh peçe
            zz=1.5-.055*i;R=.425+.012*i
            for j in range(30): a=2*pi*(j+.5*(i%2))/30;halka(R*sin(a),-R*cos(a)+.01,zz,.032,.011,zi,(pi/2-.1,0,a),n=8)
        dondur([(.45,-.04),(.465,.05),(.45,.2),(.36,.36),(.22,.52),(.1,.7),(.04,.86),(0,.92)],z,(0,.02,1.7),(1,1.02,1),n=48,dil=lambda a,q:1+.022*cos(a*12)*min(1,max(0,q*6)));dondur([(.455,-.06),(.48,-.03),(.48,.05),(.46,.08)],al,(0,.02,1.71),(1,1.02,1),kal=.02,n=36);percin(.485,1.72,12,KIZ(1.2),1,.026)
        kutu(0,-.48,1.62,.055,.05,.34,al,.02);top(0,.02,2.62,.06,al);levha([(-.1,.02),(0,-.05),(.1,.02),(.19,.16),(.15,.24),(.08,.13),(0,.1),(-.08,.13),(-.15,.24),(-.19,.16)],.035,al,(0,-.43,1.92),(-.25,0,0),.01)
        for i in range(8): a=i/8*2*pi;uzuv((0,.03,2.66),(.12*cos(a),.1*sin(a)+.2,2.3),.032,.01,kum(KAN))
L13=dict(karA=karA,karB=karB);OL={}
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW),o=OL.get(no,.96)):
        bacaklar2(s,poz)
        with grup(0,-.06 if poz=='v' else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else 0),r=(.12 if poz=='v' else .03,0,-.1 if poz=='v' else 0)): L13[no](s,poz)
def bacaklar2(s,p):
    from okcu_buyucu import bacaklar
    bacaklar(ZR(),KOY(),s,p);yur=p in 'y1234'
    for q in(-1,1): a=q*s;b=(q*(.25 if not yur else .2),.02+(.42 if p in '1234' else .3)*a,.13+(max(0,-a)*.2 if yur else 0));top(b[0],b[1]*.5-.16,.38+.0*a,.1,DEM(),(1,.7,1));sivri(b[0],b[1]*.5-.2,.4,(0,-1,.5),.045,.16,DEM())
if __name__=='__main__':
    Q.BOL={SIY:1,KAN:2}
    for no in NO.split(','):
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':
            for ev,poz in [(e,k) for e in(0,1) for k in(sys.argv[4] if len(sys.argv)>4 else 'd1234vb') if not(e and k=='b')]:
                kur(no,'d' if poz=='b' else poz,ev);sahne(440 if poz=='b' else 216);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else str(ev)+poz))
                for e in('','_m'):
                    if e: Q.maske()
                    bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
            continue
        for poz,ev,px in(('d',0,560),('v',0,340),('d',1,340)): kur(no,poz,ev);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+('e' if ev else '')+'.png');bpy.ops.render.render(write_still=True)
