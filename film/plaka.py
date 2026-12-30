"""Gercek drone karesinin icine 3B nesne: kamera ufuk cizgisi + boy olcegiyle cozulur (deneme karesi icin; filmde kare kare izleme yapilir)."""
from ortak import *
class Plaka:
    def __init__(s,ad,ufuk,yuk,mm=24,W=1600,H=900):
        s.W,s.H,s.f=W,H,mm/36*W; s.p=math.atan((H/2-ufuk)/s.f); s.h=yuk
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); c.lens=mm; o.location=(0,0,yuk); o.rotation_euler=(math.pi/2-s.p,0,0); c.clip_end=5000; bpy.context.scene.camera=o
        bpy.context.scene.render.film_transparent=True; bpy.context.scene.render.image_settings.file_format='PNG'; bpy.context.scene.render.image_settings.color_mode='RGBA'; bpy.context.scene.view_settings.look='None'; bpy.context.scene.view_settings.view_transform='Standard'
        m=mal('zem',(.55,.5,.42),1); bpy.ops.mesh.primitive_plane_add(size=900,location=(0,300,0)); z=bpy.context.object; z.is_shadow_catcher=True; z.data.materials.append(m)
    def yer(s,px,py,z=0):
        x=(px-s.W/2)/s.f; y=-(py-s.H/2)/s.f; d=Vector((x,math.cos(s.p)+y*math.sin(s.p),-math.sin(s.p)+y*math.cos(s.p))); t=(z-s.h)/d.z; return Vector((d.x*t,d.y*t,z))
def cizp(ad): sc=bpy.context.scene; sc.render.filepath=f'/home/claude/film/b/{ad}.png'; bpy.ops.render.render(write_still=True)
def yazi(t,yer,boy,m,yan=None,rot=0,kal=.18,yatik=0,pah=.012):
    c=bpy.data.curves.new('y','FONT'); c.body=t; c.font=bpy.data.fonts.load('/home/claude/film/b/archivo.ttf'); c.size=boy*1.42; c.extrude=boy*kal/2; c.bevel_depth=boy*pah; c.bevel_resolution=3; c.align_x='CENTER'; c.space_character=1.04; c.materials.append(m)
    if yan: c.materials.append(yan)
    o=bpy.data.objects.new('y',c); bpy.context.collection.objects.link(o); o.location=yer; o.rotation_euler=(math.pi/2-yatik,0,rot); return o
def boya(ad,renk): return mal(ad,renk,.3,.0,tuple(x*.75 for x in renk),1.2,.05,22,coat=.8)
def cakil(p,n,yayx,yayy,merkez,rot=0,boy=(.03,.26),tohum=3):
    m=mal('ck',(.2,.165,.12),.95,0,(.47,.41,.32),5,.8,26); q=random.Random(tohum); cs,sn=math.cos(rot),math.sin(rot)
    def y(r): a,b=r.uniform(-yayx,yayx),r.gauss(0,yayy); return (merkez[0]+a*cs-b*sn,merkez[1]+a*sn+b*cs,r.uniform(-.05,.06))
    kesekler(m,n,y,lambda r:boy[0]+(boy[1]-boy[0])*r.random()**3.2,tohum)
