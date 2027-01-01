# Şövalye seçenekleri: python sovalye_secenek.py <klasör> <s1|s2|s3|s4>
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kahraman as k
from kahraman import *
def omuz(m,r=.22):
    for q in(-1,1): top(q*.48,0,1.13,r,m)
# 2: kova miğferli haçlı
def s2_s(s):
    t=mat('#ece6d6',0,.8);r=mat('#b02318',0,.7);pelerin(t,s=s);kutu(0,-.02,.9,.8,.56,.6,t,.1);kutu(0,-.02,.45,.8,.54,.3,t,.05);kutu(0,-.31,.92,.12,.04,.5,r,.01);kutu(0,-.31,.98,.4,.04,.12,r,.01);kutu(0,-.02,.62,.88,.6,.1,DERI(),.03);kutu(0,-.33,.62,.16,.05,.14,ALT(),.02);omuz(CEL())
def s2_b():
    c=CEL();sil(0,0,1.55,.43,.7,c,.41,bev=.07);top(0,0,1.86,.4,c,(1,1,.4));kutu(0,-.42,1.58,.62,.07,.09,SIY(),.01);kutu(0,-.43,1.5,.07,.08,.62,ALT(),.02);kutu(0,-.43,1.68,.66,.08,.06,ALT(),.02)
    for s in(-1,1):
        for i in range(3): top(s*.17,-.385,1.4-i*.08,.025,SIY())
def s2_k():
    P=[(-.3,.34),(0,.42),(.3,.34),(.29,0),(0,-.5),(-.29,0)];levha([(a*1.14,c*1.12) for a,c in P],.07,CEL(),0,-.1);levha(P,.07,mat('#ece6d6',0,.7),0,-.14);r=mat('#b02318');kutu(0,-.19,0,.09,.03,.7,r,.01);kutu(0,-.19,.12,.48,.03,.09,r,.01)
# 3: sivri miğferli Selçuklu
def s3_s(s):
    z=mat('#1f8a8a',0,.7);pelerin(z,s=s);sil(0,0,.5,.5,.34,z,.42);a=ALT()
    for i in range(3):
        for j in(-1,0,1): kutu(j*.24,-.27,.78+i*.17,.22,.05,.15,CEL(),.02)
    kutu(0,-.02,.66,.9,.58,.13,mat('#b02318'),.04);top(0,-.33,.66,.1,a);omuz(CEL(),.2);[top(q*.48,-.05,1.22,.1,a) for q in(-1,1)]
def s3_b():
    yuz(biyik='#2a1a10');c=CEL();top(0,.06,1.42,.45,mat('#6d7783',.7,.45),(1,.9,.85));top(0,-.15,1.48,.33,M[('ten',)],(1,.85,.95));top(0,.02,1.72,.43,c,(1,1,.6));sil(0,.02,2.0,.36,.46,c,.03,bev=.02);halka(0,.02,1.72,.425,.045,ALT());top(0,.02,2.26,.06,ALT());kutu(0,-.44,1.58,.06,.05,.26,ALT(),.02)
    kutu(0,.1,2.42,.02,.02,.3,DERI(),0);levha([(0,0),(.3,.08),(0,.18)],.03,mat('#b02318'),0,.1,2.38)
def s3_k():
    r=(1.5,0,0);sil(0,-.1,0,.42,.08,ALT(),rot=r);sil(0,-.14,0,.36,.08,mat('#1f8a8a'),rot=r);halka(0,-.19,0,.22,.025,ALT(),r);top(0,-.2,0,.1,ALT());[top(.29*math.cos(i*1.047),-.19,.29*math.sin(i*1.047),.035,ALT()) for i in range(6)]
def s3_w(): levha([(-.05,.08),(.06,.08),(.14,.45),(.1,.85),(-.06,1.15),(0,.75),(.0,.4)],.05,sl('#e8f0f6',.85,.16));kutu(0,0,.1,.32,.11,.07,ALT(),.02);sil(0,0,-.07,.045,.24,DERI());top(.05,0,-.2,.07,ALT())
# 4: kanatlı miğferli kral muhafızı
def s4_s(s):
    m=mat('#2450a8',0,.7);a=ALT();pelerin(m,.7,1.1,.9,s);kutu(0,-.285,.95,.5,.05,.4,a,.06);top(0,-.33,.98,.09,mat('#3aa0ff',0,.2,.8));kutu(0,-.02,.62,.9,.58,.12,DERI(),.03);kutu(0,-.33,.62,.2,.05,.16,a,.02);kutu(0,-.3,.42,.3,.05,.3,m,.03);omuz(CEL(),.23);[halka(q*.48,0,1.1,.21,.035,a,(0,q*.5,0)) for q in(-1,1)];halka(0,0,1.18,.3,.1,mat('#e8e0d0',0,.95),(0,0,0),(1.25,1,.8))
def s4_b():
    yuz(kas='#8a4a1e',sakal='#a8602a',biyik='#b86a30');c=CEL();top(0,.04,1.7,.45,c,(1,1,.85));halka(0,.02,1.7,.43,.05,ALT());kutu(0,-.43,1.6,.08,.06,.24,ALT(),.02);kutu(0,0,2.07,.07,.5,.08,ALT(),.03)
    w=mat('#f4f1e4',0,.7)
    for q in(-1,1):
        for i in range(3): levha([(0,0),(q*.1,.06),(q*(.28-.05*i),.5-.13*i),(q*.06,.3-.06*i)],.05,w,q*.4,.1*i,1.74,(0,0,0))
        top(q*.43,-.02,1.76,.09,ALT())
def s4_k():
    P=[(-.34,.36),(-.17,.3),(0,.42),(.17,.3),(.34,.36),(.32,-.05),(0,-.48),(-.32,-.05)];levha([(a*1.14,c*1.12) for a,c in P],.07,ALT(),0,-.1);levha(P,.07,mat('#2450a8',0,.5),0,-.14);levha([(0,.24),(.07,.07),(.24,.07),(.1,-.05),(.15,-.24),(0,-.13),(-.15,-.24),(-.1,-.05),(-.24,.07),(-.07,.07)],.04,ALT(),0,-.19)
ten='#e0a67c'
kah('s1',ten,'#8e9aa6','#4a525c',met=.7,sus=sov_s,bas=lambda:(yuz(),sov_b()),sag=kilic,sol=kalkan)
kah('s2',ten,'#8e9aa6','#5a6570',met=.7,sus=s2_s,bas=s2_b,sag=lambda:kilic(1.15,.15),sol=s2_k)
kah('s3',ten,'#7d8894','#8a2a20',met=.7,sus=s3_s,bas=s3_b,sag=s3_w,sol=s3_k)
kah('s4',ten,'#a4b0bc','#39445a',met=.7,sus=s4_s,bas=s4_b,sag=lambda:kilic(1.1,.15),sol=s4_k)
for ad in KIM:
    for n,a,px in(('d',(0,0),520),('y',(1,0),260),('v',(0,1),260)): kur(ad,*a);sahne(px);ciz(os.path.join(CIK,ad+'_'+n),px,False)
