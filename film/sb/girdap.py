import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
sc=yeni(600,720,36); sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
r=random.Random(7); M=[mal('s',(.75,.5,.16),.6,sss=.1),mal('s2',(.9,.66,.26),.6),mal('m',(.95,.5,.05),.35),mal('y',(.2,.4,.06),.6),mal('y2',(.36,.5,.12),.6)]
K=[]
for k in range(5):
    if k==2: bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1); o=bpy.context.object; o.scale=(.55,.75,.4); bpy.ops.object.transform_apply(scale=True); bpy.ops.object.shade_smooth()
    else: bpy.ops.mesh.primitive_cylinder_add(radius=.1,depth=2.6,vertices=8); o=bpy.context.object; bpy.ops.object.shade_smooth()
    me=o.data; me.materials.append(M[k]); K.append(me); bpy.data.objects.remove(o)
for i in range(5200):
    t=r.random()**.8; kol=r.randrange(3)/3; a=2*math.pi*(t*1.55+kol)+r.gauss(0,.16); R=(.95*(1-t)**.8+.10)+r.gauss(0,.05); z=t*2.6+r.gauss(0,.05); k=r.choices(range(5),(5,4,3,3,2))[0]; o=bpy.data.objects.new('p',K[k]); b=r.uniform(.013,.024)*(1.25 if k==2 else 1); o.scale=(b,)*3; o.location=(math.cos(a)*R,math.sin(a)*R*.9,z); o.rotation_euler=(1.4+r.gauss(0,.5),r.uniform(0,6),a+r.gauss(0,.5)); bpy.context.collection.objects.link(o)
su=isik('SUN',(0,0,0),(.6,.7,-.6),5,(1,.9,.72),1); su.data.energy=4.6; duz((.5,.62,.85),.8)
kam((0,-7.2,1.7),(0,0,1.32),62); sc.render.filepath='/home/claude/film/sb/girdap.png'; bpy.ops.render.render(write_still=True)
