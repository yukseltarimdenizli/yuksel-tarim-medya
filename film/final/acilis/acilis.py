# ACILIS SAHNESI (0-5 sn, 150 kare): blender -b --factory-startup --python acilis.py -- <boyut%> <ornek> <klasor> [kareler]
import sys,os,json; KOK=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,KOK); from ortak import *
A=sys.argv[sys.argv.index('--')+1:]; YUZ,ORN,KLS=int(A[0]),int(A[1]),A[2]; SEC=[int(x) for x in A[3:]] or list(range(150)); os.makedirs(os.path.join(KOK,KLS),exist_ok=True)
sc=yeni(1080,1920,ORN); sc.render.resolution_percentage=YUZ; sc.frame_start=-2; sc.frame_end=155; sc.render.fps=30; sc.render.use_persistent_data=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.45; sc.cycles.adaptive_threshold=.02; sc.render.image_settings.quality=97
if sys.platform!='darwin': sc.cycles.device='CPU'
else:
    try: sc.cycles.denoising_use_gpu=True
    except Exception: pass
Y_=json.load(open(KOK+'/yol.json')); kis=lambda x:max(0.,min(1.,x)); yum=lambda t:(lambda q:q*q*(3-2*q))(kis(t))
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
        def img(p):
            im=bpy.data.images.load(p); im.colorspace_settings.name='Non-Color'; ti=N_('ShaderNodeTexImage'); ti.image=im; ti.extension='CLIP'; return ti
        ti,tz=img(KOK+'/murekkep.png'),img(KOK+'/zaman.png'); tz.interpolation='Closest'; sx=N_('ShaderNodeSeparateXYZ'); cx=N_('ShaderNodeCombineXYZ'); t.links.new(g.outputs['Position'],sx.inputs[0])
        for s_,o_,c_,h_ in ((0,Y_['x0'],0,.14),(2,Y_['z0'],1,Y_['z1']-Y_['z0'])):
            q=N_('ShaderNodeMath'); q.operation='SUBTRACT'; q.inputs[1].default_value=o_; w_=N_('ShaderNodeMath'); w_.operation='DIVIDE'; w_.inputs[1].default_value=h_; t.links.new(sx.outputs[s_],q.inputs[0]); t.links.new(q.outputs[0],w_.inputs[0]); t.links.new(w_.outputs[0],cx.inputs[c_])
        for z_ in (ti,tz): t.links.new(cx.outputs[0],z_.inputs[0])
        v=N_('ShaderNodeValue'); v.name='AN'; mr=N_('ShaderNodeMath'); mr.operation='MULTIPLY'; mr.inputs[1].default_value=200; t.links.new(tz.outputs[0],mr.inputs[0]); sb=N_('ShaderNodeMath'); sb.operation='SUBTRACT'; t.links.new(v.outputs[0],sb.inputs[0]); t.links.new(mr.outputs[0],sb.inputs[1]); cl=N_('ShaderNodeMath'); cl.operation='MULTIPLY'; cl.use_clamp=True; cl.inputs[1].default_value=4; t.links.new(sb.outputs[0],cl.inputs[0])
        ml=N_('ShaderNodeMath'); ml.operation='MULTIPLY'; t.links.new(ti.outputs[0],ml.inputs[0]); t.links.new(cl.outputs[0],ml.inputs[1]); m2=N_('ShaderNodeMixRGB'); m2.inputs[2].default_value=(.030,.029,.033,1); t.links.new(ml.outputs[0],m2.inputs[0]); t.links.new(son,m2.inputs[1]); son=m2.outputs[0]
    t.links.new(son,b.inputs['Base Color']); rr=N_('ShaderNodeMapRange'); rr.inputs[3].default_value=.75; rr.inputs[4].default_value=.42; t.links.new(k.outputs[0],rr.inputs[0]); t.links.new(rr.outputs[0],b.inputs['Roughness'])
    u=N_('ShaderNodeBump'); u.inputs['Strength'].default_value=.7; u.inputs['Distance'].default_value=.0012; t.links.new(k.outputs[0],u.inputs['Height']); u2=N_('ShaderNodeBump'); u2.inputs['Strength'].default_value=.3; u2.inputs['Distance'].default_value=.0015; t.links.new(n.outputs[0],u2.inputs['Height']); t.links.new(u.outputs[0],u2.inputs['Normal']); mp4=N_('ShaderNodeMapping'); mp4.inputs['Scale'].default_value=(900,900,14); t.links.new(g.outputs['Position'],mp4.inputs[0]); n4=N_('ShaderNodeTexNoise'); n4.inputs['Scale'].default_value=1; n4.inputs['Detail'].default_value=5; t.links.new(mp4.outputs[0],n4.inputs[0]); n5=N_('ShaderNodeTexNoise'); n5.inputs['Scale'].default_value=260; n5.inputs['Detail'].default_value=4; t.links.new(g.outputs['Position'],n5.inputs[0])
    u3=N_('ShaderNodeBump'); u3.inputs['Strength'].default_value=.55; u3.inputs['Distance'].default_value=.00035; t.links.new(n4.outputs[0],u3.inputs['Height']); t.links.new(u2.outputs[0],u3.inputs['Normal']); u4=N_('ShaderNodeBump'); u4.inputs['Strength'].default_value=.35; u4.inputs['Distance'].default_value=.0004; t.links.new(n5.outputs[0],u4.inputs['Height']); t.links.new(u3.outputs[0],u4.inputs['Normal']); t.links.new(u4.outputs[0],b.inputs['Normal']); return m
krem=ahsap('krem',(.62,.53,.37),(.47,.38,.24),True,.385); krem2=ahsap('krem2',(.62,.53,.37),(.47,.38,.24),None,.40); mavi=ahsap('kapi',(.05,.21,.2),(.03,.13,.14),None,.41)
sv=mal('siva',(.72,.66,.56),.92,0,(.52,.46,.37),3.2,.35,26); sv2=mal('siva2',(.1,.22,.24),.9,0,(.07,.15,.18),4,.35,26); ds=mal('doseme',(.2,.13,.085),.55,0,(.1,.06,.04),7,.25,60); mt=mal('demir',(.1,.09,.08),.5,.9,(.2,.13,.08),40,.3,200); pr=mal('pirinc',(.62,.4,.13),.32,1,bump=.08,bolcek=300)
# duvar (kapi boslugu x .07..1.03, z..2.1)
izgara('duvar',np.linspace(-2.6,-.07,260),np.linspace(0,4.4,400),lambda X,Y:.012+.012*fbm(X,Y,3,6,3)+.02*(fbm(X,Y,8,3,1)-.5),sv,'y'); kutu((-1.335,.1,2.2),(2.53,.14,4.4),sv,0); kutu((2.3,.09,2.2),(2.4,.14,4.4),sv,0); kutu((.55,.09,3.3),(1.3,.14,2.2),sv,0)
kutu((-1.335,.028,.42),(2.53,.03,.84),sv2,0)
kutu((0,0,1.075),(.14,.1,2.15),krem,.006); kutu((1.1,0,1.075),(.14,.1,2.15),krem2,.006); kutu((.55,0,2.19),(1.24,.1,.1),krem2,.006)
# kapi kanadi
KP=bpy.data.objects.new('K',None); bpy.context.collection.objects.link(KP); KP.location=(1.03,.03,0)
def kp(o): o.location.x-=1.03; o.location.y-=.03; o.parent=KP; return o
gen=.96/6
for i in range(6): kp(kutu((.07+gen*(i+.5),.03,1.05),(gen-.006,.035,2.08),mavi,.005))
for z in (.35,1.1,1.8): kp(kutu((.55,.0,z),(.9,.022,.11),mavi,.005))
# --- kalem: altigen govde, acilmis uc, altin serit, pirinc bilezik, silgi
P=bpy.data.objects.new('klm',None); bpy.context.collection.objects.link(P)
kb=mal('kalemboya',(.50,.022,.016),.26,coat=.8); ag=mal('agac',(.74,.52,.30),.62,0,(.60,.38,.20),900,.25,1500); ku=mal('kursun',(.035,.035,.04),.32,.55); al_=mal('serit',(.85,.6,.2),.3,1); slg=mal('silgi',(.74,.27,.24),.85,0,(.66,.22,.2),700,.2,1200)
def halka(ad,prof,m,n=96,hex_=0):
    """prof: [(z,r)], hex_: 1 -> altigen kesit"""
    V=[];F=[]
    for z,r in prof:
        for i in range(n):
            a=2*math.pi*i/n; q=r*(1-hex_+hex_*min(1.075,math.cos(math.pi/6)/math.cos((a%(math.pi/3))-math.pi/6)*1.075)); V.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    F.append(tuple(range(n))[::-1]); F.append(tuple((len(prof)-1)*n+i for i in range(n))); o=nesne(ad,V,F,m); o.parent=P; return o
r=.0037
# boya siniri: konide dalgali
V=[];F=[];n=192
for j in range(28):
    for i in range(n):
        a=2*math.pi*i/n; h=min(1.075,math.cos(math.pi/6)/math.cos((a%(math.pi/3))-math.pi/6)*1.075)*r; z=.0075+j/27*.0225; V.append((min(h,.00095+(z-.0055)*.140)*math.cos(a),min(h,.00095+(z-.0055)*.140)*math.sin(a),z))
for j in range(27):
    for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
o=nesne('uc',V,F,ag); o.parent=P; o.data.materials.append(kb)
for p in o.data.polygons:
    c=p.center; a=math.atan2(c.y,c.x); h=min(1.075,math.cos(math.pi/6)/math.cos((a%(math.pi/3))-math.pi/6)*1.075)*r
    if math.hypot(c.x,c.y)>h*.985: p.material_index=1
halka('kursun',[(.0,.00022),(.0004,.00034),(.004,.00078),(.0077,.00126)],ku,48)
halka('govde',[(.0298,r),(.17,r)],kb,192,1)
for z in (.150,.1535): halka('serit',[(z,r*1.004),(z+.0012,r*1.004)],al_,192,1)
halka('bilezik',[(.1695,.00395),(.1700,.0041),(.1722,.0041),(.1726,.0037),(.1735,.0037),(.1739,.0041),(.1772,.0041),(.1776,.0037),(.1785,.0037),(.1789,.0041),(.1812,.0041),(.1816,.0039)],pr)
halka('silgi',[(.1812,.0036),(.188,.0037),(.1900,.0034),(.1909,.0026),(.1912,.0012)],slg)
L=Y_['yol']; YF=np.array(L)
def yer(f): return [float(np.interp(f,YF[:,0],YF[:,c])) for c in (1,2,3)]
def key(o,yol,deg,f): setattr(o,yol,deg); o.keyframe_insert(yol,frame=f)
for q in range(-8,625):
    f=q/4; x,z,y=yer(f); key(P,'location',(x,-.0503-y,z),f)
    if q%4==0: x2,z2,_=yer(f+2); x1,z1,_=yer(f-2); key(P,'rotation_euler',(math.radians(58)+(z2-z1)*2.2,math.radians(30)+(x2-x1)*2.0+.03*math.sin(f*.21),0),f)
# --- isik duzeni: pencere golgesi + gunes; her yil bir gun gibi doner
gb=mal('gb',(.02,.02,.02),1); d=Vector((.62,.95,-.52)).normalized(); G=Vector((0,0,1.35))-d*3.2; q_=d.to_track_quat('-Z','Y'); RG=bpy.data.objects.new('rg',None); bpy.context.collection.objects.link(RG); RG.location=(0,0,1.1); bpy.context.view_layer.update()
def cita(u,v,w,h): p=G+q_@Vector((u,v,0)); o=kutu(p,(w,h,.02),gb,0); o.rotation_euler=q_.to_euler(); o.visible_camera=False; o.parent=RG; o.matrix_parent_inverse=RG.matrix_world.inverted()
for u in (-1.6,-.62,0,.62,1.6): cita(u,0,.07 if abs(u)<1 else 1.3,3.2)
for v in (-1.75,-.55,.35,1.9): cita(0,v,3.2,.06 if abs(v)<1 else 1.1)
su=isik('SUN',G,Vector((0,0,1.35)),5.6,(1,.74,.47),.7); su.parent=RG; su.matrix_parent_inverse=RG.matrix_world.inverted()
duz((.2,.24,.3),.42); bg=bpy.context.scene.world.node_tree.nodes['Background']; dl=isik('AREA',(1.6,-2.6,2.3),(.1,0,1.2),26,(1,.86,.7),1.4)
GN=[(-60,67),(67,94),(94,115.5),(115.5,134),(134,172)]
for q in range(-4,312):
    f=q/2
    for a,b in GN:
        if a<=f<b: u=(f-a)/(b-a); break
    if a==-60: u=.30+.70*max(0,(f/67))**1.6 if f>0 else .30
    s=max(.02,math.sin(math.pi*u))**.55; key(su.data,'energy',5.9*s,f); key(su.data,'color',(1,.70+.09*s-.10*(1-s),.42+.12*s-.12*(1-s)),f)
    bg.inputs[1].default_value=.15+.21*s; bg.inputs[1].keyframe_insert('default_value',frame=f); key(dl.data,'energy',5+12*s,f)
    key(RG,'rotation_euler',(0,0,math.radians(9-18*u) if a!=-60 else math.radians(9-18*u)*.8),f); key(RG,'location',(-.16+.32*u,0,1.1),f)
# gece gecislerinde ziplamasin: enterpolasyon sabit degil ama kare kare anahtarli
for o in (RG,): 
    pass
# --- havada tozlar
tz=mal('toz',(.95,.88,.75),.9); r_=random.Random(5)
for i in range(110):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r_.choice([.00012,.00018,.00026,.00038])); o=bpy.context.object; o.data.materials.append(tz); o.visible_shadow=False
    x,y,z=r_.uniform(-.10,.18),-r_.uniform(.075,.33),r_.uniform(.86,1.42); vx,vy,vz=r_.gauss(.004,.006),r_.gauss(0,.004),r_.gauss(-.004,.006); fz=r_.uniform(0,6)
    for f in range(-4,160,12): t=f/30; key(o,'location',(x+vx*t+.003*math.sin(t*1.3+fz),y+vy*t,z+vz*t+.003*math.sin(t*.9+fz*2)),f)
# --- kamera: ilk cizgi yakin, sonra yillarla birlikte yukselir
cm=kam((.17,-.42,1.02),(-.005,-.03,.965),50,8); cm.data.dof.focus_object=None
for f in range(-4,160):
    u=yum((f-58)/90.)*.8+kis((f-58)/90.)*.2; u=yum((f-56)/92.); it=yum(f/60)
    tz_=.957+.250*u; yer_=Vector((.150-.03*it+.045*u,-.355-.02*it-.055*u,tz_+.058-.025*u+.004*math.sin(f*.05))); hd=Vector((.000-.004*u,-.05,tz_)); key(cm,'location',yer_,f); key(cm,'rotation_euler',(hd-yer_).to_track_quat('-Z','Y').to_euler(),f); cm.data.dof.focus_distance=(Vector((.005,-.05,tz_-.01*(1-u)+.012*u))-yer_).length; cm.data.dof.keyframe_insert('focus_distance',frame=f)
an=krem.node_tree.nodes['AN'].outputs[0]
for f in (-4,160): an.default_value=f; an.keyframe_insert('default_value',frame=f)
def dogrusal(idb):
    ad=idb.animation_data
    if not ad or not ad.action: return
    try: fcs=ad.action.fcurves
    except AttributeError: fcs=[fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    for fc in fcs:
        for k_ in fc.keyframe_points: k_.interpolation='LINEAR'
for idb in [krem.node_tree,su.data,dl.data,bpy.context.scene.world.node_tree,*bpy.data.objects,*bpy.data.cameras]: dogrusal(idb)
sc.view_settings.exposure=.26
import time
for f in SEC:
    yol=os.path.join(KOK,KLS,f'{f:04d}.jpg')
    if os.path.exists(yol) and os.path.getsize(yol)>20000 and not A[3:]: continue   # kaldigi yerden devam
    t0=time.time(); sc.frame_set(f); sc.render.filepath=os.path.join(KOK,KLS,'_gecici.jpg'); bpy.ops.render.render(write_still=True); os.replace(sc.render.filepath,yol); print('KARE',f,round(time.time()-t0,1),flush=True)
print('BITTI',flush=True)
