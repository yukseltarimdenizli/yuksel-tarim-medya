import cv2,numpy as np
F='/home/claude/film/'
def al(p): r=cv2.imread(F+'b/'+p+'.png',-1).astype(np.float32); r=cv2.resize(r,(1600,900),interpolation=cv2.INTER_CUBIC).clip(0,255); return r[...,:3],r[...,3:]/255
Y,X=np.mgrid[:900,:1600].astype(np.float32)
for k,p in (('s9','sahayazi'),('c11','sahaok')):
    z=cv2.imread(F+f'kare/{k}.jpg').astype(np.float32); f,a=al(p); cv2.imwrite(F+f'y_{p}.jpg',(z*(1-a)+f*a),[1,94])
z=cv2.imread(F+'kare/s2.jpg').astype(np.float32)/255; f,a=al('sahayol'); f/=255
g=(z**1.2)*np.array([.62,.60,.66]); u=np.clip(1-Y/330,0,1)[...,None]; g=g*(1-u*.35)+np.array([.32,.2,.16])*u*.25; uf=np.exp(-((Y-235)/70)**2)[...,None]; g=g+uf*np.array([.12,.27,.46])*.9
e=f*a; bl=sum(cv2.GaussianBlur(e,(0,0),s)*w for s,w in ((4,.7),(14,.6),(45,.7))); g=g*(1-a)+e; g=1-(1-g.clip(0,1))*(1-bl.clip(0,1)*.9)
cv2.imwrite(F+'y_sahayol.jpg',(g*255).clip(0,255),[1,94])
