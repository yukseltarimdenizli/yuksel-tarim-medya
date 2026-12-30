import sys,json; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(640 if q else 1280,360 if q else 720,24 if q else 120)
L=json.load(open('/home/claude/film/b/logo.json')); al=mal('altin',(.95,.55,.12),.24,1,bump=.03,bolcek=30); ys=mal('yes',(.02,.13,.045),.3,.35,coat=.8)
xs=[p[0] for a,P in L for p in P]; yy=[p[1] for a,P in L for p in P]; cx=(min(xs)+max(xs))/2; y0=min(yy); k=5.2/(max(yy)-y0)
for a,P in L:
    c=bpy.data.curves.new('l','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=.34 if a else .26; c.bevel_depth=.035; c.bevel_resolution=3; s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
    for i,p in enumerate(P): s.points[i].co=((p[0]-cx)*k,(p[1]-y0)*k,0,1)
    c.materials.append(al if a else ys); o=bpy.data.objects.new('l',c); bpy.context.collection.objects.link(o); o.rotation_euler=(math.pi/2,0,0); o.location=(0,0,-.12)
tp=toprak(1,60,3)
def yer(X,Y): return -.02+.2*np.abs(np.sin(X*math.pi/.7))**.8+.12*fbm(X,Y,2,8,2.6,.6)+.03*fbm(X,Y,7,4,18,.6)-.2+.12*np.exp(-(X/3)**2-(Y/1)**2)
izgara('t',np.linspace(-16,16,1500),np.concatenate([np.linspace(-9,6,900),np.linspace(6.05,300,500)]),yer,tp)
kesekler(tp,2600,lambda r:(r.gauss(0,3.6),r.uniform(-8,4),.02),lambda r:r.choice([.02,.03,.045,.07,.1])*r.uniform(.7,1.2),3); kesekler(tp,500,lambda r:(r.uniform(-2.2,2.2),r.gauss(0,.5),.05),lambda r:r.uniform(.04,.16),8)
y=yesil(); r=random.Random(5)
for i in range(420):
    X=round(r.uniform(-7,7)/.7)*.7+.35+r.gauss(0,.03); Y=r.uniform(-7.5,14)
    if abs(X)<2.6 and -1<Y<1: continue
    b=r.uniform(.13,.24)
    for kk in range(3): a=r.uniform(0,6.28); yaprak((X,Y,.02),(math.cos(a),math.sin(a),0),b,b*.07,y,r.uniform(.25,.6),6)
dg=mal('dag',(.03,.04,.07),1); izgara('dag',np.linspace(-1500,1500,500),np.linspace(900,1300,50),lambda X,Y:-20+np.clip((Y-900)/250,0,1)*(330*fbm(X,Y*.2,21,6,.003,.48)-60),dg)
gok(3.2,-9,.2,True,2.0); isik('AREA',(-5,-7,6),(0,0,2.5),420,(1,.86,.7),4); isik('AREA',(6,-5,3),(0,0,2.5),160,(.6,.75,1),3)
kam((-1.6,-10.5,.95),(.35,0,2.45),36,5.6,10.6); ciz('logo3')
