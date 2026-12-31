import bpy, math, random, numpy as np, os, sys
from mathutils import Vector, noise as N
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences
    try: p.compute_device_type='METAL'; p.get_devices()
    except TypeError: return
    if 0: pass
    for d in p.devices: d.use=(d.type=='METAL')
def yeni(w=1280,h=720,s=96):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles'); gpu()
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='GPU'; c.samples=s; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True
    try: c.denoiser='OPENIMAGEDENOISE'
    except Exception as e: print(e)
    c.max_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=94
    return sc
def ciz(ad):
    sc=bpy.context.scene; sc.render.filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)),f'{ad}.jpg'); bpy.ops.render.render(write_still=True)
def gok(el=4,rot=180,guc=.25,gunes=True,yog=1.0,siddet=1.0):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; sk=t.nodes.new('ShaderNodeTexSky')
    sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_elevation=math.radians(el); sk.sun_rotation=math.radians(rot); sk.sun_disc=gunes
    for k,v in (('sun_size',math.radians(1.6)),('sun_intensity',siddet),('aerosol_density',yog)):
        if hasattr(sk,k): setattr(sk,k,v)
    bg=t.nodes['Background']; bg.inputs[1].default_value=guc; t.links.new(sk.outputs[0],bg.inputs[0]); return w
def duz(renk,guc=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*renk,1); b.inputs[1].default_value=guc
def kam(yer,hedef,mm=35,f=None,odak=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=yer
    o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); c.lens=mm; c.clip_end=5000; c.clip_start=.001
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=odak or (Vector(hedef)-Vector(yer)).length; c.dof.aperture_blades=9
    bpy.context.scene.camera=o; return o
def isik(tip,yer,hedef,guc,renk=(1,1,1),boy=1,aci=60):
    l=bpy.data.lights.new('l',tip); l.energy=guc; l.color=renk
    if tip=='AREA': l.size=boy
    if tip=='SPOT': l.spot_size=math.radians(aci); l.spot_blend=.6; l.shadow_soft_size=boy
    if tip=='SUN': l.angle=math.radians(boy)
    o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=yer; o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); return o
def mal(ad,renk,puruz=.5,metal=0,r2=None,olcek=8,bump=0,bolcek=40,coat=0,emis=None,eguc=0,sss=0,trans=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=puruz; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.02
    if emis: b.inputs['Emission Color'].default_value=(*emis,1); b.inputs['Emission Strength'].default_value=eguc
    co=t.nodes.new('ShaderNodeNewGeometry')
    if r2:
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=olcek; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.65; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=(*renk,1); r.color_ramp.elements[1].color=(*r2,1)
        t.links.new(co.outputs['Position'],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bolcek; n.inputs['Detail'].default_value=10; n.inputs['Roughness'].default_value=.7; u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=1/bolcek
        t.links.new(co.outputs['Position'],n.inputs['Vector']); t.links.new(n.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def nesne(ad,v,f,m,duzgun=True):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); me.materials.append(m)
    if duzgun: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); return o
def fbm(X,Y,tohum=0,okt=7,fr=1.0,rug=.5):
    """hizli deger-gurultusu (numpy)"""
    r=np.random.RandomState(tohum); T=r.rand(256,256); o=np.zeros_like(X,dtype=float); a=1; top=0
    for k in range(okt):
        x=X*fr+17.3*k; y=Y*fr+9.1*k; xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); u=x-xi; w=y-yi; u=u*u*(3-2*u); w=w*w*(3-2*w)
        g=lambda i,j:T[i%256,j%256]
        o+=a*((g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-w)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*w); top+=a; a*=rug; fr*=2.03
    return o/top
def izgara(ad,xs,ys,h,m,eksen='z'):
    X,Y=np.meshgrid(xs,ys); Z=h(X,Y); nx,ny=len(xs),len(ys); V=np.stack([X,Y,Z] if eksen=='z' else [X,Z,Y],-1).reshape(-1,3)
    i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel(); F=np.stack([i,i+1,i+nx+1,i+nx],-1)
    me=bpy.data.meshes.new(ad); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4)); me.polygons.foreach_set('loop_total',np.full(len(F),4)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(m)
    o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); return o
def kesekler(m,n,yerler,boy,tohum=1,cesit=10):
    """parcali toprak topaklari; yerler() -> (x,y,z)"""
    r=random.Random(tohum); K=[]
    for k in range(cesit):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=bpy.context.object; me=o.data; s=Vector((r.uniform(.7,1.2),r.uniform(.7,1.2),r.uniform(.5,.95)))
        for v in me.vertices:
            p=v.co.copy(); q=p*1.1+Vector((k*7.1,k*3,0)); v.co=Vector((p.x*s.x,p.y*s.y,p.z*s.z))*(1+.42*N.noise(q)+.22*N.noise(q*2.7)+.1*N.noise(q*6.5))
        me.materials.append(m); K.append(me); bpy.data.objects.remove(o)
    for i in range(n):
        x,y,z=yerler(r); o=bpy.data.objects.new('k',K[r.randrange(cesit)]); b=boy(r); o.scale=(b,b,b); o.location=(x,y,z); o.rotation_euler=(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6)); bpy.context.collection.objects.link(o)
def boru(ad,noktalar,yar,m,uc=0):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=yar; c.bevel_resolution=4; s=c.splines.new('NURBS'); s.points.add(len(noktalar)-1); s.use_endpoint_u=True; s.order_u=4
    for i,p in enumerate(noktalar): s.points[i].co=(*p,1); s.points[i].radius=1-(1-uc)*i/(len(noktalar)-1) if uc is not None else 1
    c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); return o
def kutu(yer,boy,m,pah=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=yer,rotation=rot); o=bpy.context.object; o.scale=boy; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=4
    o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); 
    return o
def silindir(yer,r,h,m,rot=(0,0,0),pah=.01,v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=yer,rotation=rot,vertices=v); o=bpy.context.object; o.data.materials.append(m)
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=3; b.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def tohum(m,yer,boy,rot):
    if 'tohum' not in bpy.data.meshes:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=24,radius=1); o=bpy.context.object; o.data.name='tohum'
        for v in o.data.vertices:
            x,y,z=v.co; g=math.exp(-(x/.16)**2)*(.22 if z>0 else 0); v.co=(x*.5*(1-.12*y),y*1.0,(z*.46)*(1-g))
        o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(m); bpy.data.objects.remove(o)
    o=bpy.data.objects.new('t',bpy.data.meshes['tohum']); o.location=yer; o.scale=(boy,)*3; o.rotation_euler=rot; bpy.context.collection.objects.link(o); return o
TOPRAK=((.045,.022,.011),(.16,.088,.048))
def toprak(bump=.9,bolcek=60,olcek=6): return mal('toprak',TOPRAK[0],.95,0,TOPRAK[1],olcek,bump,bolcek)
def yaprak(kok,yon,boy,en,m,egri=.5,n=14):
    """tek cenekli yaprak seridi"""
    V=[];F=[]; d=Vector(yon).normalized(); yan=d.cross(Vector((0,0,1))).normalized()
    for i in range(n+1):
        t=i/n; p=Vector(kok)+Vector((0,0,1))*boy*(t-.0)*(1-egri*t*.75)+d*boy*egri*t*t*1.1; w=en*math.sin(math.pi*min(1,.12+t*.88))**.7*(1-t**6)
        c=Vector((0,0,-w*.35)); V+=[p-yan*w-c*.6,p+c*.4,p+yan*w-c*.6]
        if i: a=(i-1)*3; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    o=nesne('y',V,F,m); s=o.modifiers.new('s','SUBSURF'); s.levels=2; s.render_levels=2; return o
def yesil():
    m=mal('yesil',(.12,.34,.035),.38,0,(.22,.5,.06),30); t=m.node_tree; b=t.nodes['Principled BSDF']; tr=t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(.45,.85,.1,1); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.45; o=t.nodes['Material Output']; t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); return m
