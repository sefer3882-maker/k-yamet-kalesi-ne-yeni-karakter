# Sıradan zombi seçenekleri: python zombi.py <klasör> <1|2|3|4> [örnek sayısı | blend | oyun]
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q
from sovalye2 import *
DIS=lambda:mat('#f0e6c4',0,.5,kenar=.1);KAN=lambda:mat('#8e0f12',0,.25,kir=.05);IC=lambda:mat('#2a0708',0,.5,kenar=0)
def ten(c): return mat(c,0,.6,kenar=.25,kir=.3,derin=.45)
def kafa(t,z=1.5,gen=1):   # iri, çökük yanaklı kafa
    dondur([(0,-.4),(.17,-.38),(.27,-.27),(.33,-.13),(.42,.03),(.43,.2),(.33,.37),(.16,.45),(0,.47)],t,(0,0,z),(gen,.94,1),n=28)
def gz(x,y,z,r,c,g=5): top(x,y+.03,z,r*1.45,IC(),(1,.45,1));top(x,y-.01,z,r,mat(c,isik=g),(1,.55,1));top(x+.01,y-.055,z,r*.32,mat('#3a0a00',0,.3,kenar=0),(1,.4,1))
def agiz(z,w=.17,h=.09,n=5,y=-.33):
    top(0,y,z,1,IC(),(w,.1,h))
    for i in range(n):
        x=(i-(n-1)/2)/(n/2)*w*.85;k=.03+.012*(i%2)
        for s in((1,-1) if i%2 else (1,)): dondur([(0,0),(k*.8,.01),(k*.7,.05),(0,.085+.02*(i%3))],DIS(),(x,y-.085+.35*x*x,z+s*h*.75),rot=(pi if s>0 else 0,0,0),n=8)
def sac(c,n=9,z=1.5):
    for i in range(n): a=-1.2+2.4*i/(n-1);kil([(.25*sin(a),.1*cos(a)-.05,z+.42),(.36*sin(a),.16,z+.5-.05*abs(a)),(.47*sin(a)+.04*(i%2),.16+.1*(i%3),z+.3-.16*abs(a))],[.05,.05,.006],mat(c,0,.85))
def yirtik(m,z0,uz,r0,ac,yr=.8,n=11,den=.16,s=0):   # dişli kenarlı kumaş
    def fn(u,v): a=2*pi*u;d=uz*(1+den*2*(abs((u*n)%1-.5)*2-.5)+den*sin(a*3));r=r0+ac*v+.015*v*sin(7*a);return (r*sin(a)+.04*s*v,-r*yr*cos(a),z0-d*v)
    kumas(fn,n*6,5,m,.04,0)
def yama(P,m,y,z,x=0): levha(P,.03,m,(x,y,z),bev=.006)
def dikis(x,y,z,L,r=(0,0,0)):
    with grup(x,y,z,r=r): kutu(0,0,0,L,.02,.018,IC(),.004);[kutu(-L/2+L*(i+.5)/4,-.005,0,.014,.022,.07,IC(),.003) for i in range(4)]
def eller(t,pence=1,k=1):   # el, uzuvun ucu (0,0,0), parmaklar +z
    top(0,0,0,.12*k,t,(1.1,.75,1.1))
    for i in range(4): x=(i-1.5)*.06*k;kil([(x,0,.05),(x*1.3,-.02,.16*k),(x*1.45,-.08,.24*k)],[.036*k,.033*k,.026*k],t);pence and dondur([(.022*k,0),(.016*k,.05*k),(0,.11*k)],mat('#4a3a2a',0,.4),(x*1.45,-.08,.23*k),rot=(.5,0,0),n=8)
    kil([(.1*k,0,0),(.17*k,-.04,.06),(.17*k,-.08,.13)],[.038*k,.034*k,.026*k],t)
def kollar(t,kolm,s,kes=(.45,.55),poz='d',k=1,gen=.46,alcak=0):
    for q in(-1,1):
        o=V((q*gen,0,1.06));v=poz=='v';y=(.05 if q>0 else -.05)*s*2
        d=V((q*(gen+.14),-.3+y,1.02-.06*alcak));e=V((q*(gen-.02),-.68+y+(-.08 if v else 0),1.02+.07*q+(.24 if v else -.05)-.35*alcak*(not v)))
        uzuv(o,d,.13*k,.1*k,kolm if kolm else t);uzuv(o+(d-o)*.8,e,.095*k,.085*k,t,.11*k)
        kolm and uzuv(o+(d-o)*.5,o+(d-o)*1.15,.125*k,.14*k,kolm)
        with grup(*e,mx=yon(e-d+V((0,0,-.12 if not v else .1)),V((0,0,-1)))): eller(t,k=k)
def bacaklar(t,pan,ayak,s,poz,k=1,gen=.18):
    for q in(-1,1):
        a=q*s;kl=max(0,-a)*.16 if poz not in 'dv' else 0;y=.02+.34*a;dz=V((q*(gen+.03),y*.5-.1,.38+kl*.5));b=V((q*(gen+.05),y,.12+kl));uzuv((q*gen,0,.66),dz,.155*k,.13*k,pan);uzuv(dz,b,.13*k,.1*k,t)
        uzuv(dz+(V((q*gen,0,.66))-dz)*.2,dz+(b-dz)*.4,.14*k,.155*k,pan)
        if ayak: dondur([(0,-.1),(.12,-.1),(.14,-.06),(.13,.03),(.1,.1),(0,.11)],ayak,(b.x,b.y-.08,b.z),(1,1.5,1),n=18)
        else: top(b.x,b.y-.08,b.z-.02,.115*k,t,(1.05,1.55,.75));[top(b.x+(i-1)*.07,b.y-.25,b.z-.05,.045,t) for i in range(3)]
def gvd(m,k=1,kam=0): dondur([(0,.56),(.3,.56),(.35,.64),(.37+kam,.78),(.4+kam*.6,.95),(.42,1.07),(.36,1.18),(.2,1.26),(.13,1.32)],m,s=(k,.76*k,1))
def kaburga(y=-.3,z=.92,x=.14):
    top(x,y+.03,z,1,IC(),(.15,.08,.17))
    for i in range(3): kil([(x-.12,y-.035,z+.09-.085*i),(x,y-.075,z+.1-.085*i),(x+.13,y-.02,z+.07-.085*i)],[.02,.024,.016],DIS())
def z1(s,p):   # köylü zombi
    t=ten('#7fb04a');g=kum('#8a5a34');bacaklar(t,kum('#4a3c30'),mat('#3a2617',0,.7),s,p)
    with grup(0,0,.03*abs(s),r=(.12,0,.1*s)):
        gvd(g);yirtik(g,.72,.24,.37,.08,s=s);halka(0,0,.7,.375,.03,DERI(),s=(1,.8,1));kaburga();yama([(-.1,-.08),(.1,-.1),(.11,.08),(-.09,.1)],kum('#b08a4a'),-.335,.78,-.16)
        [top(x,-.34,z,r,KAN(),(1,.35,1.3)) for x,z,r in((.2,.74,.07),(.08,.72,.05),(.27,.66,.04))];kollar(t,g,s,poz=p)
        with grup(0,-.05,0,r=(-.18,.12,-.04)):
            kafa(t);gz(-.155,-.37,1.55,.085,'#ffd21a');gz(.16,-.36,1.53,.065,'#ffd21a');agiz(1.3);top(0,-.415,1.43,.045,IC(),(1,.5,.8));sac('#3a2a1c');dikis(.16,-.3,1.76,.2,(.55,.3,.2));top(-.28,.0,1.86,.16,mat('#e07a8a',0,.35),(1.1,1,.55));[halka(-.28+.05*i,-.03,1.9,.05,.022,mat('#c05a70',0,.35),(.3,0,0)) for i in(-1,0,1)]
            for q in(-1,1): top(q*.42,.02,1.5,.1,t,(.5,.8,1.2))
def z2(s,p):   # asker zombi
    t=ten('#8fb58a');g=ZIN();bacaklar(t,kum('#5a3a2a'),mat('#4a3322',0,.6),s,p);ps=mat('#8f7f74',.6,.5,kir=.5)
    with grup(0,0,.03*abs(s),r=(.12,0,.1*s)):
        gvd(g);yirtik(kum('#7a1f1a'),.95,.52,.41,.06,s=s);halka(0,0,.7,.405,.035,DERI(),s=(1,.8,1));kutu(0,-.34,.7,.14,.05,.13,ps,.02);kollar(t,g,s,poz=p);dondur([(0,.2),(.15,.17),(.23,.05),(.24,-.03)],ps,(-.47,0,1.08),rot=(0,-.4,0),kal=.03,n=22)
        uzuv((.16,-.25,1.0),(.3,-.75,1.22),.022,.02,mat('#8a5a2b'));[levha([(0,0),(.06,.05),(.06,.2),(0,.14)],.012,mat('#e8e0d0'),(.3+.0,-.73,1.2),(1.1,0,a)) for a in(0,1.57,3.14,4.7)];top(.16,-.33,1.0,.07,KAN(),(1,.5,1))
        with grup(0,-.05,0,r=(-.2,-.1,-.04)):
            kafa(t);gz(-.155,-.385,1.5,.08,'#ff5a1a');gz(.155,-.385,1.5,.08,'#ff5a1a');agiz(1.28,.15,.07);top(0,-.415,1.41,.045,IC(),(1,.5,.8))
            dondur([(.44,0),(.445,.1),(.41,.25),(.32,.38),(.17,.47),(.06,.52),(0,.58)],ps,(0,.04,1.57),(1,1,1),kal=.03,n=34,dil=lambda a,z:1-.07*max(0,1-((a-1.1)**2)*9)*min(1,z*5));halka(0,.04,1.6,.445,.032,mat('#9a5a2c',.4,.7,kir=.5),n=34);[top(x,y,z,.07,mat('#9a5a2c',.2,.8,kir=.5),(1,1,.5)) for x,y,z in((.2,-.28,1.86),(-.28,-.1,1.9))];kil([(0,.04,2.12),(0,.3,2.2),(0,.5,1.95)],[.03,.09,.01],kum('#7a1f1a'));kutu(0,-.47,1.52,.07,.05,.26,ps,.02);percin(.465,1.6,12,CEL(),1,.018)
            dikis(-.2,-.33,1.36,.16,(0,.4,-.5))
def z3(s,p):   # mezar zombisi (kefenli)
    t=ten('#8a9a8c');k=kum('#d8cba8');bacaklar(t,k,None,s,p,.9)
    with grup(0,0,.03*abs(s),r=(.14,0,.1*s)):
        gvd(t,.92);yirtik(k,1.14,.66,.38,.08,n=9,den=.2,s=s)
        for i in range(4): halka(0,0,.76+.11*i,.395+.01*i,.03,kum('#c4b48c'),(.12*(-1)**i,.08,0),(1,.8,1))
        kollar(t,None,s,poz=p,k=.88);[halka(q*.56,-.24-.07*i,1.03,.12,.026,k,(1.35,q*.2,0),n=16) for q in(-1,1) for i in range(3)]
        with grup(0,-.05,0,r=(-.18,.08,-.04)):
            kafa(t,gen=.95);gz(-.15,-.36,1.53,.08,'#5affc8');gz(.15,-.36,1.53,.08,'#5affc8');agiz(1.28,.13,.11,4);top(0,-.41,1.41,.045,IC(),(1,.5,.9))
            for i in range(4): halka(0,0,1.7+.075*i,.42-.045*i,.045,k,(.1*(-1)**i,.16*(-1)**i,0),(.97,.95,1))
            top(0,.03,1.93,.24,k,(1,1,.5));kumas(lambda u,v:(.3+.12*u+.05*sin(v*6),.2+.25*v,1.78-.5*v+.1*(u-.5)),3,8,k,.03)
        for x,y in((.3,.1),(-.34,.08)): top(x,y,1.2,.08,mat('#6a4a2a',0,.9,kir=.5),(1.3,1,.6))
        top(-.1,-.34,.9,.06,mat('#6a4a2a',0,.9),(1.4,.4,1))
def z4(s,p):   # vahşi zombi: kambur, iri ağızlı
    t=ten('#9ac83a');g=kum('#54465e');bacaklar(t,g,None,s,p,1.05,.21)
    with grup(0,0,.03*abs(s)-.04,r=(.2,0,.12*s)):
        gvd(t,1.1,.05);yirtik(g,.74,.2,.42,.08,n=7,s=s);kumas(lambda u,v:(-.3+.62*v+.1*(u-.5),-.3-.09*sin(v*pi),1.2-.55*v+.14*(u-.5)),3,10,g,.035);kollar(t,None,s,poz=p,k=1.18,gen=.5,alcak=.1)
        for i in range(4): dondur([(.06,0),(.045,.08),(0,.2)],DIS(),(0,.3+.03*sin(i),1.22-.15*i),rot=(-1.1,0,0),n=10)
        for x,z in((.25,1.0),(-.22,.72),(.3,.8)): top(x,-.3,z,.055,mat('#d8e86a',0,.3),(1,.5,1))
        with grup(0,-.12,-.1,r=(-.22,.05,-.04)):
            kafa(t,gen=1.08);top(0,-.17,1.24,.3,t,(1.1,.95,.62));gz(-.18,-.36,1.6,.1,'#ff3a1a',6);gz(.17,-.37,1.62,.062,'#ff3a1a',6);agiz(1.32,.25,.14,7,-.36);top(0,-.43,1.5,.04,IC(),(1.3,.5,.7))
            for q in(-1,1): kil([(q*.06,-.42,1.68),(q*.2,-.41,1.74),(q*.32,-.3,1.72)],[.04,.05,.01],t);dondur([(.08,0),(.06,.1),(0,.26)],t,(q*.42,.03,1.58),rot=(0,q*1.1,0),s=(1,.5,1),n=12)
            kil([(0,-.42,1.24),(.05,-.5,1.14),(.08,-.48,1.02)],[.05,.05,.02],mat('#c8405a',0,.3));[kil([(.1*i,.05,1.94),(.14*i,.1,2.08),(.2*i+.03,.2,2.14)],[.025,.02,.004],mat('#2a2030')) for i in(-1,0,1)]
Z={'1':z1,'2':z2,'3':z3,'4':z4}
def kur(no,poz):
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s={'d':.35,'y':1,'v':-.5,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz]
    with grup(r=(0,0,YAW)): Z[no](s,poz)
if __name__=='__main__':
    if ORN=='blend': kur(NO,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,'zombi-%s.blend'%NO)),compress=True);sys.exit()
    if ORN=='oyun':   # maske: 1 deri, 2 bez
        Q.BOL={'#8a9a8c':1,'#d8cba8':2,'#c4b48c':2}
        for poz,px in [(k,144) for k in (sys.argv[4] if len(sys.argv)>4 else 'd1234vb')]:
            kur(NO,'d' if poz=='b' else poz);sahne(440 if poz=='b' else 144);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),'z%s_%s'%(NO,'b' if poz=='b' else '0'+poz))
            for e in('','_m'):
                if e: Q.maske()
                bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
        sys.exit()
    for poz,px in(('d',620),('y',300),('v',300)): kur(NO,poz);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),'z%s_%s.png'%(NO,poz));bpy.ops.render.render(write_still=True)
