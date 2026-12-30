import sys; sys.path.insert(0,'/home/claude/film/b'); from plaka import *
q=len(sys.argv)>1; yeni(1600 if not q else 800,900 if not q else 450,16 if q else 70); P=Plaka('s2',236,6.5)
al=mal('i',(1,.6,.15),1,emis=(1,.48,.08),eguc=5); be=mal('b',(1,.8,.5),.4,emis=(1,.72,.34),eguc=1.5)

def yay(t,px,uz,z,b,tepe):
    x=(px-800)/P.f*uz; A=P.yer(735,560); K=[]
    for i in range(30): u=i/29; K.append((A.x+(x-A.x)*u,A.y+(uz-A.y)*u,z*u+z*.24*4*u*(1-u)*(1-.35*u)))
    c=bpy.data.curves.new('s','CURVE'); c.dimensions='3D'; c.bevel_depth=.05; c.bevel_resolution=2; s=c.splines.new('POLY'); s.points.add(29)
    for i,p in enumerate(K): s.points[i].co=(*p,1); s.points[i].radius=1+i*.16
    c.materials.append(al); o=bpy.data.objects.new('s',c); bpy.context.collection.objects.link(o)
    yazi(t,(x,uz,z+b*.62),b,be,kal=.12,rot=-math.atan2(x,uz)*.7)
yay('DATÇA',250,120,13,5.2,9); yay('ELMALI',575,130,20,5.0,9); yay('ISPARTA',940,125,13,4.8,8); yay('TÜRKMENİSTAN',1270,150,25,4.6,11); yay('BURDUR',1440,120,8,4.2,6)
duz((.5,.6,.8),.3); isik('SUN',(0,0,0),(.8,.4,-.6),1.2,(1,.75,.45),1)
cizp('sahayol')
