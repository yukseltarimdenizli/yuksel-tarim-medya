import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(640 if q else 1280,360 if q else 720,24 if q else 140)
# goble diski: ic bukey celik canak, ustunde ziplayan bugday
ce=mal('celik',(.42,.43,.45),.22,1,(.62,.62,.63),14,.12,160); t=ce.node_tree; t.nodes['Principled BSDF'].inputs['Anisotropic'].default_value=.6
V=[];F=[]; nr,na=60,160
for i in range(nr+1):
    r=.3*i/nr; z=.055*(r/.3)**2+(.004*math.sin(r*420)*(.25 if r>.05 else 0))*.25
    for j in range(na): a=2*math.pi*j/na; V.append((math.cos(a)*r,math.sin(a)*r,z))
for i in range(nr):
    for j in range(na): F.append((i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na))
o=nesne('disk',V,F,ce); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.006; m.offset=-1
for i in range(5): a=i*2*math.pi/5; silindir((math.cos(a)*.052,math.sin(a)*.052,.006),.008,.01,ce,pah=.0015,v=6)
silindir((0,0,.004),.028,.012,ce,pah=.003)
bg=mal('bg',(.62,.3,.075),.38,0,(.86,.55,.2),60,.3,420,sss=.12); r=random.Random(11)
for i in range(420):
    a=r.uniform(0,6.28); d=abs(r.gauss(0,.12)); x,y=math.cos(a)*d,math.sin(a)*d; hava=r.random()<.42
    if not hava and d<.07: d+=.07; x,y=math.cos(a)*d,math.sin(a)*d
    z=.055*(d/.3)**2+(.005 if not hava else abs(r.gauss(0,.075))+.012)
    if d<.27: tohum(bg,(x,y,z),r.uniform(.0062,.0078),(r.uniform(0,6),r.uniform(0,6),r.uniform(0,6)) if hava else (r.uniform(-.3,.3),0,r.uniform(0,6)))
duz((.004,.005,.007),1); isik('AREA',(-.5,.7,.4),(0,0,.05),16,(1,.6,.28),.25); isik('AREA',(.7,.45,.35),(0,0,.05),7,(.45,.65,1),.25); isik('AREA',(0,-.3,.9),(0,0,0),2.4,(1,.92,.8),.5)
tz=mal('toz',(.8,.6,.35),1,emis=(1,.6,.25),eguc=.6)
for i in range(160): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r.uniform(.0003,.0009),location=(r.gauss(0,.18),r.gauss(0,.18),abs(r.gauss(0,.12))+.02)); bpy.context.object.data.materials.append(tz)
kam((.03,-.47,.17),(0,0,.052),50,3.2,.47); ciz('ritim')
