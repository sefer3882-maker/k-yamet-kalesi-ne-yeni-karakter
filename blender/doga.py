# Ağaç, kaya ve zemin seçenekleri: python doga.py <klasör> <camA,camB,agaA,agaB,kayA,kayB,zemA,zemB> [örnek sayısı | blend | oyun]
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, kale as KL
from sovalye2 import *
from kale import TAS,TAH
YP=lambda c:mat(c,0,.8,kenar=.3,kir=.3,derin=.35);GOV=lambda c='#6a4628':mat(c,0,.85,kenar=.4,kir=.5)
def ot(x,y,rs,c=('#5f8f3a','#4a7a32'),k=1):
    for j in(-2,-1,0,1,2): kil([(x+.03*j*k,y,0),(x+.06*j*k,y-.02,.11*k),(x+.13*j*k,y-.04,(.2-.03*abs(j))*k)],[.022*k,.018*k,.003],YP(rs.choice(c)))
def kok(rs,r=.17,n=5,c='#6a4628'):   # yere yayılan kökler
    for i in range(n): a=2*pi*i/n+rs.uniform(-.3,.3);kil([(r*.5*sin(a),-r*.5*cos(a),.2),(r*1.5*sin(a),-r*1.5*cos(a),.06),(r*2.5*sin(a+.2),-r*2.5*cos(a+.2),.0)],[r*.5,r*.35,.01],GOV(c))
def cam_kat(z,r,h,c,n,rs,kar=0):   # sarkık dallı bir kat: uçları aşağı kıvrık
    def dil(a,zz): return 1+.13*abs(cos(a*n/2))-.05
    dondur([(r*.55,-.06),(r*.98,-.1),(r,-.02),(r*.72,h*.28),(r*.4,h*.62),(r*.14,h*.9),(0,h)],YP(c),(0,0,z),n=n*6,sub=0,dil=dil,rot=(0,0,rs.uniform(0,1)))
def camA(rs):   # dolgun, kat kat çam
    uzuv((0,0,0),(0,0,.9),.17,.13,GOV());kok(rs)
    for i,(z,r,h) in enumerate(((.62,.95,1.0),(1.1,.8,.95),(1.58,.64,.9),(2.05,.46,.85))): cam_kat(z,r,h,('#245a33','#2a6639','#317341','#3a804a')[i],9,rs)
    for i in range(5): a=rs.uniform(-1.2,1.2);z=rs.uniform(.7,1.7);r=.9-(z-.62)*.38;top(r*sin(a),-r*cos(a),z-.05,.055,mat('#8a5a30',0,.7),(1,1,1.5))
    [ot(x,y,rs) for x,y in((-.42,-.3),(.4,-.35),(.1,-.5))]
def camB(rs):   # eğri, yaşlı, kuzgunlu çam
    g='#5a4030';P=[(0,0,0),(.06,0,.6),(-.05,0,1.3),(.1,.02,2.0),(.0,0,2.75)];kil(P,[.2,.15,.115,.075,.01],GOV(g));kok(rs,.19,6,g)
    def dal(x,z,d,L,c):
        kil([(x,0,z),(x+d*L*.5,-.1,z+.06),(x+d*L,-.14,z-.14)],[.05,.035,.012],GOV(g))
        for i in range(5): u=.3+.17*i;px=x+d*L*u;pz=z+.05-.16*u*u;kil([(px,-.13,pz+.03),(px+d*.07,-.17,pz-.12),(px+d*.05,-.18,pz-.34+.05*i)],[.11-.008*i,.09,.005],YP(c if i%2 else '#2f5f4a'));
        top(x+d*L*.6,-.1,z+.05,.2,YP(c),(L*1.9,.9,.5),(0,d*.18,0))
    for i,(x,z,d,L) in enumerate(((.03,.95,1,.78),(0,1.12,-1,.72),(-.04,1.5,1,.6),(-.02,1.68,-1,.58),(.06,2.02,1,.42),(.06,2.14,-1,.42),(.04,2.4,1,.24))): dal(x,z,d,L,('#3a7058','#44806a')[i%2])
    kil([(0,0,.55),(-.3,-.06,.66),(-.5,-.08,.6)],[.05,.03,.008],GOV(g));k=mat('#1c1a22',0,.5)
    with grup(.58,-.16,1.08,r=(0,0,.7),o=.85): top(0,0,.1,.12,k,(.85,1.45,.95),(.3,0,0));top(0,-.16,.24,.085,k);dondur([(.035,0),(0,.13)],mat('#d9a63a',0,.4),(0,-.22,.24),rot=(pi/2,0,0),n=8);levha([(-.05,0),(.05,0),(.03,.2),(-.03,.2)],.03,k,(0,.14,.06),(-2.0,0,0));[top(q*.045,-.22,.27,.02,mat('#ff4a2a',isik=4)) for q in(-1,1)]
    top(-.16,-.13,.4,.07,YP('#6a8a3a'),(1,.6,.8));[ot(x,y,rs,('#4a6a3a','#5a6a3a')) for x,y in((-.4,-.3),(.42,-.3))]
def yaprak(x,y,z,r,c,rs,n=26,uc=1):   # yaprak topu: küre ve üstünde yaprak tutamları
    top(x,y,z,r,YP(c[0]),(1,.9,.88))
    for i in range(n):
        a=rs.uniform(-1.7,1.7);e=rs.uniform(-.55,1.3);d=V((cos(e)*sin(a),-cos(e)*cos(a),sin(e)*.9));p=V((x,y,z))+d*r*.93;q=rs.uniform(.2,.3)*r+.03
        with grup(*p,mx=d.to_track_quat('-Y','Z').to_matrix()): top(0,0,0,q,YP(c[1 if e<.45 else 2]),(1.15,.5,.85),(0,rs.uniform(-.5,.5),0))
def agaA(rs):   # gür meşe
    kil([(0,0,0),(.03,0,.5),(0,0,1.1)],[.21,.15,.14],GOV());kok(rs,.2,6);[kil([(0,0,.85),(q*.25,-.05,1.15),(q*.5,-.06,1.4)],[.1,.075,.04],GOV()) for q in(-1,1)]
    c=('#3a7030','#4c8c3a','#74b04a');yaprak(0,.15,1.95,.62,c,rs,34);yaprak(-.52,0,1.55,.46,c,rs);yaprak(.54,0,1.6,.45,c,rs);yaprak(.05,-.28,1.5,.44,c,rs)
    for x,y,z in((-.55,-.45,1.5),(.35,-.6,1.45),(.6,-.4,1.75),(-.2,-.45,2.05),(.1,-.68,1.62)): top(x,y,z,.065,mat('#d8402a',0,.35))
    top(.02,-.17,.62,.07,mat('#1a100a',0,.9),(1,.4,1.3));[ot(x,y,rs) for x,y in((-.45,-.3),(.42,-.35),(.0,-.48))]
def agaB(rs):   # kurumuş, lanetli ağaç
    g='#55423a';m=GOV(g);kil([(0,0,0),(.08,0,.5),(-.06,0,1.05),(.02,0,1.45)],[.25,.17,.16,.12],m);kok(rs,.23,7,g)
    D=[((-.02,0,1.2),(-.35,-.05,1.6),(-.55,-.05,2.1),(-.85,-.02,2.45)),((.0,0,1.35),(.3,-.06,1.7),(.45,-.04,2.2),(.32,0,2.7)),((.02,0,1.4),(-.05,.05,1.9),(-.15,.02,2.4),(-.05,0,2.85)),((.05,0,.95),(.42,-.08,1.2),(.72,-.08,1.35),(.92,-.05,1.75)),((-.05,0,.9),(-.38,-.08,1.05),(-.68,-.06,1.15),(-.9,-.02,1.05)),((-.55,-.05,2.1),(-.5,-.04,2.35),(-.35,0,2.5),(-.3,0,2.7)),((.45,-.04,2.2),(.65,-.03,2.4),(.82,0,2.45),(.95,0,2.65))]
    for i,P in enumerate(D): w=(.1,.1,.08,.075,.065,.035,.035)[i];kil(P,[w,w*.7,w*.45,.006],m)
    for a,b in(((.72,-.08,1.35),(.9,-.1,1.25)),((-.35,-.05,1.6),(-.6,-.1,1.65)),((.3,-.06,1.7),(.55,-.1,1.75))): kil([a,b],[.03,.004],m)
    for x,z,c in((-.84,2.44,0),(-.62,2.16,1),(.33,2.66,0),(.5,2.28,1),(-.1,2.8,0),(.92,1.72,0),(.74,1.42,1),(-.86,1.1,1),(.93,2.62,0),(-.3,2.68,1),(-.42,1.74,0)): [top(x+rs.uniform(-.13,.13),-.08+rs.uniform(-.08,.05),z+rs.uniform(-.08,.1),rs.uniform(.06,.1),YP(('#a8502a','#c8782e')[c]),(1.3,.5,.8),(0,rs.uniform(-.8,.8),0)) for _ in range(5)]
    for q in(-1,1): top(.03+q*.075,-.15,.92,.05,mat('#120a08',0,.9),(1.15,.5,1),(0,q*.6,0))
    kil([(-.07,-.15,.66),(-.02,-.17,.74),(.05,-.17,.7),(.12,-.15,.66)],[.012,.032,.032,.012],mat('#120a08',0,.9));L=(-.68,-.1)   # fener
    uzuv((L[0],L[1],1.13),(L[0],L[1],.92),.008,.008,KL.DEM());kutu(L[0],L[1],.8,.13,.13,.18,mat('#ffc24a',isik=3),.02);[kutu(L[0],L[1],z,.17,.17,.03,KL.DEM(),.01) for z in(.7,.9)];dondur([(.1,0),(0,.08)],KL.DEM(),(L[0],L[1],.91),n=4,sub=0)
    [ot(x,y,rs,('#6a6a3a','#56603a')) for x,y in((-.5,-.3),(.5,-.3))]
def tas1(x,y,z,r,c,rs,s=(1,.8,.8),n=14):   # köşeli kaya
    b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=2,radius=r)
    for i in range(n):
        d=V((rs.gauss(0,1),rs.gauss(0,1),rs.gauss(.15,1))).normalized();h=r*rs.uniform(.72,.9);bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=d*h,plane_no=d,clear_outer=True);e=[q for q in b.edges if q.is_boundary];e and bmesh.ops.edgeloop_fill(b,edges=e)
    bmesh.ops.dissolve_limit(b,angle_limit=.12,verts=b.verts,edges=b.edges);v=[q.co.copy() for q in b.verts];b.verts.index_update();f=[[q.index for q in p.verts] for p in b.faces];b.free();return ag(v,f,TAS(c),0,r*.07,0,(0,0,rs.uniform(0,3)),(x,y,z),s,duz=False)
def kayA(rs):   # yosunlu kaya öbeği
    tas1(-.08,.1,.5,.72,'#8b929b',rs,(1.05,.8,.95));tas1(.58,-.2,.25,.38,'#7b828b',rs);tas1(-.62,-.28,.2,.3,'#9aa1a9',rs)
    bpy.context.view_layer.update();d=bpy.context.evaluated_depsgraph_get();Y=[]
    for i in range(70):   # yosun: yukarıdan ışınla yüzeye oturur
        x=rs.gauss(-.08,.3) if i<52 else rs.gauss(.58,.14);y=rs.gauss(-.02,.26) if i<52 else rs.gauss(-.25,.1);h=bpy.context.scene.ray_cast(d,V((x,y,5)),V((0,0,-1)))
        if h[0] and h[2].z>.35 and h[1].z>.3: Y.append((h[1].copy(),h[2].copy()))
    for p,nr in Y:
        with grup(*p,mx=nr.to_track_quat('Z','Y').to_matrix()): top(0,0,0,rs.uniform(.07,.14),YP(rs.choice(['#4f7d34','#5f8f3a','#6a9a40'])),(1.1,1.1,.38))
    for x,y in((.15,-.55),(.32,-.5)): uzuv((x,y,0),(x,y,.14),.03,.028,mat('#efe2c8',0,.6));dondur([(.09,-.02),(.085,.03),(.04,.08),(0,.09)],mat('#c4311f',0,.4),(x,y,.13),n=16);[top(x+.05*cos(k),y-.05,.17+.02*sin(k),.014,mat('#ffffff',0,.5)) for k in(0,2,4)]
    [ot(x,y,rs) for x,y in((-.3,-.55),(.75,-.5),(-.85,-.4))]
def kayB(rs):   # savaştan kalma: sivri kaya, saplı kılıç, kafatası
    tas1(-.25,.12,.6,.62,'#7d8189',rs,(.8,.75,1.35));tas1(.35,.02,.4,.52,'#6c7078',rs,(.85,.8,1.05));tas1(.72,-.3,.16,.24,'#868a92',rs);tas1(-.72,-.3,.14,.22,'#6c7078',rs)
    with grup(.42,-.12,.86,r=(.1,.3,0)): levha([(-.05,-.2),(.05,-.2),(.05,.55),(-.05,.55)],.025,mat('#b8a89c',.6,.5,kir=.5));kutu(0,0,.57,.28,.05,.05,mat('#8a6a3a',.5,.5),.012);uzuv((0,0,.6),(0,0,.8),.028,.028,KDER());top(0,0,.84,.045,mat('#8a6a3a',.5,.5));kumas(lambda u,v:(.03+.3*u,-.03-.03*sin(u*6),.52-.06*u-.22*v*(1-.5*u)),8,3,kum('#9a2418'),.015)
    with grup(-.15,-.62,.13,r=(.1,-.25,.3)): b=mat('#e6dcbf',0,.6,kenar=.3,kir=.25,derin=.3);top(0,0,.03,.15,b,(1,1.05,.95));kutu(0,-.1,-.08,.14,.1,.08,b,.02);[top(q*.055,-.135,.02,.038,mat('#1a100a',0,.9),(1,.6,1)) for q in(-1,1)]
    [ot(x,y,rs,('#5a6a3a','#6a6a3a')) for x,y in((-.5,-.5),(.5,-.5),(.9,-.4))]
L=dict(camA=camA,camB=camB,agaA=agaA,agaB=agaB,kayA=kayA,kayB=kayB)
# ---- zemin: kenardan kenara birleşen kare (kamera 50 derece yukarıdan, y buna göre uzatılır) ----
EG=math.radians(50);KR=6.4   # karenin kenarı (birim): oyunda 320
def toprak(c1,c2,c3,sk=1.0):   # döngülü gürültü: 4 boyutlu çember üstünde
    m=bpy.data.materials.new('z');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.95;g=n.new('ShaderNodeNewGeometry');a=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],a.inputs[0])
    def mt(op,x,y=None):
        q=n.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((x,y)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: l.new(v,q.inputs[i])
        return q.outputs[0]
    u=mt('MULTIPLY',a.outputs[0],2*pi/KR);v=mt('MULTIPLY',a.outputs[1],2*pi*sin(EG)/KR);cv=n.new('ShaderNodeCombineXYZ')
    for i,z in enumerate((mt('COSINE',u),mt('SINE',u),mt('COSINE',v))): l.new(z,cv.inputs[i])
    def gur(s,d):
        t=n.new('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['Scale'].default_value=s;t.inputs['Detail'].default_value=d;l.new(cv.outputs[0],t.inputs['Vector']);l.new(mt('SINE',v),t.inputs['W']);return t.outputs['Fac']
    r=n.new('ShaderNodeValToRGB');l.new(gur(1.3*sk,5),r.inputs[0]);e=r.color_ramp.elements;e[0].position=.36;e[1].position=.66;e.new(.5)
    for i,c in enumerate((c1,c2,c3)): e[i].color=(lin(c[1:3]),lin(c[3:5]),lin(c[5:7]),1)
    x=n.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=.5;l.new(r.outputs[0],x.inputs[1]);r2=n.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.35;r2.color_ramp.elements[0].color=(.45,.45,.5,1);r2.color_ramp.elements[1].position=.62;l.new(gur(9,3),r2.inputs[0]);l.new(r2.outputs[0],x.inputs[2]);l.new(x.outputs[0],b.inputs['Base Color'])
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.08;l.new(gur(6,4),bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);return m
def sar_(x,y,f):   # kenara yakınsa karşı kenara da koy
    H=KR/sin(EG)
    for i in(-1,0,1):
        for j in(-1,0,1):
            X=x+i*KR;Y=y+j*H
            if abs(X)<KR/2+.5 and abs(Y)<H/2+.6: f(X,Y)
CES=None   # (ortak tohum, çeşit tohumu): kenardakiler bütün karelerde aynı, içeridekiler çeşide göre
def zemin(no,rs,gec=0):
    H=KR/sin(EG);A=no=='zemA';gec or ag([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],toprak('#1b3020','#264428','#35562c') if A else toprak('#332a20','#343a24','#454829',1.3))
    P=lambda:(rs.uniform(-KR/2,KR/2),rs.uniform(-H/2,H/2))
    def sar(x,y,f):
        ken=abs(x)>KR/2-.62 or abs(y)>H/2-.75
        if CES is None or ken==(gec==0): sar_(x,y,f)
    for i in range(70 if A else 42):
        x,y=P();k=rs.uniform(.8,1.35);s=rs.random();sar(x,y,lambda X,Y:ot(X,Y,random.Random(s),('#4f7a34','#3f6a2e','#5f8a3c') if A else ('#6a6a3a','#56603a','#7a6f42'),k))
    if A:
        for i in range(9):   # çiçek
            x,y=P();c=rs.choice(['#e8d06a','#d8d4e8','#c86a8a']);sar(x,y,lambda X,Y:[(uzuv((X+a,Y+e,0),(X+a,Y+e,.13),.01,.01,YP('#4a7a32')),[top(X+a+.045*cos(q*1.257),Y+e+.045*sin(q*1.257),.145,.028,mat(c,0,.6),(1,1,.6)) for q in range(5)],top(X+a,Y+e,.16,.024,mat('#f0b12c',0,.5))) for a,e in((0,0),(.17,.1),(-.1,.18))])
    for i in range(12 if A else 16): x,y=P();r=rs.uniform(.04,.1);s=rs.random();sar(x,y,lambda X,Y:top(X,Y,.01,r,TAS(['#8a8f88','#7a7f7a'][s>.5]),(1.25,1,.6),(0,0,s*3)))
    if not A:
        b=mat('#d8ceb0',0,.7,kenar=.3,kir=.3,derin=.3)
        for i in range(3): x,y=P();a=rs.uniform(0,3);sar(x,y,lambda X,Y:(uzuv((X-.13*cos(a),Y-.13*sin(a),.04),(X+.13*cos(a),Y+.13*sin(a),.04),.028,.028,b),[top(X+q*.15*cos(a)+w*.035*sin(a),Y+q*.15*sin(a)-w*.035*cos(a),.045,.042,b) for q in(-1,1) for w in(-1,1)]))
        for i in range(3): x,y=P();a=rs.uniform(-.5,.5);sar(x,y,lambda X,Y:(uzuv((X,Y,0),(X+.2*sin(a),Y+.1,.42),.014,.014,TAH('#8a6a44')),[levha([(0,0),(.05,.03),(.05,.14),(0,.11)],.012,kum('#9a2418'),(X+.14*sin(a),Y+.07,.3),(-.2,a,q)) for q in(0,2.1,4.2)]))
        x,y=P();sar(x,y,lambda X,Y:[levha([(.02,0),(.05,.0),(.34,.1),(.36,.16),(.06,.05)],.02,mat('#8a7f78',.5,.6,kir=.5),(X,Y,.03),(-pi/2+.1,0,.7))])
def yolkur(no,rs,dik=0):   # x (dik: y) boyunca birleşen toprak ya da taş yol
    A=no=='zemA';e_=sin(EG);K=lambda x,y:(y*e_,x/e_) if dik else (x,y)
    w=lambda x,f:.06*sin(x/KR*2*pi*3+f)+.04*sin(x/KR*2*pi*7+2*f);n=90;g=1.05
    v=[(-4.5+9*i/n,y,z) for y,z in((-g,-.02),(-g+.16,.03),(0,.05),(g-.16,.03),(g,-.02)) for i in range(n+1)];v=[(x,y+(w(x,1) if y<0 else w(x,4) if y>0 else 0),z) for x,y,z in v];v=[(*K(x,y),z) for x,y,z in v];f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(4) for i in range(n)]
    ag(v,f,toprak('#3d3024','#513f2b','#645035',2) if A else toprak('#2c241d','#3a2f24','#483b2d',2))
    def sx(x,f): [f(x+i*KR) for i in(-1,0,1) if abs(x+i*KR)<KR/2+.5]
    if A:
        for i in range(34): x=rs.uniform(-3.2,3.2);y=rs.uniform(-.85,.85);r=rs.uniform(.03,.08);s=rs.random();sx(x,lambda X:top(*K(X,y),.05,r,TAS(['#9a8f80','#857a6c'][s>.5]),(1.25,1,.5),(0,0,s*3)))
    else:
        for j in range(5):
            for i in range(13):
                x=-KR/2+KR*(i+.5*(j%2))/13;y=-.78+.39*j+rs.uniform(-.03,.03);s=rs.random();a=rs.uniform(-.12,.12);rs.random()<.88 and sx(x,lambda X:kutu(*K(X,y),.04,*((.33*e_,.43/e_) if dik else (.43,.33)),.09,TAS(['#7d7a74','#8d8a84','#6d6a66'][int(s*3)]),.045,(0,0,a)))
    for i in range(26): x=rs.uniform(-3.2,3.2);q=rs.choice([-1,1]);y=q*1.05+w(x,1 if q<0 else 4);s=rs.random();sx(x,lambda X:ot(*K(X,y),random.Random(s),('#4f7a34','#3f6a2e') if A else ('#6a6a3a','#56603a'),.9))
def kus(px,py=None,en=KR,boy=None):   # yukarıdan kamera
    s=bpy.context.scene;sahne(px);o=s.camera;c=o.data;c.ortho_scale=en;o.location=V((0,-cos(EG),sin(EG)))*20;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler();s.render.resolution_y=py or px
    for q in list(s.objects):
        if q.type=='LIGHT': bpy.data.objects.remove(q)
    for r,e,cl in(((.75,-.35,0),2.6,(1,.93,.8)),((-.9,.5,0),.7,(.6,.75,1))): d=bpy.data.lights.new('g','SUN');d.energy=e;d.color=cl;d.angle=.15;q=bpy.data.objects.new('g',d);s.collection.objects.link(q);q.rotation_euler=r
def bas(): bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None
def ciz(f): bpy.context.scene.render.filepath=os.path.join(os.path.abspath(CIK),f+'.png');bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    for no in NO.split(','):
        bas()
        if no[:3]=='zem' and ORN=='oyun':   # 3 kare ve iki yönde yol
            for k in(sys.argv[4] if len(sys.argv)>4 else 'abcyd'):
                bas()
                if k in 'yd': yolkur(no,random.Random(5),k=='d');kus(*((160,480) if k=='d' else (480,160)))
                else: CES=1;zemin(no,random.Random(11));zemin(no,random.Random(50+ord(k)),1);kus(480)
                bpy.context.scene.cycles.samples=64;ciz(no+'_'+k)
            continue
        if no[:3]=='zem':
            for yol in(0,1):
                bas();yolkur(no,random.Random(5)) if yol else zemin(no,random.Random(11));kus(480,160 if yol else 480);ciz(no+('_y' if yol else '_z'))
            continue
        L[no](random.Random(4))
        if ORN=='oyun': sahne(160 if no[:3]=='kay' else 232);bpy.context.scene.cycles.samples=96;ciz(no);continue
        if ORN=='blend': sahne(900);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.path.join(CIK,no+'.blend')),compress=True);continue
        sahne(520);ciz(no)
