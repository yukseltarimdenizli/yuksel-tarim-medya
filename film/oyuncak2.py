import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(640 if q else 1280,360 if q else 720,24 if q else 120)
# ahsap masa
ah=bpy.data.materials.new('ah'); ah.use_nodes=True; t=ah.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.42; g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3,38,38); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=10; n.inputs['Distortion'].default_value=.7; r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.75; r.color_ramp.elements[0].color=(.07,.028,.01,1); r.color_ramp.elements[1].color=(.34,.17,.07,1); u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.002
t.links.new(g.outputs['Position'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs[0]); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color']); t.links.new(n.outputs[0],u.inputs['Height']); t.links.new(u.outputs[0],b.inputs['Normal'])
for k in range(-6,9): kutu((0,k*.105,-.02),(2.4,.1025,.04),ah,.003)
# masaya dokulmus toprak + minik cizgiler
tp=toprak(1,500,40)
def h(X,Y):
    d=np.sqrt((X*.75-.0)**2+((Y-.02)*1.25)**2); m=np.clip((.235+.05*(fbm(X,Y,4,5,14)-.5)*2-d)/.05,0,1); return -.004+m*(.0075+.0075*np.abs(np.sin((Y+.02)*math.pi/.026))**.9+.008*fbm(X,Y,3,8,60,.6))
izgara('t',np.linspace(-.42,.42,1100),np.linspace(-.3,.32,800),h,tp)
kesekler(tp,1700,lambda r:(lambda a,d:(math.cos(a)*d/.75,math.sin(a)*d/1.25+.02,.003 if d>.23 else .013))(r.uniform(0,6.28),abs(r.gauss(.15,.075))),lambda r:r.choice([.0012,.0016,.0025,.004])*r.uniform(.7,1.3),3)
mv=mal('mavi',(.012,.13,.55),.28,0,(.02,.2,.68),30,.05,150,coat=.7); sy=mal('siyah',(.012,.012,.013),.6,0,(.03,.03,.03),60,.2,200); gr=mal('gri',(.5,.5,.5),.35,.7); kr=mal('kirmizi',(.6,.02,.015),.3,coat=.6); sr=mal('far',(1,.85,.5),.2,emis=(1,.8,.4),eguc=1.2)
z=.012
def par(o): o.location.z+=z; o.parent=E; return o
E=bpy.data.objects.new('E',None); bpy.context.collection.objects.link(E)
R=math.pi/2
par(kutu((.052,0,.058),(.088,.042,.036),mv,.009)); par(kutu((.052,0,.079),(.08,.03,.012),mv,.006)); par(kutu((-.005,0,.046),(.13,.03,.018),sy,.004)); par(kutu((-.028,0,.052),(.05,.05,.02),mv,.006))
par(kutu((.0965,0,.056),(.003,.034,.028),sy,.002)); 
for i in range(5): par(kutu((.0985,0,.046+i*.005),(.0015,.03,.0014),gr,.0004))
for s in (-1,1): par(silindir((.098,s*.0125,.072),.0045,.004,sr,(0,R,0),.0008,24))
# kabin
for x in (-.052,-.004):
    for s in (-1,1): par(kutu((x,s*.0235,.095),(.0035,.0035,.072),mv,.001))
par(kutu((-.028,0,.133),(.062,.057,.007),mv,.0035)); par(kutu((-.034,0,.072),(.022,.026,.006),sy,.003)); par(kutu((-.046,0,.084),(.005,.026,.022),sy,.002,(0,-.15,0)))
par(silindir((-.006,0,.083),.0012,.02,sy,(0,-.7,0),0)); bpy.ops.mesh.primitive_torus_add(major_radius=.0085,minor_radius=.0013,location=(-.012,0,.09),rotation=(0,-.7,0)); o=bpy.context.object; o.data.materials.append(sy); bpy.ops.object.shade_smooth(); par(o)
par(silindir((.05,.016,.1),.0028,.05,sy)); par(silindir((.05,.016,.127),.0034,.006,gr))
def teker(x,y,r,w):
    bpy.ops.mesh.primitive_torus_add(major_radius=r-w*.42,minor_radius=w*.5,location=(x,y,r),rotation=(R,0,0),major_segments=80,minor_segments=24); o=bpy.context.object; o.scale=(1,1,1.05); o.data.materials.append(sy); bpy.ops.object.shade_smooth(); par(o)
    s=1 if y>0 else -1; par(silindir((x,y,r),r-w*.62,w*.7,kr,(R,0,0),.002)); par(silindir((x,y+s*w*.36,r),r*.2,.004,gr,(R,0,0),.001,32))
    nn=int(22*r/.035)
    for i in range(nn):
        for ss in (-1,1):
            a=(i+.25*ss)*2*math.pi/nn; k=kutu((x+math.cos(a)*(r+.0002),y+ss*w*.22,r+math.sin(a)*(r+.0002)),(.0042,w*.42,.0028),sy,.0008,(0,-a+R,0)); k.rotation_euler=(0,-a+R,ss*.45); par(k)
for s in (-1,1):
    teker(-.028,s*.042,.037,.021); teker(.076,s*.033,.0225,.015); par(kutu((-.028,s*.041,.082),(.052,.022,.004),mv,.0018))
par(silindir((-.028,0,.037),.004,.08,gr,(R,0,0),0)); par(silindir((.076,0,.0225),.003,.066,gr,(R,0,0),0))
# oyuncak pulluk
par(kutu((-.075,0,.03),(.05,.006,.006),kr,.001)); par(kutu((-.112,0,.032),(.007,.07,.007),kr,.001,(0,0,.5)))
for i in range(3):
    x=-.122+i*.011; y0=-.024+i*.024; par(kutu((x,y0,.02),(.005,.005,.026),kr,.001,(0,.25,0))); o=kutu((x+.003,y0,.007),(.022,.002,.014),gr,.0008,(.35,0,.6)); par(o)
E.rotation_euler=(0,0,math.radians(-28)); E.location=(.02,.01,0)
duz((.012,.014,.02),1)
# pencere isigi + arkada bokeh
isik('AREA',(-1.1,.9,.75),(0,0,.04),15,(1,.72,.42),.45); isik('AREA',(.8,-.7,.7),(0,0,.05),5,(.75,.85,1),.9); isik('AREA',(.55,-.25,.32),(0,0,.05),3.2,(1,.82,.6),.25); isik('AREA',(.5,1.2,.5),(0,0,.05),6,(1,.8,.6),.4)
rr=random.Random(3)
for i in range(26):
    e=mal('bk',(0,0,0),1,emis=rr.choice([(1,.62,.25),(1,.75,.4),(1,.5,.2)]),eguc=rr.uniform(2,9)); bpy.ops.mesh.primitive_uv_sphere_add(radius=rr.uniform(.008,.016),location=(rr.uniform(-2.2,.6),rr.uniform(1.7,2.6),rr.uniform(-.1,.42))); bpy.context.object.data.materials.append(e)
kam((-.27,-.25,.075),(-.055,.02,.03),46,3.2,.31); ciz('oyuncak2')
