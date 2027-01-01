# Şövalye: python sovalye2.py <klasör> <1|2|3|4> [örnek sayısı | blend | oyun]
import bpy,bmesh,math,sys,os
from mathutils import Vector,Matrix
from math import sin,cos,pi
CIK,NO=sys.argv[1],sys.argv[2];ORN=sys.argv[3] if len(sys.argv)>3 else '72'
YAW=.5;EV=0;M={};B=None;V=Vector
KAM=Matrix.Rotation(-YAW,3,'Z')@V((0,-cos(.4),sin(.4)))
def lin(x): x=int(x,16)/255; return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def mat(c,met=0,p=.6,isik=0,doku=None,kenar=.35,kir=.18,derin=.28):
    """elle boyanmış gibi: köşeler açık, girintiler koyu, aşağı doğru kararan malzeme"""
    k=(c,met,p,isik,doku,kenar)
    if k in M: return M[k]
    m=bpy.data.materials.new(c+(doku or ''));m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];col=(lin(c[1:3]),lin(c[3:5]),lin(c[5:7]),1)
    b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=p
    if isik: b.inputs['Base Color'].default_value=col;b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=isik;M[k]=m;return m
    def mix(tip,f,a,c2):
        q=n.new('ShaderNodeMixRGB');q.blend_type=tip
        for i,v in enumerate((f,a,c2)):
            if isinstance(v,(int,float,tuple)): q.inputs[i].default_value=v
            else: l.new(v,q.inputs[i])
        return q.outputs[0]
    def aralik(v,a,b2,c1,d):
        q=n.new('ShaderNodeMapRange');l.new(v,q.inputs[0])
        for i,z in enumerate((a,b2,c1,d)): q.inputs[i+1].default_value=z
        return q.outputs[0]
    g=n.new('ShaderNodeNewGeometry');ao=n.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.22;ao.samples=6
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=5;t.inputs['Detail'].default_value=5;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector'])
    ayr=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],ayr.inputs[0])
    koyu=tuple(v*derin for v in col[:3])+(1,);r=mix('MIX',aralik(ao.outputs['AO'],.25,.85,0,1),koyu,col)
    r=mix('MULTIPLY',1.0,r,mix('MIX',aralik(ayr.outputs[2],0,1.5,0,1),(.55,.5,.62,1),(1,1,1,1)))
    r=mix('MULTIPLY',kir*2,r,mix('MIX',aralik(t.outputs['Fac'],.35,.65,0,1),(.5,.48,.5,1),(1,1,1,1)))
    acik=tuple(min(1,v*1.5+.16) for v in col[:3])+(1,);r=mix('MIX',aralik(g.outputs['Pointiness'],.52,.6,0,kenar),r,acik)
    l.new(r,b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.02
    if doku=='zincir':
        v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=17;v.inputs['Randomness'].default_value=.15;l.new(tc.outputs['Object'],v.inputs['Vector']);bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.05;l.new(v.outputs['Distance'],bp.inputs['Height']);l.new(mix('MULTIPLY',1,r,mix('MIX',aralik(v.outputs['Distance'],.05,.5,0,1),(1.1,1.1,1.15,1),(.18,.18,.22,1))),b.inputs['Base Color'])
    else:
        t2=n.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=60 if doku=='kumas' else 9;l.new(tc.outputs['Object'],t2.inputs['Vector']);bp.inputs['Strength'].default_value=.3 if doku=='kumas' else .1;l.new(t2.outputs['Fac'],bp.inputs['Height'])
    l.new(bp.outputs[0],b.inputs['Normal']);M[k]=m;return m
CEL=lambda:mat('#dbe3ec',.72,.3);KCEL=lambda:mat('#8995a3',.75,.38);BIC=lambda:mat('#ffd24a',.5,.25,.45) if EV else mat('#f4f8fc',.45,.22);ALT=lambda:mat('#ffc038',.7,.3);DERI=lambda:mat('#6a4224',0,.6);KDER=lambda:mat('#3a2415',0,.6);SIY=lambda:mat('#120d0c',0,.3);TEN=lambda:mat('#ffc79c',0,.5,kenar=.1,kir=.03,derin=.62);ZIN=lambda:mat('#98a3b0',.75,.4,doku='zincir');KIR=lambda:mat('#c4211a',0,.75,doku='kumas')
kum=lambda c:mat(c,0,.78,doku='kumas')
class grup:
    def __init__(s,x=0,y=0,z=0,r=(0,0,0),mx=None,o=1): s.a=(x,y,z,r,mx,o)
    def __enter__(s):
        global B
        x,y,z,r,mx,ol=s.a;s.o=B;o=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(o)
        if mx: o.matrix_local=Matrix.Translation((x,y,z))@mx.to_4x4()@Matrix.Scale(ol,4)
        else: o.location=(x,y,z);o.rotation_euler=r;o.scale=(ol,)*3
        o.parent=B;B=o;return o
    def __exit__(s,*a): global B; B=s.o
def ag(v,f,m,sub=0,bev=0,kal=0,rot=(0,0,0),yer=(0,0,0),s=(1,1,1),duz=False):
    d=bpy.data.meshes.new('a');d.from_pydata([tuple(p) for p in v],[],f);b=bmesh.new();b.from_mesh(d);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(d);b.free()
    o=bpy.data.objects.new('a',d);bpy.context.scene.collection.objects.link(o);o.location=yer;o.rotation_euler=rot;o.scale=s;o.parent=B;d.materials.append(m)
    if kal: q=o.modifiers.new('k','SOLIDIFY');q.thickness=kal;q.offset=0
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE';q.harden_normals=False
    if sub: q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    for p in d.polygons:p.use_smooth=not duz
    return o
def dondur(P,m,yer=(0,0,0),s=(1,1,1),rot=(0,0,0),n=32,sub=1,kal=0,a0=0,a1=2*pi,dil=None):
    """profil [(r,z)] döndürülür; dil(açı,z)->yarıçap çarpanı"""
    v=[];f=[];tam=a1-a0>6.28;k=n if tam else n+1
    for r,z in P:
        for i in range(k): a=a0+(a1-a0)*i/n;q=r*(dil(a,z) if dil else 1);v.append((q*sin(a),-q*cos(a),z))
    for j in range(len(P)-1):
        for i in range(n): a,b=j*k+i,j*k+(i+1)%k;f.append((a,b,b+k,a+k))
    return ag(v,f,m,sub,0,kal,rot,yer,s)
def top(x,y,z,r,m,s=(1,1,1),rot=(0,0,0)): return dondur([(r*sin(pi*i/10),-r*cos(pi*i/10)) for i in range(11)],m,(x,y,z),s,rot,20)
def kutu(x,y,z,a,b,c,m,bev=.03,rot=(0,0,0)):
    v=[(i*a/2,j*b/2,k*c/2) for i in(-1,1) for j in(-1,1) for k in(-1,1)];return ag(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,0,bev,0,rot,(x,y,z))
def halka(x,y,z,r,k,m,rot=(0,0,0),s=(1,1,1),n=32):
    v=[];f=[]
    for i in range(n):
        for j in range(8): a=i/n*2*pi;b=j/8*2*pi;q=r+k*cos(b);v.append((q*cos(a),q*sin(a),k*sin(b)))
    for i in range(n):
        for j in range(8): f.append((i*8+j,((i+1)%n)*8+j,((i+1)%n)*8+(j+1)%8,i*8+(j+1)%8))
    return ag(v,f,m,0,0,0,rot,(x,y,z),s)
def yon(d,yuz=None):   # z ekseni d olan, yassı yüzü kameraya bakan taban
    z=V(d).normalized();y=-(yuz or KAM);y=(y-z*y.dot(z)).normalized();x=y.cross(z);return Matrix((x,y,z)).transposed()
def uzuv(a,b,r1,r2,m,orta=None):
    a,b=V(a),V(b);L=(b-a).length;o=orta or (r1+r2)/2
    with grup(*a,mx=yon(b-a)): dondur([(0,-r1*.5),(r1*.8,-r1*.35),(r1,0),(o,L*.5),(r2,L),(r2*.75,L+r2*.4),(0,L+r2*.5)],m,n=20)
def kumas(fn,nu,nv,m,kal=.035,sub=1):
    v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)];return ag(v,f,m,sub,0,kal)
def levha(P,kal,m,yer=(0,0,0),rot=(0,0,0),bev=.012,sub=0):
    n=len(P);return ag([(a,-kal/2,c) for a,c in P]+[(a,kal/2,c) for a,c in P],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m,sub,bev,0,rot,yer,duz=True)
def kil(P,R,m,sev=(1,1,1)):   # uçları incelen kıl/bıyık/sakal tutamı
    d=bpy.data.curves.new('k','CURVE');d.dimensions='3D';d.bevel_depth=1;d.bevel_resolution=4;d.resolution_u=10;q=d.splines.new('BEZIER');q.bezier_points.add(len(P)-1)
    for z,p,w in zip(q.bezier_points,P,R): z.co=p;z.radius=w;z.handle_left_type=z.handle_right_type='AUTO'
    d.materials.append(m);o=bpy.data.objects.new('k',d);bpy.context.scene.collection.objects.link(o);o.parent=B;return o
# ---- ortak parçalar ----
def pelerin(m,kenar,s,uz=1.12,gen=.5):
    def fn(u,v):
        a=(u-.5)*2;w=gen*(.85+.8*v);k=.05*v*sin(u*pi*6+.6)+.035*v*sin(u*pi*11);return (a*w+.05*s*v,.3+.05*(1-a*a)+.34*v**1.4+k+.12*abs(s)*v*v,1.25-uz*v+.03*sin(u*pi*5)*v)
    kumas(fn,30,12,m);kumas(lambda u,v:tuple(V(fn(u,.93+.08*v))+V((0,.004,0))),30,2,kenar,.055)
def etek(m,kenar,z0=.72,uz=.42,r0=.42,ac=.17,kiv=9,s=0,yr=.82,on=0):
    def fn(u,v): a=2*pi*u;r=r0+ac*v+.028*v*sin(kiv*a);f=max(0,cos(a));return (r*sin(a)+.05*s*v,-r*yr*cos(a)-.05*abs(s)*v*f,z0-uz*v)
    kumas(fn,72,7,m);kenar and kumas(lambda u,v:fn(u,.9+.12*v),72,1,kenar,.055)
def govde(m): dondur([(0,.56),(.34,.56),(.385,.62),(.42,.78),(.46,.95),(.47,1.07),(.42,1.19),(.28,1.27),(.16,1.3)],m,s=(1,.78,1))
def kemer(m,t,z=.68): dondur([(.44,z-.06),(.465,z-.05),(.465,z+.05),(.44,z+.06)],m,s=(1,.8,1),kal=.02);t()
def bacak(k,b,zrh,cizme,s):   # kalça, ayak bileği
    k,b=V(k),V(b);d=(k+b)/2+V((0,-.07,.02));uzuv(k,d,.16,.13,ZIN());uzuv(d,b,.13,.115,zrh,.145);top(d.x,d.y-.06,d.z,.115,zrh,(1,.75,1.05));top(d.x,d.y-.13,d.z,.035,ALT())
    dondur([(0,-.1),(.13,-.1),(.15,-.07),(.14,.02),(.1,.07),(0,.08)],cizme,(b.x,b.y-.09,b.z),(1,1.6,1),n=20);dondur([(.13,0),(.145,.03),(.13,.06)],cizme,(b.x,b.y,b.z+.06),kal=.03,n=20)
def kol(o,d,e,ust,alt,eld):
    uzuv(o,d,.125,.105,ust);uzuv(d,e,.1,.095,alt,.125);top(*d,.115,alt);f=V(e)-V(d);f.normalize()
    with grup(*(V(e)-f*.1),mx=yon(f)): dondur([(.09,0),(.15,-.06),(.155,-.08)],eld,kal=.02,n=20)
def el(eld):   # silah ekseni z
    top(0,0,0,.115,eld,(1,1,.95))
    for i in range(4): top(.02,-.095,.075-.05*i,.042,eld,(1.5,.9,.75))
    top(-.07,-.07,.06,.045,eld,(1,1,1.5))
def omuzluk(o,q,m,t,kat=3,r=.235):
    with grup(*o,r=(0,q*.38,0)):
        for i in range(kat): R=r-.012*i;dondur([(0 if i==0 else R*.9,R*.86 if i==0 else R*.5),(R*.55,R*.74) if i==0 else (R*.96,R*.4),(R*.9,R*.4),(R*1.05,-.0),(R*1.04,-.04)],m,(q*.02*i,0,.03-.095*i),(1,.98,1),kal=.018,n=24);halka(q*.02*i,0,-.01-.095*i,R*1.04,.016,t if i==kat-1 else m,n=24)
def yuz(kas,biyik=None,sakal=None,y=0,z=1.56,ince=1):
    dondur([(0,-.4),(.2,-.36),(.33,-.22),(.385,0),(.37,.2),(.25,.36),(0,.41)],TEN(),(0,0,z),(1,.94,1),n=28);top(0,-.385+y,z-.06,.052,TEN(),(1,1,.9))
    for s in(-1,1):
        top(s*.15,-.335+y,z+.02,.088,mat('#fbf7ee',0,.3,kenar=0),(.85,.5,1.15));top(s*.143,-.365+y,z+.015,.062,mat('#2a1712',0,.2,kenar=0),(.85,.5,1.2));top(s*.143+.022,-.398+y,z+.05,.02,mat('#ffffff',isik=2.5))
        with grup(s*.15,-.375+y,z+.145,r=(0,s*.28,0)): top(0,0,0,.05,mat(kas),(1.9,.7,.65))
        top(s*.27,-.265+y,z-.1,.06,mat('#e88a6a',0,.6,kenar=0),(1,.4,.7))
    if biyik:
        for s in(-1,1): kil([(s*.01,-.4+y,z-.13),(s*.1,-.405+y,z-.145),(s*.2,-.35+y,z-.13),(s*.3,-.27+y,z-.055)],[.045*ince,.055*ince,.042*ince,.008],mat(biyik,0,.6));ince==1 and kil([(s*.01,-.4+y,z-.15),(s*.1,-.39+y,z-.18),(s*.19,-.34+y,z-.185),(s*.27,-.28+y,z-.14)],[.03,.045,.035,.006],mat(biyik,0,.6))
        if biyik!='#1f120b': top(0,-.385+y,z-.2,.045,mat('#7a2a20',0,.5),(1.5,.5,.6))
    if sakal:
        for i in range(9): a=(i-4)/4;top(.3*a,-.27+.12*a*a+y,z-.27+.14*a*a,.13,mat(sakal),(.85,.8,1.5),(0,-a*.35,0))
        for i in range(5): a=(i-2)/2;top(.15*a,-.3+y,z-.42+.07*a*a,.09,mat(sakal),(.8,.8,1.7),(0,-a*.25,0))
def kilic(L=1.25,g=.11,egri=0,kab='duz',tas='#e02a2a'):
    c=BIC();[kutu(0 if not egri else .0,q*.022,.12+L*.38,.035,.012,L*.62,mat('#8fa0b2',.6,.3),.004) for q in(-1,1) if not egri];n=14;v=[];f=[]
    for i in range(n+1):
        t=i/n;z=.12+L*t;ox=egri*t*t;w=g*(1-.18*t if t<.86 else (1-t)/.14*.84) if not egri else g*(.78+.55*sin(min(1,t*1.15)*pi*.72) if t<.82 else (1-t)/.18*1.0)
        w=max(w,.004);v+=[(ox-w,0,z),(ox-w*.25,-.032,z),(ox+w*.25,-.032,z),(ox+w,0,z),(ox+w*.25,.032,z),(ox-w*.25,.032,z)]
    for i in range(n):
        for j in range(6): a=i*6+j;b=i*6+(j+1)%6;f.append((a,b,b+6,a+6))
    f+=[tuple(range(6)),tuple(range(n*6,n*6+6))];ag(v,f,c,0,.004)
    for s in(-1,1): uzuv((0,0,.1),(s*.25,0,.1+(.05 if not egri else .0)),.055,.04,ALT());top(s*.26,0,.1+(.05 if not egri else 0),.055,ALT())
    top(0,-.04,.1,.055,mat(tas,0,.1,kenar=0));uzuv((0,0,.08),(0,0,-.2),.045,.042,KDER());[halka(0,0,.03-.055*i,.046,.012,ALT(),n=14) for i in range(4)];top(0,0,-.25,.075,ALT(),(1,.7,1));top(0,-.05,-.25,.035,mat(tas,0,.1,kenar=0))
def kalkan_yuvarlak(r,c1,sus):
    a=ALT();P=lambda R:[(0,.13*R/r),(R*.5,.1*R/r),(R*.85,.03),(R,0)]
    with grup(r=(pi/2,0,0)):
        dondur(P(r),c1,n=40,kal=.04);halka(0,0,.0,r,.045,a,n=40);halka(0,0,.1,r*.3,.022,a);top(0,0,.13,r*.24,a,(1,1,.65));[top(r*.99*cos(i*pi/6),r*.99*sin(i*pi/6),.045,.026,CEL()) for i in range(12)];sus()
def kalkan_uzun(w,h,c1,kenar,sus):   # eğri yüzeyli uzun kalkan; sus(yuzey)
    def en(v): return 1 if v<.38 else max(0,1-((v-.38)/.62)**2.1)
    def yz(k,d): return lambda u,v:((u-.5)*2*w*k*max(en(v),.0),d+.55*((u-.5)*2*w*k*en(v))**2,h*k*(.42-v)+(.05*k*(1-((u-.5)*2)**2) if v<.05 else 0))
    kumas(yz(1.13,0),16,18,kenar,.07);kumas(yz(1,-.045),16,18,c1,.04)
    yuzey=lambda X,Z,d=.075:(X,-d+.55*X*X,Z);sus(yuzey)
def serit(yzy,x0,x1,z0,z1,m,nx=6,nz=6): kumas(lambda u,v:yzy(x0+(x1-x0)*u,z0+(z1-z0)*v),nx,nz,m,.03,0)
def sekil(yzy,P,m,kal=.03):   # merkezden yelpaze
    n=len(P);cx=sum(p[0] for p in P)/n;cz=sum(p[1] for p in P)/n;ag([yzy(cx,cz)]+[yzy(*p) for p in P],[(0,i+1,(i+1)%n+1) for i in range(n)],m,0,0,kal)
def percin(r,z,n,m,yy=1,b=.022,a0=0,a1=2*pi): [top(r*sin(a),-r*yy*cos(a),z,b,m) for a in [a0+(a1-a0)*i/n for i in range(n)]]
# ---- dört tasarım ----
def d1(s):   # kırmızı tüylü
    pelerin(KIR(),ALT(),s);govde(CEL());etek(KIR(),ALT(),.66,.25,.42,.11,8,s);kemer(DERI(),lambda:(kutu(0,-.385,.68,.17,.04,.15,ALT(),.02),kutu(0,-.41,.68,.08,.02,.06,KDER(),.008)))
    for i in range(3): dondur([(.43+.012*i,.8+i*.1),(.455+.01*i,.84+i*.1)],CEL(),s=(1,.8,1),kal=.02)
    f=lambda u,v:((u-.5)*.34,-.375-.02*sin(v*pi)-.0*u,1.17-.42*v);kumas(f,6,8,KIR());[kumas(lambda u,v:tuple(V(f(q+u*.1,v))+V((0,-.008,0))),1,8,ALT(),.035) for q in(-.04,.94)]
    sekil(lambda X,Z:(X,-.42,Z),[(.1*(1 if i%2==0 else .42)*sin(i*pi/4),.99+.13*(1 if i%2==0 else .42)*cos(i*pi/4)) for i in range(8)],ALT());halka(0,0,1.25,.25,.07,ZIN(),s=(1.1,.9,.8))
def b1():
    yuz('#4a2a14');c=CEL();dondur([(.43,-.02),(.45,.06),(.445,.2),(.38,.36),(.22,.46),(0,.49)],c,(0,.02,1.62),(1,1.02,1),kal=.03,n=36);dondur([(.44,.02),(.53,.035),(.545,.03)],c,(0,-.0,1.76),(1,1.08,1),kal=.025,a0=-1.25,a1=1.25,n=20);halka(0,.02,1.72,.452,.03,ALT(),s=(1,1.02,1))
    for s in(-1,1): levha([(-.02,.1),(.15,.1),(.17,-.16),(.06,-.34),(-.02,-.2)],.045,c,(s*.405,-.06,1.6),(0,0,s*1.3),.02);top(s*.45,0,1.72,.07,ALT(),(.6,1,1))
    kutu(0,-.465,1.6,.075,.05,.27,c,.022);kutu(0,0,2.02,.06,.62,.1,ALT(),.03,(-.05,0,0));percin(.455,1.72,14,c,1.03,.018)
    for i in range(17):   # at kılı tüy: öne doğru kabarık, arkaya süzülen
        t=i/16;a=-.75+2.55*t;r=.5+.03*sin(t*pi);L=.42+.14*sin(t*pi)+.1*t;y,z=r*sin(a),1.62+r*cos(a)
        with grup(0,y,z,r=(-(a+.28+.5*t),0,0)): dondur([(0,-.05),(.07,.02),(.085,L*.45),(.06,L*.8),(0,L)],mat('#d2261c' if i%2 else '#a81a14',0,.8,doku='kumas'),s=(.75,1.15,1),n=10)
def k1():
    def ss():
        for i in range(4): a=i*pi/2+.785;ag([(0,0,.0)]+[(R*cos(a+q),R*sin(a+q),z) for R,z in((.14,.145),(.27,.12),(.4,.055)) for q in(-.34,.34)],[(1,2,4,3),(3,4,6,5)],mat('#f2e6cc',0,.6),0,0,.03)
    kalkan_yuvarlak(.44,mat('#b81d18',0,.45),ss)
def d2(s):   # haçlı
    w=kum('#f3ecdc');r=KIR();pelerin(w,r,s,1.05);govde(ZIN());dondur([(.43,.66),(.45,.8),(.485,.95),(.495,1.07),(.44,1.2),(.3,1.28)],w,s=(1,.8,1),kal=.03);etek(w,r,.68,.33,.44,.13,8,s);kemer(DERI(),lambda:(kutu(0,-.4,.68,.16,.04,.16,ALT(),.02),kutu(.1,-.41,.5,.08,.03,.34,DERI(),.02,(0,-.2,0)),top(.14,-.42,.33,.05,ALT())))
    f=lambda X,Z:(X,-.42+.75*X*X-.0,Z);serit(f,-.055,.055,.76,1.2,r);serit(f,-.2,.2,.97,1.08,r);halka(0,0,1.27,.28,.08,ZIN(),s=(1.1,.9,.8))
def b2():
    c=CEL();fas=lambda a,z:1+.018*cos(a*2)
    dondur([(.36,-.44),(.43,-.3),(.445,-.05),(.45,.16)],c,(0,0,1.64),(1,1.04,1),kal=.03,n=36,dil=fas);dondur([(.465,.1),(.455,.28),(.42,.42),(.36,.47),(0,.5)],c,(0,0,1.64),(1,1.04,1),kal=.03,n=36,dil=fas);halka(0,0,1.77,.462,.022,KCEL(),s=(1,1.04,1))
    for s in(-1,1): dondur([(.462,-.035),(.462,.035)],SIY(),(0,0,1.69),(1,1.045,1),kal=.02,a0=min(s*.12,s*.78),a1=max(s*.12,s*.78),n=10);dondur([(.475,-.02),(.475,.02)],ALT(),(0,0,1.765),(1,1.045,1),kal=.03,a0=min(0,s*.9),a1=max(0,s*.9),n=12)
    dondur([(.415,-.34),(.465,-.05),(.475,.12),(.468,.27),(.44,.38)],ALT(),(0,0,1.64),(1,1.045,1),kal=.035,a0=-.1,a1=.1,n=3)
    for s in(-1,1):
        for i in range(3):
            for j in range(3): a=s*(.28+.16*i);top(.45*sin(a),-.468*cos(a),1.53-.075*j,.021,SIY())
    percin(.47,1.79,18,ALT(),1.04,.016);halka(0,0,2.02,.4,.025,KCEL(),s=(1,1.04,1))
    dondur([(.45,0),(.475,.02),(.475,.1),(.455,.12)],ALT(),(0,0,1.94),(1,1.04,1),kal=.02,n=36)
    for i in range(8):
        a=i*pi/4+.2
        with grup(.465*sin(a),-.484*cos(a),2.04,r=(0,0,a)): levha([(-.075,0),(.075,0),(.04,.08),(.085,.13),(0,.25),(-.085,.13),(-.04,.08)],.035,ALT(),rot=(.1,0,0));top(0,-.02,-.05,.032,mat('#e02a2a' if i%2 else '#36b0ff',0,.1,kenar=0))
def k2():
    r=KIR()
    def ss(f): serit(f,-.055,.055,-.42,.36,r,2,14);serit(f,-.3,.3,.06,.17,r,12,2);[top(*f(.0+.0,.115,.1),.07,ALT(),(1,.6,1))]
    kalkan_uzun(.36,1.02,mat('#f3ecdc',0,.5),CEL(),ss)
def d3(s):   # Selçuklu
    t=kum('#14908e');pelerin(kum('#a51f1a'),ALT(),s,1.0);govde(KCEL())
    for i in range(6):
        z=.72+.085*i;R=.425+.05*sin(min(1,(i+1)/5)*pi*.6)+.004*i;n=22
        for j in range(n):
            a=2*pi*(j+.5*(i%2))/n
            with grup(R*sin(a),-R*.8*cos(a),z,r=(0,0,a)): levha([(-.055,-.05),(0,-.065),(.055,-.05),(.055,.055),(-.055,.055)],.028,CEL() if i%3 else ALT(),rot=(-.16,0,0),bev=.01)
    etek(t,ALT(),.68,.34,.43,.14,7,s);dondur([(.43,.6),(.47,.62),(.475,.68),(.47,.74),(.43,.76)],kum('#c4211a'),s=(1,.82,1),n=32);top(0,-.4,.68,.1,ALT(),(1,.5,1));top(0,-.45,.68,.045,mat('#2ad0c8',0,.1,kenar=0))
    for q in(-1,1): kumas(lambda u,v:(q*.06+.09*(u-.5)+q*.05*v,-.42-.06*v-.02*sin(v*5),.64-.34*v),2,8,kum('#c4211a'),.03)
def b3():
    yuz('#1f120b','#1f120b',ince=.62);c=CEL();dondur([(.47,-.4),(.45,-.25),(.43,-.05),(.43,.1)],ZIN(),(0,.02,1.62),(1,1.02,1),kal=.035,a0=.75,a1=2*pi-.75,n=30)
    dondur([(.44,-.02),(.455,.05),(.43,.2),(.33,.36),(.2,.5),(.09,.66),(.04,.8),(0,.84)],c,(0,.02,1.69),(1,1.02,1),kal=.0,n=48,dil=lambda a,z:1+.022*cos(a*12)*min(1,max(0,z*6)));dondur([(.455,-.05),(.475,-.03),(.475,.05),(.455,.07)],ALT(),(0,.02,1.71),(1,1.02,1),kal=.02,n=36);percin(.478,1.72,12,mat('#2ad0c8',0,.15,kenar=0),1.0,.028)
    kutu(0,-.475,1.63,.05,.04,.3,ALT(),.018);top(0,.02,2.52,.055,ALT());uzuv((0,.02,2.5),(0,.03,2.72),.018,.015,ALT())
    for i in range(7): a=i/7*2*pi;uzuv((0,.03,2.7),(.09*cos(a)+.02,.09*sin(a)+.12,2.42),.03,.012,kum('#c4211a'))
def k3():
    t=mat('#14908e',0,.4)
    def ss():
        for q in(0,pi/4): P=[(.27*cos(i*pi/2+q+pi/4),.27*sin(i*pi/2+q+pi/4)) for i in range(4)];[uzuv((*P[i],.105),(*P[(i+1)%4],.105),.022,.022,ALT()) for i in range(4)]
        [top(.34*cos(i*pi/4),.34*sin(i*pi/4),.085,.03,mat('#c4211a',0,.2)) for i in range(8)]
    kalkan_yuvarlak(.44,t,ss)
def d4(s):   # kral muhafızı
    m=kum('#2452b8');pelerin(m,ALT(),s,1.15,.55);govde(CEL());etek(m,ALT(),.66,.28,.42,.12,8,s);kemer(DERI(),lambda:(kutu(0,-.39,.68,.2,.05,.16,ALT(),.03),top(0,-.42,.68,.045,mat('#36b0ff',0,.1,kenar=0))))
    f=lambda X,Z:(X,-.392+.72*X*X,Z)
    for q in(-1,1): sekil(f,[(q*.02,.8),(q*.02,.9),(q*.15,1.0),(q*.27,1.16),(q*.3,1.1),(q*.2,.92),(q*.1,.84)],ALT(),.04)
    top(0,-.4,1.02,.075,mat('#36b0ff',isik=1.2),(1,.6,1.25));halka(0,-.4,1.02,.085,.02,ALT(),(pi/2,0,0),(1,1.25,1))
    k=mat('#ece2cf',0,.95)
    for i in range(26): a=2*pi*i/26;kil([(.3*sin(a),-.22*cos(a)+.06,1.26),(.4*sin(a),-.33*cos(a)+.05,1.24),(.47*sin(a),-.4*cos(a)+.05,1.1-.04*(i%2))],[.05,.085,.008],k)
def sakal4():
    a=mat('#c8702a',0,.7);k2=mat('#a85a20',0,.7)
    for q,(n,m,o) in enumerate(((11,k2,0),(9,a,-.035),(6,a,-.06))):
        for i in range(n):
            t=(i/(n-1)-.5)*2;g=.36-.06*q;L=.42-.2*t*t-.05*q;x=g*sin(t*1.25);yy=-.36*cos(t*1.25)+o
            kil([(x,yy+.05,1.37-.03*q+.17*t*t),(x*1.04,yy-.01,1.29-.02*q+.13*t*t),(x*.75,yy-.04,1.26-L*.5),(x*.42,yy-.02,1.24-L*.8)],[.04,.062,.05,.006],m)
def b4():
    yuz('#9a4f1c','#d98a3c');sakal4();c=CEL();dondur([(.43,-.02),(.45,.06),(.445,.2),(.38,.36),(.22,.46),(0,.5)],c,(0,.02,1.62),(1,1.02,1),kal=.03,n=36);dondur([(.45,-.06),(.475,-.04),(.475,.05),(.45,.07)],ALT(),(0,.02,1.72),(1,1.02,1),kal=.025,n=36);kutu(0,-.475,1.61,.08,.05,.25,ALT(),.022);top(0,-.5,1.74,.05,mat('#36b0ff',isik=1),(1,.6,1.3))
    for a in(0,pi/2): 
        with grup(0,.02,1.62,r=(0,0,a)): kumas(lambda u,v:((v-.5)*.06,.468*sin(-pi/2+pi*u)*.97,.06+.46*cos(-pi/2+pi*u)),20,1,ALT(),.035,0)
    top(0,.02,2.14,.06,ALT());w=mat('#fbf7ec',0,.7)
    for q in(-1,1):
        with grup(q*.45,.0,1.76,r=(-.25,q*.28,0)):
            for i in range(5): L=.72-.11*i;levha([(0,-.03),(.055,L*.3),(.05,L*.75),(0,L),(-.05,L*.75),(-.055,L*.3)],.05,w,(0,.07*i,.02),(-.24*i,0,0),.02)
            for i in range(4): levha([(0,0),(.045,.1),(0,.24),(-.045,.1)],.05,mat('#cfd9ea',0,.7),(q*.03,.07*i,.02),(-.24*i,0,0),.015)
            top(0,.02,0,.1,ALT(),(.7,1.1,1))
def k4():
    a=ALT()
    def ss(f): sekil(f,[(-.2,-.06),(-.24,.2),(-.12,.07),(0,.26),(.12,.07),(.24,.2),(.2,-.06)],a,.04);serit(f,-.2,.2,-.14,-.09,a,8,1);[top(*f(x,z,.09),.032,a) for x,z in((-.24,.22),(0,.28),(.24,.22))]
    kalkan_uzun(.37,1.0,mat('#2452b8',0,.42),a,ss)
T={'1':(d1,b1,k1,lambda:kilic(),CEL,ALT,ZIN),'2':(d2,b2,k2,lambda:kilic(1.35,.12),CEL,CEL,ZIN),'3':(d3,b3,k3,lambda:kilic(1.25,.1,.3,tas='#2ad0c8'),KCEL,ALT,ZIN),'4':(d4,b4,k4,lambda:kilic(1.35,.13,tas='#36b0ff'),CEL,ALT,ZIN)}
S=23;BY=.13
def kur(no,poz,ev=0):
    global B,EV
    EV=ev
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();B=None;D,H,K,W,zrh,sus,ust=T[no]
    s={'d':.25,'y':1,'v':-.55,'1':.75,'2':1.1,'3':-.5,'4':-.85}[poz];vr=poz=='v'
    with grup(r=(0,0,YAW)):
        for q in(-1,1):
            a=q*s;kl=max(0,-a)*.2 if poz in 'y1234' else 0
            bacak((q*.19,0,.62+BY),(q*(.25 if poz not in 'y1234' else .2),(.02+.3*a if poz not in '1234' else .02+.42*a),.13+kl),zrh(),zrh(),s)
        with grup(0,-.07 if vr else 0,BY+(.03 if poz=='y' else .055*abs(s) if poz in '1234' else (-.04 if vr else 0)),r=(.14 if vr else .03,0,-.28 if vr else 0)):
            D(s);O=(.51,0,1.13);C=(-.51,0,1.13)
            if vr: d,e,yo=(.62,-.34,1.12),(.44,-.66,1.14),(.55,-.75,.42)
            else: d,e,yo=(.72,.05,.88+.02*s),(.72,-.32-.06*s,.86),(.34,-.02,1)
            kol(O,d,e,ust(),zrh(),sus());omuzluk(O,1,zrh(),ALT())
            with grup(*e,mx=yon(yo)):
                el(zrh())
                with grup(o=1.15 if ev else 1): W()
            d2_,e2=((-.8,.02,.88),(-.68,-.36+.05*s,.84)) if not vr else ((-.82,.1,.92),(-.78,-.24,.88))
            kol(C,d2_,e2,ust(),zrh(),sus());omuzluk(C,-1,zrh(),ALT())
            with grup(e2[0]-.05,e2[1]-.12,e2[2]+.02,r=(-.08,0,-.62),o=.86): K()
            with grup(0,.03,0,r=(-.13,0,.15 if vr else -.06)): H()
def sahne(px):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=int(ORN) if ORN.isdigit() else 64;s.cycles.max_bounces=4;s.cycles.sample_clamp_indirect=3;s.render.threads_mode='FIXED';s.render.threads=1
    try: s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception as e: s.cycles.use_denoising=False;print('gürültü azaltma yok',e)
    s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.view_settings.look='None'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;g=n.new('ShaderNodeNewGeometry') ;tc=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],a.inputs[0]);r=n.new('ShaderNodeValToRGB');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;l.new(a.outputs[2],mr.inputs[0]);l.new(mr.outputs[0],r.inputs[0])
    e=r.color_ramp.elements;e[0].position=.3;e[0].color=(.2,.16,.17,1);e[1].position=1;e[1].color=(.5,.62,.9,1);q=e.new(.5);q.color=(.45,.42,.46,1);q=e.new(.62);q.color=(.85,.85,.95,1);l.new(r.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=.75
    for loc,en,c,b in [((-3.5,-5,6.5),620,(1,.92,.8),1.6),((4.5,4,4.5),900,(.55,.75,1),1.6),((-5,3.5,3),420,(1,.6,.35),1.4)]:
        d=bpy.data.lights.new('l','AREA');d.energy=en;d.color=c;d.size=b;o=bpy.data.objects.new('l',d);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(V((0,0,1.1))-V(loc)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=3.75;a=.4;m=V((0,0,1.34));o.location=m+V((0,-cos(a),sin(a)))*20;o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler();s.render.resolution_x=s.render.resolution_y=px
# Kıyafet renkleri için maske: 1 gövde (kırmızı), 2 pelerin ve kuşak (yeşil)
BOL={'#14908e':1,'#8995a3':1,'#a51f1a':2,'#c4211a':2}
def maske():
    s=bpy.context.scene
    for m in bpy.data.materials:
        n=m.node_tree.nodes;l=m.node_tree.links;q=BOL.get(m.name[:7],0);e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(q==1,q==2,0,1);e.inputs[1].default_value=1 if q else 0;l.new(e.outputs[0],next(z for z in n if z.type=='OUTPUT_MATERIAL').inputs[0])
    for o in s.objects:
        if o.type=='LIGHT': o.hide_render=True
    s.cycles.samples=12;s.cycles.use_denoising=False
if __name__=='__main__':
    if ORN=='oyun':
        for ev in (0,1):
            for poz in 'd1234v':
                kur(NO,poz,ev);sahne(144);bpy.context.scene.cycles.samples=48;f=os.path.join(os.path.abspath(CIK),'o%s_%d%s'%(NO,ev,poz))
                for e in('','_m'):
                    if e: maske()
                    bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
        kur(NO,'d');sahne(440);f=os.path.join(os.path.abspath(CIK),'o%s_b'%NO)
        for e in('','_m'):
            if e: maske()
            bpy.context.scene.render.filepath=f+e+'.png';bpy.ops.render.render(write_still=True)
        sys.exit()
    if ORN=='blend': kur(NO,'d');sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,'sovalye-%s.blend'%NO)),compress=True);sys.exit()
    for poz,px in(('d',620),('y',300),('v',300)): kur(NO,poz);sahne(px);bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),'t%s_%s.png'%(NO,poz));bpy.ops.render.render(write_still=True)
