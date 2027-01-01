# yandan tandem romork fotografi: kasayi kesip arkadan mafsalli gercekten kaldirir (tek kare fonksiyonu)
import cv2,numpy as np,math
S=3.0; im=cv2.resize(cv2.imread('/home/claude/film/ur/ta_18_4x.png'),(2400,1800),interpolation=cv2.INTER_AREA); h,w=im.shape[:2]; Sx=lambda P:[np.int32([[a*S,b*S] for a,b in P])]
KASA=[(160,140),(497,144),(690,145),(691,217),(699,219),(699,334),(694,336),(694,374),(612,373),(612,379),(430,383),(427,374),(172,381),(166,360),(163,232),(166,218),(160,216)]
SAG=int(120*S)
m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,Sx(KASA),255,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),1.1)
bg=im.copy().astype(np.float32); y0,y1,x0,x1=int(118*S),int(386*S),int(150*S),int(703*S)
sag=im[y0:y1,int(706*S):int(792*S)].astype(np.float32); sag=np.concatenate([sag[:,::-1],sag],1); sag=np.tile(sag,(1,4,1))[:,:x1-x0]; sag=cv2.GaussianBlur(sag,(0,0),sigmaX=105,sigmaY=3)
sol=im[y0:y1,int(140*S):int(149*S)].astype(np.float32).mean(1,keepdims=True); g=np.linspace(0,1,x1-x0)[None,:,None]; g=np.clip(g*3,0,1); dol=sag; ust=int((285-118)*S); gk=np.linspace(im[y0,int(145*S)].astype(np.float32),im[y0+ust,int(720*S)].astype(np.float32),ust)[:,None]; 
sagg=im[y0:y0+ust,int(720*S):int(790*S)].astype(np.float32).mean(1,keepdims=True); soll=im[y0:y0+ust,int(120*S):int(140*S)].astype(np.float32).mean(1,keepdims=True); q=np.linspace(0,1,x1-x0)[None,:,None]; dol[:ust]=soll*(1-q)+sagg*q
al=int(6*S); mm=np.zeros((h,w),np.float32); cv2.fillPoly(mm,Sx([(156,136),(694,140),(704,216),(704,338),(698,378),(616,377),(616,384),(426,387),(424,379),(170,386),(162,360)]),1.); mm=cv2.GaussianBlur(mm,(0,0),2)[...,None]; dd=cv2.resize(cv2.GaussianBlur(cv2.imread('/home/claude/film/final/mak/r_bos.png'),(0,0),.9),(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32); bg=bg*(1-mm)+dd*mm
# sasi ustu: kasanin altinda kalan koyu kiris
cv2.rectangle(bg,(int(176*S),int(379*S)),(int(648*S),int(390*S)),(38,36,34),-1); cv2.rectangle(bg,(int(176*S),int(379*S)),(int(648*S),int(381*S)),(70,66,62),-1)
# site logosu ve ilan no temizligi
im2=im.copy()
def temiz(b):
    b=b.astype(np.uint8); lm=np.zeros((h,w),np.uint8); lm[int(505*S):int(596*S),int(5*S):int(106*S)]=255; lm[:int(13*S),:int(70*S)]=255; b=cv2.inpaint(b,lm,4,cv2.INPAINT_TELEA); r=np.random.RandomState(2).normal(0,6,(h,w,1)); return np.where(lm[...,None]>0,np.clip(b+r,0,255),b).astype(np.float32)
bg=temiz(bg)
tl=np.zeros((h,w),np.uint8)   # havada biten elektrik tellerini sil
for a_,b_ in (((196,-4),(520,192)),((270,-4),(556,192)),((350,-4),(608,200))): cv2.line(tl,tuple(int(v*S) for v in a_),tuple(int(v*S) for v in b_),255,int(7*S))
tl=cv2.bitwise_and(tl,255-cv2.dilate((mm[...,0]>.02).astype(np.uint8)*0,np.ones((3,3)))); kb_=cv2.GaussianBlur(bg*(tl[...,None]==0),(0,0),9*S)/(cv2.GaussianBlur((tl==0).astype(np.float32),(0,0),9*S)[...,None]+1e-3); ys_=cv2.GaussianBlur(tl.astype(np.float32)/255,(0,0),2)[...,None]; bg=bg*(1-ys_)+kb_*ys_
bg= bg=cv2.copyMakeBorder(bg,0,0,0,SAG,cv2.BORDER_REFLECT)
im=cv2.copyMakeBorder(im,0,0,0,SAG,cv2.BORDER_REPLICATE); m=cv2.copyMakeBorder(m,0,0,0,SAG,cv2.BORDER_CONSTANT,value=0); w+=SAG; PIV=(640*S,384*S)
def ciz(aci):
    """aci derece: 0 kapali, ~42 tam"""
    M=cv2.getRotationMatrix2D(PIV,-aci,1.0); pay=int(330*S); T=np.float32([[1,0,0],[0,1,pay],[0,0,1]]); M=(T@np.vstack([M,[0,0,1]]))[:2]; H2=h+pay
    f=np.zeros((H2,w,3),np.float32); f[pay:]=bg; ustk=bg[:6].mean(0,keepdims=True); f[:pay]=cv2.GaussianBlur(np.repeat(ustk,pay,0),(0,0),45)*np.linspace(.70,1,pay)[:,None,None]
    if aci>1:   # hidrolik silindir
        a=math.radians(aci); px,py=330*S,378*S; ux,uy=px-PIV[0],py-PIV[1]; tx=PIV[0]+ux*math.cos(a)-uy*math.sin(a)*1; ty=PIV[1]+ux*math.sin(a)+uy*math.cos(a); b0=(int(400*S),int(388*S+pay)); b1=(int(tx),int(ty+pay)); dx,dy=b1[0]-b0[0],b1[1]-b0[1]
        for k,(c,wd) in enumerate((((40,38,36),int(13*S)),((90,86,82),int(9*S)),((205,205,205),int(5.5*S)))): e=[.42,.74,1.0][k]; s0=[0,.40,.72][k]; cv2.line(f,(int(b0[0]+dx*s0),int(b0[1]+dy*s0)),(int(b0[0]+dx*e),int(b0[1]+dy*e)),c,wd,cv2.LINE_AA)
    k=cv2.warpAffine(im,M,(w,H2),flags=cv2.INTER_CUBIC).astype(np.float32); a_=cv2.warpAffine(m,M,(w,H2)).astype(np.float32)[...,None]/255
    # govde altindaki yumusak golge
    return (f*(1-a_)+k*a_).clip(0,255).astype(np.uint8),pay
if __name__=='__main__':
    L=[cv2.resize(ciz(a)[0],None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA) for a in (0,14,28,42)]; cv2.imwrite('/tmp/td.jpg',np.hstack(L))
