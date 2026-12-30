import sys,json; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
from shapely.geometry import Polygon,box
Z=np.load('/home/claude/film/ok/dunya.npz'); Cw,Mw,f=Z['C'],Z['M'],float(Z['f']); n=len(Cw)
from mathutils import Matrix
sc=yeni(960,540,10); sc.cycles.max_bounces=3; sc.cycles.use_adaptive_sampling=False; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.look='None'; sc.view_settings.view_transform='Standard'; sc.render.use_persistent_data=True
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); bpy.context.collection.objects.link(cam); sc.camera=cam; cd.lens=f/1280*36; cd.clip_end=3000
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,200,0)); z=bpy.context.object; z.is_shadow_catcher=True; z.data.materials.append(mal('zem',(.55,.5,.42),1))
al=mal('altin',(.83,.47,.1),.24,1,(.95,.6,.16),1.1,.05,5)
from shapely.geometry import LineString
from shapely.ops import unary_union
k=8.2/240; TB=Vector((5.35,18.4,0)); rot=-.26; YOL=[np.array(p,float) for p in ((196,-321),(295,-220),(327,-251),(421,-155))]
SG=[np.linalg.norm(b-a) for a,b in zip(YOL,YOL[1:])]; TOP=sum(SG); HW=14.6
def yon(s):  # koselerde yumusak donen bas
    o=np.zeros(2)
    for d in np.linspace(-11,11,9):
        q=min(max(s+d,0),TOP-.01); a=0
        for l,A,B in zip(SG,YOL,YOL[1:]):
            if q<=a+l: o+=(B-A)/l; break
            a+=l
    return o/np.linalg.norm(o)
def ilerle(i):
    t=min(1,max(0,(i-16)/62)); return t*t*(3-2*t)*.45+(1-(1-t)**2.4)*.55
def ok(i):
    s=ilerle(i)*TOP; P=[YOL[0]]; a=0
    for l,A,B in zip(SG,YOL,YOL[1:]):
        if s>=a+l: P.append(B)
        else: P.append(A+(B-A)*max(0,s-a)/l); break
        a+=l
    u=yon(s); v=np.array([-u[1],u[0]]); e=P[-1]; tip=e+u*59; g=[]
    if s>2: g.append(LineString([tuple(p) for p in P]).buffer(HW,cap_style='flat',join_style='mitre'))
    g.append(Polygon([tuple(e-u*3+v*0),tuple(e-u*9+v*40),tuple(tip),tuple(e-u*9-v*40)]))
    U=unary_union(g); U=Polygon([((x-222)*k,(y+300)*k) for x,y in (U.exterior if U.geom_type=='Polygon' else max(U.geoms,key=lambda q:q.area).exterior).coords]); P=U.intersection(box(-50,-.25,50,50)); L=[P] if P.geom_type=='Polygon' else list(P.geoms)
    c=bpy.data.curves.new('o','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.46; c.bevel_depth=.05; c.bevel_resolution=3
    for p in L:
        if p.is_empty or p.area<.002: continue
        q=list(p.exterior.coords)[:-1]; sp=c.splines.new('POLY'); sp.points.add(len(q)-1); sp.use_cyclic_u=True
        for jj,(x,y) in enumerate(q): sp.points[jj].co=(x,y,0,1)
    c.materials.append(al); return c,L
OB=bpy.data.objects.new('ok',bpy.data.curves.new('b','CURVE')); bpy.context.collection.objects.link(OB); OB.location=TB; OB.rotation_euler=(math.pi/2,0,rot)
# taban cakili (kesit genisledikce ortaya cikar) + firlayan taslar
ck=mal('ck',(.27,.21,.16),.95,0,(.6,.5,.41),5,.8,26); r=random.Random(5); once=set(bpy.data.objects)
def yy(r): a=r.gauss(.15,.75); b=r.gauss(0,.5); return (TB.x+a*math.cos(rot)-b*math.sin(rot),TB.y+a*math.sin(rot)+b*math.cos(rot),r.uniform(-.04,.05))
kesekler(ck,760,yy,lambda r:.025+.17*r.random()**3.4,5); T=[o for o in bpy.data.objects if o not in once]; B0=[o.scale[0] for o in T]; X0=[(o.location.x-TB.x) for o in T]
once=set(bpy.data.objects); kesekler(ck,150,lambda r:(0,0,-5),lambda r:.03+.13*r.random()**2,9); U=[o for o in bpy.data.objects if o not in once]; UU=[(r.gauss(.2,.45),r.gauss(0,.35),12+38*r.random()**2,r.gauss(0,1.5),r.gauss(-.4,1.4),r.uniform(2.5,7.2),r.uniform(3,9)) for _ in U]
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; tc=t.nodes.new('ShaderNodeTexCoord'); en=t.nodes.new('ShaderNodeTexEnvironment'); en.image=bpy.data.images.load('/home/claude/film/kare/c11.jpg'); t.links.new(tc.outputs['Generated'],en.inputs[0]); t.links.new(en.outputs[0],t.nodes['Background'].inputs[0])
isik('SUN',(0,0,0),(.35,.55,-1),2.0,(1,.95,.86),6); SUP=isik('AREA',(-14,2,16),(8,18,4),1300,(1,.92,.8),3)
def genis(i): # yer kesitinin sag ucu
    c,L=ok(i); xs=[x for p in L if not p.is_empty for x,y in p.exterior.coords if y<.05]; return c,(max(xs) if xs else -9),(min(xs) if xs else -9)
sec=[int(a) for a in sys.argv[1:]] or range(n); mx=-9; gez={}
for i in range(n): c,a,b=genis(i); bpy.data.curves.remove(c); mx=max(mx,a); gez[i]=mx
for i in sec:
    if len(sys.argv)<2 and os.path.exists(f'/home/claude/film/ok/r/{i:04d}.png'): continue
    c,_,_=genis(i); e=OB.data; OB.data=c; bpy.data.curves.remove(e)
    sx=-16+34*min(1,max(0,(i-70)/62)); SUP.location=(sx,1,13); SUP.rotation_euler=(Vector((8,19,4))-SUP.location).to_track_quat('-Z','Y').to_euler()
    M=Mw[i].T@np.diag([1,-1,-1]); m=np.eye(4); m[:3,:3]=M; m[:3,3]=Cw[i]; cam.matrix_world=Matrix(m.tolist())
    for o,b,x in zip(T,B0,X0): g=min(1,max(0,(i-13-abs(x)*5)/7)); o.scale=(b*g,)*3; o.hide_render=g<=0
    for o,(a,b,t0,vx,vy,vz,rr) in zip(U,UU):
        t1=(i-t0)/30; o.hide_render=t1<0 ; zz=vz*t1-4.9*t1*t1; ts=max(0,t1)
        if zz<0: ts=vz/4.9; zz=0
        o.location=(TB.x+a+vx*ts,TB.y+b+vy*ts,zz); o.rotation_euler=(rr*ts,rr*.7*ts,0)
    if i<12:
        import shutil; from PIL import Image; Image.new('RGBA',(960,540)).save(f'/home/claude/film/ok/r/{i:04d}.png'); continue
    pr=[]
    for X in (-3.2,10.5):
        for Y in (-3.5,3.5):
            for zz in (-.3,8.6 if abs(Y)<9 else 0):
                q=Mw[i]@(np.array([TB.x+X,TB.y+Y*(1 if zz<0 else .3),zz])-Cw[i]); pr.append(((f*q[0]/q[2]+640)/1280,1-(f*q[1]/q[2]+360)/720))
    u=[p[0] for p in pr]; v=[p[1] for p in pr]; rr=sc.render; rr.use_border=True; rr.use_crop_to_border=False; rr.border_min_x=max(0,min(u)); rr.border_max_x=min(1,max(u)); rr.border_min_y=max(0,min(v)); rr.border_max_y=min(1,max(v))
    sc.render.filepath=f'/home/claude/film/ok/r/{i:04d}.png'; bpy.ops.render.render(write_still=True)
