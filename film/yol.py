import sys; sys.path.insert(0,'/home/claude/film/b'); from ortak import *
q=len(sys.argv)>1; yeni(640 if q else 1280,360 if q else 720,24 if q else 100)
as_=mal('asf',(.012,.012,.014),.62,0,(.035,.035,.038),260,.5,320); bz=mal('bz',(.75,.72,.62),.6,0,(.35,.33,.3),50,.3,200); tp=toprak(1,40,2.2)
G=lambda Y:1/(1+np.exp(-(Y-13)/1.6))
def yer(X,Y):
    g=G(Y+1.6*(fbm(X,Y,9,4,.8)-.5)*4); f=.3*np.abs(np.sin(X*math.pi/.75))**.8*np.sign(1)+.12*fbm(X,Y,2,8,2.2,.6)+.05*fbm(X,Y,7,4,14,.6)
    ken=np.clip((np.abs(X)-3.7)/.6,0,1); return np.maximum(-.05+g*f*1.15,(ken*(.02+.14*fbm(X,Y,5,7,1.5,.6))-.05)*1)
ys=np.concatenate([np.linspace(-1,30,900),np.linspace(30.05,400,700)])
izgara('t',np.linspace(-30,30,1400),ys,yer,tp)
izgara('a',np.linspace(-3.7,3.7,300),np.linspace(-2,18,700),lambda X,Y:.006*fbm(X,Y,1,4,3)-.02-.05*G(Y+2.5*(fbm(X,Y,9,5,1.1)-.5)*4-0.2)*2,as_)
r=random.Random(2)
for y in np.arange(0,16,3.6):
    izgara('c',np.linspace(-.08,.08,30),np.linspace(y,y+2.3,200),lambda X,Y:np.where(fbm(X,Y,3,5,14)>.36+.34*np.clip((Y-9)/5,0,1),-.0105+.006*fbm(X,Y,1,4,3),-.2),bz)
for s in (-1,1): izgara('k',np.linspace(s*3.35-.06,s*3.35+.06,20),np.linspace(-2,14,900),lambda X,Y:np.where(fbm(X,Y,3,5,14)>.36+.34*np.clip((Y-8)/5,0,1),-.0105+.006*fbm(X,Y,1,4,3),-.2),bz)
kesekler(tp,3200,lambda r:(r.uniform(-9,9),11+abs(r.gauss(0,10)),.12+r.uniform(-.1,.12)),lambda r:r.choice([.03,.04,.06,.09,.13])*r.uniform(.7,1.2),3)
kesekler(tp,350,lambda r:(r.uniform(-3.5,3.5),r.uniform(6,14),-.005),lambda r:r.uniform(.008,.04),6)
dg=mal('dag',(.01,.016,.03),1); izgara('dag',np.linspace(-900,900,500),np.linspace(600,900,60),lambda X,Y:-20+np.clip((Y-600)/200,0,1)*(230*fbm(X,Y*.2,12,6,.0045,.48)-28),dg)
gok(-1.5,4,.55,False,2.2); isik('SPOT',(-.75,-3,1.1),(-.6,14,-.2),4200,(1,.9,.72),.06,60); isik('SPOT',(.75,-3,1.1),(.6,14,-.2),4200,(1,.9,.72),.06,60); isik('AREA',(0,60,9),(0,20,0),26000,(1,.45,.16),30)
kam((.5,-2.6,2.1),(-.1,14,.9),27,5.6,14); ciz('yol')
