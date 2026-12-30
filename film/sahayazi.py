import sys; sys.path.insert(0,'/home/claude/film/b'); from plaka import *
q=len(sys.argv)>1; yeni(1600 if not q else 800,900 if not q else 450,16 if q else 80); P=Plaka('s9',-15,18)
kir=boya('kir',(.55,.012,.012)); yes=boya('yes',(.01,.16,.045)); mv=boya('mv',(.01,.1,.5)); alt=mal('al',(.95,.55,.12),.25,1)
kir=boya('kr',(.34,.003,.003)); yan=boya('ky',(.09,.002,.002))
for t,px,py,b,m,r in (("NE LAZIMSA",415,505,2.5,mal('bz',(.80,.70,.46),.4,coat=.6),.08),("HAZIR",425,800,3.9,kir,.08)):
    y=P.yer(px,py); y.z=-.04; yazi(t,y,b,m,rot=r,kal=.3); cakil(P,380,b*len(t)*.40,.28,y,r,(.03,.2),len(t))
duz((.55,.68,.9),.5); isik('SUN',(0,0,0),(-.62,.3,-.8),2.7,(1,.95,.86),.5); isik('AREA',(6,-2,20),(-8,22,2),700,(1,.96,.9),10)
cizp('sahayazi')
