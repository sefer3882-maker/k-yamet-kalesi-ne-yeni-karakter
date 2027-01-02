# Simyacı ve Yeniçeri: python simya_yeni.py <klasör> <simA,simB,yenA,yenB> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
from dusman0 import kol2,TAHT
from dalga import kurk
from okcu_buyucu import bacaklar,entari,yildiz
from suik_imam import sac,sarik
EV=0;TUR='#1f7a6b';KTU='#124a41';KZL='#b0391f';MAV='#24406b';BY=.13
CAM=lambda c,i=1.1:mat(c,0,.12,isik=i,kenar=0)
def sise(r,c,boy=.2,mantar=1,uz=0):   # yuvarlak cam şişe, ağzı +z
    top(0,0,0,r,CAM(c));top(-r*.35,-r*.72,r*.35,r*.2,mat('#ffffff',isik=2.5),(1,.5,1.3));dondur([(r*.5,r*.72),(r*.3,r*.95),(r*.28,r+boy),(r*.38,r+boy+.02),(r*.38,r+boy+.05)],mat('#dfeef0',.1,.1,kenar=0),n=18,kal=.012);halka(0,0,r*.98,r*.33,.02,ALT(),n=16)
    mantar and dondur([(0,0),(r*.27,0),(r*.33,.1),(0,.12)],TAHT('#a9743c'),(0,0,r+boy+.02),n=14)
    for i in range(5): a=i*2.1;top(r*.5*cos(a),-r*.78,r*(-.45+.22*i),r*.1,mat('#eaffd0',isik=2),(1,.6,1))
def iksir():
    c,r=('#8a35e8',.25) if EV else ('#6fd23a',.2);sise(r,c)
    if EV: [top(.3*cos(a),.2*sin(a)-.05,.1+.14*i,.04,mat('#9dff4a',isik=2.5)) for i,a in enumerate((.4,2.2,3.9,5.3))]
def gozluk(m,cam,r=.115):
    for q in(-1,1): halka(q*.155,-.4,1.57,r,.026,m,(pi/2,0,q*.22),n=22);top(q*.155,-.39,1.57,r*.9,cam,(1,.18,1),(0,0,q*.22))
    kil([(-.05,-.425,1.58),(0,-.44,1.6),(.05,-.425,1.58)],[.02]*3,m);[kil([(q*.27,-.36,1.58),(q*.38,-.1,1.6)],[.02,.02],m) for q in(-1,1)]
def simA(s,p):   # çılgın mucit: kabarık saç, deri önlük, sırtta şişeler
    t=kum(TUR);k=kum(KTU);al=ALT();d=mat('#7a4a28',0,.6,kenar=.45);kd=KDER();v=p=='v';govde(t);etek(t,None,.72,.4,.42,.14,7,s)
    kumas(lambda u,w:((u-.5)*(.5+.18*w),-.43-.1*w+.34*(u-.5)**2,1.12-.82*w),8,12,d,.045);kutu(0,-.5,.52,.3,.05,.18,kd,.03,(-.12,0,0));[kutu(x,-.53,.58,.03,.03,.2,BIC(),.008,(-.12,0,.1)) for x in(-.08,.02)];[kil([(q*.22,-.38,1.1),(q*.26,-.2,1.24),(q*.2,.1,1.28)],[.035]*3,kd) for q in(-1,1)]
    dondur([(.44,.66),(.47,.67),(.47,.75),(.44,.76)],kd,s=(1,.9,1),n=32);[top(q*.2,-.44,.71,.035,al) for q in(-1,1)]
    for x,c in((-.36,'#ff5a4a'),(.37,'#3aa8ff')):
        with grup(x,-.3,.6,r=(-.1,0,0)): sise(.09,c,.06)
    kutu(0,.47,.98,.56,.28,.56,TAHT('#7a4a26'),.05);[kutu(0,.47,z,.59,.31,.05,al,.012) for z in(.78,1.16)]
    for x,c,r in((-.2,'#ff8a2a',.12),(.03,'#c05aff',.14),(.24,'#3ad0ff',.11)):
        with grup(x,.47,1.34): sise(r,c,.14)
    b=iksir
    if not v: kol2(kd,t,1,(.7,-.12,1.0),(.66,-.52,1.1),(0,-.1,1),None,k=1);kol2(kd,t,-1,(-.7,-.1,.96),(-.56,-.5,1.0),(0,0,1),k=1);F=(.68,-.62,1.34)
    else: kol2(kd,t,1,(.7,-.28,1.3),(.64,-.62,1.56),(.1,-.3,1),None,k=1);kol2(kd,t,-1,(-.74,-.12,1.1),(-.66,-.5,1.3),(0,0,1),k=1);F=(.7,-.76,1.78)
    with grup(*F,r=(.1 if not v else .5,.15,0)): b()
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        sc=mat('#b8541f',0,.7);yuz('#8a3a14','#b8541f',ince=.8)
        for q in(-1,1):
            for i in range(7): a=.9+.33*i;kil([(q*.36*sin(a),.04-.3*cos(a),1.66+.03*(i%3)),(q*.55*sin(a),.06-.42*cos(a),1.72+.1*(i%2)),(q*(.72+.06*(i%2))*sin(a),.08-.52*cos(a),1.7+.2*(i%3)-.1)],[.14,.12,.01],sc)
        for i in range(9): a=i*.7;kil([(.2*cos(a),.06+.2*sin(a),1.9),(.3*cos(a),.08+.3*sin(a),2.06),(.36*cos(a),.1+.36*sin(a),2.2+.05*(i%3))],[.13,.1,.01],sc)
        dondur([(.4,.1),(.33,.28),(.18,.39),(0,.42)],sc,(0,.05,1.58),n=28);[kil([(x*.8,-.24,1.94),(x*1.1,-.38,1.86),(x*1.35,-.43+.3*x*x,1.72+.03*(i%2))],[.12,.1,.01],sc) for i,x in enumerate((-.27,-.16,-.05,.06,.17,.27))]
        gozluk(al,mat('#8fe8c0',.1,.1,isik=.25),.125);dondur([(.405,-.03),(.42,0),(.405,.03)],kd,(0,.02,1.63),(1,1,1),kal=.02,n=30,a0=.8,a1=2*pi-.8)
def simB(s,p):   # hekim simyacı: sarıklı kavuk, yıldızlı kaftan, uzun boyunlu imbik
    t=kum(TUR);k=kum(KTU);al=ALT();v=p=='v';kumas(lambda u,w:((u-.5)*2*(.43+.34*w)+.05*s*w,.3+.3*w**1.4+.04*w*sin(u*17),1.25-1.05*w),30,10,k,.05);govde(t);entari(t,al,s)
    for q in(-1,1): kumas(lambda u,w:(q*(.15+.22*u+.1*w),-.35-.2*w+.17*u*u,1.24-1.02*w),5,14,k,.045);kumas(lambda u,w:(q*(.13+.045*u+.1*w),-.365-.2*w,1.24-1.02*w),2,14,al,.03)
    dondur([(.43,.64),(.47,.66),(.47,.77),(.43,.79)],mat('#7a4a28',0,.6),s=(1,.88,1),n=32);top(0,-.43,.71,.07,al,(1.2,.5,1))
    for x,c in((-.3,'#ff5a4a'),(-.14,'#ffb52a'),(.3,'#3aa8ff')):
        with grup(x,-.42-.03*(abs(x)<.2),.58,r=(-.1,0,0)): sise(.08,c,.06)
    def imbik():
        iksir();r=.25 if EV else .2;kil([(0,0,r+.22),(.08,0,r+.42),(.26,0,r+.42),(.4,0,r+.2)],[.05,.055,.045,.025],mat('#dfeef0',.1,.1,kenar=0));top(.41,0,r+.08,.032,mat('#9dff4a',isik=2.5),(1,1,1.4))
    if not v: kol2(TEN(),t,1,(.7,-.12,1.0),(.64,-.52,1.1),(0,-.1,1),k=1);F=(.66,-.62,1.33);kol2(TEN(),t,-1,(-.7,-.1,.98),(-.52,-.5,1.06),(0,0,1),k=1)
    else: kol2(TEN(),t,1,(.68,-.3,1.22),(.58,-.72,1.36),(.1,-.3,1),k=1);F=(.62,-.86,1.56);kol2(TEN(),t,-1,(-.74,-.12,1.12),(-.66,-.48,1.36),(0,0,1),k=1)
    with grup(*F,r=(.1 if not v else .7,0,0)): imbik()
    with grup(0,-.02,.03,r=(-.1,0,.02)):
        gr=mat('#8f8a84',0,.75);yuz('#6a645e','#8f8a84',ince=.8)
        for i in range(7): t_=(i-3)/3;kil([(.3*t_,-.29+.12*t_*t_,1.42),(.24*t_,-.4+.08*t_*t_,1.24),(.1*t_,-.46,.98+.2*abs(t_))],[.07,.085,.008],gr)
        gozluk(al,mat('#cfeee8',.1,.08,isik=.15),.12);dondur([(.34,0),(.36,.18),(.34,.4),(.25,.52),(0,.56)],t,(0,.03,1.86),n=32,dil=lambda a,z:1+.025*cos(a*10));sarik('#f2ead2',1.78,3);yildiz(0,-.3,2.24,.085,al,(-.12,0,0));top(0,.03,2.44,.05,al);top(0,-.45,1.9,.07,al,(1,.5,1.2));top(0,-.485,1.9,.04,mat('#9dff4a',0,.1,isik=1))
def tufek(ates=0):   # uzun fitilli tüfek; namlu +z, kundak aşağıda
    th=TAHT('#7a3f1e');dm=mat('#8f9aa8',.75,.3);al=ALT();kil([(0,.06,-.62),(0,.03,-.34),(0,0,-.1),(0,0,.5)],[.1,.075,.05,.045],th,(1,1,1));kutu(0,.07,-.66,.1,.19,.05,al,.015)
    N=((0,0),) if not EV else ((-.06,0),(.06,0),(0,-.09))
    for x,y in N: m=al if EV else dm;uzuv((x,-.045+y,-.1),(x,-.045+y,1.0),.042,.036,m);halka(x,-.045+y,1.0,.045,.016,al,n=16);top(x,-.045+y,1.012,.03,mat('#14100c'))
    [halka(0,-.03-.02*EV,z,.065+.05*EV,.016,al,n=18) for z in(.1,.36,.62)];kil([(.06,-.02,-.08),(.1,-.1,.0),(.07,-.13,.08)],[.02,.018,.012],dm);top(.07,-.14,.09,.028,mat('#ffb52a',isik=3));halka(0,.08,-.16,.05,.012,al,(0,pi/2,0),n=14)
    if ates: 
        for i in range(7): a=i*.9;kil([(0,-.05,1.02),(.1*cos(a),-.05+.1*sin(a),1.14),(.2*cos(a),-.05+.2*sin(a),1.26+.07*(i%2))],[.05,.055,.005],mat('#ff9a2a',isik=3))
        top(0,-.05,1.1,.1,mat('#fff3b0',isik=4),(1,1,1.5))
def yentut(t,eld,p):   # dururken omuza dayalı, vururken nişan
    if p!='v':
        kol2(eld,t,1,(.7,-.12,.94),(.62,-.46,.92),(0,0,1),k=1)
        with grup(.64,-.5,1.06,r=(.12,.16,-.2)): tufek()
        kol2(eld,t,-1,(-.7,-.08,.94),(-.56,-.42,.8),(0,0,1),k=1)
    else:
        kol2(eld,t,1,(.66,-.1,1.12),(.44,-.4,1.16),(0,0,1),k=1);kol2(eld,t,-1,(-.44,-.5,1.06),(.2,-.78,1.16),(0,0,1),k=1)
        with grup(.36,-.48,1.24,r=(pi/2,0,.12),o=.95): tufek(1)
def bork(kat=1):   # ak keçe börk: arkaya düşen yatırtma
    ke=mat('#f7f2e4',0,.9);al=ALT();dondur([(.42,0),(.415,.2),(.4,.42),(.38,.56),(.3,.64),(0,.66)],ke,(0,.03,1.74),n=32);halka(0,.03,1.79,.43,.05,al,n=36);halka(0,.03,1.88,.425,.018,al,n=36)
    kumas(lambda u,v:((u-.5)*2*(.37+.05*v),.1+.5*sin(min(1,v*1.5)*pi/2)+.02*sin(u*12)*v-.1*(2*u-1)**2,2.38+.07*sin(v*pi)-1.22*max(0,v-.16)),14,16,ke,.055)
    kutu(0,-.42,1.96,.09,.05,.34,al,.03);top(0,-.45,1.86,.045,mat('#d8202f',0,.12,isik=.7),(1,.6,1))
def biyikli(c='#1f120b',pala=1):
    yuz(c,c,ince=1);m=mat(c,0,.6);pala and [kil([(q*.02,-.41,1.43),(q*.16,-.43,1.395),(q*.33,-.36,1.42),(q*.46,-.27,1.54)],[.05,.062,.045,.006],m) for q in(-1,1)]
def yenA(s,p):   # klasik yeniçeri: ak börk, kızıl dolama, mavi şalvar
    t=kum(KZL);k=kum(MAV);al=ALT();govde(t)
    kumas(lambda u,v:(lambda a:((.42+.2*v)*sin(a)+.05*s*v,-(.35+.18*v)*cos(a),.74-.46*v))(.5+(2*pi-1.0)*u),60,8,t,.05);kumas(lambda u,v:(lambda a:((.6+.02*v)*sin(a)+.05*s,-(.51+.02*v)*cos(a),.31-.045*v))(.5+(2*pi-1.0)*u),60,1,al,.055)
    etek(k,None,.72,.3,.4,.06,8,s);[kutu(0,-.415+.0*z,z,.24-.04*i,.02,.03,al,.008) for i,z in enumerate((1.14,1.04,.94,.84))];[top(0,-.43,z,.03,al) for z in(1.14,1.04,.94,.84)]
    dondur([(.43,.6),(.475,.62),(.48,.7),(.475,.78),(.43,.8)],kum('#e0b040'),s=(1,.86,1),n=32);[kutu(.16,-.43,.74,.05,.06,.28,TAHT('#5a2c16'),.02,(0,.5,0)),top(.08,-.45,.87,.04,al)];kil([(-.36,-.2,1.2),(-.05,-.42,.98),(.36,-.3,.76)],[.035]*3,KDER());[uzuv((x,-.34-.1*(1-abs(x)*2),z),(x,-.34-.1*(1-abs(x)*2),z-.12),.028,.028,TAHT('#c9a06a')) for x,z in((-.24,1.12),(-.15,1.05),(-.05,.98))]
    yentut(t,TEN(),p)
    with grup(0,-.02,.02,r=(-.1,0,.02)): biyikli();bork()
def yenB(s,p):   # yeniçeri ağası: kürk yakalı kaftan, tüy sorguçlu börk, belinde kılıç
    t=kum(KZL);k=kum(MAV);al=ALT();kf='#5a3a22';kumas(lambda u,w:((u-.5)*2*(.45+.34*w)+.05*s*w,.3+.32*w**1.4+.04*w*sin(u*17),1.25-1.0*w),30,10,k,.05);govde(t);etek(t,al,.72,.5,.42,.17,8,s)
    for q in(-1,1): kumas(lambda u,w:(q*(.2+.2*u+.08*w),-.35-.18*w+.17*u*u,1.24-.98*w),5,14,k,.05);[top(q*(.2+.08*w),-.38-.18*w,1.22-.98*w,.06,mat(kf,0,.9),(1,.8,1)) for w in [i/21 for i in range(22)]]
    [kutu(0,-.415,z,.2,.02,.03,al,.008) for z in(1.06,.96,.86)];dondur([(.43,.62),(.475,.64),(.475,.77),(.43,.79)],kum('#e0b040'),s=(1,.86,1),n=32);top(0,-.43,.7,.08,al,(1.1,.5,1));top(0,-.47,.7,.045,mat('#3ac8ff',0,.1,isik=.8))
    with grup(-.5,-.02,.72,r=(.75,-.2,0)): dondur([(0,-.62),(.05,-.56),(.065,0),(.07,.02)],mat('#5a1a14',0,.5),s=(1,.5,1),n=14);halka(0,0,0,.07,.018,al,s=(1,.6,1),n=14);uzuv((-.0,-.12,.05),(0,.12,.05),.03,.03,al);uzuv((0,0,.05),(0,0,.2),.035,.04,KDER());top(0,0,.24,.05,al)
    kurk(1.24,.33,.1,22,c=kf);yentut(t,TEN(),p)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        biyikli('#3a2416');sk=mat('#3a2416',0,.75);[kil([(.34*t_,-.26+.14*t_*t_,1.45),(.3*t_,-.37+.1*t_*t_,1.3),(.15*t_,-.4,1.14+.1*abs(t_))],[.06,.075,.008],sk) for t_ in [(i-4)/4 for i in range(9)]];bork()
        for i in range(7): a=(i-3)*.27;levha([(0,0),(.05,.12),(.055,.34),(0,.5-.03*abs(i-3)),(-.055,.34),(-.05,.12)],.02,mat('#f7f2e4' if i%2 else '#d8342a',0,.7),(.03*(i-3),-.4,2.08),(-.06,a,0),.01)
        top(0,-.44,2.08,.085,al,(1.2,.5,1));top(0,-.48,2.08,.05,mat('#3ac8ff',0,.1,isik=.8))
L12=dict(simA=simA,simB=simB,yenA=yenA,yenB=yenB);OL={}
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];ye=no[:3]=='yen'
    with grup(r=(0,0,YAW),o=OL.get(no,1)):
        bacaklar(kum(MAV if ye else '#4a4034'),mat('#d8a02a' if ye else '#4a2c1a',0,.6,kenar=.4),s,poz,no=='simB')
        with grup(0,-.05 if poz=='v' else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else 0),r=(.08 if poz=='v' else .03,0,-.1 if poz=='v' else 0)): L12[no](s,poz)
if __name__=='__main__':
    Q.BOL={TUR:1,KTU:2,KZL:1,MAV:2}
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
