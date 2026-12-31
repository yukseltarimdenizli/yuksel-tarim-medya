import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(486,864,36)
tp=toprak(1,900,60)
h=lambda X,Y: .012*fbm(X,Y,3,8,22,.55)+.006*fbm(X,Y,5,5,90,.6)-.035*np.exp(-((X)**2+(Y)**2)/.0006)*0+.007*np.exp(-(X**2+Y**2)/.0004)
izgara('z',np.linspace(-.35,.35,900),np.linspace(-.12,.9,1100),h,tp)
kesekler(tp,2600,lambda r:(r.gauss(0,.13),r.uniform(-.1,.6),.008+r.uniform(-.003,.004)),lambda r:r.choice([.0015,.002,.003,.004,.0065,.009])*r.uniform(.7,1.3))
y=yesil(); 
boru('sap',[(0,0,-.005),(.0006,0,.01),(-.0002,0,.013),(0,0,.018)],.0019,y,.6)
yaprak((0,0,.012),(.8,-.75,0),.052,.0036,y,.62); yaprak((0,0,.016),(-.85,-.55,0),.047,.0034,y,.55); yaprak((0,0,.02),(-.35,.9,0),.043,.0028,y,.42)
for k,(x,yy) in enumerate([(-.09,.12),(.1,.17),(.02,.28),(-.17,.33),(.2,.4),(-.05,.5)]):
    boru('s',[(x,yy,0),(x,yy,.01),(x,yy,.02)],.002,y,.8); yaprak((x,yy,.02),(1,.3*k-.6,0),.045,.004,y,.6); yaprak((x,yy,.02),(-1,.2,0),.045,.004,y,.5); yaprak((x,yy,.02),(.2,1,0),.05,.0035,y,.15)
dm=mal('damla',(1,1,1),.02); dm.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1; dm.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33
for (x,z,r) in ():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=(x,-.0025,z)); bpy.context.object.data.materials.append(dm); bpy.ops.object.shade_smooth()
gok(6,13,.15,True,1.6); isik('AREA',(-.25,-.3,.25),(0,0,.03),.35,(.75,.85,1),.25); isik('AREA',(.14,.35,.12),(0,0,.03),.55,(1,.62,.3),.08)
kam((.02,-.2,.034),(.012,0,.033),62,2.8,.195); bpy.context.scene.render.filepath='/home/claude/film/sb/filiz_v.jpg'; bpy.ops.render.render(write_still=True)
