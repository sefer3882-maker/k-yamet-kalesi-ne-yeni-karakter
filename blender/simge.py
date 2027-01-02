# Simgeler (seviye kartları, silah yuvaları, pazar, yadigârlar, menü): python simge.py <klasör> <ad,...|hepsi> [örnek sayısı | oyun]
# Merkez (0,0,.98), kadraj 1.75. Emoji eşleşmesi index.html içinde SIM3
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import silah as W, esya as E, yoldas as YO
from silah import *
from zombi import DIS,agiz
from yoldas import kandil,kuru
MER=lambda **k:grup(0,0,.98,**k)
def cevir(a,f,o=1,x=0,z=0):   # hazır silahı merkez çevresinde döndür
    with grup(x,0,.98+z,r=(0,a,0),o=o):
        with grup(0,0,-.98): f()
YESL=lambda c='#5fae4a':mat(c,0,.55,kenar=.4);KIRM=lambda:mat('#d8281f',0,.35,kenar=.3)
yld=lambda R,r,n=5,a0=0:[((R if i%2==0 else r)*sin(a0+i*pi/n),(R if i%2==0 else r)*cos(a0+i*pi/n)) for i in range(2*n)]
def yay():
    with MER(r=(0,-.785,0)):
        m=TH('#8a5426');P=[(-.42+.62*cos(a)-.0,0,.78*sin(a)) for a in (-1.3,-1,-.6,-.2,.2,.6,1,1.3)];kil(P,[.035,.05,.065,.075,.075,.065,.05,.035],m);[uzuv(P[0 if q<0 else -1],(-.5,0,0),.014,.014,mat('#f4ecd8',isik=.3)) for q in(-1,1)];halka(.19,0,0,.08,.03,KDER(),(0,pi/2 if 0 else 0,0),n=16)
        uzuv((-.5,-.05,0),(.52,-.05,0),.034,.034,TH('#c99a5a'));levha([(.44,-.14),(.78,0),(.44,.14),(.52,0)],.07,DD(),(0,-.05,0),bev=.02);[levha([(-.3,q*.02),(-.42,q*.15),(-.66,q*.15),(-.54,q*.02)],.03,KIRM(),(0,-.05,0),bev=.005) for q in(-1,1)]
def hancer(): cevir(-.785,lambda:w_hancer(0),1.08)
def mizrak():   # üç dişli kara mızrak
    with MER(r=(0,.7,0)):
        k=mat('#3a3046',.4,.4,kenar=.5);p=mat('#a860ff',.3,.3,isik=.7);uzuv((0,0,-.86),(0,0,.28),.05,.05,k);kutu(0,0,.28,.2,.14,.14,mat('#5a4a70',.6,.35),.04);top(0,-.09,.28,.06,ISK('#e0b0ff',1.6));levha([(-.05,.32),(.05,.32),(.085,.6),(0,.9),(-.085,.6)],.07,p,bev=.02)
        for q in(-1,1): kil([(0,0,.3),(q*.2,0,.32),(q*.28,0,.5),(q*.24,0,.78)],[.05,.055,.055,.005],p)
def cekic():
    with MER(r=(0,.6,0),o=1.35):
        with grup(0,0,-.1): YO.a_cekic()
def balta(): cevir(.25,lambda:w_balta(0),.98)
def boncuk():
    with MER():
        m=mat('#c9843a',0,.22,kenar=.3);[top(.5*sin(a),0,.14+.5*cos(a),.125,m) for a in [i*2*pi/14 for i in range(14)]];top(0,-.02,-.42,.13,ALK());[kil([(x*.3,0,-.5),(x,0,-.66),(x*1.2,0,-.84)],[.03,.04,.012],KIRM()) for x in(-.1,-.03,.04,.11)]
def tuzak():
    with grup(0,0,.1,o=1.05): w_tuzak(0)
def sise():
    with grup(-.06,0,-.16,o=1.2): w_sise(0)
def topuz():
    with grup(.16,0,-.02,o=.86): w_topuz(0)
    with grup(-.42,.1,1.46,r=(0,-.72,0)): [halka(0,0,.26-.2*i,.11,.042,DD(),(pi/2,0,0) if i%2 else (pi/2,0,pi/2),(1,1.4,1),n=20) for i in range(4)]
def hilal(): cevir(0,lambda:w_hilal(0),1.08)
def buz():
    with MER():
        b=mat('#8fdcff',.0,.1,isik=.35,kenar=1);h=mat('#eafaff',0,.1,isik=.9)
        for i in range(6):
            a=i*pi/3;d=(sin(a),cos(a));dondur([(0,0),(.085,.2),(.07,.5),(0,.8)],b,rot=(0,a,0),n=6,sub=0);[uzuv((d[0]*.42,0,d[1]*.42),(d[0]*.42+.24*sin(a+q),0,d[1]*.42+.24*cos(a+q)),.045,.02,h) for q in(-.8,.8)]
        dondur([(0,-.16),(.2,-.06),(.2,.06),(0,.16)],h,rot=(pi/2,0,0),n=6,sub=0)
def alev(ic='#ffc23a',dis='#ff6a1a',cek='#fff3b8',o=1):
    with MER(o=o):
        for y,m,k,ok in((.1,mat(dis,0,.5,isik=1),1,0),(-.14,mat(ic,0,.5,isik=1.5),.68,-.1),(-.32,mat(cek,0,.5,isik=2.2),.38,-.26)):
            P=[(0,-.74),(.3,-.68),(.5,-.42),(.52,-.1),(.4,.2),(.36,.02),(.26,.28),(.06,.82),(0,.5),(-.1,.3),(-.24,.44),(-.3,.16),(-.5,-.1),(-.5,-.42),(-.3,-.68)];levha([(x*k,z*k+ok) for x,z in P],.24*k,m,(0,y,0),bev=.06,sub=1)
def gulle():
    with grup(-.05,0,-.1,o=1.2): w_gulle(0)
    [top(x,-.3,z,r,mat('#8a8f98',0,.9)) for x,z,r in((.58,.46,.12),(-.62,.44,.09))]
def kiliclar():
    for q in(-1,1):
        with grup(-q*.5,-.06*q,.46,r=(0,q*.72,0)): Q.kilic(1.16,.115,0)
def fener():
    with grup(0,0,1.56,o=2.0): kandil()
def kopuz():
    YO.EV=0;import altili as A;A.EV=0
    with MER(r=(0,.75,0),o=.98):
        with grup(0,0,-.34): A.kopuz()
def testi():
    with MER():
        m=mat('#c8743a',0,.5,kenar=.4,kir=.25);dondur([(0,-.72),(.24,-.72),(.28,-.64),(.5,-.2),(.46,.12),(.22,.34),(.2,.5),(.3,.62),(.24,.64),(.16,.5)],m,n=34);halka(0,0,-.06,.5,.03,mat('#f0d9a0',0,.6),n=36);halka(0,0,-.3,.455,.03,mat('#7a3a18',0,.6),n=36)
        for q in(-1,1): kil([(q*.2,0,.5),(q*.44,0,.48),(q*.52,0,.28),(q*.42,0,.12)],[.045,.055,.055,.045],m)
def ari():
    with MER(r=(0,-.25,0)):
        m=mat('#ffc42a',0,.5,kenar=.2);s=mat('#2a1a10',0,.6);top(-.12,0,-.08,.42,m,(1.15,1,1));[halka(x,0,-.08,r,.07,s,(0,pi/2,0),n=30) for x,r in((-.22,.385),(.02,.395))];top(.38,-.05,.06,.3,m);[top(.42+q*.0+.1*q,-.3,.1,.075,SIY(),(.9,.6,1.2)) for q in(-1,1)];[kil([(.4+.1*q,-.05,.32),(.48+.14*q,-.08,.5),(.6+.12*q,-.1,.54)],[.022,.02,.035],s) for q in(-1,1)]
        dondur([(.08,0),(0,.2)],s,(-.58,0,-.1),rot=(0,-pi/2,0),n=12);[top(-.14-.18*q,-.02+.14*q,.48,.3,mat('#e8f6ff',0,.1,isik=.35),(.62,.2,1.05),(0,-.25-.3*q,0)) for q in(0,1)]
def yaprak():
    with MER():
        for a,o,c in((0,1,'#6cc04e'),(-.85,.86,'#57a83e'),(.85,.86,'#57a83e')): levha([(x*o,z*o) for x,z in((0,-.1),(.2,.1),(.27,.36),(.17,.62),(0,.86),(-.17,.62),(-.27,.36),(-.2,.1))],.07,YESL(c),(0,-.05*(a==0),-.12),(0,a,0),bev=.03);uzuv((0,-.1*(a==0)-.04,-.1),(.72*o*sin(a),-.1*(a==0)-.04,-.12+.72*o*cos(a)),.022,.008,YESL('#2f6e2a'))
        kil([(0,0,-.1),(.04,0,-.4),(-.04,0,-.74)],[.05,.05,.04],YESL('#3f7a30'))
def girdap():
    with MER():
        for k,c in((0,'#7fe0ff'),(pi,'#3aa8e8')): P=[((.06+.68*i/15)*cos(k+i*.55),-.02*i/15,(.06+.68*i/15)*sin(k+i*.55)) for i in range(16)];kil(P,[.02+.09*(i/15)*(1 if i<13 else (15-i)/2.4) for i in range(16)],mat(c,0,.3,isik=.5))
def cizme():
    with MER(r=(0,0,-.25)):
        m=mat('#8a5228',0,.5,kenar=.5,kir=.25);dondur([(.21,-.3),(.2,.0),(.25,.34),(.28,.66),(.24,.66)],m,(-.16,0,0),n=26,kal=.03);dondur([(0,-.34),(.2,-.34),(.24,-.2),(.2,.0),(0,.04)],m,(-.14,0,-.22),n=24);top(.16,0,-.36,.24,m,(1.5,.95,.85));kutu(.08,0,-.6,.96,.46,.09,mat('#3a2013',0,.7),.04);halka(-.16,0,.64,.275,.055,mat('#e8dcc0',0,.9),n=26);halka(-.16,0,.02,.225,.03,KDER(),n=24);kutu(-.06,-.24,.02,.1,.05,.1,ALK(),.02)
        for i in range(3): levha([(0,0),(-.34,.06+.02*i),(-.3,-.06)],.03,mat('#f4f0e4',0,.7),(-.34,.1,.26-.13*i),bev=.008)
def kalkan():
    with MER(o=1.0): Q.kalkan_uzun(.56,1.42,mat('#2f62a8',.2,.45,kenar=.5),DD(),lambda y:None);levha([(-.06,-.44),(.06,-.44),(.06,.08),(.3,.08),(.3,.2),(.06,.2),(.06,.42),(-.06,.42),(-.06,.2),(-.3,.2),(-.3,.08),(-.06,.08)],.05,AL(),(0,-.1,0),bev=.015) if 0 else (levha(yld(.3,.13,8),.06,AL(),(0,-.11,.14),bev=.012),top(0,-.15,.14,.09,KIRM()))
def hedef():
    with MER(r=(.1,0,.3)):
        for i,(r,c) in enumerate(((.7,'#c8281f'),(.53,'#f4ecd8'),(.36,'#c8281f'),(.18,'#ffd24a'))): dondur([(0,0),(r,0),(r,.05),(0,.06)],mat(c,0,.6,kenar=.25),(0,-.04*i,0),rot=(pi/2,0,0),n=40,sub=0)
        halka(0,0,0,.71,.05,TH('#7a4a26'),(pi/2,0,0),n=44);uzuv((.02,-.2,.02),(.6,-.62,.62),.035,.035,TH('#c99a5a'));[levha([(0,0),(.12,.04),(.12,.24),(0,.18)],.02,mat('#3aa0e0',0,.6),(.5,-.55,.5),(.3,.6+a,.2),bev=.004) for a in(0,pi)]
def kitap():
    with MER(r=(0,0,.3)):
        for z,c,r,w in((-.42,'#2f62a8',.05,1.24),(-.1,'#3f9a4a',-.12,1.14),(.22,'#c8322a',.08,1.1)):
            with grup(0,0,z,r=(0,0,r)): kutu(0,0,0,w,.8,.27,mat(c,0,.55,kenar=.5),.05);kutu(.05,-.03,0,w-.04,.78,.18,mat('#f4ead0',0,.8),.01);[kutu(-w*.3+w*.6*q,-.395,0,.07,.05,.29,ALK(),.01) for q in(0,1)]
        uzuv((.1,-.1,.36),(.34,-.3,.44),.04,.0,mat('#c8322a'))
def bandaj():
    with MER(r=(.15,-.65,0)):
        m=mat('#e8c095',0,.8,kenar=.2);kutu(0,0,0,1.44,.16,.46,m,.07);kutu(0,-.07,0,.46,.1,.42,mat('#fbf1dc',0,.85),.03);[top(q*(.38+.14*i),-.085,z,.025,mat('#a8784a')) for q in(-1,1) for i in(0,1) for z in(-.12,0,.12)];[kutu(0,-.13,0,a,.03,b,KIRM(),.01) for a,b in((.28,.09),(.09,.28))]
def bulut():
    with MER():
        m=mat('#9aa8c0',0,.8,kenar=.2);[top(x,y,z,r,m) for x,y,z,r in((-.4,0,.2,.28),(-.1,0,.38,.36),(.28,0,.3,.32),(.52,0,.16,.22),(.05,-.06,.14,.3),(-.2,-.06,.12,.26),(.3,-.06,.12,.24))];levha([(.1,.1),(-.26,-.32),(-.02,-.32),(-.16,-.8),(.34,-.18),(.1,-.18),(.28,.1)],.14,mat('#ffd02a',0,.3,isik=1.2),(.02,-.3,0),bev=.03)
def gunes():
    with MER(): top(0,0,0,.42,mat('#ffc42a',0,.4,isik=.6));top(-.05,-.34,.08,.2,mat('#fff3b0',0,.4,isik=1.2),(1,.5,1));[dondur([(.14,0),(0,.28 if i%2 else .36)],mat('#ffb01f' if i%2 else '#ffd84a',0,.4,isik=.7),(.48*sin(i*pi/6),0,.48*cos(i*pi/6)),rot=(0,i*pi/6,0),n=4,sub=0) for i in range(12)]
def kan():
    with MER(): dondur([(0,-.68),(.24,-.62),(.43,-.38),(.42,-.1),(.26,.24),(.1,.56),(0,.78)],mat('#c8141f',0,.14,isik=.08,kenar=.3),n=34);top(-.16,-.36,-.16,.09,mat('#ffb8b8',0,.2,isik=.6),(.8,.3,1.5),(0,.3,0))
def iksir():
    with grup(0,0,-.3,o=1.3): E.e_kalp(1,random.Random(1))
def kalp():
    with grup(0,0,-.17,o=1.17): E.e_kalp(0,random.Random(1))
def kalpy():
    o0=E.mat;E.mat=lambda c,*a,**k:o0({'#e8263f':'#3fb04a','#ffc0c8':'#d0ffd0'}.get(c,c),*a,**k)
    try: kalp()
    finally: E.mat=o0
def yildiz(): 
    with MER(): levha(yld(.78,.36),.26,mat('#ffc42a',.3,.3,kenar=.5),bev=.08);levha(yld(.44,.2),.1,mat('#fff0a0',0,.3,isik=.9),(0,-.13,0),bev=.03)
def yildizs():
    with MER(): levha(yld(.78,.36),.26,mat('#ffc42a',.3,.3,kenar=.5),bev=.08)
def tac():
    with MER(r=(.18,0,0)):
        g=AL();dondur([(.56,-.42),(.6,-.42),(.6,-.16),(.56,-.16)],g,n=40,kal=.04);halka(0,0,-.42,.6,.05,g,n=40);halka(0,0,-.16,.6,.035,g,n=40);top(0,0,-.2,.5,mat('#a8202f',0,.7),(1,1,.8))
        for i in range(8): a=i*pi/4;x,y=.6*sin(a),-.6*cos(a);levha([(-.2,0),(.2,0),(0,.56)],.06,g,(x,y,-.16),(0,0,a),bev=.015);top(x*1.05,y*1.05,.44,.085,g);top(x*1.06,y*1.06,-.29,.07,TAS_(('#e8203a','#3aa0f0')[i%2]))
def kilit():
    with MER():
        kil([(-.3,0,.06),(-.3,0,.42),(0,0,.7),(.3,0,.42),(.3,0,.06)],[.085]*5,DD());kutu(0,0,-.26,1.06,.44,.84,mat('#e0a32a',.65,.35,kenar=.5),.1);top(0,-.21,-.18,.13,mat('#2a1a10',0,.8),(1,.4,1));levha([(-.05,0),(.05,0),(.1,-.3),(-.1,-.3)],.06,mat('#2a1a10',0,.8),(0,-.22,-.2));[top(x,-.22,z,.045,ALK()) for x in(-.42,.42) for z in(-.58,.06)]
def tik():
    with MER(): dondur([(0,-.08),(.7,-.08),(.74,0),(.7,.08),(0,.08)],mat('#3fa84a',0,.4,kenar=.4),rot=(pi/2,0,0),n=44);halka(0,-.05,0,.7,.05,AL(),(pi/2,0,0),n=44);levha([(-.4,.04),(-.27,.17),(-.09,-.03),(.27,.37),(.4,.24),(-.08,-.3)],.12,mat('#ffffff',0,.4,isik=.3),(0,-.14,0),bev=.03)
def hediye():
    with MER(r=(.1,0,.45)):
        kutu(0,0,-.3,.98,.98,.78,KIRM(),.05);kutu(0,0,.18,1.1,1.1,.24,mat('#e8382a',0,.35,kenar=.3),.05);[kutu(0,0,-.1,*q,mat('#ffcf3a',.2,.35),.02) for q in((.2,1.13,.86),(1.13,.2,.86))];[kil([(0,0,.3),(q*.3,-.05,.62),(q*.46,0,.44),(q*.2,0,.31),(0,0,.3)],[.06,.09,.085,.07,.06],mat('#ffcf3a',.2,.35)) for q in(-1,1)]
def kupa():
    with MER():
        g=AL();dondur([(0,-.1),(.12,-.08),(.36,.14),(.46,.5),(.47,.72),(.41,.72),(.38,.5),(0,.16)],g,n=34);uzuv((0,0,-.4),(0,0,-.06),.09,.1,g);dondur([(0,-.5),(.34,-.5),(.3,-.38),(.1,-.32)],g,n=30);kutu(0,0,-.62,.74,.6,.22,TH('#6a3a20'),.04);[kil([(q*.44,0,.6),(q*.72,0,.58),(q*.66,0,.24),(q*.32,0,.1)],[.05]*4,g) for q in(-1,1)];levha(yld(.17,.075),.05,mat('#fff0a0',isik=.8),(0,-.42,.42),(-.2,0,0),bev=.01)
def ferman():
    with MER(r=(0,-.12,0)):
        p=mat('#ecd9a8',0,.8,kenar=.35,kir=.3);kumas(lambda u,w:((u-.5)*.98,-.06*sin(w*pi),.52-1.04*w),6,10,p,.03);[(uzuv((-.52,0,z),(.52,0,z),.115,.115,p),[top(q*.62,0,z,.085,TH('#8a5426')) for q in(-1,1)]) for z in(.58,-.58)];[kutu(-.05*(i%2),-.09,.3-.17*i,.62-.1*(i%2),.02,.045,mat('#7a5a34',0,.8),.008) for i in range(4)];dondur([(0,-.03),(.14,-.03),(.15,.03),(0,.04)],KIRM(),(.28,-.12,-.4),rot=(pi/2,0,0),n=22)
def acikkitap():
    with MER(r=(.5,0,0)):
        kutu(0,.05,-.0,1.5,.1,1.06,mat('#8a2f22',0,.6,kenar=.5),.04);p=mat('#f6ecd0',0,.8,kenar=.2)
        for q in(-1,1): kumas(lambda u,w:(q*(.02+.68*u),-.07-.15*sin(pi*min(1,u*1.15)**.6),.47-.94*w),12,4,p,.05);[kutu(q*.36,-.235+.02*0,.26-.17*i,.44,.015,.04,mat('#8a6a44',0,.8),.006,(0,0,q*.1)) for i in range(4)]
        levha([(-.05,0),(.05,0),(.05,-.6),(0,-.5),(-.05,-.6)],.02,KIRM(),(.0,-.16,-.1))
def kart():
    for a,y,c in((-.28,.1,'#2f4f8a'),(.16,-.06,'#8a2030')):
        with MER(r=(0,a,0)): kutu(.0,y,0,.84,.05,1.24,mat('#e0b04a',.4,.4),.05);kutu(0,y-.02,0,.74,.05,1.14,mat(c,0,.5,kenar=.3),.04)
    with MER(r=(0,.16,0)): levha(yld(.29,.13),.06,AL(),(0,-.12,0),bev=.015);[top(x,-.1,z,.045,AL()) for x in(-.28,.28) for z in(-.47,.47)]
def takvim():
    with MER(r=(.1,0,.2)):
        kutu(0,0,-.08,1.22,.16,1.2,mat('#f4ead0',0,.8,kenar=.2),.05);kutu(0,-.02,.4,1.26,.18,.34,KIRM(),.05);[halka(x,-.04,.58,.09,.032,DD(),(0,pi/2,0),n=18) for x in(-.34,.34)];[kutu(-.38+.38*(i%3),-.095,.06-.28*(i//3),.22,.03,.18,mat('#c8322a' if i==4 else '#b09a70',0,.7),.02) for i in range(6)]
def cark():
    with MER(r=(.15,0,.25)):
        m=mat('#9aa6b4',.7,.35,kenar=.6);levha([(r*sin(a),r*cos(a)) for i in range(10) for a,r in((i*pi/5-.2,.55),(i*pi/5-.13,.76),(i*pi/5+.13,.76),(i*pi/5+.2,.55))],.26,m,bev=.03);dondur([(.2,-.18),(.34,-.16),(.34,.16),(.2,.18)],mat('#6d7886',.7,.4),rot=(pi/2,0,0),n=32,kal=.02);top(0,-.1,0,.19,mat('#2a2420',0,.9),(1,.5,1))
def torba():
    with grup(-.0,0,-.12,o=1.12): E.e_kese(1,random.Random(1))
def kafatasi_():
    with MER(): kuru(.62,'#1a0f0a')
def seytan():
    with MER():
        m=mat('#c82f22',0,.5,kenar=.3);dondur([(0,-.62),(.22,-.56),(.42,-.3),(.52,.04),(.48,.32),(.28,.54),(0,.6)],m,s=(1,.9,1),n=30);[kil([(q*.3,-.1,.42),(q*.6,-.1,.52),(q*.66,-.1,.84)],[.14,.1,.005],KEM_()) for q in(-1,1)];[(top(q*.2,-.42,.06,.13,mat('#ffe04a',isik=1.8),(1,.5,.7),(0,q*.35,0)),top(q*.19,-.49,.06,.045,SIY()),kil([(q*.06,-.48,.14),(q*.2,-.47,.22),(q*.4,-.36,.34)],[.04,.06,.01],mat('#5a100c'))) for q in(-1,1)];agiz(-.28,.26,.1,6,-.4);[dondur([(.05,0),(0,.2)],DIS(),(q*.2,-.48,-.32),n=10) for q in(-1,1)]
KEM_=lambda:mat('#e6dcbf',0,.6,kenar=.3)
def zombi_():
    with MER():
        m=mat('#7fae5a',0,.6,kenar=.25,kir=.3);dondur([(0,-.64),(.26,-.6),(.42,-.34),(.5,.06),(.5,.3),(.34,.54),(0,.62)],m,s=(1,.9,1),n=30);[(top(q*.2,-.4,.08,.15-.02*(q>0),mat('#f4f0dc',0,.4),(1,.5,1)),top(q*.2,-.475,.07,.055,SIY())) for q in(-1,1)];agiz(-.3,.26,.1,5,-.4);[kil([(x,-.3,.5),(x*1.2,-.44,.4),(x*1.3,-.46,.28)],[.08,.07,.008],mat('#3a3026',0,.9)) for x in(-.24,-.08,.1,.26)];top(.3,-.34,-.1,.07,mat('#a8322a',0,.4),(1,.4,.7));[top(q*.52,0,.04,.1,m,(.5,.8,1.2)) for q in(-1,1)]
def kurt():
    with MER(o=.98):
        f=mat('#7d7a84',0,.9,kenar=.4,kir=.25);ac=mat('#dcd8d0',0,.95);top(0,0,.06,.5,f,(1,.9,.92));[kil([(q*.36,-.05,.0),(q*.58,0,-.14),(q*.6,.02,-.42)],[.2,.15,.008],ac) for q in(-1,1)];uzuv((0,-.3,-.1),(0,-.72,-.2),.24,.15,ac);uzuv((0,-.3,.02),(0,-.72,-.1),.18,.1,f);top(0,-.84,-.08,.085,SIY(),(1.2,.8,.8));kil([(-.12,-.74,-.28),(0,-.8,-.25),(.12,-.74,-.28)],[.015,.02,.015],SIY())
        for q in(-1,1): dondur([(.2,0),(.15,.22),(0,.5)],f,(q*.3,.04,.38),(1,.5,1),(0,q*.2,0),n=16);dondur([(.12,0),(.08,.18),(0,.36)],mat('#c98f86',0,.8),(q*.3,-.05,.4),(1,.4,1),(0,q*.2,0),n=14);top(q*.2,-.42,.12,.085,mat('#ffc42a',isik=1.6),(1,.5,.8));top(q*.2,-.47,.12,.035,SIY());kil([(q*.06,-.46,.16),(q*.2,-.46,.24),(q*.38,-.34,.32)],[.03,.045,.01],mat('#3a383f'))
def tugla():
    rs=random.Random(3)
    with MER(r=(.05,0,.2)): kutu(0,.03,0,1.36,.3,1.18,mat('#cbb8a0',0,.95),.02);[kutu(-.46+.46*i+(-.0 if j%2 else .0),-.04,-.44+.29*j,.42,.34,.25,mat(rs.choice(['#b8482f','#a83f2a','#c45a3a']),0,.8,kenar=.3,kir=.3),.04) if not j%2 else kutu(-.57+.57*i,-.04,-.44+.29*j,(.28 if i!=1 else .78),.34,.25,mat(rs.choice(['#b8482f','#a83f2a','#c45a3a']),0,.8,kenar=.3,kir=.3),.04) for j in range(4) for i in range(3)]
def gomlek():
    with MER():
        m=kum('#b8301f');levha([(-.24,.6),(-.5,.5),(-.78,.18),(-.54,-.02),(-.42,.12),(-.44,-.64),(.44,-.64),(.42,.12),(.54,-.02),(.78,.18),(.5,.5),(.24,.6),(.0,.4)],.3,m,bev=.09);kutu(0,-.16,-.18,.88,.06,.13,AL(),.02);kutu(0,-.2,-.18,.2,.06,.2,ALK(),.03);kil([(-.25,-.14,.6),(0,-.17,.36),(.25,-.14,.6)],[.04,.045,.04],AL());kil([(-.43,-.14,-.62),(0,-.17,-.62),(.43,-.14,-.62)],[.035]*3,AL())
def zar():
    with MER(r=(.55,.25,.6)):
        kutu(0,0,0,.98,.98,.98,mat('#f6ecd4',0,.35,kenar=.3),.12);k=KIRM();[top(x,-.49,z,.085,k,(1,.3,1)) for x,z in((-.25,-.25),(.25,.25),(0,0),(-.25,.25),(.25,-.25))];[top(-.49,y,z,.085,k,(.3,1,1)) for y,z in((-.24,-.24),(.24,.24),(0,0))];[top(x,y,.49,.09,k,(1,1,.3)) for x,y in((-.22,-.22),(.22,.22))]
def unlem():
    with MER(): levha([(-.76,-.58),(.76,-.58),(.0,.76)],.2,mat('#ffc42a',0,.4,kenar=.4),bev=.1);levha([(-.085,.3),(.085,.3),(.05,-.16),(-.05,-.16)],.08,SIY(),(0,-.12,0),bev=.02);top(0,-.12,-.34,.085,SIY(),(1,.5,1))
def soru():
    with MER(): dondur([(0,-.08),(.7,-.08),(.74,0),(.7,.08),(0,.08)],mat('#2f6ab8',0,.4,kenar=.4),rot=(pi/2,0,0),n=44);halka(0,-.05,0,.7,.05,AL(),(pi/2,0,0),n=44);w=mat('#ffffff',0,.4,isik=.3);kil([(-.2,-.17,.2),(-.1,-.18,.38),(.12,-.18,.36),(.2,-.18,.18),(.04,-.18,.0),(0,-.17,-.16)],[.075]*6,w);top(0,-.16,-.38,.095,w,(1,.7,1))
def kure():
    with MER(): top(0,0,.14,.54,mat('#8a4af0',0,.08,isik=.5,kenar=.6));top(-.18,-.42,.34,.11,mat('#f0e0ff',isik=1.3),(1,.4,1.2));kil([(-.25,-.42,-.06),(0,-.5,.1),(.26,-.42,.02)],[.01,.05,.01],mat('#e0b8ff',isik=1.3));dondur([(.3,-.34),(.44,-.34),(.56,-.6),(.5,-.68),(0,-.68)],AL(),n=34);[top(.5*sin(a),-.5*cos(a),-.5,.06,TAS_('#e8203a')) for a in(-.8,0,.8)]
def muska():
    with MER():
        kil([(-.1,0,.3),(-.36,0,.6),(0,0,.84),(.36,0,.6),(.1,0,.3)],[.035]*5,AL());dondur([(0,-.1),(.5,-.1),(.56,0),(.5,.1),(0,.1)],AL(),(0,0,-.2),rot=(pi/2,0,0),n=36);dondur([(0,0),(.34,0),(.28,.12),(0,.16)],TAS_('#d8202f'),(0,-.08,-.2),rot=(pi/2,0,0),n=8,sub=0);[top(.44*sin(a),-.1,-.2+.44*cos(a),.045,mat('#fff0b0')) for a in [i*pi/4 for i in range(8)]]
def kristal():
    with MER(): dondur([(0,-.78),(.34,-.3),(.36,.3),(0,.8)],CAM('#4ac0ff',.35),n=6,sub=0);[dondur([(0,-.3),(.13,-.1),(.13,.12),(0,.34)],CAM('#a0e6ff',.5),(x,-.1,z),rot=(0,a,0),n=6,sub=0) for x,z,a in((.42,-.4,.5),(-.42,-.46,-.5))]
def can_():
    with MER(r=(0,.2,0)): g=AL();dondur([(.0,.56),(.2,.52),(.32,.3),(.38,-.1),(.58,-.42),(.6,-.5),(.5,-.5),(0,-.36)],g,n=36);halka(0,0,-.47,.58,.045,ALK(),n=36);halka(0,0,-.02,.385,.03,ALK(),n=32);halka(0,0,.66,.1,.04,ALK(),(pi/2,0,0),n=20);top(0,-.05,-.6,.14,ALK())
def goz():
    with MER(): [dondur([(0,0),(r,0),(r*.94,.07),(0,.1)],mat(c,0,.15,kenar=.3),(0,-.07*i,0),rot=(pi/2,0,0),n=40) for i,(r,c) in enumerate(((.72,'#2f9a5a'),(.5,'#eafff0'),(.35,'#5fd08a'),(.17,'#10201a')))];halka(0,-.02,0,.72,.055,AL(),(pi/2,0,0),n=44);top(-.16,-.34,.2,.08,mat('#ffffff',isik=1.5),(1,.4,1))
def yumurta():
    with MER():
        m=mat('#c8321f',0,.35,kenar=.4);dondur([(0,-.64),(.3,-.56),(.5,-.26),(.48,.06),(.3,.46),(0,.68)],m,n=32);o=mat('#ff8a3a',0,.3,isik=.25)
        for j,(z,r,n) in enumerate(((-.34,.47,7),(-.06,.5,8),(.2,.42,7),(.42,.31,5))): [levha([(0,-.09),(.085,0),(0,.1),(-.085,0)],.05,o,(r*sin(a),-r*cos(a),z),(-.25*(z),0,a),bev=.01) for a in [(i+.5*(j%2))*2*pi/n for i in range(n)]]
def melek():
    with MER():
        w=mat('#fbf7ee',0,.6,kenar=.15)
        for q in(-1,1):
            for i in range(5): kil([(q*.12,.05,-.06+.06*i),(q*(.46-.02*i),.05,.1+.14*i-.1),(q*(.78-.07*i),.02,-.18+.19*i)],[.09,.13,.02],w)
        kil([(0,-.1,-.5),(0,-.1,.18)],[.05,.05],w) if 0 else dondur([(0,-.56),(.24,-.3),(.3,0),(.26,.22),(0,.3)],mat('#3a9ae0',.1,.25,isik=.2),(0,-.08,0),s=(1,.5,1),n=28);halka(0,0,.52,.26,.045,mat('#ffe27a',isik=1.8),(.3,0,0),n=32)
def golge():
    with MER(): m=mat('#4a3a6a',0,.8,kenar=.3);dondur([(.62,-.7),(.5,-.3),(.3,-.02),(.0,.04)],m,n=30,s=(1,.7,1));dondur([(.3,-.1),(.38,.1),(.38,.3),(.26,.52),(0,.64)],m,n=30);top(0,-.2,.24,.25,SIY(),(1,.8,1.1));[top(q*.1,-.42,.25,.055,mat('#c98bff',isik=2.5),(1.2,.5,.8),(0,q*.3,0)) for q in(-1,1)]
def kalabalik():
    for x,y,o in((-.4,.3,.78),(.4,.3,.78),(0,-.2,1)):
        with grup(x,y,.98-.14*(1-o)*2,o=o*.84):
            m=mat('#7fae5a',0,.6,kenar=.25);dondur([(.46,-.74),(.4,-.36),(.24,-.16),(0,-.1)],kum('#5b4a3a'),n=26,s=(1,.7,1));top(0,0,.2,.36,m);[(top(q*.14,-.3,.24,.09,mat('#f4f0dc'),(1,.5,1)),top(q*.14,-.35,.24,.035,SIY())) for q in(-1,1)];kil([(-.14,-.32,.05),(0,-.35,.02),(.14,-.32,.05)],[.015,.03,.015],SIY())
def parilti():
    with MER(): [levha([(x*o+a,z*o+c) for x,z in yld(.62,.15,4)],.14*o,mat('#ffe27a',0,.3,isik=.8),(0,y,0),bev=.03*o) for a,c,o,y in((-.14,-.08,1,0),(.46,.46,.48,-.1),(.5,-.44,.34,-.1))]
def sandik_():
    with grup(0,0,.4,r=(0,0,.35),o=.98): E.sandik(random.Random(4),TH('#9a5f2e'),DEM())
def dalga_():
    with MER():
        for y,c,k in((.12,'#1f6ab0',1),(-.1,'#3a9ae0',.84)): levha([(x*k,z*k-.1*(1-k)*3) for x,z in((-.78,-.6),(-.7,-.1),(-.46,.3),(-.1,.56),(.26,.54),(.5,.34),(.52,.1),(.36,.0),(.24,.12),(.1,.14),(.0,-.0),(-.0,-.2),(.14,-.38),(.4,-.47),(.78,-.5),(.78,-.66),(-.78,-.66))],.24,mat(c,0,.2,kenar=.5),(0,y,0),bev=.05,sub=1)
        [top(x,-.2,z,r,mat('#eefaff',0,.4)) for x,z,r in((.5,.2,.1),(.4,.02,.08),(.42,.4,.1),(.24,.52,.09),(.02,.5,.08),(.56,-.5,.1),(.3,-.5,.08))]
AD=dict(kafatasi=kafatasi_,zombi=zombi_,can=can_,sandik=sandik_,dalga=dalga_)
# çizim 144 px; simgeduzelt.py 88 px'e indirir
TUM='yay hancer mizrak cekic balta boncuk tuzak sise topuz hilal buz alev gulle kiliclar fener kopuz testi ari yaprak girdap cizme kalkan hedef kitap bandaj bulut gunes kan iksir kalp kalpy yildiz yildizs tac kilit tik hediye kupa ferman acikkitap kart takvim cark torba kafatasi seytan zombi kurt tugla gomlek zar unlem soru kure muska kristal can goz yumurta melek golge kalabalik parilti sandik dalga'.split()
if __name__=='__main__':
    for no in (TUM if NO=='hepsi' else NO.split(',')):
        bas();AD.get(no,globals().get(no))();esahne(144 if ORN=='oyun' else 176);bpy.context.scene.cycles.samples=int(ORN) if ORN.isdigit() else 96;ciz(no)
