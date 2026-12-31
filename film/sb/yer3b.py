import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
import json
KR=sys.argv[1]; W,HH=486,864; sc=yeni(W,HH,40); sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
pitch,h=25.,7.
c=kam((0,0,h),(0,math.cos(math.radians(pitch))*10,h-math.sin(math.radians(pitch))*10),18); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=24; c.data.lens=12/math.tan(math.radians(35))
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,0)); p=bpy.context.object; p.is_shadow_catcher=True
su=isik('SUN',(0,0,0),(-.95,.12,-.42),6,(1,.86,.66),.6); su.data.energy=5.2; duz((.45,.58,.8),.75)
tp=mal('tp',(.16,.11,.07),.95,0,(.4,.33,.25),8,.5,40); r0=random.Random(2)
if KR=='hazir':
    F=bpy.data.fonts.load('/home/claude/film/b/archivo.ttf')
    def yz(t,x,y,b,m,e):
        cu=bpy.data.curves.new(t,'FONT'); cu.body=t; cu.font=F; cu.size=b; cu.extrude=e; cu.bevel_depth=.025; cu.bevel_resolution=3; cu.align_x='CENTER'; cu.offset=.03; cu.materials.append(m); o=bpy.data.objects.new(t,cu); bpy.context.collection.objects.link(o); o.location=(x,y,.12); o.rotation_euler=(math.pi/2-.42,0,0)
    kr=mal('kr',(.62,.02,.02),.28,.1,coat=.8); kv=mal('kv',(.008,.11,.045),.35,coat=.5)
    yz('NE LAZIMSA',.5,10.6,1.42,kv,.12); yz('HAZIR',.15,7.6,1.85,kr,.28)
    kesekler(tp,190,lambda r:(r.uniform(-3.2,3.2),r.choice([7.3,10.2])-abs(r.gauss(0,.18)),.0),lambda r:r.uniform(.025,.08),4); kesekler(tp,60,lambda r:(r.uniform(-3.2,3.2),r.uniform(7.2,11.6),r.uniform(.2,2.6)),lambda r:r.uniform(.02,.07),6)
else:
    au=mal('altin',(1.,.52,.07),.24,.9); Y=[(-2.6,0),(-.6,2.3),(.3,1.35),(3.0,4.6)]; hw=.34
    from math import hypot
    def bant():
        L=[];R=[]; n=len(Y)
        for i in range(n):
            ds=[]
            if i>0: d=(Y[i][0]-Y[i-1][0],Y[i][1]-Y[i-1][1]); l=hypot(*d); ds.append((d[0]/l,d[1]/l))
            if i<n-1: d=(Y[i+1][0]-Y[i][0],Y[i+1][1]-Y[i][1]); l=hypot(*d); ds.append((d[0]/l,d[1]/l))
            nx=[(-d[1],d[0]) for d in ds]; mx=(sum(a[0] for a in nx),sum(a[1] for a in nx)); l=hypot(*mx); mx=(mx[0]/l,mx[1]/l); k=hw/max(.35,mx[0]*nx[0][0]+mx[1]*nx[0][1]); L.append((Y[i][0]+mx[0]*k,Y[i][1]+mx[1]*k)); R.append((Y[i][0]-mx[0]*k,Y[i][1]-mx[1]*k))
        d=(Y[-1][0]-Y[-2][0],Y[-1][1]-Y[-2][1]); l=hypot(*d); d=(d[0]/l,d[1]/l); q=(-d[1],d[0]); e=Y[-1]; b=[(e[0]+q[0]*.95,e[1]+q[1]*.95),(e[0]+d[0]*1.45,e[1]+d[1]*1.45),(e[0]-q[0]*.95,e[1]-q[1]*.95)]
        return L+b+R[::-1]
    P=bant(); cu=bpy.data.curves.new('ok','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.32; cu.bevel_depth=.05; cu.bevel_resolution=4; s=cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
    for i,q in enumerate(P): s.points[i].co=(q[0],q[1]-.35,0,1)
    cu.materials.append(au); o=bpy.data.objects.new('ok',cu); bpy.context.collection.objects.link(o); o.location=(-1.5,12.6,0); o.rotation_euler=(math.pi/2,0,math.radians(-14)); o.scale=(1.12,)*3
    kesekler(tp,260,lambda r:(r.gauss(-4.4,.6),13.1+r.gauss(0,.5),0),lambda r:r.uniform(.03,.16),4); kesekler(tp,110,lambda r:(r.gauss(-4.3,.8),12.8+r.gauss(0,.6),abs(r.gauss(.8,.8))),lambda r:r.uniform(.02,.08),6)
sc.render.filepath=f'/home/claude/film/sb/{KR}.png'; bpy.ops.render.render(write_still=True)
