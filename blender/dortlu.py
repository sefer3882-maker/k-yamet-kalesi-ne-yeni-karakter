# Demirci, Avcı Bacı, Derviş, Gölge: python dortlu.py <klasör> <dem,avc,der,gol> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
from dusman0 import kol2,kukul,TAHT,PAS
from dalga import kurk
from okcu_buyucu import bacaklar
from suik_imam import sac
EV=0;BY=.13
BOLR=dict(dem=('#7a4a2b','#3a3a40'),avc=('#8a5a2b','#3a2a18'),der=('#a8743a','#5a3d24'),gol=('#5a2a72','#2a1a3a'))
AD=mat
def cekic():   # dev örs çekici; sap z, baş yukarıda
    th=TAHT('#7a4a26');k=1.28 if EV else 1;uzuv((0,0,-.62),(0,0,.98),.05,.05,th);[halka(0,0,z,.056,.02,KDER(),n=14) for z in(-.5,-.36,-.22,-.08)];top(0,0,-.64,.075,PAS('#8f9aa8'))
    d=mat('#6d7686',.6,.42);a=ALT() if EV else mat('#a9b3c0',.75,.3)
    with grup(0,0,.98,o=k):
        kutu(0,0,0,.66,.36,.36,d,.05);[kutu(q*.33,0,0,.1,.43,.43,a,.045) for q in(-1,1)];kutu(0,0,0,.15,.42,.42,a,.03);top(0,-.215,0,.06,mat('#ff8a2a',isik=2),(1,.5,1))
        if EV: [kutu(x,-.185,0,.035,.02,.25,mat('#ff7a1a',isik=3.5),.006) for x in(-.2,-.12,.12,.2)];[kutu(x,0,.185,.035,.25,.02,mat('#ff7a1a',isik=3.5),.006) for x in(-.2,-.12,.12,.2)]
def dem(s,p):   # demirci: kısa kollu, deri önlük, gür sakal, dev çekiç
    c1,c2=BOLR['dem'];t=kum(c1);d=mat('#4a2e1c',0,.55,kenar=.5);al=mat('#a9b3c0',.75,.3);v=p=='v'
    with grup(o=1.0): dondur([(0,.54),(.36,.54),(.43,.62),(.48,.8),(.5,.97),(.5,1.09),(.44,1.2),(.28,1.28),(.16,1.3)],t,s=(1,.8,1))
    etek(t,None,.7,.2,.45,.06,6,s);kumas(lambda u,w:((u-.5)*(.56+.16*w),-.46-.08*w+.34*(u-.5)**2,1.14-.8*w),8,12,d,.05);[kil([(q*.25,-.4,1.12),(q*.3,-.2,1.25),(q*.22,.12,1.28)],[.045]*3,KDER()) for q in(-1,1)];[top(q*.24,-.43,1.08,.04,al) for q in(-1,1)]
    dondur([(.47,.66),(.505,.68),(.505,.79),(.47,.81)],KDER(),s=(1,.88,1),n=32);kutu(0,-.46,.735,.19,.05,.17,al,.03);kutu(0,-.475,.735,.1,.05,.08,KDER(),.01)
    with grup(-.3,-.47,.58,r=(-.1,0,.2)): uzuv((0,0,.1),(0,0,-.16),.022,.022,TAHT('#a9743c'));[kil([(q*.01,0,-.1),(q*.05,0,-.2),(q*.02,0,-.3)],[.02,.024,.014],al) for q in(-1,1)]
    eld=mat('#4a2e1c',0,.6)
    if not v:
        kol2(eld,None,1,(.78,-.12,.98),(.72,-.5,1.02),(0,0,1),k=1.2,g=.5);kol2(eld,None,-1,(-.78,-.1,.98),(-.62,-.46,.84),(0,0,1),k=1.2,g=.5)
        with grup(.74,-.56,1.14,r=(.1,.12,-.35),o=.98): cekic()
    else:
        kol2(eld,None,1,(.72,-.32,1.08),(.5,-.72,.98),(0,-1,0),k=1.2,g=.5);kol2(eld,None,-1,(-.66,-.36,1.02),(.04,-.7,.94),(0,0,1),k=1.2,g=.5)
        with grup(.34,-.7,.96,r=(1.85,0,.38),o=.98): cekic()
    for q in(-1,1): top(q*.5,0,1.1,.16,TEN());kol_=[halka(q*(.66 if not v else .6),-.06-.1*v,1.04,.0,.0,KDER())] if 0 else 0
    with grup(0,-.02,.05,r=(-.1,0,.02)):
        sc=mat('#4a2a16',0,.75);yuz('#4a2a16','#4a2a16',ince=1)
        for k_,(R,Z,L) in enumerate(((.35,1.44,.36),(.3,1.38,.46),(.2,1.36,.54))):
            for i in range(9): t_=(i-4)/4;kil([(R*t_,-.25-.05*k_+.14*t_*t_,Z),(R*1.05*t_,-.38-.04*k_+.12*t_*t_,Z-L*.45),(R*.6*t_,-.4-.04*k_,Z-L*(1-.3*abs(t_)))],[.07,.095,.01],sc)
        dondur([(.4,-.02),(.41,.1),(.36,.27),(.22,.39),(0,.43)],kum('#b8342a'),(0,.02,1.62),(1,1.02,1),n=32);dondur([(.415,-.045),(.435,0),(.415,.045)],kum('#8a241c'),(0,.01,1.66),n=32,kal=.02)
        for q in(-1,1): levha([(0,0),(.09,-.12),(.07,-.34),(-.05,-.3)],.03,kum('#b8342a'),(-.36,.24,1.66),(.5,.5*q-.9,0),.01)
        top(-.4,.2,1.66,.07,kum('#8a241c'));[top(x,y,z,r,mat('#3a2a22',0,.9),(1,.3,.7)) for x,y,z,r in((.25,-.325,1.5,.05),)]
def kapan(r=.3):   # kurt kapanı: iki yay çene, ortada tetik; düz yatar (z yukarı)
    m=ALT() if EV else mat('#aab4c2',.75,.3);k=mat('#4a505c',.6,.4)
    halka(0,0,0,r,.03,k,n=24);uzuv((-r-.1,0,0),(r+.1,0,0),.035,.035,k);dondur([(0,0),(.1,0),(.1,.03),(0,.04)],mat('#e0311a',0,.3,isik=.6 if not EV else 2.2),n=18)
    for q in(-1,1):
        P=[(r*cos(a),q*r*sin(a)*.55,r*.95*sin(a)) for a in [pi*i/10 for i in range(11)]];kil(P,[.032]*11,m)
        for i in range(1,10): a=pi*i/10;x,y,z=P[i];levha([(-.045,0),(.045,0),(0,.16)],.03,m,(x,y,z),(q*.95,0,0),.004)
    [halka(q*(r+.14),0,0,.05,.018,k,(pi/2,0,0),n=14) for q in(-1,1)]
def avc(s,p):   # avcı bacı: kurt başlı post, örgüler, deri giysi, kapan
    c1,c2=BOLR['avc'];t=kum(c1);d=mat('#4a3020',0,.6,kenar=.45);al=mat('#c9a04a',.7,.32);v=p=='v';kr='#7d7a80';pm=mat(kr,0,.95)
    kumas(lambda u,w:((u-.5)*2*(.45+.2*w)+.05*s*w,.3+.3*w**1.4+.03*w*sin(u*17),1.26-(.92-.1*abs(sin(u*pi*6)))*w),40,12,pm,.07)
    for i in range(11): a=(i-5)/5;kil([(a*.6,.55,.5),(a*.64,.62,.36),(a*.66,.64,.2+.05*(i%2))],[.07,.07,.008],pm)
    govde(t);etek(t,d,.72,.34,.42,.16,7,s);kemer(d,lambda:(kutu(0,-.38,.68,.14,.05,.14,al,.03),kutu(-.26,-.34,.6,.17,.12,.17,d,.04)));kil([(-.34,-.2,1.2),(-.02,-.41,.97),(.35,-.28,.74)],[.04]*3,d)
    for i in range(3): kil([(.08+.09*i,-.43,.6),(.09+.09*i,-.46,.5),(.07+.09*i,-.45,.42)],[.028,.024,.004],mat('#efe6d0',0,.5))
    for i in range(7): a=-.75+.25*i;kil([(.27*sin(a),-.3*cos(a),1.27),(.26*sin(a),-.36*cos(a),1.2),(.25*sin(a),-.37*cos(a),1.1)],[.02,.03,.004],mat('#efe6d0',0,.5))
    if not v:
        kol2(d,t,1,(.7,-.12,.98),(.64,-.52,1.02),(0,-.3,1),k=1);F=(.66,-.66,1.1);R=(-.25,0,.25)
        kol2(d,t,-1,(-.7,-.1,.98),(-.56,-.46,.84),(0,0,1),k=1)
    else:
        kol2(d,t,1,(.68,-.36,1.12),(.56,-.8,1.1),(0,-.6,.6),k=1);F=(.58,-1.06,1.06);R=(.55,0,.2)
        kol2(d,t,-1,(-.76,-.05,1.1),(-.74,-.36,1.34),(0,0,1),k=1)
    with grup(*F,r=R,o=1.1 if not EV else 1.25): kapan()
    [halka(q*.62,-.3 if not v else -.4,1.0,.0,.0,d) for q in()]
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        sc=mat('#3a1f14',0,.45,kenar=.3);yuz('#e0b48c');[kil([(q*.06,-.425,1.66),(q*.17,-.41,1.71),(q*.29,-.33,1.72)],[.018,.028,.006],sc) for q in(-1,1)];[kil([(q*.2,-.395,1.6),(q*.27,-.36,1.62),(q*.315,-.31,1.66)],[.016,.014,.004],mat('#14101a')) for q in(-1,1)]
        kil([(-.07,-.375,1.37),(0,-.392,1.355),(.07,-.375,1.37)],[.01,.02,.01],mat('#b84a3a',0,.4));[kil([(q*.2,-.34,1.5),(q*.3,-.28,1.5)],[.016,.012],mat('#b0301f',0,.6)) for q in(-1,1)]
        [kil([(x*.8,-.24,1.9),(x*1.1,-.38,1.84),(x*1.3,-.41+.3*x*x,1.73)],[.11,.09,.01],sc) for x in(-.27,-.14,0,.14,.27)]
        for q in(-1,1):   # öne düşen iki örgü
            for i in range(9): w=i/8;top(q*(.37+.05*sin(w*3)),-.2-.16*w,1.52-.66*w,.085-.02*w,sc,(1,1,.85),(0,.5*(-1)**i,0))
            halka(q*.37,-.37,.86,.06,.02,al,n=16);kil([(q*.37,-.37,.84),(q*.36,-.38,.7)],[.06,.008],sc)
        # kurt başı
        dondur([(.42,-.34),(.455,-.15),(.455,.08),(.4,.28),(.24,.42),(0,.46)],pm,(0,.06,1.66),(1,1,1),n=32,kal=.06,a0=1.0,a1=2*pi-1.0);dondur([(.45,.1),(.4,.28),(.24,.42),(0,.46)],pm,(0,.05,1.67),n=32)
        kil([(0,-.08,2.06),(0,-.34,2.09),(0,-.56,2.06)],[.3,.19,.1],pm,(1,1,.75));top(0,-.655,2.09,.065,mat('#1a1416',0,.3));top(0,-.42,2.02,.14,mat('#cfcac4',0,.95),(1,1.3,.5))
        for q in(-1,1): top(q*.14,-.31,2.235,.05,mat('#ffb52a',isik=1.2),(1,.7,.8));dondur([(.13,0),(.09,.16),(0,.32)],pm,(q*.24,.08,2.06),(1,.55,1),(-.1,q*.25,0),n=14);dondur([(.08,0),(.05,.12),(0,.22)],mat('#c98f86',0,.8),(q*.235,.0,2.08),(1,.4,1),(-.1,q*.25,0),n=12);levha([(-.03,0),(.03,0),(0,-.11)],.03,mat('#f7f2e4'),(q*.085,-.52,2.02),(0,0,0),.004)
def der(s,p):   # derviş: uzun sikke, açılan tennure, sema duruşu
    c1,c2=BOLR['der'];t=kum(c1);ak=mat('#f3ead0',0,.85);be=kum('#f3ead0');v=p=='v';al=ALT();govde(be);ac=.34 if not v else .62;uz=.58 if not v else .42
    for m,z,k,o in((be,.74,1,0),(mat('#e2d6b8',0,.9),.7,.92,.05)): 
        def fn(u,w,z=z,k=k,o=o): a=2*pi*u;r=.4+ac*k*w**.8+.04*w*sin(11*a+(1.6*w if not v else 3.5*w));return (r*sin(a)+.04*s*w,-r*.9*cos(a),z-uz*(w if not v else w**1.5)-o)
        kumas(fn,88,9,m,.04)
    kumas(lambda u,w:(lambda a,r:(r*sin(a)+.04*s,-r*.9*cos(a),.74-uz-.01+.05*w))(2*pi*u,.4+ac+.04*sin(11*2*pi*u+(1.6 if not v else 3.5))),88,1,t,.055)
    for q in(-1,1): kumas(lambda u,w:(q*(.475+.02*w)*sin(.16+.05*w+1.5*u),-(.395+.03*w)*cos(.16+.05*w+1.5*u),1.25-.05*u-(.52-.1*max(0,.3-u)/.3)*w),12,10,t,.045)
    dondur([(.42,.62),(.455,.64),(.455,.76),(.42,.78)],kum(c2),s=(1,.86,1),n=32);top(0,-.4,.7,.05,al,(1.2,.5,1));kumas(lambda u,w:(-.12+.09*(u-.5)-.04*w,-.44-.42*w,.68-.3*w),2,6,kum(c2),.03)
    sa,so=((.72,-.06,1.3),(.72,-.3,1.72)),((-.72,-.04,1.0),(-.96,-.3,.94))
    if v: sa,so=((.74,-.1,1.24),(.98,-.34,1.62)),((-.74,-.06,1.1),(-1.04,-.28,1.14))
    kol2(TEN(),be,1,*sa,(0,-.3,1),k=1.05);kol2(TEN(),be,-1,*so,(-.3,-.9,-.2),k=1.05)
    for d,e in(sa,so): f=V(e)-V(d);f.normalize();c=V(d)*.55+V(e)*.45
    for (d,e) in(sa,so):
        f=V(e)-V(d);f.normalize()
        with grup(*(V(d)+f*.02),mx=yon(f)): dondur([(.12,-.04),(.16,.1),(.21,.2),(.22,.22)],be,kal=.03,n=20);halka(0,0,.215,.215,.014,t,n=20)
    with grup(0,-.02,.02,r=(-.06,.1 if not v else .2,.02)):
        sk=mat('#6a4a30',0,.75);yuz('#6a4a30','#6a4a30',ince=.7)
        for i in range(9): t_=(i-4)/4;kil([(.34*t_,-.26+.14*t_*t_,1.45),(.3*t_,-.37+.1*t_*t_,1.3),(.14*t_,-.4,1.13+.1*abs(t_))],[.06,.075,.008],sk)
        [kil([(q*.37,-.02,1.62),(q*.42,.0,1.42),(q*.38,.04,1.2)],[.08,.08,.01],sk) for q in(-1,1)]
        dondur([(.42,-.02),(.41,.12),(.385,.4),(.35,.66),(.3,.76),(.18,.8),(0,.81)],t,(0,.03,1.72),(1,1,1),n=36);dondur([(.425,-.04),(.445,0),(.43,.09),(.42,.1)],kum(c2),(0,.03,1.73),n=36,kal=.02)
    if EV:   # rüzgâr kuşakları
        w=mat('#5fd8ff',isik=1.3);w2=mat('#c8f4ff',isik=1.2)
        for z,R,a0,L,m,r_ in((.3,1.1,.4,2.4,w,.035),(.62,1.2,2.6,2.0,w2,.025),(.95,1.15,4.6,2.2,w,.03)): kil([(R*cos(a0+L*i/12),R*.9*sin(a0+L*i/12),z+.16*i/12) for i in range(13)],[.004+r_*1.4*sin(pi*i/12) for i in range(13)],w if m is w else w2)
def orak(q=1):   # mor orak; sap z
    m=mat('#a040ff',isik=2.2) if EV else mat('#c9c4dc',.75,.25);k=ALT();uzuv((0,0,-.24),(0,0,.14),.04,.042,KDER());top(0,0,-.26,.055,k);halka(0,0,.13,.05,.018,k,n=14)
    n=14;D=[];I=[]
    for i in range(n+1): a=-.35+2.5*i/n;D.append((q*(.3-.38*cos(a)),.3+.38*sin(a)));w=.13*sin(pi*min(1,(i/n)*.85+.15))*(1-.0*i);I.append((q*(.3-(.38-w)*cos(a)),.3+(.38-w)*sin(a)))
    levha(D+I[::-1],.035,m,(0,-.0,-.0),(0,0,0),.006)
def gol(s,p):   # gölge: yüzsüz kukuleta, mor gözler, dumana karışan pelerin
    c1,c2=BOLR['gol'];t=kum(c1);k=kum(c2);v=p=='v';g=mat('#b45cff',isik=3);al=mat('#9a7fc0',.7,.3);govde(k)
    def fn(u,w): a=.5+(2*pi-1.0)*u;r=.43+.24*w+.03*w*sin(9*a);y=.2*abs(sin(a*4.5))+.08*abs(sin(a*11));return (r*sin(a)+.1*s*w,-r*.85*cos(a)+.14*w*w,1.24-(1.16-y*.8)*w)
    kumas(fn,80,14,t,.045);etek(k,None,.72,.42,.4,.1,7,s)
    dm=[mat('#6a3a9a',isik=.35),mat('#4a2470',isik=.2)]
    for i in range(10): a=i*.63+.3;r=.55+.1*(i%2);x,y=r*sin(a),-r*.8*cos(a)+.15;kil([(x,y,.3),(x*1.15+.06,y*1.1+.05,.16),(x*1.35+.1*sin(i),y*1.3+.16,.1+.05*(i%3)),(x*1.4+.22*sin(i*2),y*1.35+.3,.2+.06*(i%3))],[.1,.1,.07,.006],dm[i%2])
    for q in(-1,1): sekil(lambda X,Z:(X,-.39+.7*X*X,Z),[(q*.03,.82),(q*.05,.95),(q*.24,1.16),(q*.28,1.06),(q*.16,.9)],al,.035)
    top(0,-.42,1.0,.075,al,(1,.5,1.2));top(0,-.455,1.0,.05,g,(1,.6,1.3));dondur([(.42,.62),(.455,.64),(.455,.73),(.42,.75)],k,s=(1,.86,1),n=30)
    for q in(-1,1):
        with grup(q*.47,0,1.17,r=(0,q*.5,0)): dondur([(.22,-.1),(.21,.02),(.13,.11),(0,.14)],t,kal=.03,n=22);dondur([(.07,.08),(.05,.2),(0,.34)],al,n=12)
    eld=mat('#2a2036',0,.6)
    if not v:
        kol2(eld,k,1,(.7,-.12,.98),(.66,-.52,1.0),(0,-.5,1),lambda:orak(1),k=1);kol2(eld,k,-1,(-.72,-.1,.98),(-.62,-.5,.98),(0,-.5,1),lambda:orak(-1),k=1)
    else:
        kol2(eld,k,1,(.66,-.36,1.1),(.5,-.8,1.08),(.2,-1,.35),lambda:orak(-1),k=1);kol2(eld,k,-1,(-.78,-.02,1.2),(-.8,-.34,1.46),(-.2,-.2,1),lambda:orak(-1),k=1)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        top(0,.02,1.56,.38,mat('#0a0610',0,.95));kukul(c1,1.58);[kil([(q*.05,-.37,1.55),(q*.15,-.375,1.585),(q*.28,-.31,1.66)],[.022,.058,.008],mat('#b04dff',isik=2.2)) for q in(-1,1)]
        kil([(-.33,-.28,1.86),(0,-.33,2.04),(.33,-.28,1.86)],[.02,.03,.02],al);top(0,-.36,2.03,.055,g,(1,.6,1.3))
        EV and [kil([(q*.1,-.38,1.72),(q*.17,-.37,1.76),(q*.24,-.33,1.81)],[.01,.026,.004],mat('#b04dff',isik=2.2)) for q in(-1,1)]
L14=dict(dem=dem,avc=avc,der=der,gol=gol);OL=dict(avc=.97,der=.95,dem=1)
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];v=poz=='v'
    with grup(r=(0,0,YAW),o=OL.get(no,1)):
        pan=dict(dem=kum(BOLR['dem'][1]),avc=kum(BOLR['avc'][1]),der=kum('#e2d6b8'),gol=kum(BOLR['gol'][1]))[no]
        bacaklar(pan,mat(dict(dem='#3a2618',avc='#5a3a22',der='#5a3d24',gol='#2a2036')[no],0,.6,kenar=.4),s,poz,no=='der')
        with grup(0,-.06 if v and no!='der' else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else 0),r=(dict(dem=.2,avc=.12,der=0,gol=.16)[no] if v else .03,.1 if v and no=='der' else 0,(-.5 if no=='der' else -.14) if v else 0)): L14[no](s,poz)
if __name__=='__main__':
    for no in NO.split(','):
        Q.BOL={BOLR[no][0]:1,BOLR[no][1]:2}
        if ORN=='blend': kur(no,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        if ORN=='oyun':
            for ev,poz in [(e,k) for e in(0,1) for k in(sys.argv[4] if len(sys.argv)>4 else 'd1234vb') if not(e and k=='b')]:
                kur(no,'d' if poz=='b' else poz,ev);sahne(440 if poz=='b' else 144);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),no+'_'+('b' if poz=='b' else str(ev)+poz))
                for e in('','_m'):
                    if e: Q.maske()
                    bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
            continue
        for poz,ev,px in(('d',0,560),('v',0,340),('d',1,340)): kur(no,poz,ev);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),no+'_'+poz+('e' if ev else '')+'.png');bpy.ops.render.render(write_still=True)
