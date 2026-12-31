# gecici muzik+efekt, tamami kodla uretildi. 120 bpm (kesmeler saniye basinda = vurus)
import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100;T=120;n=sr*T;t=np.arange(n)/sr;r=np.random.RandomState(4)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,fs=sr,output='sos'),x)
D=np.zeros(n+sr*4);M=np.zeros(n+sr*4)
def ko(B,x,b,g=1): i=int(b*sr); 
def ek(B,x,b,g=1.):
    i=int(b*sr); 
    if i<0: x=x[-i:]; i=0
    B[i:i+len(x)]+=x[:max(0,len(B)-i)]*g
nt=lambda m:440*2**((m-69)/12)
def tel(m,d=1.6,g=1,par=.5):   # telli calgi (karplus)
    f=nt(m);N=int(sr/f);L=int(d*sr);b=r.uniform(-1,1,N);b=lp(np.tile(b,3),1500+5000*par)[N:2*N];y=np.zeros(L);y[:N]=b
    for k in range(N,L,N):
        e=min(N,L-k);p=y[k-N:k];q=.5*(p+np.roll(p,1));y[k:k+e]=q[:e]*.996
    return y*np.exp(-np.arange(L)/sr*1.3)*g/max(1e-6,np.abs(y).max())
def dum(g=1): L=int(.7*sr);u=np.arange(L)/sr;return (np.sin(2*np.pi*(56*u+2.2*(1-np.exp(-u*28))))*np.exp(-u*6.5)+bp(r.randn(L),200,900)*np.exp(-u*60)*.7)*g
def tek(g=1): L=int(.14*sr);u=np.arange(L)/sr;return (bp(r.randn(L),900,4200)*np.exp(-u*42)*2.2+np.sin(2*np.pi*330*u)*np.exp(-u*50)*.3)*g
def ped(ms,d,g=1,ac=.8):
    L=int(d*sr);u=np.arange(L)/sr;y=np.zeros(L)
    for m in ms:
        for c in (-.06,0,.07):
            f=nt(m+c);y+=sum(np.sin(2*np.pi*f*k*u+r.uniform(0,6))/k**1.5 for k in range(1,7))
    z=np.minimum(1,u/ac)*np.minimum(1,(d-u)/ac).clip(0);return lp(y,1700)*z*g/len(ms)/3
AK=[(38,[62,65,69,74]),(34,[58,62,65,70]),(41,[60,65,69,72]),(36,[60,64,67,72])] # Dm Bb F C
# 0-28 hikaye: seyrek tel
MEL=[74,77,81,77,74,72,69,72, 70,74,77,74,72,69,67,69]
for k in range(26):
    b=1.5+k; 
    if b<27.4: ek(M,tel(MEL[k%16],2.4,.30+.10*(k%4==0)),b)
for k in range(7): bs,ch=AK[k%4]; ek(M,ped(ch[:3],4.6,.20+.02*k,1.4),k*4+.0); ek(M,tel(bs+12,3,.32,.2),k*4+1.5)
# 28 kapi: yukselis + patlama
u=np.arange(int(3*sr))/sr; ek(D,bp(r.randn(len(u)),400,6000)*(u/3)**3*.35,26.4)
def bolum(a,b,g,yog):
    k=a
    while k<b:
        bs,ch=AK[int((k-a)//4)%4]; o=(k-a)
        if o%4<.01: ek(M,ped(ch,4.5,.17*g,.3),k); ek(M,ped([bs,bs+12],4.4,.24*g,.1),k)
        q=round((o%2)*4)/4
        if q in (0,.75,1.25) : ek(D,dum(.95*g*(1 if q==0 else .72)),k)
        if q in (.5,1.0,1.5,1.75): ek(D,tek(.42*g*(1 if q in(.5,1.5) else .6)),k)
        if yog and (o*4)%1<.01: ek(M,tel(ch[int(o*4)%4]+(12 if int(o*4)%8>3 else 0),.7,.26*g,.8),k)
        k+=.25
bolum(29,43,.85,1); bolum(43,79,1,1); 
# 79 kalem yazar (sakin), 86-92 basak: yukselis, 89.1 ok: doruk
ek(M,ped([50,57,62,65],4.4,.42,.9),79); ek(M,ped([45,57,61,64],3.8,.42,.9),82.6)
for i,q in enumerate((74,77,81,79,77,81,84,86,88)): ek(M,tel(q,2.4,.28),79.5+i*.75)
u=np.arange(int(2.9*sr))/sr; ek(D,bp(r.randn(len(u)),300,5000)*(u/2.9)**3*.26,86.2); ek(M,ped([50,57,62,69],3.4,.45,1.2),86); 
for i,q in enumerate((62,65,69,74,77,81,86,89)): ek(M,tel(q,1.8,.30),86.6+i*.29)
ek(D,dum(1.15),89.0); u=np.arange(int(1.6*sr))/sr; ek(D,lp(r.randn(len(u)),130)*np.exp(-u*2.2)*4,89.0); ek(M,ped([38,50,57],3.2,.5,.1),89); ek(M,ped([74,77,81,86],3.2,.30,.1),89); bolum(89,92,1.05,1)
bolum(92,100,.62,1)
import json as _j; import yazan as _y; hz=np.hypot(np.gradient(_y.tx),np.gradient(_y.ty)); tt_=np.arange(7*sr)/sr; hz=np.interp(tt_,np.linspace(0,8,961),hz); hz/=np.percentile(hz[(tt_>.6)&(tt_<4)],90); ek(D,bp(r.randn(len(tt_)),1600,7000)*np.clip(hz,0,1.3)*((tt_>_y.T0)&(tt_<_y.T1))*(.7+.3*np.abs(np.sin(tt_*31))),79,.13)
for _ in range(150): b=81.6+4.6*r.rand(); L=int(.018*sr); ek(D,bp(r.randn(L+300),1200,6000)[300:]*np.exp(-np.linspace(0,6,L)),b,r.uniform(.03,.12))
for k in range(8): ek(M,tel(MEL[k%16],2.4,.30),100.5+k); 
for k in range(4): bs,ch=AK[k%4]; ek(M,ped(ch[:3],4.6,.24,1.2),100+k*3.3)
for k in range(5): ek(M,tel(MEL[k],2.6,.34),108.5+k*.9)
# kesme vuruslari
for b in (33,38,43,48,52,55,59,63,67,73,92,96): u=np.arange(int(.55*sr))/sr; ek(D,bp(r.randn(len(u)),700,7000)*np.sin(np.pi*u/.55)**2*.20,b-.38)
# efektler
def kalem(b,d,g): 
    u=np.arange(int(d*sr))/sr; ek(D,bp(r.randn(len(u)),2200,8500)*(.45+.55*np.abs(np.sin(u*17+np.sin(u*5))))*np.minimum(1,u*12)*np.minimum(1,(d-u)*9)*g,b)
kalem(.4,1.5,.16); kalem(2.6,.7,.10); kalem(109.2,1.5,.17); kalem(111.1,.6,.1)
for b,f in ((25.6,2300),(26.05,1500),(26.5,900)): u=np.arange(int(.09*sr))/sr; ek(D,(np.sin(2*np.pi*f*u)+bp(r.randn(len(u)),1200,6000)*2)*np.exp(-u*60)*.42,b)
u=np.arange(int(1.6*sr))/sr; ek(D,np.sin(2*np.pi*(190*u+26*np.sin(u*9)))*np.sin(np.pi*u/1.6)**2*.05*(1+np.sign(np.sin(u*150))*.6),28.6)
for _ in range(60): b=15+1.5*r.rand(); L=int(.02*sr); ek(D,bp(r.randn(L+300),900,5000)[300:]*np.exp(-np.linspace(0,6,L)),b,r.uniform(.05,.25))
u=np.arange(int(3.4*sr))/sr; ek(D,bp(r.randn(len(u)),1800,9000)*(.5+.5*np.sin(u*38)**2)*np.sin(np.pi*u/3.4)*.07,48.3)      # tohum
u=np.arange(int(3.6*sr))/sr; ek(D,bp(r.randn(len(u)),500,4500)*(.5+.5*np.sin(2*np.pi*23*u))*np.sin(np.pi*u/3.6)**.5*.12,59.2) # silaj
u=np.arange(int(5.6*sr))/sr; ek(D,bp(r.randn(len(u)),250,1800)*(.6+.4*np.sin(u*7))*np.sin(np.pi*u/5.6)*.18,67.2)              # girdap
u=np.arange(int(3.6*sr))/sr; ek(D,(np.sign(np.sin(2*np.pi*(150+18*u)*u))*.03+bp(r.randn(len(u)),300,1200)*.05)*np.sin(np.pi*u/3.6)**.4,73.4) # hidrolik
u=np.arange(int(4*sr))/sr; ek(D,lp(r.randn(len(u)),190)*(1+.4*np.sin(2*np.pi*27*u))*np.sin(np.pi*u/4)*1.0,96)                  # motor
h=wave.open('/home/claude/film/logo5/ses.wav');L=np.frombuffer(h.readframes(h.getnframes()),np.int16)/32768; L=np.interp(np.arange(int(len(L)*sr/h.getframerate()))*h.getframerate()/sr,np.arange(len(L)),L); ek(D,L,113,.95)
ek(M,ped([50,57,62,69,74],5.6,.40,.5),116.3)
ir=r.randn(int(1.9*sr))*np.exp(-np.linspace(0,7,int(1.9*sr)));ir=bp(ir,180,6500);ir/=np.sqrt((ir**2).sum())
o=D+M*1.15+fftconvolve(M*.5+D*.10,ir)[:len(D)]*.8; o=o[:n]*np.interp(t,[0,.05,118.6,120],[0,1,1,0]); o=np.tanh(o/np.percentile(np.abs(o),99.7)*.85)*.86
h=wave.open('kaba.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
for a,b in ((0,28),(28,43),(43,79),(79,91),(91,113),(113,120)): x=o[a*sr:b*sr]; print(a,b,round(20*np.log10(np.sqrt((x**2).mean())),1))
