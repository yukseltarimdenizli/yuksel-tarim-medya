# 4. sahne: yuzeyde filiz buyur. filiz.py zemin|bitki <genislik> <ornek> [kareler]
import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
MOD,GW,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); KL='/home/claude/film/final/tohum/'; sc=yeni(GW,GW*16//9,ORN); sc.cycles.adaptive_threshold=.015; sc.render.image_settings.file_format='PNG'
kis=lambda x:max(0.,min(1.,x)); yum=lambda t:(lambda q:q*q*(3-2*q))(kis(t)); cik=lambda t:1-(1-kis(t))**3
tp=toprak(1,900,60); y=yesil()
h=lambda X,Y: .012*fbm(X,Y,3,8,22,.55)+.006*fbm(X,Y,5,5,90,.6)+.007*np.exp(-(X**2+Y**2)/.0004)
def isiklar(): gok(6,13,.15,True,1.6); isik('AREA',(-.25,-.3,.25),(0,0,.03),.50,(.75,.85,1),.25); isik('AREA',(.14,.35,.12),(0,0,.03),.60,(1,.62,.3),.08); isik('AREA',(.22,-.25,.06),(0,0,.02),.16,(1,.80,.58),.12)
kam((.02,-.245,.040),(.004,0,.040),55,4.0,.243)
if MOD=='zemin':
    izgara('z',np.linspace(-.35,.35,1400),np.linspace(-.16,.9,1700),h,tp)
    kesekler(tp,3200,lambda r:(r.gauss(0,.13),r.uniform(-.13,.6),.008+r.uniform(-.003,.004)),lambda r:r.choice([.0012,.002,.003,.004,.0065,.009])*r.uniform(.7,1.3))
    yz=yesil(); yz.node_tree.nodes['Mix Shader'].inputs[0].default_value=.22; rb=random.Random(6)
    for sx in np.arange(-.60,.61,.10):
        for yy in np.arange(.13,.88,.05):
            if abs(sx)<.02 and yy<.2: continue
            x=sx+rb.gauss(0,.006)+.01; yq=yy+rb.uniform(-.012,.012); boy=rb.uniform(.030,.045)
            for q in range(3): a=rb.uniform(0,6.28); yaprak((x,yq,.004),(math.cos(a),math.sin(a)*.5,0),boy*(1-.1*q),.0021,yz,.30+.15*q,8)
    isiklar(); sc.render.filepath=KL+('fzemin.png' if GW>800 else 'fzemin_k.png'); bpy.ops.render.render(write_still=True); sys.exit()
SEC=[int(x) for x in sys.argv[4:]] if '-' not in sys.argv[4] else list(range(*[int(v)+i for i,v in enumerate(sys.argv[4].split('-'))])); os.makedirs(KL+'f',exist_ok=True)
sc.camera.data.dof.use_dof=False; sc.render.use_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=.24,.92,.33,.76; sc.cycles.use_adaptive_sampling=False; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True; isiklar()
izgara('z',np.linspace(-.05,.05,160),np.linspace(-.05,.08,160),h,tp); g=bpy.context.scene.collection.all_objects['z']; g.is_shadow_catcher=True
kesekler(tp,26,lambda r:(lambda a,q:(q*math.cos(a),q*math.sin(a)*.8-.0006,.0174+r.uniform(-.0008,.0005)))(r.uniform(0,6.28),r.uniform(.0024,.0062)),lambda r:r.uniform(.0008,.0022),31)
Z0=float(h(np.array([[0.]]),np.array([[0.]]))[0,0])
def damar(m): # yaprak boyunca ince damar
    t=m.node_tree; b=t.nodes['Principled BSDF']; uv=t.nodes.new('ShaderNodeAttribute'); uv.attribute_name='en'; w=t.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=5.5; w.inputs['Distortion'].default_value=.4; cx=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(uv.outputs['Fac'],cx.inputs[0]); t.links.new(cx.outputs[0],w.inputs[0]); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.8; u.inputs['Distance'].default_value=.0004; t.links.new(w.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
damar(y); y.node_tree.nodes['Mix Shader'].inputs[0].default_value=.60; [setattr(n_.inputs[0],'default_value',(.50,.88,.12,1)) for n_ in y.node_tree.nodes if n_.bl_idname=='ShaderNodeBsdfTranslucent']
RS=.00175
def serit(yon,boy,en,egri,don,acil,z1,n=64,m=14):
    """bugday yapragi: dipte sapi sarar (kin), sonra ayrilip acilir, ucta sarkar"""
    d=Vector((math.cos(yon),math.sin(yon),0)); yan=Vector((-d.y,d.x,0)); V=[];F=[];EN=[]; p=Vector((0,0,z1))+d*RS*1.04; ac=math.radians(90); ds=boy/n
    for i in range(n+1):
        t=i/n; k=math.exp(-(t*boy/.0085)**2); w=(.0044*k+en*(1-k))*max(0,1-t**2.4)**.8*min(1,boy/.012); f0=2.45*k+(1-k)*(.34+1.5*(1-acil)*(1-t*.5)); R_=w/f0
        bur=don*t*t; T_=(d*math.cos(ac)+Vector((0,0,1))*math.sin(ac)).normalized(); N0=T_.cross(yan).normalized(); yn=(yan*math.cos(bur)+N0*math.sin(bur)).normalized(); N_=T_.cross(yn).normalized()
        for j in range(m+1):
            s=(j/m-.5)*2; f=s*f0; V.append(tuple(p+yn*(R_*math.sin(f))+N_*(R_*(1-math.cos(f))))); EN.append(s)
        p=p+T_*ds; ac-=math.radians(egri)*(1-k)*(.35+2.0*t*t)/n
    for i in range(n):
        for j in range(m): a=i*(m+1)+j; F.append((a,a+1,a+m+2,a+m+1))
    o=nesne('YP',V,F,y); at=o.data.attributes.new('en','FLOAT','POINT'); at.data.foreach_set('value',EN); q=o.modifiers.new('so','SOLIDIFY'); q.thickness=.00016; q.offset=0; return o
def sapcik(boy,r0,z1):
    V=[];F=[];n=40;m=28
    for i in range(n+1):
        t=i/n; rr=r0*(1-.25*t)*(min(1,(1-t)*boy/.011))**.5 if t<1 else 1e-5
        for j in range(m): a=2*math.pi*j/m; V.append((rr*math.cos(a)+.0004*math.sin(t*3),rr*.9*math.sin(a),z1-.006+t*boy))
    for i in range(n):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    o=nesne('YP',V,F,y); at=o.data.attributes.new('en','FLOAT','POINT'); at.data.foreach_set('value',[0.]*len(V)); return o
for f in SEC:
    for o in [o for o in bpy.data.objects if o.name.startswith('YP')]: bpy.data.objects.remove(o)
    b=lambda a,s:yum((f-a)/s)
    sapcik(.0085+.0125*b(-30,75),.00172,Z0)
    sal=.05*math.sin(f*.075)+.03*math.sin(f*.13+1)
    for yon,a,s,boy,en,eg,dn in ((.22,2,112,.070,.0035,76,.5),(2.75,16,112,.063,.0033,84,-.6),(1.75,38,104,.058,.0030,34,.3),(4.3,62,84,.036,.0024,26,-.2)):
        q=b(a-12,s); 
        if q<=.02: continue
        serit(yon+sal*.3,boy*q+.001,en*(.45+.55*q),eg*q**1.6*(1+sal*.6),dn*q,b(a+6,s*.8),Z0-.004+a*.00006)
    sc.render.filepath=KL+f'f/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('KARE',f,flush=True)
