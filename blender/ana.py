# Ana ekran sahnesi: python ana.py <klasör> <A|B|C> [örnek] [genişlik px] [suru]   A kızıl ay, B gece kuşatması, C altın şafak. 'suru': öndeki canlı sürünün kareleri
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sovalye2 as Q, zombi as ZM, doga as D, kale as K, yer as Y, dusman0 as DU
from sovalye2 import *
ST=NO
PAL=dict(A=dict(yer='#6a4238',ot=('#7a4a30','#5c3a2c'),yol='#a0705a',gok=((.30,.07,.10),(.55,.16,.12)),guc=.75,arka=(1,.42,.16),ag=26,on=(1,.72,.55),og=2.0,sis=(.85,.28,.14),sg=.55),
 B=dict(yer='#3f4a5c',ot=('#3c5a58','#31484e'),yol='#7f8aa0',gok=((.05,.09,.2),(.13,.22,.42)),guc=.95,arka=(.5,.72,1),ag=17,on=(.72,.82,1),og=1.5,sis=(.25,.42,.72),sg=.5),
 C=dict(yer='#6f7a3c',ot=('#7f9a3c','#5f8433'),yol='#c9a878',gok=((.55,.5,.5),(.72,.76,.9)),guc=1.0,arka=(1,.78,.42),ag=12,on=(1,.9,.74),og=3.2,sis=(1,.8,.55),sg=.5))[ST]
def yuk(x,y):
    h=1.0*math.exp(-((x/13)**2+((y-21)/6)**2))+.35*sin(x*.45+1)*sin(y*.3)*min(1,abs(x)/4)+max(0,abs(x)-7)*.16*(1 if y>-4 else .5)
    return h*min(1,max(0,(y+9)/6))
def zemin_():
    nx,ny=90,70;v=[];f=[]
    for j in range(ny+1):
        for i in range(nx+1): x=-24+48*i/nx;y=-11+39*(j/ny)**1.5;v.append((x,y,yuk(x,y)))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];Q.ag(v,f,mat(PAL['yer'],0,.95,kenar=.2,kir=.5,derin=.5),0)
def yollar(rs):
    for i in range(150):
        y=-9+27*(rs.random()**1.25);g=1.5-.035*y;x=rs.uniform(-g,g)+.5*sin(y*.35);r=rs.uniform(.16,.34);top(x,y,yuk(x,y)-.02,r,mat(rs.choice([PAL['yol'],PAL['yol']]),0,.9,kenar=.5,kir=.5),(1.2,.9,.28),(0,0,rs.uniform(0,3)))
def topla(f):   # modeli bir kez kur, kopyala
    eski=set(bpy.data.objects);f();c=bpy.data.collections.new('k')
    for o in set(bpy.data.objects)-eski: bpy.context.scene.collection.objects.unlink(o);c.objects.link(o)
    return c
def koy(c,x,y,r=0,o=1,z=0):
    e=bpy.data.objects.new('i',None);bpy.context.scene.collection.objects.link(e);e.instance_type='COLLECTION';e.instance_collection=c;e.location=(x,y,yuk(x,y)+z);e.rotation_euler=(0,0,r);e.scale=(o,)*3
def sis(y,h,g,z0=-.2):
    m=bpy.data.materials.new('sis');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();t=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*PAL['sis'],1);e.inputs[1].default_value=.8;x=n.new('ShaderNodeMixShader');c=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');q=n.new('ShaderNodeMapRange');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.35;k=n.new('ShaderNodeMath');k.operation='MULTIPLY';o=n.new('ShaderNodeOutputMaterial')
    l.new(c.outputs['Object'],s.inputs[0]);l.new(s.outputs[2],q.inputs[0]);q.inputs[1].default_value=z0;q.inputs[2].default_value=h;q.inputs[3].default_value=g*1.7;q.inputs[4].default_value=0;q.interpolation_type='SMOOTHSTEP';l.new(c.outputs['Object'],no.inputs['Vector']);l.new(q.outputs[0],k.inputs[0]);l.new(no.outputs[0],k.inputs[1]);l.new(k.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0])
    d=bpy.data.meshes.new('s');d.from_pydata([(-30,y,-1),(30,y,-1),(30,y,h),(-30,y,h)],[],[(0,1,2,3)]);d.materials.append(m);ob=bpy.data.objects.new('s',d);bpy.context.scene.collection.objects.link(ob);ob.visible_shadow=False;ob.visible_diffuse=False
def isiklar(s):
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],a.inputs[0]);r=n.new('ShaderNodeValToRGB');l.new(a.outputs[2],r.inputs[0]);e=r.color_ramp.elements;e[0].color=(*PAL['gok'][0],1);e[1].color=(*PAL['gok'][1],1);l.new(r.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=PAL['guc']
    for yon_,g,c,ac in (((.25,-1,-.32) if ST!='C' else (-.75,-.7,-.55),PAL['ag']*.28,PAL['arka'],.05),((.5,1,-.75),PAL['og'],PAL['on'],.25)):
        d=bpy.data.lights.new('g','SUN');d.energy=g;d.color=c;d.angle=ac;o=bpy.data.objects.new('g',d);s.collection.objects.link(o);o.rotation_euler=V(yon_).to_track_quat('-Z','Y').to_euler()
def nokta(x,y,z,c,g,r=.25):
    d=bpy.data.lights.new('n','POINT');d.energy=g;d.color=c;d.shadow_soft_size=r;o=bpy.data.objects.new('n',d);bpy.context.scene.collection.objects.link(o);o.location=(x,y,z)
def ayar(s,px,py,sm):
    s.render.engine='CYCLES';s.cycles.samples=sm;s.cycles.max_bounces=4;s.cycles.transparent_max_bounces=12;s.cycles.sample_clamp_indirect=3;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('TH','4'));s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.view_settings.look='None';s.render.resolution_x=px;s.render.resolution_y=py
SUR=[('1',.35),('2',.75),('3',-.5),('4',.35)]
def zom(i): n,s=SUR[i%4];return lambda:ZM.Z[n](s,'d')
if __name__=='__main__':
    sm=int(ORN) if ORN.isdigit() else 64;px=int(sys.argv[4]) if len(sys.argv)>4 else 1000
    if len(sys.argv)>5:   # öndeki sürü: sahne ışığında tek tek, kahramana dönük
        for i in range(4):
            bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s=bpy.context.scene
            with grup(r=(0,0,.55)): zom(i)()
            isiklar(s);ayar(s,px,px,sm);c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;c.type='ORTHO';c.ortho_scale=3.1;a=.12;m=V((0,0,1.12));o.location=m+V((0,-cos(a),sin(a)))*20;o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=os.path.join(os.path.abspath(CIK),'suru%s_%d.png'%(ST,i));bpy.ops.render.render(write_still=True)
        sys.exit()
    bpy.ops.wm.read_factory_settings(use_empty=True);M.clear();Q.B=None;s=bpy.context.scene;rs=random.Random(4)
    zemin_();yollar(rs)
    K.cim=K.taslar=K.yol=lambda *a,**k:None
    kal=topla(lambda:K.k2(random.Random(7)));koy(kal,0,20.5,0,2.55,-.15)
    def duvar(): c='#d2b385';ck=['#bd9c6c','#e2c79c','#b08f60'];r=random.Random(3);K.sur(-2.3,2.3,0,1.0,c,ck,r,tas=22,dis=13)
    def burc(): c='#d2b385';ck=['#bd9c6c','#e2c79c','#b08f60'];r=random.Random(5);K.kule(0,0,.5,1.65,c,ck,r,sek=8,mazgal=0,tas=14,dr=1.2);K.kiremit(0,0,1.78,.66,.85,'#128c88','#1fb0a8',sek=8,kat=4);top(0,0,2.66,.05,ALT());K.bayrak(0,0,2.64,'#c4211a' if ST!='B' else '#7a1f6a',ters=1);K.pencere(0,-.5,.95,.13,.3,sv=.5)
    dv=topla(duvar);bu=topla(burc)
    for q in(-1,1): koy(dv,q*8.3,21.2,q*-.1,2.2,-.35);koy(bu,q*13.2,21.4,0,2.3,-.45);koy(dv,q*18,22.6,q*-.25,2.2,-.55)
    zz=[topla(zom(i)) for i in range(4)];P=[]
    for i in range(2400):
        y=rs.uniform(3.6,16.5);x=rs.uniform(-14,14);ic=1.5+.03*y
        if abs(x-.5*sin(y*.35))<ic or any((x-a)**2+(y-b)**2<(.9+.012*b)**2 for a,b in P): continue
        P.append((x,y))
        if len(P)>=(150 if ST!='C' else 110): break
    for i,(x,y) in enumerate(P): koy(zz[rs.randrange(4)],x,y,math.atan2(x,y+12)*-.0+(-.35 if x>0 else .35)*1+rs.uniform(-.3,.3),rs.uniform(.86,1.08))
    if ST=='C': ag1=topla(lambda:D.camA(random.Random(2)));ag2=topla(lambda:D.agaA(random.Random(3)))
    elif ST=='B': ag1=topla(lambda:D.camB(random.Random(2)));ag2=topla(lambda:D.agaB(random.Random(3)))
    else: ag1=ag2=topla(lambda:D.agaB(random.Random(3)))
    for i,(x,y,o) in enumerate([(-5.3,2.2,1.5),(5.6,2.9,1.55),(-9.4,7,1.9),(9.8,6,1.9),(-8.2,14.5,1.8),(8.6,15.5,1.75),(-13.5,10,2.1),(14,11,2.1),(-16,17,2.4),(16.5,17,2.4),(-4.9,17.6,1.1),(5.1,17.9,1.1)]): koy((ag1,ag2)[i%2],x,y,i*1.7,o)
    ky=topla(lambda:D.kayB(random.Random(2)) if ST!='C' else D.kayA(random.Random(2)))
    for x,y,o in[(-4.4,1.2,.62),(4.3,1.6,.6),(-7.4,3,.8),(7.6,2.5,.85),(-11,3,1),(11,2.5,1)]: koy(ky,x,y,x,o)
    fl=topla(lambda:Y.flama(0,0,0,2.5,'#a8202c' if ST!='B' else '#5a1f7a'))
    for x,y in[(-3.1,7.5),(3.3,8.5),(-5.9,11.5),(6.1,12.5),(-9,8.5),(9.4,9),(-3.4,14.5),(3.5,15)]: koy(fl,x,y,0,1.25)
    for i in range(170):
        x=rs.uniform(-14,14);y=rs.uniform(-7.5,9)
        if abs(x)>1.5: D.ot(x,y,rs,PAL['ot'],rs.uniform(1.2,2.2))
    if ST!='C':
        at=topla(lambda:Y.ates(0,0,random.Random(1)))
        for x,y in([(-2.5,4.6),(2.7,5.4),(-6.3,9.5),(6.6,10.5),(-2.5,13),(2.6,13.5)] if ST=='B' else [(-2.5,5.0),(2.7,6.0)]): koy(at,x,y,0,1.6);nokta(x,y-.2,yuk(x,y)+.9,(1,.45,.12),140 if ST=='B' else 90)
    nokta(0,16.6,2.6,(1,.6,.25),420 if ST!='C' else 60,.6);[nokta(q*4.5,17.2,3.2,(1,.6,.25),260 if ST!='C' else 20,.5) for q in(-1,1)]
    sis(23.5,7,PAL['sg']*.9);sis(17.6,3.2,PAL['sg']*.75);sis(11,2.4,PAL['sg']*.5);sis(6.2,1.3,PAL['sg']*.3);isiklar(s)
    # bakış tanjantı: yatay ±.6, düşey -.34 … +.36; kahramanın ayağı -.139 (oyunda SAB ile aynı)
    py=round(px*.7/1.2);ayar(s,px,py,sm);c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o;o.location=(0,-13,2.3);o.rotation_euler=(pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=30;c.shift_y=.01/1.2;c.clip_end=200
    s.render.filepath=os.path.join(os.path.abspath(CIK),'ana%s.png'%ST);bpy.ops.render.render(write_still=True)
