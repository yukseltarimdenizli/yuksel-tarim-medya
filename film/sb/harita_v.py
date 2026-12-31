import sys,json; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
from matplotlib.path import Path
q=len(sys.argv)>1; yeni(486,864,36)
PL=json.load(open('/home/claude/film/b/tr.json')); K=lambda lo,la:((lo-35.4)*.78*.25,(la-39)*.25)
nx,ny=(1500,700); xs=np.linspace(-2.05,2.05,nx); ys=np.linspace(-.95,.95,ny); X,Y=np.meshgrid(xs,ys); ic=np.zeros(X.shape,bool)
for P in PL: ic|=Path([K(*p) for p in P]).contains_points(np.stack([X.ravel(),Y.ravel()],-1)).reshape(X.shape)
kenar=lambda X,Y:np.where(ic,0,-.2)
dogu=lambda X:.35+.65*np.clip((X+1.2)/2.4,0,1)
H=lambda X,Y:kenar(X,Y)+.09+np.maximum(0,fbm(X,Y,31,9,3.2,.56)-.38)*.42*dogu(X)+.01*fbm(X,Y,3,5,40,.6)
tp=mal('tp',(.035,.022,.012),.9,0,(.17,.115,.055),9,.6,160); izgara('tr',xs,ys,H,tp)
dn=mal('dn',(.006,.013,.022),.18,0,coat=.5); izgara('d',np.linspace(-6,6,50),np.linspace(-6,6,50),lambda X,Y:X*0-.0,dn)
def yuk(x,y): i=int(np.clip((x+2.05)/4.1*(nx-1),0,nx-1)); j=int(np.clip((y+.95)/1.9*(ny-1),0,ny-1)); return max(0,Z[j,i])
Z=H(X,Y); is_=mal('is',(1,.6,.2),1,emis=(1,.5,.12),eguc=9); nk=mal('nk',(1,.8,.4),1,emis=(1,.72,.3),eguc=26); D=K(29.09,37.78)
S={'Dat':(27.69,36.73),'Isp':(30.55,37.76),'Elm':(29.92,36.74),'Cav':(29.69,37.15),'Aci':(29.35,37.42),'a':(32.5,37.87),'b':(35.3,37),'c':(39.2,37.1),'d':(27.9,39.65),'e':(26.6,41.6),'f':(33.8,40.6),'g':(37,39.75),'h':(41.3,39.9),'i':(43.3,38.5),'j':(30.5,39.8),'k':(36.3,41.3),'M':(47.5,38.6)}
for n,p in S.items():
    x,y=K(*p); d=math.hypot(x-D[0],y-D[1]); P=[]
    for i in range(25): t=i/24; px=D[0]+(x-D[0])*t; py=D[1]+(y-D[1])*t+.05*d*math.sin(t*math.pi); P.append((px,py,.1+.12+d*.2*math.sin(math.pi*t)+(0 if 0<i<24 else -.1)))
    P[0]=(D[0],D[1],yuk(*D)+.01); P[-1]=(x,y,(yuk(x,y) if n!='M' else .25)+.01); boru('y',P,.0026,is_,1); 
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.009,location=P[-1]); bpy.context.object.data.materials.append(nk)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,location=(D[0],D[1],yuk(*D)+.03)); bpy.context.object.data.materials.append(nk); isik('POINT',(D[0],D[1]-.05,.36),(0,0,0),5,(1,.6,.25),.05)
duz((.02,.03,.055),.6); isik('AREA',(-2.5,2.2,1.5),(0,0,0),150,(.55,.7,1),1.2); isik('AREA',(2.6,1.6,.9),(0,0,0),70,(1,.6,.35),.8)
kam((-1.05,-1.9,2.5),(-.78,.08,.1),30,9,3.1); bpy.context.scene.render.filepath='/home/claude/film/sb/harita_v.jpg'; bpy.ops.render.render(write_still=True)
