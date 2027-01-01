# 3. sahne: toprak kesiti (zemin) + tohum/kok/filiz (kare kare, seffaf). sahne.py zemin|bitki <genislik> <ornek> [kareler]
import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
MOD,GW,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); KL='/home/claude/film/final/tohum/'; sc=yeni(GW,GW*16//9,ORN); sc.cycles.adaptive_threshold=.015
kis=lambda x:max(0.,min(1.,x)); yum=lambda t:(lambda q:q*q*(3-2*q))(kis(t)); cik=lambda t:1-(1-kis(t))**3
z0=-.115
def isiklar():
    gok(7,10,.22,True,1.4); isik('AREA',(.06,-.45,.02),(0,0,-.11),1.5,(1,.80,.55),.12); isik('AREA',(-.35,-.3,.1),(0,0,-.08),1.3,(.62,.76,1),.2); isik('SPOT',(0,-.14,.06),(0,-.012,z0),1.9,(1,.80,.45),.01,38)
kam((.0,-.60,-.052),(0,0,-.060),42,5,.586)
tp=toprak(1,350,28); tk=mal('koyu',(.026,.0145,.009),.95,0,(.092,.050,.028),30,1,350)
if MOD=='zemin':
    def duv(X,Z):
        oyuk=.022*np.exp(-(((X)/.040)**2+((Z-z0)/.026)**2)**2); return -.018*fbm(X,Z,4,8,18,.58)-.006*fbm(X,Z,8,5,120,.6)+oyuk+.01
    izgara('d',np.linspace(-.3,.3,1700),np.linspace(-.36,.004,1000),duv,tk,'y')
    izgara('u',np.linspace(-1.2,1.2,800),np.linspace(-.010,3,800),lambda X,Y:.012*fbm(X,Y,3,8,16,.55)-.002,tp)
    kesekler(tp,1500,lambda r:(r.uniform(-.28,.28),r.uniform(-.014,.25),.004),lambda r:r.choice([.0015,.0025,.004,.0065])*r.uniform(.7,1.2),2)
    kesekler(tk,2600,lambda r:(r.uniform(-.28,.28),-.004+r.uniform(-.004,.006),r.uniform(-.33,.002)),lambda r:r.choice([.001,.0015,.002,.003,.0048])*r.uniform(.7,1.4),5)
    ts=mal('tas',(.105,.082,.064),.72,0,(.15,.125,.10),90,.2,500); kesekler(ts,30,lambda r:(r.choice([-1,1])*r.uniform(.045,.27),.004,r.uniform(-.32,-.02)),lambda r:r.uniform(.003,.009),9)
    # saman kirintilari
    sm=mal('saman',(.27,.185,.085),.8,0,(.36,.26,.13),200); r=random.Random(12)
    for i in range(20):
        x,zz,a,L=r.uniform(-.27,.27),r.uniform(-.14,-.004),r.uniform(-.9,.9),r.uniform(.005,.016)
        if abs(x)<.02: continue
        boru('sm',[(x,-.0085,zz),(x+L*.5*math.cos(a),-.0095+r.uniform(-.002,.002),zz+L*.5*math.sin(a)+.001),(x+L*math.cos(a),-.008,zz+L*math.sin(a))],r.uniform(.0003,.0007),sm,.7)
    isiklar(); sc.render.image_settings.file_format='PNG'; sc.render.filepath=KL+('zemin.png' if GW>800 else 'zemin_k.png'); bpy.ops.render.render(write_still=True); sys.exit()
# ---------------- bitki
SEC=[int(x) for x in sys.argv[4:]] if '-' not in sys.argv[4] else list(range(*[int(v)+i for i,v in enumerate(sys.argv[4].split('-'))])); os.makedirs(KL+'b',exist_ok=True)
sc.camera.data.dof.use_dof=False; sc.render.use_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=.16,.86,.09,.74; sc.cycles.use_adaptive_sampling=False; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True; isiklar()
# zemin yansimasi icin kameraya gorunmeyen toprak duvari (renk sekmesi)
bpy.ops.mesh.primitive_plane_add(size=.7,location=(0,.03,-.17),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(tk); o.visible_camera=False
# bugday tanesi: uzun, karni oluklu, ucu tuylu
th=mal('bugday',(.46,.235,.070),.46,0,(.66,.40,.15),240,.22,900,sss=.12)
def tane(acik=0):
    n,m=96,64; V=[];F=[]
    for i in range(n+1):
        u=i/n; x=-1+2*u; R=math.sqrt(max(0,1-x*x))**.86*(1-.10*x)
        for j in range(m):
            a=2*math.pi*j/m; cy=math.cos(a); sy=math.sin(a); ol=math.exp(-((a-math.pi/2+math.pi)%(2*math.pi)-math.pi)**2/.045)*.26*(1-x**6); rr=R*(1-ol); e=.012*math.sin(a*9+x*3)*R
            V.append((x*1.0,cy*(.46*rr+e),sy*(.43*rr+e)))
    for i in range(n):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    return nesne('tane',V,F,th)
T=tane(); T.scale=(.0135,)*3; T.location=(0,-.013,z0); T.rotation_euler=(math.radians(-62),math.radians(-72),math.radians(4))
r=random.Random(5); sc_=mal('tuy',(.72,.55,.30),.7)
dirY=T.rotation_euler.to_matrix()@Vector((1,0,0))
if dirY.z<0: dirY=-dirY
ALT=Vector((0,-.013,z0))-dirY*.0125; UST=Vector((0,-.013,z0))+dirY*.0125
for i in range(40):
    d=(dirY+Vector((r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(-.2,.3)))).normalized(); p=UST+Vector((r.uniform(-.0012,.0012),r.uniform(-.0012,.0012),-.0008)); boru('ty',[p,p+d*.0012,p+d*.0026+Vector((0,0,-.0002))],.00005,sc_,.3)
kk=mal('kok',(.80,.72,.58),.48,0,(.90,.84,.72),300,.15,900,sss=.25); tl=mal('tuykok',(.88,.84,.74),.6,sss=.3)
KOK=[] # (egri, baslangic, sure)
def kokyap(P0,ac,boy,yar,t0,sure,d=0,ad=10):
    P=[Vector(P0)]; aci=ac
    for i in range(ad):
        aci+=r.gauss(0,.17)+(-math.pi/2-aci)*.05; P.append(P[-1]+Vector((math.cos(aci)*boy/ad,r.uniform(-.0009,.0009),math.sin(aci)*boy/ad)))
    c=boru('k',P,yar,kk,.28); KOK.append((c,t0,sure,yar))
    if d<2:
        for i in range(2,ad-1):
            if r.random()<(.85 if d==0 else .5): kokyap(P[i],aci*0+ac+r.choice([-1,1])*r.uniform(.5,1.05),boy*r.uniform(.22,.38),yar*.48,t0+sure*(i/ad)*.9+3,sure*.5,d+1,6)
for a,b,t0 in ((-1.62,.125,34),(-2.15,.105,40),(-1.05,.108,42),(-2.62,.080,50),(-.55,.082,52)): kokyap(ALT+Vector((0,0,.0008)),a,b,.00078,t0,62)
# sap: taneden yuzeye; uc sivri koleoptil
ys=yesil(); sp=bpy.data.materials.new('sap'); sp.use_nodes=True; t=sp.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.36; b.inputs['Subsurface Weight'].default_value=.35; b.inputs['Subsurface Radius'].default_value=(.002,.003,.001); g=t.nodes.new('ShaderNodeNewGeometry'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); mr=t.nodes.new('ShaderNodeMapRange'); cr=t.nodes.new('ShaderNodeValToRGB'); mr.inputs[1].default_value=z0; mr.inputs[2].default_value=.01
cr.color_ramp.elements[0].color=(.82,.80,.60,1); cr.color_ramp.elements[1].color=(.24,.50,.09,1); e=cr.color_ramp.elements.new(.72); e.color=(.66,.74,.36,1); t.links.new(g.outputs['Position'],sx.inputs[0]); t.links.new(sx.outputs[2],mr.inputs[0]); t.links.new(mr.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],b.inputs['Base Color'])
YOL=[ALT+Vector((.0016,-.0042,.0015)),ALT+Vector((.0042,-.0048,.008)),Vector((.0062,-.0165,z0+.010)),Vector((.0050,-.0165,z0+.028)),Vector((.0010,-.016,z0+.050)),Vector((-.0012,-.0155,z0+.074)),Vector((.0006,-.015,z0+.096)),Vector((.0004,-.0145,-.002)),Vector((0,-.014,.014)),Vector((.0003,-.014,.034))]
def yolnokta(n=240):
    c=bpy.data.curves.new('x','CURVE'); c.dimensions='3D'; c.resolution_u=40; s=c.splines.new('NURBS'); s.points.add(len(YOL)-1); s.use_endpoint_u=True; s.order_u=4
    for i,p in enumerate(YOL): s.points[i].co=(*p,1)
    o=bpy.data.objects.new('x',c); me=o.to_mesh(); P=np.array([v.co[:] for v in me.vertices]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,d[-1],n); return np.c_[[np.interp(q,d,P[:,k]) for k in range(3)]].T,d[-1]
YN,YL=yolnokta()
def sap(u):
    """u: 0..1 boy"""
    n=max(3,int(u*200)); q=np.linspace(0,u*(len(YN)-1),n); P=np.c_[[np.interp(q,np.arange(len(YN)),YN[:,k]) for k in range(3)]].T; m=24; V=[];F=[]; L=u*YL; kal=.00155*min(1,.35+u*2.2)
    for i in range(n):
        d=P[min(i+1,n-1)]-P[max(i-1,0)]; d=Vector(d).normalized(); a=d.cross(Vector((0,1,0))).normalized(); b_=d.cross(a); s=(n-1-i)/(n-1)*L; rr=kal*min(1,(s/.0085))**.55*(1-.12*i/n) if s>0 else .00001
        for j in range(m): w=2*math.pi*j/m; V.append(tuple(Vector(P[i])+a*rr*math.cos(w)+b_*rr*math.sin(w)*.86))
    for i in range(n-1):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    return nesne('SP',V,F,sp),P[-1]
# yuzeyi yaran topaklar
once=set(bpy.data.objects); kesekler(tp,26,lambda r:(0,0,0),lambda r:r.uniform(.0016,.0046),21); TOP=[o for o in bpy.data.objects if o not in once]; r2=random.Random(8); TB=[(r2.gauss(0,.0062),-.0175+r2.uniform(-.002,.004),.0005+r2.uniform(-.002,.0022),r2.uniform(.5,1.2)) for _ in TOP]
def zaman(f):
    u=.90*yum((f-44)/70)**1.05 if f>44 else 0; return u+.10*yum((f-100)/24)
uc=[]
import json
if SEC==[999]:
    for f in range(0,125):
        u=zaman(f); p=YN[min(len(YN)-1,int(u*(len(YN)-1)))] if u>0 else np.array([0,-.013,z0]); from bpy_extras.object_utils import world_to_camera_view as W2; bpy.context.view_layer.update(); v=W2(sc,sc.camera,Vector(p)); uc.append((v.x,1-v.y))
    v=W2(sc,sc.camera,Vector((0,-.013,z0))); json.dump({'uc':uc,'tohum':(v.x,1-v.y),'yuzey':(lambda v:(v.x,1-v.y))(W2(sc,sc.camera,Vector((0,-.012,0))))},open(KL+'uc.json','w')); print(v,uc[0],uc[120]); sys.exit()
for f in SEC:
    for c,t0,sr_,yr in KOK:
        q=cik((f-t0)/sr_)*.35+.65*kis((f-t0)/sr_); c.hide_render=q<=.004; c.data.bevel_factor_end=max(.005,q); c.data.bevel_depth=yr*(.55+.45*kis((f-t0)/sr_*1.3))
    sis=yum((f-8)/50); T.scale=(.0135*(1+.03*sis),.0135*(1+.13*sis),.0135*(1+.13*sis))
    for o in [o for o in bpy.data.objects if o.name.startswith('SP')]: bpy.data.objects.remove(o)
    u=zaman(f); tip=None
    if u>.01: _,tip=sap(u)
    tz=tip[2] if tip is not None else -1; it=yum((tz+.012)/.016)
    for o,(x,y,z,s) in zip(TOP,TB): k_=math.exp(-(x/.006)**2); o.location=(x+math.copysign(.0052*it*k_,x),y-.0015*it*k_,z+.0034*it*k_-.0015*yum((tz-.006)/.02)*k_); o.rotation_euler=(x*900+it*.5,it*math.copysign(.9,x)*k_+x*400,x*200)
    sc.render.filepath=KL+f'b/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('KARE',f,flush=True)
