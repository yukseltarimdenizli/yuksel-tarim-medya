# toprağa yazan kalem + filiz sprite'lari (seffaf)
import sys,os; sys.path.insert(0,'/home/claude/film/logo5'); from ortak import *
O='/home/claude/film/sb/yz/'
def sahne(w,h,s):
    sc=yeni(w,h,s); sc.cycles.device='CPU'; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; duz((.50,.62,.85),.75); isik('SUN',(6,-1.5,4.2),(0,0,0),3.6,(1,.90,.74),1.2); return sc
def kamera(sc,ort,hedef,el=40):
    e=math.radians(el); k=kam((hedef[0],hedef[1]-10*math.cos(e),hedef[2]+10*math.sin(e)),hedef,50); k.data.type='ORTHO'; k.data.ortho_scale=ort
def sil(z,r,d,m,n=48,b=0,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=r,depth=d,location=(0,0,z))
    else: bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r2,depth=d,location=(0,0,z))
    o=bpy.context.object; o.data.materials.append(m)
    if b: q=o.modifiers.new('b','BEVEL'); q.width=b; q.segments=3
    return o
if 'kalem' in sys.argv:
    sc=sahne(900,1200,64); r=.11; L=[sil(2.35,r,3.6,mal('boya',(.50,.02,.014),.28,coat=.7),6,.012),sil(4.24,r*1.06,.22,mal('pirinc',(.75,.48,.12),.3,.9),40,.01),sil(4.47,r*.98,.26,mal('silgi',(.72,.20,.18),.8),40,.05),sil(.36,r*.24,.40,mal('agac',(.70,.46,.24),.65,0,(.55,.33,.15),22),48,0,r),sil(.08,.003,.16,mal('kursun',(.03,.03,.036),.3,.5),32,0,r*.24)]
    P=bpy.data.objects.new('p',None); bpy.context.collection.objects.link(P)
    for o in L: o.parent=P
    P.rotation_euler=(math.radians(-16),math.radians(27),0); kamera(sc,4.9,(1.35,0,2.0),34); bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as W2
    sc.render.filepath=O+'kalem.png'; bpy.ops.render.render(write_still=True)
    a=[W2(sc,sc.camera,P.matrix_world@Vector((0,0,z))) for z in (0,4.6)]; open(O+'kalem.txt','w').write(' '.join(f'{v.x*900:.1f} {(1-v.y)*1200:.1f}' for v in a))
else:
    for n in range(7):
        sc=sahne(200,200,40); y=yesil(); r=random.Random(n+3); a=r.uniform(0,6.28)
        for k in range(3+n%2): b=a+k*2.2+r.uniform(-.3,.3); yaprak((0,0,0),(math.cos(b),math.sin(b),0),r.uniform(.6,.95),r.uniform(.10,.15),y,r.uniform(.35,.7))
        kamera(sc,1.75,(0,0,.42),42); sc.render.filepath=O+f'f{n}.png'; bpy.ops.render.render(write_still=True)
