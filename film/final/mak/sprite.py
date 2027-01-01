# bugday tanesi ve toprak kesegi resimleri (seffaf, rastgele durus): sprite.py
import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
import numpy as np, mathutils
KL='/home/claude/film/final/mak/sp/'; sc=yeni(176,176,48); sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True; sc.view_settings.view_transform='Standard'
try: sc.view_settings.look='None'
except Exception: pass
kam((0,-5,0),(0,0,0),80); sc.camera.data.type='ORTHO'; sc.camera.data.ortho_scale=2.35
duz((.50,.62,.85),.75); isik('SUN',(-3,-4,6),(0,0,0),3.6,(1,.93,.80),3)
def nes(ad,V,F,m):
    me=bpy.data.meshes.new(ad); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o
th=mal('bugday',(.50,.27,.075),.42,0,(.74,.47,.19),3.2,.10,26,sss=.1)
n,m=80,56; V=[];F=[]
for i in range(n+1):
    u=i/n; x=-1+2*u; R=math.sqrt(max(0,1-x*x))**.86*(1-.10*x)
    for j in range(m):
        a=2*math.pi*j/m; ol=math.exp(-((a-math.pi/2+math.pi)%(2*math.pi)-math.pi)**2/.045)*.26*(1-x**6); rr=R*(1-ol); V.append((x,math.cos(a)*.46*rr,math.sin(a)*.43*rr))
for i in range(n):
    for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
T=nes('t',V,F,th); r=random.Random(3)
def rnd(o): q=mathutils.Quaternion([r.gauss(0,1) for _ in range(4)]); q.normalize(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q
for i in range(36): rnd(T); sc.render.filepath=KL+f't{i:02d}.png'; bpy.ops.render.render(write_still=True)
T.hide_render=True
tp=mal('toprak',(.085,.050,.029),.95,0,(.235,.155,.095),3.5,.5,14)
for i in range(28):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=.8); o=bpy.context.object; s=(r.uniform(.8,1.2),r.uniform(.75,1.1),r.uniform(.6,1.0)); of=Vector((r.uniform(0,50),)*3)
    for v in o.data.vertices: p=v.co.normalized(); d=1+.34*N.noise(p*1.5+of)+.17*N.noise(p*3.6+of)+.085*N.noise(p*8+of)+.04*N.noise(p*17+of); v.co=Vector((p.x*s[0],p.y*s[1],p.z*s[2]))*.8*d
    o.data.materials.append(tp); rnd(o); sc.render.filepath=KL+f'k{i:02d}.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o)
