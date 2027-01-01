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
krem=ahsap('krem',(.62,.53,.37),(.47,.38,.24),None,.385); krem2=ahsap('krem2',(.62,.53,.37),(.47,.38,.24),None,.40); mavi=ahsap('kapi',(.05,.21,.2),(.03,.13,.14),None,.41)
sv=mal('siva',(.72,.66,.56),.92,0,(.52,.46,.37),3.2,.35,26); sv2=mal('siva2',(.1,.22,.24),.9,0,(.07,.15,.18),4,.35,26); ds=mal('doseme',(.2,.13,.085),.55,0,(.1,.06,.04),7,.25,60); mt=mal('demir',(.1,.09,.08),.5,.9,(.2,.13,.08),40,.3,200); pr=mal('pirinc',(.62,.4,.13),.32,1,bump=.08,bolcek=300)
pr=bpy.data.materials['pirinc']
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

P.location=(0,-.0503,1.5); P.rotation_euler=(math.radians(58),math.radians(30),0)
# isik: pencereden gelen gunes (cercevenin golgesi)
gb=mal('gb',(.02,.02,.02),1)
if not ACIK:
    d=Vector((.62,.95,-.52)).normalized(); G=Vector((0,0,1.35))-d*3.2; q=d.to_track_quat('-Z','Y'); 
    def cita(u,v,w,h): p=G+q@Vector((u,v,0)); o=kutu(p,(w,h,.02),gb,0); o.rotation_euler=q.to_euler(); o.visible_camera=False
    for u in (-1.9,-.78,.42,1.9): cita(u,0,.07 if abs(u)<1 else 1.3,4.4)
    for v in (-2.0,-.62,1.0,2.3): cita(0,v,4.4,.06 if abs(v)<1.1 else 1.1)
    su=isik('SUN',G,Vector((0,0,1.35)),5.6 if KR!='k7' else 1.0,(1,.74,.47),.7); su.data.energy=5.6 if KR!='k7' else 1.4
    duz((.2,.24,.3),.42 if KR!='k7' else .16); isik('AREA',(1.6,-2.6,2.3),(.1,0,1.2),26 if KR!='k7' else 7,(1,.86,.7),1.4)
else:
    im=bpy.data.images.load(sys.argv[5]); a=im.size[0]/im.size[1]; m=bpy.data.materials.new('sahne'); m.use_nodes=True; t=m.node_tree; e=t.nodes.new('ShaderNodeEmission'); ti=t.nodes.new('ShaderNodeTexImage'); ti.image=im; t.links.new(ti.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.55; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0])
    hh=5.0; ww=hh*a; me=bpy.data.meshes.new('s'); me.from_pydata([(-ww/2,0,0),(ww/2,0,0),(ww/2,0,hh),(-ww/2,0,hh)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
    me.materials.append(m); o=bpy.data.objects.new('s',me); bpy.context.collection.objects.link(o); o.location=(.62,3.1,-1.15); KP.rotation_euler=(0,0,math.radians(-104)); o.visible_shadow=False
    su=isik('SUN',(0,0,0),(-.25,-1,-.62),6,(1,.8,.55),1.2); su.data.energy=9; isik('AREA',(.55,.5,1.2),(.55,-2,.4),70,(1,.86,.66),1.0); duz((.1,.12,.16),.28)
if KR=='k7':
    A=anahtar((.155,-.045,.985),(math.radians(90),math.radians(-35),0),1.15); e=mal('isk',(0,0,0),1,emis=(1,.72,.38),eguc=60); kutu((.0735,.05,1.05),(.006,.004,2.06),e,0); isik('AREA',(.078,.03,1.05),(.0,-1,1.0),14,(1,.7,.36),.02); isik('AREA',(.5,-.6,1.5),(.15,0,1),3.2,(1,.8,.6),.3)
sc.render.film_transparent=True
kam((-.165,-1.55,1.50),(-.165,0,1.50),51,None); co=sc.camera; sc.view_settings.exposure=.15
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='gb': bpy.data.objects.remove(o)
from bpy_extras.object_utils import world_to_camera_view as W2
bpy.context.view_layer.update(); v=W2(sc,co,Vector((0,-.0503,1.5))); open('/home/claude/film/final/cizgi/kalem.txt','w').write(f'{v.x} {1-v.y}')
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/home/claude/film/final/cizgi/kalem.png'; bpy.ops.render.render(write_still=True)
