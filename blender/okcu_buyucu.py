# Okçu ve Büyücü: python okcu_buyucu.py <klasör> <okcA,okcB,buyA,buyB> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
from dusman0 import kol2,okluk,kukul,TAHT,PAS,GRI
from dalga import kurk
EV=0;YES='#3f7d44';KAH='#5a3d24';MOR='#4b3a9a';KMOR='#2f2466';BY=.13
def bacaklar(pan,cizme,s,p,et=0):   # et: 1 uzun entari, adım kısa
    for q in(-1,1):
        a=q*s;yur=p in 'y1234';kl=max(0,-a)*.2 if yur else 0;k=V((q*.19,0,.62+BY));b=V((q*(.25 if not yur else .2),.02+(.42 if p in '1234' else .3)*a*(.7 if et else 1),.13+kl));d=(k+b)/2+V((0,-.07,.02))
        uzuv(k,d,.16,.13,pan);uzuv(d,b,.13,.11,pan,.14);uzuv(d*.35+b*.65,b,.14,.125,cizme);dondur([(.14,0),(.165,.03),(.15,.07)],cizme,tuple(d*.4+b*.6),kal=.03,n=20);dondur([(0,-.1),(.13,-.1),(.15,-.07),(.14,.02),(.1,.07),(0,.08)],cizme,(b.x,b.y-.09,b.z),(1,1.6,1),n=20)
def okcuyay(c,uc,ters=.0,isi=None,gergin=1):   # ok ileri -y; ters>0: uçları geriye kıvrık (Türk yayı)
    m=TAHT(c);P=[];A=[-1.25+2.5*i/16 for i in range(17)]
    for a in A: k=max(0,abs(a)-.9)/.35;P.append((0,.32-.42*cos(a)-ters*k**1.5*.9,.76*sin(a)+(.05*ters*k*(1 if a>0 else -1))))
    kil(P,[.02+.032*(1-abs(a)/1.25)**.5 for a in A],isi or m);uzuv(P[7],P[9],.062,.062,uc);[uzuv(P[i],P[i+1],.046,.046,uc) for i in(3,12)]
    o=(0,.34 if gergin else .1,0);[uzuv(P[j],o,.009,.009,mat('#efe6d0',isik=.6)) for j in(0,-1)]
    if gergin:
        uzuv((0,.34,0),(0,-.46,0),.018,.018,TAHT('#c9a06a'));dondur([(.055,0),(.038,.05),(0,.18)],mat('#7dffe0',isik=3) if isi else PAS('#dbe3ec'),(0,-.46,0),rot=(pi/2,0,0),n=8);[levha([(0,0),(.07,.03),(.07,.15),(0,.13)],.012,mat('#c4211a'),(0,.32,0),(pi/2,a,0)) for a in(0,2.1,4.2)]
def okkol(kolm,eld,p,c,uc,ters):
    v=p=='v';isi=mat('#4af0d0',isik=1.5) if EV else None
    kol2(eld,kolm,1,(.62,-.3,1.06),(.52,-.74,1.14),(0,0,1),None,k=.95);kol2(eld,kolm,-1,(-.66,-.02,1.06),(-.18,-.4,1.16) if not v else (-.42,-.06,1.3),(0,0,1),k=.95)
    with grup(.36,-.72,1.14,r=(0,0,-.18),o=1.05): okcuyay(c,uc,ters,isi,0 if v else 1)
def okcA(s,p):   # orman avcısı: kukuleta, deri yelek
    g=kum(YES);d=mat(KAH,0,.62,kenar=.45);pelerin(g,None,s,.95,.5) if 0 else kumas(lambda u,v:((u-.5)*2*(.42+.34*v)+.05*s*v,.3+.3*v**1.4+.05*v*sin(u*19),1.24-.9*v-(.12*(abs((u*6)%1-.5)*2) if v>.92 else 0)),30,10,g,.05);govde(d)
    etek(g,None,.7,.32,.42,.12,7,s);kemer(KDER(),lambda:(kutu(0,-.38,.68,.15,.05,.14,ALT(),.03),kutu(.27,-.33,.6,.17,.12,.17,DERI(),.04)))
    for i in range(4): kil([(-.07,-.36-.004*i,.8+.1*i),(.07,-.365,.85+.1*i)],[.014,.014],mat('#e8d8b0'));
    kil([(-.36,-.2,1.2),(-.05,-.4,.98),(.33,-.3,.74)],[.045]*3,KDER());okluk(5)
    for q in(-1,1):
        with grup(q*.46,0,1.16,r=(0,q*.5,0)): dondur([(.2,-.06),(.19,.05),(.11,.12),(0,.14)],d,kal=.03,n=22)
    okkol(g,DERI(),p,'#7a4a26',KDER(),0)
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        yuz('#6a3a18');[kil([(x,-.3,1.94),(x*1.15+.03,-.42,1.82),(x*1.2+.08,-.41,1.7+.03*(i%2))],[.08,.08,.01],mat('#8a4a1f',0,.75)) for i,x in enumerate((-.2,-.1,0,.1,.2))]
        kukul(YES,1.58);levha([(0,0),(.06,.18),(.02,.5),(-.05,.2)],.02,mat('#f2ead8'),(.36,-.05,1.82),(-.5,.6,0));levha([(0,0),(.05,.14),(.02,.38),(-.04,.16)],.02,mat('#c4211a'),(.38,.02,1.8),(-.8,.7,0))
def okcB(s,p):   # Selçuklu okçusu: kürklü börk, kaftan, Türk yayı
    g=kum(YES);al=ALT();govde(g);etek(g,al,.72,.5,.42,.17,7,s);kd=mat(KAH,0,.62,kenar=.4)
    for q in(-1,1): kumas(lambda u,v:(q*(.035+.07*u+.1*(1-v)**2),-.385+.1*(1-v)**2-.02*u-.09*max(0,v-.55)-.02,1.24-.98*v),3,12,al,.028)
    [kutu(0,-.415,z,.16,.02,.028,al,.008) for z in(.82,.92,1.02)];dondur([(.43,.6),(.47,.62),(.475,.68),(.47,.74),(.43,.76)],kum('#c4211a'),s=(1,.84,1),n=32);top(0,-.42,.68,.08,al,(1.1,.5,1));kumas(lambda u,v:(-.2+.08*(u-.5)-.04*v,-.4-.06*v,.66-.3*v),2,7,kum('#c4211a'),.03)
    with grup(-.42,-.02,.5,r=(.3,-.25,0)): dondur([(0,0),(.1,0),(.14,.34),(.12,.34)],kd,s=(1,.55,1),n=20);halka(0,0,.33,.13,.02,al,s=(1,.55,1),n=20);[uzuv((x,0,.2),(x*1.2,0,.52),.013,.013,TAHT('#c9a06a')) for x in(-.06,-.02,.02,.06)];[top(x*1.2,0,.5,.035,mat('#efe6d0'),(.5,.5,1.8)) for x in(-.06,-.02,.02,.06)]
    kil([(-.36,-.2,1.2),(-.05,-.42,.98),(.36,-.3,.72)],[.038]*3,kd);kurk(1.24,.3,.075,18,c='#6b4a30')
    okkol(g,kd,p,'#7a2a1c',al,.34);[halka(*c,.115,.03,al,r_,n=18) for c,r_ in(((.56,-.58,1.11),(1.2,0,0)),)]
    with grup(0,-.02,.02,r=(-.1,0,.02)):
        yuz('#1f120b','#1f120b',ince=.7);kil([(0,-.37,1.3),(0,-.4,1.2),(.0,-.38,1.1)],[.06,.05,.006],mat('#1f120b',0,.7));[kil([(q*.37,-.02,1.56),(q*.43,-.05,1.36),(q*.42,-.1,1.1)],[.06,.07,.03],mat('#1f120b',0,.7)) for q in(-1,1)];[halka(q*.42,-.1,1.14,.035,.018,al,n=14) for q in(-1,1)]
        dondur([(.4,0),(.4,.12),(.33,.34),(.2,.5),(.07,.58),(0,.6)],g,(0,.03,1.74),(1,1,1),n=32,dil=lambda a,z:1+.02*cos(a*8));kurk(1.77,.4,.115,26,y=.03,c='#6b4a30',s=1);top(0,-.44,1.9,.06,al,(1,.5,1.1));top(0,-.47,1.9,.032,mat('#d8202f',0,.15,isik=.5))
        levha([(0,0),(.07,.2),(.03,.62),(-.06,.24)],.02,mat('#f2ead8'),(.2,-.2,2.0),(-.15,.45,0));levha([(0,0),(.05,.16),(.02,.44),(-.045,.18)],.02,mat('#2a2420'),(.24,-.16,1.98),(-.35,.75,0))
def alevtop(r,o=1):   # ateş topu
    top(0,0,0,r,mat('#ff6a14',isik=2.2));top(0,-r*.45,-.02,r*.68,mat('#ffc53a',isik=3.5));top(0,-r*.8,-.03,r*.36,mat('#fff3b0',isik=5))
    for i in range(7): a=i*.9;h=r*(1.5+.7*(i%3))*o;dondur([(0,0),(r*.42,r*.2),(r*.3,h*.55),(0,h)],mat('#ff6a14' if i%2 else '#ff9a2a',isik=2.6),(r*.62*cos(a),r*.45*sin(a),r*.15),rot=(.25*sin(a),.35*cos(a),0),n=10)
def asaA():   # budaklı asa, ateş küresi
    kil([(0,0,-.95),(.02,0,-.4),(-.02,0,.1),(.02,0,.52)],[.045,.05,.048,.06],TAHT('#6a4022'))
    for i in range(4): a=i*pi/2+.4;kil([(.02,0,.48),(.17*cos(a),.17*sin(a),.6),(.2*cos(a),.2*sin(a),.8),(.1*cos(a),.1*sin(a),.96)],[.045,.04,.03,.006],TAHT('#6a4022'))
    halka(0,0,.42,.06,.022,ALT(),n=16);halka(0,0,-.3,.055,.02,ALT(),n=16)
    with grup(.02,0,.76): alevtop(.15 if not EV else .2,1 if not EV else 1.4)
def yildiz(x,y,z,r,m,rot=(0,0,0)): levha([(r*(1 if i%2==0 else .42)*sin(i*pi/5),r*(1 if i%2==0 else .42)*cos(i*pi/5)) for i in range(10)],.03,m,(x,y,z),rot,.008)
def entari(m,kenar,s,uz=.6): etek(m,kenar,.78,uz,.41,.2,8,s)
def buyA(s,p):   # ak sakallı büyücü: sivri külah, ateş asası
    m=kum(MOR);k=kum(KMOR);al=ALT();v=p=='v';kumas(lambda u,v_:((u-.5)*2*(.44+.36*v_)+.05*s*v_,.3+.34*v_**1.4+.05*v_*sin(u*19),1.25-1.08*v_),30,10,k,.05);govde(m);entari(m,al,s)
    kumas(lambda u,w:((u-.5)*(.2+.08*w),-.4-.13*w,.72-.5*w),4,8,k,.03);yildiz(0,-.5,.42,.075,al,(-.25,0,0));dondur([(.43,.66),(.46,.68),(.46,.76),(.43,.78)],k,s=(1,.84,1),n=32);top(0,-.4,.72,.07,al,(1.2,.5,1));[yildiz(x,y,z,.05,al,(-.2,0,a)) for x,y,z,a in((.3,-.42,.45,.6),(-.34,-.4,.38,-.6))]
    if not v: kol2(TEN(),m,1,(.7,-.1,1.0),(.68,-.48,1.04),(.1,-.1,1),asaA,k=1.0);kol2(TEN(),m,-1,(-.68,-.1,.98),(-.52,-.5,1.0),(0,0,1))
    else: kol2(TEN(),m,1,(.66,-.25,1.18),(.56,-.68,1.3),(.25,-.75,.75),asaA,k=1.0);kol2(TEN(),m,-1,(-.7,-.2,1.15),(-.6,-.55,1.42),(0,0,1))
    with grup(0,-.02,.03,r=(-.1,0,.02)):
        bz=mat('#f2eee2',0,.85);yuz('#e8e4d6');[kil([(q*.01,-.4,1.42),(q*.14,-.43,1.4),(q*.28,-.38,1.34),(q*.36,-.34,1.2)],[.05,.065,.05,.008],bz) for q in(-1,1)]
        for i in range(9): t=(i-4)/4;kil([(.34*t,-.28+.12*t*t,1.42),(.34*t,-.4+.1*t*t,1.22),(.22*t,-.47+.05*t*t,.98),(.1*t,-.48,.72+.24*abs(t))],[.08,.1,.085,.008],bz)
        [kil([(.37*sin(a),.03-.3*cos(a),1.7),(.45*sin(a),.06-.3*cos(a),1.5),(.46*sin(a),.1-.3*cos(a),1.25)],[.07,.08,.01],bz) for a in(-2.7,-2.1,-1.5,1.5,2.1,2.7,3.14)]
        dondur([(.3,.04),(.62,-.02),(.68,.0),(.62,.05),(.4,.08)],m,(0,.02,1.76),rot=(.08,0,0),n=40,dil=lambda a,z:1+.05*sin(a*3));kil([(0,.03,1.76),(0,.05,1.98),(.03,.08,2.2),(.1,.13,2.4),(.24,.14,2.5),(.34,.08,2.42)],[.42,.32,.22,.13,.07,.02],m)
        halka(0,.03,1.84,.4,.05,k,n=36);kutu(0,-.41,1.85,.15,.05,.13,al,.03);top(0,-.44,1.85,.04,mat('#ff7a2a',isik=1.5));yildiz(-.14,-.27,2.05,.08,al,(-.35,0,.3));yildiz(.16,-.14,2.22,.06,al,(-.3,0,-.5));yildiz(.34,.06,2.38,.06,al)
def kitap():   # açık büyü kitabı, havada
    k=mat('#8a1f2b',0,.6);[kutu(q*.17,0,0,.34,.05,.44,k,.02,(0,0,q*.35)) for q in(-1,1)];[kutu(q*.16,-.05,0,.29,.05,.38,mat('#f5ecd2',0,.8),.015,(0,0,q*.35)) for q in(-1,1)];[kutu(q*.16,-.085-.0,z,.2,.01,.018,mat('#ff9a2a',isik=1.5),.003,(0,0,q*.35)) for q in(-1,1) for z in(-.1,-.03,.04,.11)]
def buyB(s,p):   # müneccim: sarık, yıldızlı kaftan, avucunda ateş, havada kitap
    m=kum(MOR);k=kum(KMOR);al=ALT();v=p=='v';kumas(lambda u,v_:((u-.5)*2*(.42+.3*v_)+.05*s*v_,.3+.28*v_**1.4+.04*v_*sin(u*17),1.25-1.02*v_),30,10,m,.05);govde(k);entari(k,al,s)
    for q in(-1,1): kumas(lambda u,w:(q*(.16+.2*u+.1*w),-.34-.2*w+.16*u*u-.0*u,1.22-1.0*w),5,14,m,.04);kumas(lambda u,w:(q*(.14+.04*u+.1*w),-.355-.2*w,1.22-1.0*w),2,14,al,.03)
    dondur([(.43,.64),(.47,.66),(.47,.77),(.43,.79)],kum('#c8862a'),s=(1,.86,1),n=32);top(0,-.43,.71,.08,al,(1,.5,1));top(0,-.47,.71,.04,mat('#3ac8ff',0,.1,isik=.8));[yildiz(x,y,z,.055,al,(-.2,0,a)) for x,y,z,a in((.0,-.5,.45,0),(.02,-.4,1.0,0),(-.05,-.54,.28,.3))]
    halka(0,-.3,1.14,.2,.02,al,(1.1,0,0),n=24);top(0,-.44,1.02,.05,mat('#3ac8ff',0,.1,isik=.8))
    at=lambda:None
    if not v: kol2(TEN(),m,1,(.72,-.12,.98),(.7,-.52,1.1),(0,-.3,1),k=1.0);F=(.72,-.58,1.38);kol2(TEN(),m,-1,(-.72,-.1,.96),(-.62,-.5,.98),(0,0,1))
    else: kol2(TEN(),m,1,(.68,-.3,1.16),(.56,-.78,1.22),(.1,-.9,.4),k=1.0);F=(.6,-1.06,1.36);kol2(TEN(),m,-1,(-.76,-.1,1.1),(-.74,-.45,1.34),(0,0,1))
    with grup(*F): alevtop(.17 if not EV else .24,1 if not EV else 1.4)
    with grup(-.72,-.56,1.36 if not v else 1.66,r=(-.45,0,.25)): kitap()
    for q in(-1,1): dondur([(.11,0),(.19,-.14),(.2,-.16)],m,(q*.66,-.36,1.0),rot=(1.2,0,0),kal=.03,n=20)
    with grup(0,-.02,.03,r=(-.1,0,.02)):
        sk=mat('#2a1c14',0,.75);yuz('#2a1c14','#1f120b',ince=.7)
        for i in range(7): t=(i-3)/3;kil([(.33*t,-.27+.12*t*t,1.44),(.3*t,-.37+.09*t*t,1.28),(.12*t,-.4,1.06+.14*abs(t))],[.07,.085,.008],sk)
        b=kum('#f0e8d4')
        for i in range(5): halka(0,.02,1.76+.085*i,.43-.045*max(0,i-1),.085,b,(.13*(-1)**i,.2*(-1)**i,0),n=32)
        top(0,.03,2.06,.3,b,(1,1,.62));dondur([(.2,0),(.16,.16),(.06,.26),(0,.28)],m,(0,.03,2.14),n=24);top(0,-.43,1.92,.085,al,(1,.5,1.3));top(0,-.47,1.92,.05,mat('#3ac8ff',0,.1,isik=.8),(1,.6,1.3));kil([(0,-.42,2.0),(.03,-.38,2.26),(.12,-.28,2.46)],[.03,.06,.008],mat('#f7f2e4',0,.8))
    with grup(0,.1,0) : [yildiz(x,y,z,.06,mat('#ffe27a',isik=2)) for x,y,z in((-.62,-.1,1.95),(.58,-.05,1.9),(.72,0,1.66))]
L10=dict(okcA=okcA,okcB=okcB,buyA=buyA,buyB=buyB);OL={}
def kur(no,poz,ev=0):
    global EV
    EV=ev;bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];buy=no[:3]=='buy'
    with grup(r=(0,0,YAW),o=OL.get(no,1)):
        bacaklar(kum('#3a3044' if buy else '#4a4034'),mat('#4a2c1a' if no!='okcB' else '#8a2a1c',0,.6,kenar=.4),s,poz,buy)
        with grup(0,-.05 if poz=='v' else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else 0),r=(.1 if poz=='v' else .03,0,-.1 if poz=='v' else 0)): L10[no](s,poz)
if __name__=='__main__':
    Q.BOL={YES:1,KAH:2,MOR:1,KMOR:2}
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
