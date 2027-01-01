# 10. sahne (43-48): mavi pulluklar topragi silkeleyip vurus vurus havalanir
from ort import *
K=3; OX,OY=1380,420; ze=cv2.imread(D+'p_zemin.jpg'); on=cv2.imread(D+'p_on.png').astype(np.float32); 
def yama(x,y,r_,dx,dy):
    x,y,r_,dx,dy=[int(v*K) for v in (x-OX,y-OY,r_,dx,dy)]; m=np.zeros(ze.shape[:2],np.float32); cv2.circle(m,(x,y),r_,1,-1); m=cv2.GaussianBlur(m,(0,0),r_*.16)[...,None]; ze[:]=(ze*(1-m)+np.roll(ze,(-dy,-dx),(0,1))*m).astype(np.uint8)
yama(1732,1069,23,-50,4)
MS=[cv2.imread(D+f'p_m{i}.png',0).astype(np.float32)/255 for i in range(5)]
TB=[.10,.75,1.25,2.0,2.75]; KAL=[215,235,240,225,215]; G=880.
P=[]
for i,m in enumerate(MS):
    ys,xs=np.where(m>.5); a,b,c,d=max(0,xs.min()-8),xs.max()+9,ys.min()-8,min(m.shape[0],ys.max()+9); mm=m[c:d,a:b]; q=np.concatenate([on[c:d,a:b]*mm[...,None],mm[...,None]],2)
    al=np.array([ (np.where(mm[:,x]>.5)[0].max() if (mm[:,x]>.5).any() else -1) for x in range(mm.shape[1])],np.float32); ust_=np.array([(np.where(mm[:,x]>.5)[0].min() if (mm[:,x]>.5).any() else -1) for x in range(mm.shape[1])],np.float32)
    P.append(dict(q=q,x=OX+a/K,y=OY+c/K,w=(b-a)/K,h=(d-c)/K,al=al/K,cx=OX+(a+b)/2/K,cy=OY+(c+d)/2/K,tb=TB[i],k=KAL[i]))
def durum(i,t):
    """(dx,dy,aci) orijinal piksel; t sahne saniyesi"""
    p=P[i]; a=t-p['tb']; r=R(i); tit=0
    if -.35<a<.35: tit=(1-abs(a)/.35)
    dx=2.4*tit*math.sin(t*88+i); dy=1.8*tit*math.sin(t*97+2*i); ac=.012*tit*math.sin(t*79+i)
    if a>0: u=1-math.exp(-a*3.1)*(math.cos(a*3.4)+.55*math.sin(a*3.4)); dy-=p['k']*u+5*math.sin(a*1.9+i)*min(1,a); ac+=(-.05+.02*i)*u+.018*math.sin(a*2.3+i)*min(1,a); dx+=6*u*math.sin(a*1.1+i*.7)
    return dx,dy,ac
# dokulen kesek ve ince toprak: her parca pullugun altindan kopar
CL=[]; FN=[]; r=R(5)
for i,p in enumerate(P):
    gec=np.where(p['al']>0)[0]
    for n in range(780):
        x=r.choice(gec)/K; t0=p['tb']+ (r.exponential(.28) if r.rand()<.74 else r.uniform(.2,3.0)); yb=p['al'][int(x*K)]
        CL.append((t0,i,x,yb-r.uniform(0,10),r.normal(0,26),r.uniform(-45,30),float(np.clip(np.exp(r.normal(1.45,.52)),1.8,14)),r.randint(28),r.uniform(-7,7),r.uniform(.72,1.3),r.uniform(-4,24)))
    n=16000; x=r.choice(gec,n)/K; t0=p['tb']+np.where(r.rand(n)<.7,r.exponential(.26,n),r.uniform(.2,3.2,n)); FN.append(np.stack([t0,np.full(n,i),x,p['al'][(x*K).astype(int)]-r.uniform(0,10,n),r.normal(0,30,n),r.uniform(-50,35,n),r.uniform(.6,1.9,n),r.uniform(0,22,n)],1))
CL.sort(key=lambda c:c[10]); FN=np.concatenate(FN)
def yer(i,x,y,t0):
    dx,dy,ac=durum(i,t0); p=P[i]; X,Y=p['x']+x-p['cx'],p['y']+y-p['cy']; c,s=math.cos(ac),math.sin(ac); return p['cx']+c*X-s*Y+dx,p['cy']+s*X+c*Y+dy
CLP=[(c[0],)+yer(c[1],c[2],c[3],c[0])+(P[c[1]]['y']+P[c[1]]['al'][min(len(P[c[1]]['al'])-1,int(c[2]*K))],)+c[4:] for c in CL]
FNP=np.array([(f[0],)+yer(int(f[1]),f[2],f[3],f[0])+(P[int(f[1])]['y']+P[int(f[1])]['al'][int(f[2]*K)]+f[7],f[4],f[5],f[6]) for f in FN],np.float32)
REN=np.array([52,78,106],np.float32)
def kamera(t):
    q=yum(t/5.0)*.8+.2*t/5; w=590-50*q; x0=1420+ (2590-w-1420)*q; return x0,505-10*q,w
def ciz(t):
    x0,y0,w=kamera(t); s=W/w; e=5*math.exp(-min([t-p['tb'] for p in P if t>=p['tb']] or [9])*7); x0+=e*math.sin(t*70)/s; y0+=e*math.cos(t*83)/s
    X=lambda x:(x-x0)*s; Yy=lambda y:(y-y0)*s
    f=gorunum(ze,(x0-OX)*K,(y0-OY)*K,w*K).astype(np.float32)
    # golgeler
    g=np.zeros((H//4,W//4),np.float32)
    for i,p in enumerate(P):
        dx,dy,ac=durum(i,t); u=min(1,max(0,-dy/p['k'])); m=p['q'][...,3]; sy=.50; M=np.float32([[s/K/4,0,X(p['x']+dx+10+14*u)/4],[0,s/K/4*sy,Yy(p['y']+p['h']*(1-sy)+6)/4]]); q=cv2.warpAffine(m,M,(W//4,H//4),flags=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),1.6+6*u)*(.78-.26*u); g=np.maximum(g,q)
    f*=1-.62*cv2.resize(g,(W,H))[...,None]
    L=np.zeros((H,W,4),np.float32)
    # yere dusmus kesekler (once), havadakiler pullugun onunde/arkasinda
    AL=3
    def katman(hava):
        T=np.zeros((H,W,4),np.float32)
        for s_ in range(AL if hava else 1):
            Q=np.zeros((H,W,4),np.float32) if hava else T; ts=t-s_/110
            for (t0,x,y,yg,vx,vy,b,k,w_,ton,z) in CLP:
                a=ts-t0
                if a<=0: continue
                yh=yg+z; A,B_,C=.5*G,vy,y-yh; dis=B_*B_-4*A*C; tt=(-B_+math.sqrt(max(0,dis)))/(2*A) if C<0 else 0
                if (a<tt)!=hava: continue
                a=min(a,tt); xx=X(x+vx*a); yy=Yy(y+vy*a+.5*G*a*a)
                if not hava:   # kisa sekme
                    c=min(.16,t-t0-tt); yy-=max(0,c*(.16-c))*G*.9*s*.5
                koy(Q,'k',k,xx,yy,b*2*s*.50,w_*a+k,(ton*.74,ton*.84,ton*.94))
            if hava: T+=Q/AL
        return T
    f=ust(f,katman(False))
    # toz: yerde yayilan bulut
    tz=np.zeros((H//4,W//4),np.float32); YY,XX=np.mgrid[0:H//4,0:W//4].astype(np.float32)
    for i,p in enumerate(P):
        a=t-p['tb']
        if a<=0: continue
        gx=X(p['cx'])/4; gy=Yy(p['y']+p['h']-10)/4; bu=1-math.exp(-a*2.2); gg=(1-math.exp(-a*9))*math.exp(-a*.75); rx,ry=(p['w']*(.34+.42*bu))*s/4,(16+62*bu)*s/4; tz+=gg*.95*np.exp(-((XX-gx)/rx)**2-((YY-gy+ry*.45)/ry)**2)
    n=tozgur(8,t,).clip(0,1); tz*=np.clip((n-.28)*2.1,0,1.25)
    arka=tozbas(f,tz*.8)
    f=arka
    for i in (4,3,2,1,0):
        p=P[i]; dx,dy,ac=durum(i,t); q=p['q']; h_,w_=q.shape[:2]; c,d=math.cos(ac)*s/K,math.sin(ac)*s/K; M=np.float32([[c,-d,X(p['cx']+dx)-(c*w_/2-d*h_/2)],[d,c,Yy(p['cy']+dy)-(d*w_/2+c*h_/2)]]); L=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_AREA if s<K else cv2.INTER_CUBIC); f=ust(f,L)
    # ince toprak akisi
    top=np.zeros((H,W,4),np.float32); N_=5
    for s_ in range(N_):
        a=t-s_/(N_-1)/60-FNP[:,0]; q=a>0; A=a[q]; Z=FNP[q]; yy=Z[:,2]+Z[:,5]*A+.5*G*.8*A*A; q2=yy<Z[:,3]; xx=X(Z[q2,1]+Z[q2,4]*A[q2]); yy=Yy(yy[q2]); g=Z[q2,6]; xi,yi=np.floor(xx).astype(int),np.floor(yy).astype(int); fx,fy=xx-xi,yy-yi
        d=np.zeros(W*H,np.float32)
        for a_,b_,w2 in ((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
            m=(xi+a_>=0)&(xi+a_<W)&(yi+b_>=0)&(yi+b_<H); d+=np.bincount((yi+b_)[m]*W+(xi+a_)[m],(w2*g)[m],W*H).astype(np.float32)
        top[...,3]+=(1-np.exp(-cv2.GaussianBlur(d.reshape(H,W),(0,0),.9)*6.5))/N_
    top[...,:3]=REN*top[...,3:]; f=ust(f,top)
    f=ust(f,katman(True)); f=tozbas(f,tz*.30)
    return f
if __name__=='__main__':
    import time; t=time.time(); L=[ciz(float(x)).clip(0,255).astype(np.uint8) for x in sys.argv[1:]]; print((time.time()-t)/len(L)); cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(540,960),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[0][250:1250])
