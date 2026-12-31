import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(486,864,36)
tp=toprak(1,350,28); tk=mal('koyu',(.02,.011,.007),.95,0,(.075,.04,.022),30,1,350)
# kesit duvari: x-z duzlemi, y derinlik
def duv(X,Z):
    ust=np.clip((Z-.0)/.004,0,1); oyuk=.03*np.exp(-(((X)/.045)**2+((Z+.115)/.03)**2)**2)
    return -.018*fbm(X,Z,4,8,18,.58)-.006*fbm(X,Z,8,4,120,.6)+oyuk+.01
izgara('d',np.linspace(-.3,.3,1000),np.linspace(-.3,.004,560),duv,tk,'y')
izgara('u',np.linspace(-1.2,1.2,700),np.linspace(-.01,3,700),lambda X,Y:.012*fbm(X,Y,3,8,16,.55)-.002,tp)
kesekler(tp,900,lambda r:(r.uniform(-.28,.28),r.uniform(-.012,.25),.006),lambda r:r.uniform(.0015,.007),2)
kesekler(tk,1400,lambda r:(r.uniform(-.28,.28),-.004+r.uniform(-.004,.006),r.uniform(-.24,0)),lambda r:r.choice([.0015,.002,.003,.005])*r.uniform(.7,1.4),5)
ts=mal('tas',(.075,.06,.05),.85,0,(.17,.145,.12),40,.4,200); kesekler(ts,34,lambda r:(r.choice([-1,1])*r.uniform(.05,.27),.003,r.uniform(-.23,-.03)),lambda r:r.uniform(.004,.013),9)
th=mal('th',(.5,.27,.09),.42,0,(.72,.46,.2),160,.25,500,sss=.15)
z0=-.115; tohum(th,(0,-.012,z0),.017,(math.radians(70),math.radians(12),math.radians(74)))
kk=mal('kok',(.82,.74,.6),.5,sss=.3); y=yesil(); r=random.Random(4)
def kok(x,z,ac,boy,yar,d=0):
    P=[]; 
    for i in range(9): P.append((x,-.014+r.uniform(-.002,.002),z)); ac+=r.uniform(-.35,.35); x+=math.cos(ac)*boy/8; z+=math.sin(ac)*boy/8
    boru('k',P,yar,kk,.15)
    if d<2:
        for p in P[2:8]: kok(p[0],p[2],ac+r.choice([-1,1])*r.uniform(.5,1.1),boy*.35,yar*.45,d+1)
for a in (-1.9,-1.55,-1.2,-2.4,-.75): kok(r.uniform(-.006,.006),z0-.008,a,.1,.0011)
boru('sur',[(0,-.014,z0+.008),(.004,-.014,z0+.04),(-.003,-.013,z0+.075),(0,-.008,-.012),(0,0,.012)],.0016,mal('sr',(.72,.8,.42),.4,sss=.3),.95)
yaprak((0,0,.008),(.8,-.6,0),.036,.003,y,.55); yaprak((0,0,.008),(-.8,-.5,0),.032,.0028,y,.5)
gok(7,10,.22,True,1.4); isik('AREA',(.05,-.45,-.02),(0,0,-.11),.9,(1,.78,.5),.12); isik('AREA',(-.35,-.3,.1),(0,0,-.08),.8,(.6,.75,1),.2); isik('SPOT',(0,-.14,.06),(0,-.012,z0),1.3,(1,.78,.4),.01,34)
kam((.0,-.47,-.052),(0,0,-.066),42,4,.46); bpy.context.scene.render.filepath='/home/claude/film/sb/tohum_v.jpg'; bpy.ops.render.render(write_still=True)
