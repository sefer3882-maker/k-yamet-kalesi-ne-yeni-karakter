# Kahraman modelleri: python kahraman.py <çıktı klasörü> <kahraman,...> [dene|blend]
import bpy,math,sys,os
from mathutils import Vector
CIK=sys.argv[1];KIM=sys.argv[2].split(',');MOD=sys.argv[3] if len(sys.argv)>3 else ''
M={};B=None;EV=0;MASKE={}
def lin(x): x=int(x,16)/255; return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def mat(c,met=0,puru=.6,isik=0,bol=0):
    k=(c,met,puru,isik,bol)
    if k in M: return M[k]
    m=bpy.data.materials.new('%s_%d'%(c,bol));m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];col=(lin(c[1:3]),lin(c[3:5]),lin(c[5:7]),1)
    b.inputs['Base Color'].default_value=col;b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=puru
    if isik: b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=isik
    m['bol']=bol;M[k]=m;return m
def bos(x=0,y=0,z=0,r=(0,0,0)):
    global B
    o=bpy.data.objects.new('bos',None);bpy.context.scene.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=r;o.parent=B;B=o;return o
class grup:
    def __init__(s,*a,**k): s.a=a;s.k=k
    def __enter__(s): global B; s.o=B; return bos(*s.a,**s.k)
    def __exit__(s,*a): global B; B=s.o
def son(o,m,bev,rot):
    o.rotation_euler=rot;o.data.materials.append(m);o.parent=B
    if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    for p in o.data.polygons:p.use_smooth=True
    return o
def kutu(x,y,z,a,b,c,m,bev=.04,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return son(o,m,bev,rot)
def top(x,y,z,r,m,s=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=r,location=(x,y,z));o=bpy.context.object;o.scale=s;return son(o,m,0,rot)
def sil(x,y,z,r,h,m,r2=None,rot=(0,0,0),n=28,bev=.02,s=(1,1,1)):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z));o=bpy.context.object;o.scale=s;return son(o,m,bev,rot)
def halka(x,y,z,r,k,m,rot=(0,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=k,major_segments=32,minor_segments=10,location=(x,y,z));o=bpy.context.object;o.scale=s;return son(o,m,0,rot)
def levha(noktalar,kal,m,x=0,y=0,z=0,rot=(0,0,0),bev=.015):   # xz düzleminde çokgen
    n=len(noktalar);v=[(a,-kal/2,c) for a,c in noktalar]+[(a,kal/2,c) for a,c in noktalar];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    d=bpy.data.meshes.new('l');d.from_pydata(v,[],f);o=bpy.data.objects.new('l',d);bpy.context.scene.collection.objects.link(o);o.location=(x,y,z);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');son(o,m,bev,rot)
    for p in d.polygons:p.use_smooth=False
    return o
CEL=lambda:mat('#b9c4cf',.8,.28);KOYU=lambda:mat('#3c444e',.5,.45);ALT=lambda:mat('#e8b02e',.75,.3);TAH=lambda:mat('#8a5a2b');DERI=lambda:mat('#5a3a20');SIY=lambda:mat('#17110d',0,.35);BEY=lambda:mat('#f4f1e4',0,.7)
# silah malzemesi: evrimleşince altın gibi parlar
def sl(c,met=.85,p=.2,ev='#ffd04a'): return mat(ev,.55,.25,.55) if EV else mat(c,met,p)
def isk(c,g=4): return mat(c,0,.4,g*(1.5 if EV else 1))
def yuz(goz='#17110d',isik=0,kas='#3a2616',sakal=None,biyik=None,y=0):
    g=mat(goz,0,.3,isik)
    for s in(-1,1):
        top(s*.145,-.365+y,1.5,.072,g,(.8,.55,1.25))
        if not isik: top(s*.145+.025,-.41+y,1.535,.02,mat('#ffffff',0,.3,1))
        if kas: kutu(s*.15,-.385+y,1.635,.15,.05,.045,mat(kas),.015,(0,s*.16,0))
    if sakal:
        m=mat(sakal,0,.8);top(0,-.2,1.28,.31,m,(1.05,.75,.85));top(0,-.3,1.1,.17,m,(.9,.7,1.4))
    if biyik:
        m=mat(biyik,0,.8)
        for s in(-1,1): top(s*.12,-.41,1.375,.085,m,(1.5,.6,.65),(0,s*.25,0));top(s*.25,-.37,1.41,.05,m,(1,.7,1.3),(0,-s*.5,0))
    if not isik: top(0,-.42,1.44,.055,M[('ten',)],(1,.9,.9))
def pelerin(m,z=.72,h=1.05,g=.8,s=0): kutu(0,.33,z,g,.07,h,m,.03,(-.16-.12*abs(s),0,0))
def kukuleta(m,sivri=0):
    top(0,.06,1.58,.49,m,(1,1,1.02));top(0,.02,1.16,.4,m,(1.1,.95,.5))
    # yüz açıklığı
    top(0,-.19,1.5,.345,mat('#120c12',0,.9),(1,.82,1.05))
    if sivri: sil(0,.16,2.0,.3,.5,m,.02,(-.35,0,0))
def sapka(m,bant=None,r=.62,h=.34,r1=.4,r2=.33,z=1.78): 
    sil(0,0,z,r,.07,m,bev=.03);sil(0,0,z+h/2,r1,h,m,r2,bev=.05)
    if bant: sil(0,0,z+.08,r1+.015,.1,bant,r1,bev=.01)
def asa(ust=1.1,m=None): sil(0,0,ust/2-.45,.045,ust+.55,m or (sl('#8a5a2b',0,.6,'#a8741e')),n=14)
# el içindeki silahlar: el (0,0,0), yukarı +z, ileri -y
def kilic(L=1.05,g=.13,eg=0):
    levha([(-g/2,.1),(g/2,.1),(g/2,L),(0,L+.16),(-g/2,L)],.05,sl('#e8f0f6',.85,.16));kutu(0,0,.1,.36,.11,.08,ALT(),.02);sil(0,0,-.07,.045,.24,DERI());top(0,0,-.2,.06,ALT())
def hancer(): levha([(-.06,.08),(.06,.08),(.07,.34),(0,.58),(-.05,.34)],.045,sl('#dfe9f2',.85,.18,'#b6ffdc'));kutu(0,0,.07,.2,.09,.05,mat('#8a6a2a',.7,.3),.01);sil(0,0,-.05,.04,.18,DERI())
def yay():
    m=sl('#a8672e',0,.5,'#55e0b8');L=14;P=[(0,-.34*math.cos(a)+.3,.72*math.sin(a)) for a in [(-1.35+2.7*i/L) for i in range(L+1)]]
    for a,b in zip(P,P[1:]):
        d=Vector(b)-Vector(a);c=(Vector(a)+Vector(b))/2;sil(c.x,c.y,c.z,.042,d.length*1.25,m,rot=(math.atan2(-d.y,d.z),0,0),n=10,bev=0)
    sil(0,P[0][1],0,.01,1.42,BEY(),n=6,bev=0);sil(0,0,0,.055,.22,DERI())
    sil(0,-.06,.02,.018,.75,mat('#d8b070'),rot=(1.571,0,0),n=8,bev=0);sil(0,-.47,.02,.05,.14,sl('#dfe9f2'),0,rot=(1.571,0,0),n=8,bev=0)
def ikiel(f):   # iki elle önde tutulan eşya
    with grup(.1,-.5,.9): f()
# ---- 18 kahraman: (ten, gövde, bacak, ayar, gövde süsü(s), baş(), sağ el(), sol el()) ----
KH={}
def kah(ad,ten,gov,bac,**k): KH[ad]=dict(ten=ten,gov=gov,bac=bac,**k)
def g1(met=0,p=.6): return M_(0,met,p)
def M_(i,met=0,p=.65): c=(SU['gov'],SU['bac'])[i];return mat(c,met,p,0,i+1)
def sov_s(s):
    pelerin(mat('#b02318',0,.7,0,1),s=s);kutu(0,-.285,.95,.24,.04,.4,mat('#b02318',0,.7),.02);kutu(0,-.02,.62,.9,.58,.12,DERI(),.03);kutu(0,-.32,.62,.18,.05,.15,ALT(),.02)
    for q in(-1,1): top(q*.48,0,1.13,.22,CEL())
def sov_b():
    top(0,.03,1.68,.455,CEL(),(1,1,.9));kutu(0,-.37,1.66,.72,.14,.1,CEL(),.04);kutu(0,-.44,1.5,.09,.07,.3,CEL(),.03)
    for i in range(6): top(0,-.26+i*.14,2.1+.07*math.sin(i*.63),.13,mat('#c0281c'),(.7,1,1.3))
def kalkan():
    r=(1.5,0,0);sil(0,-.1,0,.4,.1,ALT(),rot=r);sil(0,-.16,0,.32,.08,mat('#2f5fa8') if EV else mat('#b02318'),rot=r);top(0,-.22,0,.1,ALT())
kah('sov','#e0a67c','#8e9aa6','#4a525c',met=.7,sus=sov_s,bas=lambda:(yuz(),sov_b()),sag=kilic,sol=kalkan)
def okcu_s(s):
    kutu(0,-.02,.62,.88,.56,.11,DERI(),.03);kutu(0,-.3,.62,.14,.04,.13,ALT(),.02);kutu(0,-.27,.98,.1,.05,.85,DERI(),.02,(0,.75,0));sil(.2,.36,1.05,.13,.62,DERI(),rot=(0,.35,0))
    for i in range(3): kutu(.27+i*.07,.36,1.46,.05,.09,.16,BEY() if i%2 else mat('#c0392b'),.01,(0,.35,0))
    pelerin(mat('#2f5e33',0,.8,0,1),.85,.7,.76,s)
kah('okcu','#e0a67c','#3f8a48','#5a3d24',sus=okcu_s,bas=lambda:(kuk2('#2f6a38'),yuz()),sag=yay,tut='yay')
def kuk2(c,bol=0):
    m=mat(c,0,.8,0,bol);top(0,.08,1.6,.46,m,(1.02,.95,1));sil(0,.3,1.95,.26,.5,m,.02,(-.9,0,0))
def buyu_b():
    yuz(kas='#d8d8d8',sakal='#eceae2',biyik='#ffffff');m=mat('#4b3a9a',0,.7,0,1);sil(0,0,1.76,.68,.07,m,bev=.03);sil(0,.03,2.06,.43,.6,m,.15,(-.08,0,0));sil(.03,.12,2.45,.16,.34,m,.01,(-.5,.3,0));sil(0,.01,1.86,.435,.12,ALT(),.4)
def atesasa():
    asa(1.15);halka(0,0,.9,.15,.035,ALT(),(1.571,0,0));top(0,0,.9,.14,isk('#ff8a2a',5));EV and top(0,0,1.1,.1,isk('#ffe27a',5))
def cubbe(m,s=0,r=.5,ek=None,alt=.3): sil(0,-.05*s,.5,r,.84,m,alt,(0,0,0),bev=.04);ek and halka(0,-.05*s,.11,r-.02,.045,ek)
kah('buyu','#e0a67c','#4b3a9a','#2f2466',etek=1,sus=lambda s:(cubbe(M_(0),s,ek=ALT()),kutu(0,-.02,.72,.8,.54,.1,ALT(),.03),kutu(0,-.285,.98,.12,.04,.4,mat('#c9b8ff'),.01)),bas=buyu_b,sag=atesasa,vr='asa')
def maske(c,goz='#17110d',isik=0,sv=1):
    m=mat(c,0,.8);top(0,.05,1.57,.475,m,(1,1,1.03));kutu(0,-.34,1.53,.5,.16,.17,M[('ten',)],.07);yuz(goz,isik,None);top(0,-.13,1.3,.36,m,(1,.95,.5));sv and sil(0,.3,1.9,.24,.42,m,.02,(-1,0,0))
kah('suik','#d9a97f','#3a3a4a','#22222c',sus=lambda s:(kutu(0,-.02,.62,.88,.56,.1,mat('#8a1f2b'),.03),kutu(0,-.27,.98,.1,.05,.85,DERI(),.02,(0,.7,0)),kutu(0,-.27,.98,.1,.05,.85,DERI(),.02,(0,-.7,0)),kutu(.3,.38,.9,.16,.06,.75,mat('#8a1f2b'),.03,(-.35,.2,0))),bas=lambda:maske('#26262f'),sag=hancer,sol=hancer,vr='cift')
def imam_b():
    yuz(sakal='#4a3626',biyik='#4a3626');m=BEY()
    for i in range(3): halka(0,.02,1.74+i*.11,.36-i*.03,.1,m,(.12*(-1)**i,.1,0))
    top(0,.02,2.02,.27,mat('#c0392b'),(1,1,.8))
def tespih():
    for i in range(14):
        a=i/14*6.283;top(.0+.2*math.sin(a),-.05,-.2-.24*math.cos(a),.05,isk('#ffd766',1.2) if EV else mat('#a8561e',0,.25))
    sil(0,-.05,-.55,.05,.2,mat('#c0392b'),.01,rot=(3.14,0,0))
kah('imam','#d9a97f','#2e8a6c','#ece7d5',etek=1,sus=lambda s:(cubbe(M_(1),s),kutu(0,0,.85,.84,.54,.75,M_(0),.1),kutu(0,-.28,.85,.2,.04,.72,BEY(),.02)),bas=imam_b,sag=tespih,vr='asa',hav=-.9)
def cekic():
    sil(0,0,.35,.05,1.2,TAH());kutu(0,0,.95,.62,.34,.34,sl('#7d8590',.8,.3),.05);kutu(0,0,.95,.14,.37,.37,DERI(),.02)
kah('demirci','#d9a97f','#8a4f2b','#3a3636',sus=lambda s:(kutu(0,-.28,.72,.6,.08,.85,mat('#4a3322'),.04),kutu(0,-.02,.66,.9,.58,.1,mat('#2a1c12'),.03),kutu(0,-.34,.42,.28,.05,.2,mat('#3a271a'),.02)),bas=lambda:(yuz(sakal='#5a3018',biyik='#6a3a1e'),top(0,.04,1.64,.42,mat('#5a3018'),(1,1,.85)),halka(0,0,1.7,.4,.06,mat('#b02318'))),sag=cekic,kol=1.25,ciplak=1)
def tuzak():
    m=sl('#9aa4ae',.8,.3);halka(0,-.1,-.05,.3,.045,m,(1.2,0,0))
    for i in range(10):
        a=i/10*6.283;sil(.3*math.cos(a),-.17-.1*math.sin(a),-.05+.28*math.sin(a),.05,.15,m,0,rot=(1.2,0,0),n=6,bev=0)
def avci_b():
    yuz(kas='#5a3018');sac=mat('#7a3f1c',0,.7);top(0,.08,1.6,.44,sac,(1,.95,.95))
    for s in(-1,1):
        for i in range(4): top(s*(.4-.02*i),-.1-.02*i,1.34-i*.14,.11-.012*i,sac)
        top(s*.34,-.18,.84,.06,mat('#c0392b'))
    sapka(mat('#8a5a2b',0,.7),mat('#3f7d44'),.6,.3);levha([(0,0),(.1,.3),(0,.5),(-.07,.3)],.03,mat('#e8503a'),.36,0,1.9,(0,.35,0))
kah('avci','#e0a67c','#9a6a35','#3a2a18',sus=lambda s:(sil(0,0,.56,.46,.3,M_(0),.4),kutu(0,-.02,.68,.86,.56,.1,DERI(),.03),kutu(0,-.3,.68,.14,.04,.13,ALT(),.02),kutu(0,-.02,1.14,.7,.56,.14,mat('#e8dcc0',0,.9),.06)),bas=avci_b,sag=tuzak,hav=-.6)
def sise(c='#7adf4f',b=1):
    top(0,-.08,.06,.2*b,isk(c,1.6));sil(0,-.08,.3*b,.07*b,.2*b,mat('#d8f0e8',0,.15));sil(0,-.08,.43*b,.08*b,.08,TAH())
def simyaci_b():
    yuz(kas=None,sakal='#8a4a1e');top(0,.06,1.64,.44,mat('#8a4a1e'),(1,1,.9))
    for s in(-1,1): halka(s*.155,-.4,1.51,.115,.035,ALT(),(1.571,0,0))
    sapka(mat('#14594d',0,.7),ALT(),.55,.46,.38,.36)
kah('simyaci','#e0a67c','#1f8a77','#14493f',sus=lambda s:(cubbe(M_(0),s,.47),kutu(0,-.02,.66,.9,.58,.12,DERI(),.03),kutu(0,-.285,.98,.1,.04,.4,ALT(),.01),[(sil(q,-.34,.66,.06,.18,isk(c,1))) for q,c in((-.28,'#ff6a4a'),(.28,'#5ab8ff'))]),bas=simyaci_b,sag=lambda:sise(b=1.3 if EV else 1.1),sol=lambda:sise('#c86aff',.8),hav=-.9,vr='at')
kah('dervis','#d9a97f','#f3ead0','#5a3d24',etek=1,sus=lambda s:(cubbe(M_(0),s,.72 if VR else .6,ek=sl('#e0d4b0',0,.7)),kutu(0,-.02,.7,.82,.55,.12,mat('#b02318'),.03),kutu(-.24,-.03,.97,.3,.56,.5,mat('#7a4a28'),.06),kutu(.24,-.03,.97,.3,.56,.5,mat('#7a4a28'),.06)),bas=lambda:(yuz(sakal='#3a271a',biyik='#3a271a'),sil(0,.03,2.02,.36,.68,mat('#b9803f',0,.8),.28,(-.05,0,0),bev=.08)),sema=1)
def pala(): levha([(-.05,.08),(.06,.08),(.13,.45),(.08,.85),(-.06,1.05),(0,.7),(.0,.4)],.045,sl('#d5c8f0',.8,.2,'#c38bff'));kutu(0,0,.07,.24,.1,.05,mat('#5a3a8a',.5,.3),.01);sil(0,0,-.05,.04,.2,SIY())
kah('golge','#c9b0a0','#5a2a72','#241433',sus=lambda s:(pelerin(mat('#34184a',0,.8,0,1),.8,.9,.8,s),kutu(0,-.02,.62,.88,.56,.1,mat('#a86ae8',0,.5,.4),.03)),bas=lambda:(kukuleta(mat('#34184a',0,.8),1),yuz('#d08bff',5,None,y=-.06)),sag=pala,sol=pala,vr='cift')
def tufek():
    with grup(0,0,0,(1.35,0,0)):
        sil(0,0,.45,.05,1.3,sl('#8a929a',.85,.3),n=14);kutu(0,.06,.1,.09,.12,.85,TAH(),.03);kutu(0,.12,-.42,.1,.22,.34,TAH(),.04,(.25,0,0));halka(0,0,.7,.055,.02,ALT());halka(0,0,1.05,.055,.02,ALT())
def yeni_b():
    yuz(biyik='#2a1a10');b=BEY();sil(0,.02,1.95,.42,.52,b,.36,bev=.04);top(0,.05,2.2,.37,b,(1,1,.6));kutu(0,.38,1.78,.5,.16,1.0,b,.07,(-.18,0,0));sil(0,.01,1.74,.445,.14,ALT(),.435);levha([(-.06,0),(.06,0),(.09,.34),(0,.5),(-.09,.34)],.04,mat('#e8503a'),0,-.44,1.76)
kah('yeniceri','#e0a67c','#c0391f','#2a4a80',sus=lambda s:(sil(0,0,.52,.48,.34,M_(0),.4),kutu(0,-.02,.7,.88,.57,.16,mat('#e8c268'),.04),[kutu(0,-.285,.88+i*.11,.34,.03,.035,ALT(),.01) for i in range(3)]),bas=yeni_b,sag=tufek,tut='tufek')
def mizrak():
    sil(0,0,.4,.045,2.0,sl('#3a2a3a',.2,.5,'#5a2a8a'),n=14);levha([(-.13,0),(0,-.1),(.13,0),(.05,.2),(0,.5),(-.05,.2)],.06,isk('#b06bff',1.5),0,0,1.42);halka(0,0,1.33,.06,.03,CEL())
def kara_b():
    k=mat('#2b2b36',.7,.35);top(0,.02,1.58,.46,k,(1,1,1.02));kutu(0,-.36,1.53,.5,.16,.09,SIY(),.02);[top(s*.13,-.43,1.53,.05,isk('#ff2a2a',6),(1.5,.6,.8)) for s in(-1,1)];kutu(0,-.43,1.36,.08,.08,.28,k,.02)
    for s in(-1,1): sil(s*.5,0,1.86,.1,.42,mat('#8a8490',.3,.4),0,(0,s*.5,0))
    for i in range(5): top(0,-.2+i*.13,2.06,.11,mat('#8a1f2b'),(.6,1,1.2))
kah('kara','#555560','#34343f','#1c1c22',met=.6,sus=lambda s:(pelerin(mat('#4a1020',0,.8,0,1),s=s),[top(q*.49,0,1.13,.24,mat('#2b2b36',.7,.35)) for q in(-1,1)],[sil(q*.55,0,1.36,.07,.22,mat('#8a8490',.3,.4),0,(0,q*.4,0)) for q in(-1,1)],kutu(0,-.02,.62,.9,.58,.12,mat('#8a1f2b'),.03)),bas=kara_b,sag=mizrak,vr='dur')
def rah_b():
    yuz(kas='#8a5a3a');b=mat('#f6f6ff',0,.8);halka(0,.02,1.55,.4,.1,b,(1.45,0,0),(1,1.1,1));top(0,.12,1.6,.46,mat('#3a3a72',0,.8,0,2),(1,.9,1));kutu(0,.38,1.2,.8,.12,.9,mat('#3a3a72',0,.8,0,2),.06,(-.12,0,0));kutu(0,-.36,1.86,.06,.04,.16,ALT(),.01);kutu(0,-.36,1.88,.14,.04,.05,ALT(),.01)
def isikasa(): asa(1.15,mat('#c9a24a',.6,.3));halka(0,0,.95,.2,.035,ALT(),(1.571,0,0));top(0,0,.95,.13,isk('#fff0b0',5))
kah('rahibe','#e0a67c','#dcdcf0','#3a3a6a',etek=1,sus=lambda s:(cubbe(M_(0),s,ek=mat('#3a3a72')),kutu(0,-.02,.72,.8,.54,.08,ALT(),.03),kutu(0,-.285,.95,.07,.04,.34,ALT(),.01),kutu(0,-.285,1.0,.22,.04,.07,ALT(),.01)),bas=rah_b,sag=isikasa,vr='asa')
def devbalta():
    sil(0,0,.35,.05,1.5,TAH());m=sl('#c4ccd4',.85,.22);P=[(.04,-.14),(.34,-.36),(.47,0),(.34,.36),(.04,.14)];levha(P,.07,m,0,0,.82)
    levha([(-a,c) for a,c in (P if EV else [(.04,-.1),(.22,-.05),(.22,.05),(.04,.1)])],.07,m,0,0,.82)
kah('cellat','#d9a97f','#7a1616','#241212',sus=lambda s:(kutu(0,-.27,.95,.1,.05,.85,DERI(),.02,(0,.7,0)),kutu(0,-.02,.62,.9,.58,.14,DERI(),.03),kutu(0,-.33,.62,.2,.05,.18,CEL(),.02)),bas=lambda:(top(0,.03,1.56,.47,mat('#3a0c0c',0,.8),(1,1,1.03)),sil(0,.05,1.98,.34,.45,mat('#3a0c0c',0,.8),.03,(-.12,0,0)),sil(0,0,1.2,.5,.2,mat('#3a0c0c',0,.8),.4),[top(s*.14,-.4,1.52,.085,BEY(),(1,.6,.8)) for s in(-1,1)],[top(s*.14,-.445,1.52,.035,SIY()) for s in(-1,1)]),sag=devbalta,kol=1.3,ciplak=1)
def fener():
    sil(0,-.05,-.12,.015,.16,KOYU(),bev=0);sil(0,-.05,-.2,.17,.12,ALT(),.05);sil(0,-.05,-.4,.13,.3,isk('#ffd24a',4));sil(0,-.05,-.58,.17,.07,ALT())
    for i in range(4): a=i*1.571+.785;sil(.14*math.cos(a),-.05+.14*math.sin(a),-.4,.018,.32,ALT(),n=6,bev=0)
kah('bekci','#e0a67c','#274f7a','#16243a',sus=lambda s:(cubbe(M_(0),s,.47),pelerin(mat('#16304e',0,.8),.85,.8,.82,s),kutu(0,-.02,.66,.9,.58,.11,DERI(),.03),[top(0,-.29,.84+i*.13,.035,ALT()) for i in range(3)],kutu(0,0,1.16,.86,.6,.14,mat('#16304e',0,.8),.06)),bas=lambda:(yuz(biyik='#6a6a6a',kas='#6a6a6a'),sapka(mat('#16243a',0,.7),ALT(),.66,.3,.42,.38)),sag=fener,sol=lambda:(sil(0,0,.25,.045,1.0,TAH()),top(0,0,.78,.09,CEL())),hav=-1.15,vr='asa')
def topuz():
    sil(0,0,.1,.05,.7,TAH())
    m=CEL();[halka(.02*i,-.05-.09*i,.5+.02*i-.05*i*i*.3,.055,.018,m,(0,(i%2)*1.571,0)) for i in range(4)]
    b=sl('#8a929a',.8,.3)
    with grup(.06,-.48,.32):
        top(0,0,0,.23,b)
        for v in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(.7,-.7,0),(-.7,-.7,0),(0,-.7,.7),(0,-.7,-.7)]:
            e=Vector(v).to_track_quat('Z','Y').to_euler();sil(v[0]*.26,v[1]*.26,v[2]*.26,.06,.15,b,0,rot=e,n=8,bev=0)
kah('pehlivan','#d9a97f','#c98f63','#2a1a10',sus=lambda s:(top(-.19,-.2,1.0,.2,M[('ten',)],(1.05,.6,.8)),top(.19,-.2,1.0,.2,M[('ten',)],(1.05,.6,.8)),kutu(0,-.02,.64,.9,.58,.18,mat('#c0281c',0,.7,0,1),.05),kutu(0,-.33,.64,.24,.05,.2,ALT(),.03)),bas=lambda:(yuz(biyik='#2a1a10'),halka(0,.02,1.66,.395,.045,mat('#c0281c'))),sag=topuz,kol=1.35,ciplak=1,tors=1,gen=1.12)
def kopuz():
    with grup(0,0,0,(0,.95,0)):
        sil(0,0,0,.27,.16,sl('#b9783a',0,.4,'#ffc23a'),rot=(1.571,0,0),s=(1,1.25,1),bev=.05);sil(0,-.09,0,.08,.02,SIY(),rot=(1.571,0,0));kutu(0,-.02,.62,.08,.07,.85,TAH(),.02);kutu(0,0,1.08,.16,.08,.16,DERI(),.03);[kutu(q,-.1,.42,.008,.01,1.2,BEY(),0) for q in(-.025,.025)]
kah('ozan','#e0a67c','#9a3040','#4a3220',sus=lambda s:(sil(0,0,.54,.48,.34,M_(0),.4),kutu(0,-.02,.68,.88,.57,.1,ALT(),.03),pelerin(mat('#2f5a7a',0,.8),.85,.8,.72,s)),bas=lambda:(yuz(biyik='#4a2a16'),top(0,.1,1.56,.43,mat('#4a2a16'),(1.02,.9,.95)),sapka(mat('#8a2f3a',0,.7),ALT(),.58,.26),levha([(0,0),(.11,.3),(0,.6),(-.08,.3)],.03,BEY(),.34,.05,1.9,(0,.4,0))),sag=kopuz,tut='kopuz')
def kafaasa():
    asa(1.1,mat('#4a3a5a'));b=mat('#eee8d5',0,.5)
    with grup(0,-.02,.98):
        top(0,0,0,.2,b);kutu(0,-.06,-.17,.2,.18,.12,b,.03);[top(s*.08,-.16,.0,.06,isk('#a050ff',5)) for s in(-1,1)];[kutu(s*.05,-.155,-.19,.015,.02,.07,SIY(),0) for s in(-1,0,1)]
        if EV: [sil(s*.24,0,.16,.07,.34,mat('#8f5ae0',0,.4,1),0,(0,s*.6,0)) for s in(-1,1)]
kah('ruhcu','#cbb8d8','#4a2e6c','#1c1030',etek=1,sus=lambda s:(cubbe(M_(0),s,.52,ek=mat('#8f5ae0',0,.5,.6)),kutu(0,-.285,.8,.07,.05,.7,mat('#8f5ae0',0,.5,1),.01),[top(q*.3,-.12,1.16,.1,mat('#eee8d5')) for q in(-1,1)]),bas=lambda:(kukuleta(M_(1),1),top(0,-.13,1.48,.34,M[('ten',)],(1,.9,1)),yuz('#b06bff',5,'#1c1030',y=-.06)),sag=kafaasa,vr='asa')
VR=0;SU=None
def kur(ad,s=0,vur=0,ev=0):
    """s: adım -1..1, vur: vuruş duruşu, ev: evrimleşmiş silah"""
    global B,EV,VR,SU
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();B=None;EV=ev;VR=vur;SU=h=KH[ad];vr=h.get('vr','savur');tut=h.get('tut')
    M[('ten',)]=ten=mat(h['ten'],0,.55);met=h.get('met',0);gm=ten if h.get('tors') else M_(0,met,.35 if met else .65);bm=M_(1,met*.6,.45 if met else .7);k=h.get('kol',1);gn=h.get('gen',1)
    bos(0,0,0,(0,0,.5))
    for q in(-1,1):
        a=q*s*.62
        with grup(q*.21,0,.56,r=(a,0,0)):
            if not h.get('etek'): kutu(0,0,-.24,.28,.32,.5,bm,.08)
            kutu(0,-.07,-.48,.31,.44,.17,CEL() if met else mat('#2e2018'),.06)
    with grup(0,0,.045*abs(s)-(.03 if vur else 0),r=(.1 if vur else .03*abs(s),0,s*.1+(-.25 if vur and vr=='savur' else 0))):
        kutu(0,0,.88,.82*gn,.52,.68,gm,.13);h['sus'](s)
        with grup(0,0,.04,r=(0,0,-.1*s)):
            if ad!='kara' and ad!='cellat': top(0,0,1.53,.4,ten,(1,.95,1))
            h['bas']()
        for q in(1,-1):   # 1: silah eli (ekranda sağ)
            hv=h.get('hav',-.45) if q>0 else -.25
            rx=hv-q*s*.35 if not(q>0) else hv+s*.15
            rz=0;tilt=.22;yan=q*.12
            if tut in('yay','tufek','kopuz'):
                rx,yan=(-1.25,.1) if q>0 else (-1.15,-.1)
                if tut=='kopuz': rx,yan=(-.95,-.25) if q>0 else (-.85,.3)
                if vur: rx-=.15
                tilt=0
            elif vur:
                if vr=='savur' and q>0: rx,tilt=-1.35,1.25
                elif vr=='asa' and q>0: rx,tilt=-1.9,.1
                elif vr=='at' and q>0: rx,tilt=-2.3,0
                elif vr=='cift': rx,tilt=-1.45,1.3
                elif vr=='dur' and q>0: rx,tilt=-1.3,1.35
            if h.get('sema'): rx,yan=(-.3,q*(1.75 if vur else 1.1))
            with grup(q*.47*gn,0,1.1,r=(rx,-yan if not h.get('sema') else -yan,0)):
                top(0,0,0,.17*k,gm if not h.get('tors') else ten);kutu(0,0,-.2,.18*k,.2*k,.36,ten if h.get('ciplak') else gm,.07)
                top(0,0,-.43,.125*k,ten if not met else CEL())
                with grup(0,0,-.45,r=(-rx,0,0)):
                    with grup(0,0,0,r=(tilt,yan+ (.2 if q>0 and not tut else 0),0)):
                        f=h.get('sag' if q>0 else 'sol')
                        if f and not(tut=='kopuz'):
                            if EV and q>0:
                                with grup() as o: o.scale=(1.18,)*3;f()
                            else: f()
        if tut=='kopuz':
            with grup(-.02,-.52,.86) as o: o.scale=(1.15,)*3 if EV else (1,)*3;h['sag']()
S=21
def sahne(px):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=36;s.cycles.use_denoising=False;s.cycles.max_bounces=3;s.render.threads_mode='FIXED';s.render.threads=1
    s.render.film_transparent=True;s.render.resolution_x=px;s.render.resolution_y=round(px*70/72);s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.6,.66,.8,1);b.inputs[1].default_value=.85
    for loc,e,c,b in [((-4,-5,7),780,(1,.94,.84),2),((4.5,3,4),450,(.7,.8,1),1.5)]:
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.color=c;l.size=b;o=bpy.data.objects.new('l',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=72/S;a=math.radians(28);m=Vector((0,0,24/(math.cos(a)*S)));o.location=m+Vector((0,-math.cos(a),math.sin(a)))*20;o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler()
def ciz(yol,px,maske=True):
    s=bpy.context.scene;s.render.resolution_x=px;s.render.resolution_y=round(px*70/72);s.render.filepath=yol+'.png';bpy.ops.render.render(write_still=True)
    if not maske: return
    for m in bpy.data.materials:
        b=m.node_tree.nodes['Principled BSDF'];q=m.get('bol',0);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Emission Color'].default_value=(q==1,q==2,0,1);b.inputs['Emission Strength'].default_value=1 if q else 0
        b.inputs['Specular IOR Level'].default_value=0;b.inputs['Metallic'].default_value=0;[m.node_tree.links.remove(l) for l in list(m.node_tree.links) if l.to_node==b]
    for o in s.objects:
        if o.type=='LIGHT': o.hide_render=True
    s.world.node_tree.nodes['Background'].inputs[1].default_value=0;s.cycles.samples=10;s.render.filepath=yol+'_m.png';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    for ad in KIM:
        if MOD=='blend': kur(ad);sahne(720);bpy.ops.wm.save_as_mainfile(filepath=os.path.join(CIK,ad+'.blend'),compress=True);continue
        if MOD=='dene':
            for n,a in(('d',(0,0,0)),('y',(1,0,0)),('v',(0,1,0)),('e',(0,1,1))): kur(ad,*a);sahne(200);ciz(os.path.join(CIK,ad+'_'+n),200,False)
            continue
        for ev in(0,1):
            for n,a in(('0',(0,0)),('1',(.7,0)),('2',(1,0)),('3',(-.7,0)),('4',(-1,0)),('5',(0,1))): kur(ad,*a,ev);sahne(130);ciz(os.path.join(CIK,'%s_%d_%s'%(ad,ev,n)),130)
        kur(ad);sahne(400);ciz(os.path.join(CIK,ad+'_b'),400)
