# filizden basak, basaktan logo oku (seffaf + golge). basak3b.py <genislik> <ornek> <kareler>
import sys,os,json; sys.path.insert(0,'/home/claude/film/logo5'); from ortak import *
W=int(sys.argv[1]); ORN=int(sys.argv[2]); a=sys.argv[3:]; SEC=[int(x) for x in a] if '-' not in a[0] else list(range(int(a[0].split('-')[0]),int(a[0].split('-')[1])+1)); D=json.load(open('/home/claude/film/sb/yz/basak.json')); os.makedirs('/home/claude/film/final/basak/b',exist_ok=True)
sc=yeni(W,W*16//9,ORN); sc.cycles.device='CPU'; sc.render.use_persistent_data=True; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.cycles.max_bounces=4
pt,h=30.,7.; c=kam((0,0,h),(0,math.cos(math.radians(pt))*10,h-math.sin(math.radians(pt))*10),18); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=24; c.data.lens=12/math.tan(math.radians(35))
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,20,0)); bpy.context.object.is_shadow_catcher=True
su=isik('SUN',(0,0,0),(-.86,.22,-.50),4,(1,.88,.70),.7); su.data.energy=3.4; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.85
E_=cr.color_ramp.elements; E_[0].color=(.20,.15,.10,1); E_[1].color=(.25,.45,.85,1)
for p_,c_ in ((.48,(.42,.33,.22,1)),(.53,(1.5,1.25,.95,1)),(.68,(.55,.75,1.05,1))): e_=E_.new(p_); e_.color=c_
kis=lambda x:max(0.,min(1.,x)); cik=lambda t:1-(1-kis(t))**3; yum=lambda t:(lambda q:q*q*(3-2*q))(kis(t)); yay=lambda t,g=1.4:1+(g+1)*(kis(t)-1)**3+g*(kis(t)-1)**2
# olgunlasan malzeme: yesil -> altin
def olgun(ad,y1,y2,altin,puruz=.27):
    m=bpy.data.materials.new(ad); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=puruz; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; g=t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],n.inputs['Vector'])
    r=t.nodes.new('ShaderNodeMix'); r.data_type='RGBA'; r.inputs[6].default_value=(*y1,1); r.inputs[7].default_value=(*y2,1); t.links.new(n.outputs[0],r.inputs[0]); k=t.nodes.new('ShaderNodeMix'); k.data_type='RGBA'; k.inputs[7].default_value=(*altin,1); t.links.new(r.outputs[2],k.inputs[6]); v=t.nodes.new('ShaderNodeValue'); t.links.new(v.outputs[0],k.inputs[0]); t.links.new(k.outputs[2],b.inputs['Base Color']); mm=t.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=.9; t.links.new(v.outputs[0],mm.inputs[0]); t.links.new(mm.outputs[0],b.inputs['Metallic']); return m,v
AL=(.74,.37,.045); MY=[olgun(f'y{i}',(.07,.26,.02),(.20,.46,.05),AL) for i in range(9)]; al=mal('altin',(.86,.47,.075),.21,.92)
GX,GY,GS=-2.13,7.62,1.10; k=.0146; KX,KY=211,-312
gr=bpy.data.objects.new('g',None); bpy.context.collection.objects.link(gr); gr.location=(GX,GY,-.06); gr.scale=(GS,)*3; gr.rotation_euler=(-.30,0,0)
def egri(ad,Ps,m,ex,bv,off=0,pv=(0,0)):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=4; c.offset=off
    for P in Ps:
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=((p[0]-KX)*k-pv[0],(p[1]-KY)*k-pv[1],0,1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.parent=gr; o.location=(pv[0],0,pv[1]); return o
def ip(ad,P,m,r,uc=.1):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; c.use_fill_caps=True; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=True; s.order_u=4
    for i,p in enumerate(P): s.points[i].co=((p[0]-KX)*k,p[2] if len(p)>2 else 0,(p[1]-KY)*k,1); s.points[i].radius=1-(1-uc)*i/(len(P)-1)
    c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); o.parent=gr; return o
NZ=np.load('/home/claude/film/sb/yz/ag.npz')
def agn(ad,anh,m,pv=(0,0)):
    V=NZ[anh+'_v'];F=NZ[anh+'_f'];n=int(NZ[anh+'_n']); q=np.c_[(V[:,0]-KX)*k-pv[0],-V[:,2]*k-.01*(1),(V[:,1]-KY)*k-pv[1]]; r_=q.copy(); r_[:,1]=V[:,2]*k*.8+.01; N=len(q); K=[(i,i+N,(i+1)%n+N,(i+1)%n) for i in range(n)]
    o=nesne(ad,np.r_[q,r_],[*map(tuple,F),*[tuple(x[::-1]+N) for x in F],*K],m); o.parent=gr; o.location=(pv[0],0,pv[1]); return o
YP=[(tuple(NZ[f'y{i}_p']),tuple(NZ[f'y{i}_u']),i) for i in range(7)]; BL=[]
for i,(b,u,P) in enumerate(YP):
    pv=((b[0]-KX)*k,(b[1]-KY)*k); o=agn(f'yp{i}',f'y{i}',MY[i%9][0],pv); L=math.hypot(u[0]-b[0],u[1]-b[1]); a=[]
    if L>50:
        d=((u[0]-b[0])/L,(u[1]-b[1])/L)
        for q in (-.10,.12): a.append(ip(f'kl{i}',[(u[0]-d[0]*6,u[1]-d[1]*6),(u[0]+d[0]*22+q*20,u[1]+d[1]*24),(u[0]+d[0]*46+q*62,u[1]+d[1]*50+4)],MY[i%9][0],.014,.15))
    BL.append((o,a,L))
SP=ip('govde',[(211,-318),(214,-285),(226,-240),(250,-190),(280,-140),(310,-100),(335,-66)],MY[8][0],.055,.35)
OK=[agn(f'ok{i:02d}',f'o{i}',al) for i in range(len(D['ok']))]
tp=toprak(1,60,3) if 'toprak' in globals() else mal('tp',(.16,.11,.07),.95); once=set(bpy.data.objects); kesekler(tp,110,lambda r:(0,0,-5),lambda r:.014+.042*r.random()**2,9); U=[o for o in bpy.data.objects if o not in once]; r=random.Random(3); UB=[(r.gauss(0,.42),r.gauss(.25,.38),r.uniform(.8,2.5),r.randint(0,7) if i<70 else r.randint(56,64),r.uniform(2,9),r.gauss(0,.15),r.gauss(.03,.09)) for i,_ in enumerate(U)]
sc.render.use_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=.0,1.,.33,.86
for f in SEC:
    # govde
    g=SP.data; g.bevel_factor_end=max(.001,yum(f/30)); ince=1-yum((f-60)/18); g.bevel_depth=.055*max(.001,ince); SP.hide_render=ince<=.01
    ol=lambda i:yum((f-38-i*2.2)/20)
    for i in range(9): MY[i][1].outputs[0].default_value=ol(min(i,8))
    for i,(o,a,L) in enumerate(BL):
        b=(9+i*4.0) if L>50 else 74; t=(f-b)/15; s=max(.001,yay(t)); o.hide_render=t<=0; o.scale=(s,s,s); o.rotation_euler=(0,.7*(1-cik(t)),0)
        for q in a: e=yum((f-b-9)/10)*(1-yum((f-60)/16)); q.hide_render=e<.02; q.data.bevel_factor_end=max(.001,e)
    j=int((yum((f-58)/34)*.85+kis((f-58)/34)*.15)*34)-1
    for i,o in enumerate(OK): o.hide_render=(i!=j)
    sal=.05*math.exp(-max(0,f-60)/22)*math.sin(f*.16)+.035*math.exp(-max(0,f-92)/7)*math.sin((f-92)*.7)*(f>=92); gr.rotation_euler=(-.30,sal,0)
    for o,(vx,vy,vz,t0,w,x0,y0) in zip(U,UB):
        t=(f-t0)/30; ts=vz/4.9; o.hide_render=t<0; q=min(max(t,0),ts); o.location=(GX+x0+vx*q,GY+.05+y0+vy*q,.02+vz*q-4.9*q*q); o.rotation_euler=(w*q,w*.7*q,0)
    sc.render.filepath=f'/home/claude/film/final/basak/b/{f:04d}.png'; bpy.ops.render.render(write_still=True)
