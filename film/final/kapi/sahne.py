import sys,os; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
KR=sys.argv[1]; W,HH,SM=(int(x) for x in sys.argv[2:5]); sc=yeni(W,HH,SM); D='/home/claude/film/sb/'
ACIK=KR=='k8'; YENI=KR=='k22'
def ahsap(ad,boya,kirik,yazi=None,oran=.42):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); N_=t.nodes.new
    mp=N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(34,34,2.2); t.links.new(g.outputs['Position'],mp.inputs[0])
    n=N_('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=10; n.inputs['Distortion'].default_value=.6; t.links.new(mp.outputs[0],n.inputs[0])
    r=N_('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[1].position=.74; e[0].color=(.05,.024,.011,1); e[1].color=(.24,.13,.062,1); t.links.new(n.outputs[0],r.inputs[0])
    mp2=N_('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(9,9,2.6); t.links.new(g.outputs['Position'],mp2.inputs[0]); n2=N_('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.1; n2.inputs['Detail'].default_value=12; n2.inputs['Roughness'].default_value=.72; t.links.new(mp2.outputs[0],n2.inputs[0])
    k=N_('ShaderNodeValToRGB'); k.color_ramp.elements[0].position=oran; k.color_ramp.elements[1].position=oran+.022; t.links.new(n2.outputs[0],k.inputs[0])
    n3=N_('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=6; n3.inputs['Detail'].default_value=8; t.links.new(g.outputs['Position'],n3.inputs[0]); r3=N_('ShaderNodeValToRGB'); r3.color_ramp.elements[0].color=(*kirik,1); r3.color_ramp.elements[1].color=(*boya,1); r3.color_ramp.elements[0].position=.3; r3.color_ramp.elements[1].position=.65; t.links.new(n3.outputs[0],r3.inputs[0])
    mx=N_('ShaderNodeMixRGB'); t.links.new(k.outputs[0],mx.inputs[0]); t.links.new(r.outputs[0],mx.inputs[1]); t.links.new(r3.outputs[0],mx.inputs[2]); son=mx.outputs[0]
    if yazi:
        im=bpy.data.images.load(yazi); im.colorspace_settings.name='Non-Color'; ti=N_('ShaderNodeTexImage'); ti.image=im; ti.extension='CLIP'; mp3=N_('ShaderNodeMapping'); sx=N_('ShaderNodeSeparateXYZ'); cx=N_('ShaderNodeCombineXYZ'); t.links.new(g.outputs['Position'],sx.inputs[0])
        a=N_('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=1/.14; a.inputs[2].default_value=.5; t.links.new(sx.outputs[0],a.inputs[0]); c=N_('ShaderNodeMath'); c.operation='DIVIDE'; c.inputs[1].default_value=2.15; t.links.new(sx.outputs[2],c.inputs[0]); t.links.new(a.outputs[0],cx.inputs[0]); t.links.new(c.outputs[0],cx.inputs[1]); t.links.new(cx.outputs[0],ti.inputs[0])
        m2=N_('ShaderNodeMixRGB'); m2.inputs[2].default_value=(.018,.018,.022,1); ml=N_('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.95; t.links.new(ti.outputs[0],ml.inputs[0]); t.links.new(ml.outputs[0],m2.inputs[0]); t.links.new(son,m2.inputs[1]); son=m2.outputs[0]
    t.links.new(son,b.inputs['Base Color']); rr=N_('ShaderNodeMapRange'); rr.inputs[3].default_value=.75; rr.inputs[4].default_value=.42; t.links.new(k.outputs[0],rr.inputs[0]); t.links.new(rr.outputs[0],b.inputs['Roughness'])
    u=N_('ShaderNodeBump'); u.inputs['Strength'].default_value=.7; u.inputs['Distance'].default_value=.0012; t.links.new(k.outputs[0],u.inputs['Height']); u2=N_('ShaderNodeBump'); u2.inputs['Strength'].default_value=.3; u2.inputs['Distance'].default_value=.0015; t.links.new(n.outputs[0],u2.inputs['Height']); t.links.new(u.outputs[0],u2.inputs['Normal']); t.links.new(u2.outputs[0],b.inputs['Normal']); return m
krem=ahsap('krem',(.62,.53,.37),(.47,.38,.24),D+('cizgi2.png' if YENI else 'cizgi.png'),.385); krem2=ahsap('krem2',(.62,.53,.37),(.47,.38,.24),None,.40); mavi=ahsap('kapi',(.05,.21,.2),(.03,.13,.14),None,.41)
sv=mal('siva',(.72,.66,.56),.92,0,(.52,.46,.37),3.2,.35,26); sv2=mal('siva2',(.1,.22,.24),.9,0,(.07,.15,.18),4,.35,26); ds=mal('doseme',(.2,.13,.085),.55,0,(.1,.06,.04),7,.25,60); mt=mal('demir',(.1,.09,.08),.5,.9,(.2,.13,.08),40,.3,200); pr=mal('pirinc',(.62,.4,.13),.32,1,bump=.08,bolcek=300)
# duvar (kapi boslugu x .07..1.03, z..2.1)
izgara('duvar',np.linspace(-2.6,-.07,260),np.linspace(0,4.4,400),lambda X,Y:.012+.012*fbm(X,Y,3,6,3)+.02*(fbm(X,Y,8,3,1)-.5),sv,'y'); kutu((-1.335,.1,2.2),(2.53,.14,4.4),sv,0); kutu((2.3,.09,2.2),(2.4,.14,4.4),sv,0); kutu((.515,.0905,3.3),(1.168,.14,2.2),sv,0)
kutu((-1.335,.028,.42),(2.53,.03,.84),sv2,0)
kutu((0,0,1.075),(.14,.1,2.15),krem,.006); kutu((1.1,0,1.075),(.14,.1,2.15),krem2,.006); kutu((.55,0,2.19),(1.24,.1,.1),krem2,.006)
for i in range(-10,22):
    for j in range(-12,3): kutu((i*.302-.02,j*.302-.12,-.02),(.298,.298,.04),ds,.004)
# kapi kanadi
KP=bpy.data.objects.new('K',None); bpy.context.collection.objects.link(KP); KP.location=(1.03,.03,0)
def kp(o): o.location.x-=1.03; o.location.y-=.03; o.parent=KP; return o
gen=.96/6
for i in range(6): kp(kutu((.07+gen*(i+.5),.03,1.05),(gen-.006,.035,2.08),mavi,.005))
for z in (.35,1.1,1.8): kp(kutu((.55,.0,z),(.9,.022,.11),mavi,.005))
kp(kutu((.155,-.018,1.02),(.075,.012,.2),mt,.004)); bpy.ops.mesh.primitive_torus_add(major_radius=.034,minor_radius=.007,location=(.155,-.05,1.075),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(mt); bpy.ops.object.shade_smooth(); kp(o)
kp(silindir((.155,-.0245,.985),.0065,.003,mal('delik',(.002,.002,.002),1),(math.pi/2,0,0),0,24)); kp(kutu((.155,-.0245,.972),(.006,.003,.022),bpy.data.materials['delik'],0))
def anahtar(yer,rot,boy=1):
    A=bpy.data.objects.new('an',None); bpy.context.collection.objects.link(A); L=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=.013,minor_radius=.0028,location=(0,0,.062)); o=bpy.context.object; o.rotation_euler=(math.pi/2,0,0); o.scale=(1,1.25,1); L.append(o); o.data.materials.append(pr); bpy.ops.object.shade_smooth()
    L+=[silindir((0,0,.012),.0032,.075,pr,(0,0,0),.0006,32),silindir((0,0,.043),.005,.004,pr,(0,0,0),.001,32),kutu((.009,0,-.018),(.014,.0025,.016),pr,.0004),kutu((.014,0,-.0135),(.004,.0027,.004),pr,0),silindir((0,0,.037),.0045,.003,pr,(0,0,0),.001,32)]
    for o in L: o.parent=A
    A.location=yer; A.rotation_euler=rot; A.scale=(boy,)*3; return A
# kasket (civide asili)
tw=mal('tuvit',(.085,.07,.055),.95,0,(.21,.18,.14),420,.9,700)
def kasket(yer,rot,s=1):
    C=bpy.data.objects.new('kk',None); bpy.context.collection.objects.link(C)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=1); o=bpy.context.object
    for v in o.data.vertices:
        x,y,z=v.co; a=math.atan2(y,x); rr=math.hypot(x,y); X=x*.142; Y=y*.125; Z=z*(.05 if z>0 else .032); Z+=.018*(y*.5+.2)*(z>-.2)+.0035*math.sin(a*8)*rr*(z>0)+.004*N.noise(Vector((x*3,y*3,z*3))); v.co=(X,Y,Z)
    o.data.materials.append(tw); bpy.ops.object.shade_smooth(); o.parent=C
    xs=np.linspace(-1,1,60); ys=np.linspace(0,1,24); V=[];F=[]
    for q in (0,):
        for b_ in ys:
            for a_ in xs: g=.092*(1-.22*b_*abs(a_)); yy=-.098-.066*b_*math.sqrt(max(0,1-a_**2*.985))+.055*a_**2; V.append((a_*g,yy,-.006-.034*b_*math.sqrt(max(0,1-a_**2*.985))-.016*a_**2-.010*b_*b_*(1-a_*a_)))
    n=60
    for q in (0,):
        for j in range(23):
            for i in range(59): k=q*n*24+j*n+i; F.append((k,k+1,k+n+1,k+n))
    b=nesne('siper',V,F,tw); b.parent=C; q_=b.modifiers.new('so','SOLIDIFY'); q_.thickness=.0042; q_.offset=0; q2=b.modifiers.new('bv','BEVEL'); q2.width=.0016; q2.segments=3; o2=silindir((0,.0,.062),.011,.006,tw,(0,0,0),.002,32); o2.parent=C
    C.location=yer; C.rotation_euler=rot; C.scale=(s,)*3; return C
silindir((-.185,-.02,1.828),.004,.07,mt,(math.pi/2,0,0),.001,24)
kasket((-.212,-.075,1.768),(math.radians(-5),0,math.radians(-90)),1.0); silindir((-.092,-.018,1.685),.003,.05,mt,(math.pi/2,0,0),.001,24)

EK,SEC=sys.argv[5],sys.argv[6:]; SEC=list(range(int(SEC[0].split('-')[0]),int(SEC[0].split('-')[1])+1)) if '-' in SEC[0] else [int(x) for x in SEC]; KL='/home/claude/film/final/kapi/'+EK+'/'; os.makedirs(KL,exist_ok=True)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
# kilitteki anahtar (donmus) kapiyla birlikte acilir
from mathutils import Matrix
A=anahtar((0,0,0),(0,0,0),1.15); bpy.context.view_layer.update(); A.parent=KP; A.matrix_local=Matrix.Translation(Vector((.155-1.03,-.030-.03,.985)))@Matrix.Rotation(-math.pi/2,4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Scale(1.15,4)
# ust bosluk, derz
kutu((.5,-1.6,-.034),(7,4.35,.02),mal('derz',(.10,.075,.05),.95),0)
kutu((.55,.055,2.125),(1.0,.03,.09),mal('koyu',(.02,.018,.015),1),0)
gb=mal('gb',(.02,.02,.02),1); d=Vector((.62,.95,-.52)).normalized(); G=Vector((0,0,1.35))-d*3.2; q=d.to_track_quat('-Z','Y')
def cita(u,v,w,h): p=G+q@Vector((u,v,0)); o=kutu(p,(w,h,.02),gb,0); o.rotation_euler=q.to_euler(); o.visible_camera=False
for u in (-1.9,-.78,.42,1.9): cita(u,0,.07 if abs(u)<1 else 1.3,4.4)
for v in (-2.0,-.62,1.0,2.3): cita(0,v,4.4,.06 if abs(v)<1.1 else 1.1)
su=isik('SUN',G,Vector((0,0,1.35)),5.6,(1,.74,.47),.7); duz((.2,.24,.3),.42); IA=isik('AREA',(1.6,-2.6,2.3),(.1,0,1.2),26,(1,.86,.7),1.4)
# disaridaki gunes: kapi acildikca iceri dolar
s2=isik('SUN',(0,3,3),(-.25,2,2.38),9,(1,.80,.55),1.2); s2.data.energy=9; DA=isik('AREA',(.40,1.9,1.7),(.55,-2,.3),70,(1,.86,.66),1.6); DA.visible_camera=False
bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.42
kam((.46,-3.0,1.25),(.56,0,1.16),34,11); sc.view_settings.exposure=.15
sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True; sc.cycles.adaptive_threshold=.03
for o_ in bpy.data.objects:
    if o_.type=='LIGHT': o_.visible_camera=False
import time; sc.cycles.max_bounces=int(os.environ.get("ZP","6")); sc.cycles.diffuse_bounces=min(3,sc.cycles.max_bounces)
def aci(f): return 104*(.06*ss(4,16,f)+.94*ss(10,78,f)**.92)
for f in SEC:
    a_=aci(f); KP.rotation_euler=(0,0,math.radians(-a_)); DA.data.energy=150*math.sin(math.radians(min(90,a_)))**1.3; su.data.energy=5.6*(1-.55*ss(10,70,f)); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.42-.14*ss(10,70,f); IA.data.energy=26*(1-.72*ss(10,70,f)); sc.view_settings.exposure=.15-.10*ss(20,70,f)
    t0=time.time(); sc.render.filepath=KL+f'{f:04d}.png'; bpy.ops.render.render(write_still=True); print('KARE',f,round(time.time()-t0,1),flush=True)
