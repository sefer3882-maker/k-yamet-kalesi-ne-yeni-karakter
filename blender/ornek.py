import bpy,math,sys,time
from mathutils import Vector
STIL=sys.argv[1]  # A: oyuncak, cizgili | B: koyu, gercekci
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
M={}
def mat(ad,c,met=0,puru=.6,isik=0):
    k=ad
    if k in M: return M[k]
    m=bpy.data.materials.new(k);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF')
    def h(x): x=int(x,16)/255; return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    col=(h(c[1:3]),h(c[3:5]),h(c[5:7]),1)
    b.inputs['Base Color'].default_value=col;b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=puru
    if isik: b.inputs['Emission Color'].default_value=col;b.inputs['Emission Strength'].default_value=isik
    if STIL=='B' and not isik:
        n=m.node_tree.nodes;l=m.node_tree.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=7;t.inputs['Detail'].default_value=6
        r=n.new('ShaderNodeMixRGB');r.blend_type='MULTIPLY';r.inputs[0].default_value=.55;r.inputs[1].default_value=col;l.new(t.outputs['Fac'],r.inputs[2]);l.new(r.outputs[0],b.inputs['Base Color'])
        u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.35;l.new(t.outputs['Fac'],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
    M[k]=m;return m
def son(o,m,bev=.03,rot=(0,0,0)):
    o.rotation_euler=rot;o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    for p in o.data.polygons:p.use_smooth=True
    return o
def kutu(x,y,z,a,b,c,m,bev=.04,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return son(o,m,bev,rot)
def top(x,y,z,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=18,radius=r,location=(x,y,z));o=bpy.context.object;o.scale=s;return son(o,m,0)
def sil(x,y,z,r,h,m,r2=None,rot=(0,0,0),n=28,bev=.02):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z));return son(bpy.context.object,m,bev,rot)
def sovalye():
    ten=mat('ten','#e0a67c');cel=mat('celik','#aeb9c4',.85,.3);koyu=mat('koyu','#3c444e',.5,.45);alt=mat('altin','#e0ac2e',.8,.3);kir=mat('kirmizi','#b02318',0,.7);goz=mat('goz','#17110d')
    for s in(-1,1):
        kutu(s*.21,0,.28,.26,.3,.56,koyu,.07);kutu(s*.21,-.06,.06,.3,.42,.16,cel,.05)
        top(s*.5,0,1.12,.19,cel);kutu(s*.55,-.04,.86,.18,.22,.44,ten if s<0 else cel,.07)
    kutu(0,0,.88,.82,.5,.66,cel,.12);kutu(0,-.02,.6,.86,.54,.12,mat('kemer','#5a3a20'),.03);kutu(0,-.29,.6,.16,.05,.14,alt,.02);kutu(0,-.27,.95,.2,.04,.34,kir,.02)
    kutu(0,.3,.72,.74,.06,1.0,kir,.03,(-.14,0,0))
    top(0,-.02,1.55,.41,ten);top(0,.02,1.68,.43,cel,(1,1,.86));kutu(0,-.35,1.6,.7,.14,.1,cel,.04);kutu(0,-.41,1.47,.09,.07,.3,cel,.03)
    for s in(-1,1): kutu(s*.15,-.4,1.48,.08,.05,.13,goz,.02)
    for i in range(6): top(0,-.26+i*.13,2.08+.07*math.sin(i*.63),.12,kir,(.7,1,1.25))
    # kalkan
    o=sil(-.72,-.22,.85,.36,.1,alt,rot=(1.45,0,-.35));sil(-.74,-.29,.85,.28,.08,kir,rot=(1.45,0,-.35));top(-.76,-.35,.85,.09,alt)
    # kilic
    kutu(.66,-.22,1.45,.11,.045,1.05,mat('bicak','#e8f0f6',.9,.18),.02,(.12,.18,0));kutu(.56,-.16,.9,.34,.1,.08,alt,.02,(.12,.18,0));sil(.53,-.15,.76,.045,.22,mat('kabza','#5a3a20'),rot=(.12,.18,0))
def zombi():
    ten=mat('zten','#86ad5c');bez=mat('bez','#6e4a30');pan=mat('pan','#3a3026');goz=mat('zgoz','#ffd24a',isik=6);kan=mat('zkan','#8c1016',0,.3);dis=mat('dis','#e8dfc4')
    for s in(-1,1): kutu(s*.19,0 if s<0 else -.08,.27,.24,.27,.54,pan,.06);kutu(s*.19,-.07+(0 if s<0 else -.08),.06,.26,.38,.13,mat('bot','#241a12'),.05)
    kutu(0,0,.85,.72,.42,.64,bez,.1,(-.14,0,.05));kutu(.16,-.25,.78,.26,.05,.28,kan,.05,(0,.3,0));kutu(-.12,-.25,1.0,.3,.05,.1,ten,.03,(0,.4,0))
    for s in(-1,1): kutu(s*.44,-.34,1.0+s*.06,.17,.66,.17,ten,.06,(.12*s,0,0));top(s*.44,-.7,1.02+s*.09,.12,ten)
    top(0,-.06,1.5,.42,ten,(1,.95,1));top(.25,.02,1.78,.14,mat('beyin','#c96a78'),(1.2,1,.6))
    for s in(-1,1): top(s*.16,-.41,1.54,.085 if s<0 else .065,goz)
    kutu(0,-.42,1.29,.3,.08,.1,mat('agiz','#2a0c0c'),.03)
    for i in(-1,0,1): kutu(i*.09,-.46,1.32,.05,.04,.06,dis,.01)
    for i in range(5): kutu(-.24+i*.1,.05,1.9,.07,.3,.05,pan,.02,(.3,.2*i,0))
def kale():
    tas=mat('tas','#a89c90',0,.85);tas2=mat('tas2','#857a72',0,.9);cati=mat('cati','#a8261c',0,.6);tah=mat('tah','#6a4526',0,.8);alt=mat('altin','#e0ac2e',.8,.3);ik=mat('pencere','#ffc45a',isik=5);dem=mat('dem','#2c2a2c',.7,.5)
    kutu(0,0,.9,2.5,1.5,1.8,tas,.05)
    for i in range(6): kutu(-1.1+i*.44,-.72,1.92,.25,.18,.28,tas,.03);kutu(-1.1+i*.44,.72,1.92,.25,.18,.28,tas,.03)
    kutu(0,.25,1.9,1.2,.95,1.7,tas,.05)
    for i in range(4): kutu(-.5+i*.333,-.2,2.86,.19,.16,.24,tas,.03)
    for s in(-1,1):
        sil(s*1.4,-.45,1.35,.47,2.7,tas,.43);sil(s*1.4,-.45,2.66,.54,.2,tas2);sil(s*1.4,-.45,3.3,.62,1.1,cati,.02,n=20);sil(s*1.4,-.45,4.0,.025,.5,dem);kutu(s*1.4+.18,-.45,4.12,.34,.03,.2,alt,.01)
        kutu(s*1.4,-.9,1.75,.15,.08,.36,ik,.03);kutu(s*.3,-.24,2.2,.17,.06,.34,ik,.03)
        for z in(.5,1.1,2.1):
            for k in range(3): kutu(s*1.4+(k-1)*.2,-.88+abs(k-1)*.05,z+k*.09,.2,.07,.09,tas2,.02,(0,0,(k-1)*.45))
    kutu(0,-.77,.55,.8,.1,1.1,tas2,.05);kutu(0,-.82,.5,.6,.08,1.0,tah,.03)
    for i in(-1,0,1): kutu(i*.17,-.87,.5,.03,.03,.96,dem,.005)
    for z in(.25,.7): kutu(0,-.88,z,.56,.03,.05,dem,.005)
    for i,(x,z) in enumerate([(-.8,.4),(.75,.9),(-.65,1.3),(.9,.35),(-.95,.95),(.62,1.45)]): kutu(x,-.76,z,.3,.04,.13,tas2,.02)
def sahne(px,oran,merkez,gen):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=False;s.cycles.device='CPU'
    s.render.film_transparent=True;s.render.resolution_x=px;s.render.resolution_y=int(px*oran);s.view_settings.view_transform='Standard' if STIL=='A' else 'AgX'
    if STIL=='B': s.view_settings.exposure=.5
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.8,1) if STIL=='A' else (.25,.3,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75 if STIL=='A' else .55
    for loc,e,c,b in [((-4,-5,7),750 if STIL=='A' else 850,(1,.93,.82),2),((4.5,3,4),450,(1,.55,.3) if STIL=='B' else (.7,.8,1),1.5)]:
        bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=e;l.data.color=c;l.data.size=b;l.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    bpy.ops.object.camera_add();c=bpy.context.object;s.camera=c;c.data.type='ORTHO';c.data.ortho_scale=gen;a=math.radians(28);c.location=Vector(merkez)+Vector((0,-math.cos(a),math.sin(a)))*20;c.rotation_euler=(Vector(merkez)-c.location).to_track_quat('-Z','Y').to_euler()
for ad,f,px,o,mr,gen in [('sov',sovalye,360,1.15,(0,0,1.08),2.75),('zom',zombi,360,1.15,(0,0,.98),2.65),('kale',kale,520,1.15,(0,0,2.0),4.9)]:
    M.clear();temiz();f();sahne(px,o,mr,gen);t=time.time();bpy.context.scene.render.filepath=''+__import__('os').path.join(__import__('os').getcwd(),'%s_%s.png'%(STIL,ad));bpy.ops.render.render(write_still=True);print('SURE',ad,round(time.time()-t,1))
