# Yuksel Tarim Denizli - 5 sn dikey logo filmi (150 kare). blender -b --factory-startup --python logo_film.py -- <boyut%> <ornek> <klasor> [kareler]
import sys,json,os,time; KOK=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,KOK); from ortak import *
A=sys.argv[sys.argv.index('--')+1:]; YUZ,ORN,KLS=int(A[0]),int(A[1]),A[2]; SEC=[int(x) for x in A[3:]] or list(range(150)); os.makedirs(os.path.join(KOK,KLS),exist_ok=True)
sc=yeni(1080,1920,ORN); sc.render.resolution_percentage=YUZ; sc.frame_start=0; sc.frame_end=149; sc.render.fps=30; sc.render.use_persistent_data=True; sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.45; sc.cycles.max_bounces=5
try: sc.cycles.denoising_use_gpu=True
except Exception: pass
D=json.load(open(os.path.join(KOK,'sahne.json')))
kis=lambda x:max(0.,min(1.,x))
def cik(t): t=kis(t); return 1-(1-t)**3
def yay(t,g=1.25): t=kis(t); return 1+(g+1)*(t-1)**3+g*(t-1)**2
def ara(t): t=kis(t); return t*t*t*(t*(6*t-15)+10)
def egri(ad,Ps,m,k,cx,cy,ex,bv,off=0,piv=(0,0)):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=3; c.offset=off
    for P in Ps:
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=((p[0]-cx)*k-piv[0],(p[1]-cy)*k-piv[1],0,1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); return o
al=mal('altin',(1.,.5,.055),.27,.82,bump=.03,bolcek=30); yz=mal('yazi',(.016,.085,.026),.45,.1); ys=mal('yes',(.02,.105,.03),.3,.25,coat=.7)
# --- amblem
MZ=2.42; k=4.4/332.; cx,cy=306,-365
gr=bpy.data.objects.new('amblem',None); bpy.context.collection.objects.link(gr)
for P in D['yesil']: egri('kalkan',[P],ys,k,cx,cy,.24,.03).parent=gr
YP=[]
for P in D['yaprak']:
    b=min(P,key=lambda p:p[1]); pv=((b[0]-cx)*k,(b[1]-cy)*k); o=egri('yaprak',[P],al,k,cx,cy,.31,.03,0,pv); o.parent=gr; o.location=(pv[0],0,pv[1]); YP.append((b[1],o))
OK=[egri(f'ok{i:02d}',P,al,k,cx,cy,.31,.03) for i,P in enumerate(D['ok'])]
for o in OK: o.parent=gr
def key(o,yol,deg,f): setattr(o,yol,deg); o.keyframe_insert(yol,frame=f)
F0,F1=2,48
for f in range(-1,152):
    if f>F1+2: break
    t=(f-F0)/(F1-F0); key(gr,'location',(0,0,MZ-6.7*(1-yay(t,.55))),f); key(gr,'rotation_euler',(0,0,-1.15*(1-cik(t))),f)
OB=27
for i,o in enumerate(OK):
    a=OB+i; key(o,'hide_render',True,-1); key(o,'hide_render',False,a)
    if i<len(OK)-1: key(o,'hide_render',True,a+1)
YP.sort(key=lambda q:q[0])
for j,(_,o) in enumerate(YP):
    a=46+j*3.2; o.hide_render=True; o.keyframe_insert('hide_render',frame=-1); key(o,'hide_render',False,math.ceil(a))
    for f in range(int(a),int(a)+17): s=max(.001,yay((f-a)/14,1.9)); key(o,'scale',(s,s,s),f); key(o,'rotation_euler',(math.pi/2,-.9*(1-cik((f-a)/14)),0),f)
# --- isim
kt=5.35/533.; tx=301.5; HB=[]
for sat,(z0,taban,kk,bas) in enumerate(((1.5,-438.1,kt,62),(.72,-503.6,kt*1.2,84))):
    for j,h in enumerate([h for h in D['harf'] if h['sat']==sat]):
        P=h['P']; arka=egri('harf',P,al,kk,tx,taban,.13,.02,.009); on=egri('yuz',P,al if sat else yz,kk,tx,taban,.02,.008,-.007); on.parent=arka; on.matrix_parent_inverse=arka.matrix_world.inverted() ; on.rotation_euler=(0,0,0); on.location=(0,0,.15)
        x=(np.mean([p[0] for q in P for p in q])-tx)*kk; HB.append((x,bas+j*1.9))
        for f in range(-1,152):
            t=(f-bas-j*1.9)/19
            if t>1.1: break
            key(arka,'location',(0,-.25-.25*sat,z0-(z0+.95)*(1-yay(t,1.1))),f); key(arka,'rotation_euler',(math.pi/2-.5*(1-cik(t)),0,0),f)
# --- tarla
tp=toprak(1,60,3)
def yer(X,Y): return -.02+.2*np.abs(np.sin(X*math.pi/.7))**.8+.12*fbm(X,Y,2,8,2.6,.6)+.03*fbm(X,Y,7,4,18,.6)-.2+.14*np.exp(-(X/2.8)**2-(Y/.8)**2)
izgara('t',np.concatenate([np.linspace(-90,-6.1,160),np.linspace(-6,6,1000),np.linspace(6.1,90,160)]),np.concatenate([np.linspace(-11,5,1100),np.linspace(5.05,300,420)]),yer,tp)
kesekler(tp,2000,lambda r:(r.gauss(0,2.8),r.uniform(-9.5,4),.02),lambda r:r.choice([.02,.03,.045,.07])*r.uniform(.7,1.2),3); kesekler(tp,520,lambda r:(r.uniform(-2.7,2.7),r.gauss(-.1,.45),.05),lambda r:r.uniform(.03,.13),8)
y=yesil(); r=random.Random(5)
for i in range(300):
    X=round(r.uniform(-5,5)/.7)*.7+.35+r.gauss(0,.03); Y=r.uniform(-8,16)
    if (abs(X)<3 and -1.2<Y<.9) or (abs(X)<1.5 and Y<-4.6): continue
    b=r.uniform(.12,.22)
    for kk in range(3): a=r.uniform(0,6.28); yaprak((X,Y,.02),(math.cos(a),math.sin(a),0),b,b*.07,y,r.uniform(.25,.6),6)
# firlayan toprak
once=set(bpy.data.objects); kesekler(tp,230,lambda r:(0,0,-5),lambda r:.02+.085*r.random()**2,9); U=[o for o in bpy.data.objects if o not in once]; r=random.Random(11)
for n_,o in enumerate(U):
    if n_<140: x,t0,vz=r.uniform(-1.9,1.9),3+18*r.random()**1.3,r.uniform(2,6.4)
    else: h=r.choice(HB); x,t0,vz=h[0]+r.gauss(0,.12),h[1]+1+r.uniform(0,3),r.uniform(1.3,3.3)
    y0=r.gauss(-.25,.3); vx,vy,w=x*.5+r.gauss(0,.7),r.gauss(-.5,.8),r.uniform(3,10); t0=int(t0); ts=vz/4.9
    o.hide_render=True; o.keyframe_insert('hide_render',frame=-1); key(o,'hide_render',False,t0)
    for f in range(t0,min(152,t0+int(ts*30)+3)):
        t=min(ts,(f-t0)/30); key(o,'location',(x+vx*t,y0+vy*t,.02+vz*t-4.9*t*t),f); key(o,'rotation_euler',(w*t,w*.7*t,0),f)
dg=mal('dag',(.05,.055,.085),1); izgara('dag',np.linspace(-1500,1500,500),np.linspace(900,1300,50),lambda X,Y:-20+np.clip((Y-900)/250,0,1)*(150*fbm(X,Y*.2,21,6,.004,.5)+14),dg)
w=gok(3,SUNR:=4,.2,True,2.0); sk=[n for n in w.node_tree.nodes if n.type=='TEX_SKY'][0]
for f in (0,150): sk.sun_elevation=math.radians(1.8+3.2*f/150); sk.keyframe_insert('sun_elevation',frame=f)
isik('AREA',(-5,-7,6),(0,0,2.8),520,(1,.84,.64),4); isik('AREA',(6,-6,3),(0,0,2.8),110,(.8,.87,1),3)
LC=bpy.data.collections.new('parilti')
for o in [*gr.children_recursive,*[o for o in bpy.data.objects if o.name.startswith(('harf','yuz')) and o.data.materials[0].name!='yazi']]: LC.objects.link(o)
sp=isik('AREA',(-9,-5,5),(0,0,3),0,(1,.94,.82),1); sp.data.shape='RECTANGLE'; sp.data.size=.55; sp.data.size_y=9
try: sp.light_linking.receiver_collection=LC
except Exception as e: print('baglama',e)
for f in range(104,142):
    t=(f-106)/32; x=-7.6+15.2*t; sp.location=(x,-3.2,3.6); R=(Vector((x*.8,0,3.6))-sp.location).to_track_quat('-Z','Y').to_matrix(); from mathutils import Matrix as Mx; sp.rotation_euler=(R@Mx.Rotation(-.45,3,'Z')).to_euler(); sp.data.energy=330*math.sin(math.pi*kis(t))**.6
    sp.keyframe_insert('location',frame=f); sp.keyframe_insert('rotation_euler',frame=f); sp.data.keyframe_insert('energy',frame=f)
cam=kam((0,-6,.3),(0,0,1),35,7,6); CP=[]
def kamera(f):
    t=ara((f+6)/68); s=f/150; p=Vector((-1.55+.45*t+.25*s,-7.5-3.65*t,.34+.18*t+.14*s)); h=Vector((.05,0,1.3+2.0*t+.05*s+.75*math.sin(math.pi*t))); return p,h
for f in range(-1,152):
    p,h=kamera(f); cam.location=p; cam.rotation_euler=(h-p).to_track_quat('-Z','Y').to_euler(); cam.data.dof.focus_distance=(h-p).length*.985
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f); cam.data.dof.keyframe_insert('focus_distance',frame=f)
from bpy_extras.object_utils import world_to_camera_view as wc
if not A[3:]:
    for f in range(150):
        sc.frame_set(f); e=math.radians(1.8+3.2*f/150); q=lambda P:list(wc(sc,cam,Vector(P))); CP.append({'gunes':q((9000*math.sin(math.radians(SUNR))*math.cos(e),9000*math.cos(math.radians(SUNR))*math.cos(e),9000*math.sin(e))),'g':[q((x,-.2,0)) for x in (-2.5,0,2.5)],'g1':q((0,-.2,1))})
    json.dump(CP,open(os.path.join(KOK,KLS,'kamera.json'),'w'))
    try: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(KOK,'logo-filmi.blend'))
    except Exception as e: print(e)
for f in SEC:
    yo=os.path.join(KOK,KLS,f'{f:04d}.jpg')
    if not A[3:] and os.path.exists(yo): continue
    t1=time.time(); sc.frame_set(f); sc.render.filepath=yo; bpy.ops.render.render(write_still=True); print('KARE',f,round(time.time()-t1,1),flush=True)
