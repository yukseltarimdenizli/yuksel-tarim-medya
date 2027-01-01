# silaj makinesi: bacanin agzindan gercekci kiyilmis yesil misir akisi
import cv2,numpy as np,math,sys,os
W,H=1080,1920; ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a)))); D='/home/claude/film/final/silaj/'
YO=250; AX,AY=(219*1.5,YO+70*1.5)
def zemin():
    p=D+'zemin.png'
    if os.path.exists(p): return cv2.imread(p).astype(np.float32)
    s=cv2.resize(cv2.imread(D+'s4.png'),(1080,1372),interpolation=cv2.INTER_AREA).astype(np.float32); T=np.zeros((H,W,3),np.float32)
    # gok: ust seridin aynasi, yukari dogru bulaniklasip hafif koyulasir
    b=s[:96].copy(); mk=np.ones((96,1080),np.float32); mk[:,290:560]=0; n_=cv2.GaussianBlur(b*mk[...,None],(0,0),110)/(cv2.GaussianBlur(mk,(0,0),110)[...,None]+1e-4); u=cv2.resize(n_[::-1],(1080,YO),interpolation=cv2.INTER_CUBIC); nz=cv2.resize(np.random.RandomState(4).normal(0,1,(7,9)).astype(np.float32),(1080,YO),interpolation=cv2.INTER_CUBIC)[...,None]; u=u+nz*np.array([7,5,5],np.float32)*np.linspace(1,0,YO)[:,None,None]; k=np.linspace(0,1,YO)[:,None,None]; T[:YO]=u*(.80+.20*k); T[YO:YO+1372]=s
    m=46
    for i in range(m): a=i/m; T[YO+i]=T[YO+i]*a+u[-1]*(1-a) if i<m else T[YO+i]
    g=cv2.GaussianBlur(s[-60:].mean(0,keepdims=True),(0,0),60); r=np.random.RandomState(2); k=H-YO-1372; T[YO+1372:]=g+r.normal(0,6,(k,W,1))
    for i in range(160): a=i/160; y=YO+1372-160+i; T[y]=T[y]*(1-a)+g[0]*a
    # baca bir ton doygun/koyu dursun
    cv2.imwrite(p,T.clip(0,255)); return T
N=420000; r=np.random.RandomState(11); OMUR=1.35; TOPL=4.6
P=dict(dog=np.sort(r.rand(N))*TOPL-.0, tau=np.exp(r.normal(math.log(.75),.45,N)), vx=-(520+75*r.normal(0,1,N)), vy=130+70*r.normal(0,1,N), ax=r.normal(0,1,N), ay=r.normal(0,1,N), faz=r.rand(N)*6.28, boy=np.clip(np.exp(r.normal(-.06,.36,N)),.5,3.8), par=r.normal(0,1,N), tur=r.rand(N))
# topaklanma: yayilma yonu ve hiz, zamana bagli ortak gurultu ile dalgalanir
def gur(t,s): q=np.random.RandomState(s).normal(0,1,600); x=(t*9)%590; i=x.astype(int); a=x-i; a=a*a*(3-2*a); return q[i]*(1-a)+q[i+1]*a
P['vx']+=34*gur(P['dog'],1)+22*gur(P['dog']*2.7,2); P['vy']+=34*gur(P['dog'],3)+26*gur(P['dog']*2.7,4); yog=.55+.45/(1+np.exp(-1.6*gur(P['dog']*1.7,5)))
P['var']=r.rand(N)<yog
REN=np.array([(44,104,92),(62,128,118),(34,80,70),(96,160,152),(150,196,196),(56,92,108)],np.float32); RI=np.searchsorted(np.cumsum([.30,.28,.18,.13,.06,.05]),P['tur']).clip(0,5)
G=1750.
def konum(t):
    a=t-P['dog']; ok=(a>0)&(a<OMUR)&P['var']; a=np.where(ok,a,0); T=P['tau']; e=1-np.exp(-a/T); x=AX-6+5*P['ax']+P['vx']*T*e; y=AY+4+9*P['ay']+(P['vy']-G*T)*T*e+G*T*a; w=a*a*55; x+=w*np.sin(P['faz']+a*5)*.55; y+=w*np.cos(P['faz']*1.7+a*4)*.35; return ok,x,y
def akis(t,bas):
    """on carpimli renk + alfa (H,W,4)"""
    AL=12; W,H=470,1330; top=np.zeros((H,W,4),np.float32); ok=(P['dog']>bas)&konum(t)[0]
    for s in range(AL):
        o,x,y=konum(t-(s/(AL-1))*(1/62)); q=ok&o&(x>-30)&(x<W)&(y<H+20); I=np.where(q)[0]; kat=np.zeros((H,W,4),np.float32)
        c=REN[RI[I]]*(1+.20*P['par'][I,None]).clip(.45,1.7); a=t-P['dog'][I]; isik=1.06-.22*np.exp(-a/.12); c=(c*isik[:,None]).clip(0,255); bo=P['boy'][I]; 
        # ince parcalar: cift dogrusal nokta
        k=bo<1.95; X,Y=x[I][k],y[I][k]; x0,y0=np.floor(X).astype(int),np.floor(Y).astype(int); fx,fy=X-x0,Y-y0; g=np.minimum(1,bo[k]*.75)
        for dx,dy,w in ((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
            xx,yy=x0+dx,y0+dy; m=(xx>=0)&(xx<W)&(yy>=0)&(yy<H); ww=(w*g)[m]; f=yy[m]*W+xx[m]
            for ch in range(3): kat[...,ch]+=np.bincount(f,ww*c[k][m,ch],W*H).reshape(H,W)
            kat[...,3]+=np.bincount(f,ww,W*H).reshape(H,W)
        al=1-np.exp(-kat[...,3]*.95); kat[...,:3]*=(al/np.maximum(kat[...,3],1e-4))[...,None]; kat[...,3]=al
        # iri yaprak/sap kiyimlari: donen kucuk dortgenler
        im=np.zeros((H,W,4),np.uint8)
        for X,Y,b,cc,fz,aa in zip(x[I][~k],y[I][~k],bo[~k],c[~k],P['faz'][I][~k],a[~k]):
            th=fz+aa*(9+3*math.sin(fz)); en=max(.25,abs(math.sin(fz*3+aa*13))); ux,uy=math.cos(th)*b*1.5,math.sin(th)*b*1.5; vx,vy=-math.sin(th)*b*.6*en,math.cos(th)*b*.6*en; L=.72+.45*en
            cv2.fillConvexPoly(im,(np.float32([[X-ux-vx,Y-uy-vy],[X+ux-vx,Y+uy-vy],[X+ux+vx,Y+uy+vy],[X-ux+vx,Y-uy+vy]])*8).astype(np.int32),(*[float(min(255,v*L)) for v in cc],255),cv2.LINE_AA,3)
        im=im.astype(np.float32); ia=im[...,3:]/255; kat=kat*(1-ia)+np.concatenate([im[...,:3],ia],2); top+=kat/AL
    o=np.zeros((1920,1080,4),np.float32); o[:H,:W]=top; return o
def ciz(t,bg,bas=.15):
    q=akis(t,bas); f=bg.copy(); a=q[...,3:]
    # ince yesil toz: akisin cevresinde
    b=cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9); b=cv2.resize(b,(W,H))[...,None]*.42; f=f*(1-b)+np.array([128,176,160],np.float32)*b
    go=cv2.GaussianBlur(np.roll(a[...,0],(10,6),(0,1)),(0,0),5)[...,None]*.16; f*=1-go*(1-a)
    f=f*(1-a)+q[...,:3]
    return f
if __name__=='__main__':
    bg=zemin(); L=[ciz(float(x),bg).clip(0,255).astype(np.uint8) for x in sys.argv[1:]]; cv2.imwrite('/tmp/k.jpg',np.hstack([cv2.resize(l,(540,960),interpolation=cv2.INTER_AREA) for l in L])); cv2.imwrite('/tmp/a.png',L[-1][250:1000,:620])
