# bastan uretilen ses (telif yok)
import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000; T=5.; n=int(sr*T); t=np.arange(n)/sr; r=np.random.RandomState(2)
bp=lambda x,a,b:sosfilt(butter(3,[a,b],'band',fs=sr,output='sos'),x); lp=lambda x,a:sosfilt(butter(4,a,fs=sr,output='sos'),x); ip=lambda p,v:np.interp(t,p,v)
K=np.zeros(n); Y=np.zeros(n) # kuru, yankili
K+=lp(r.randn(n),75)*8*ip([0,.1,.45,1.2,1.9],[0,.8,1,.35,0])+bp(r.randn(n),60,260)*1.7*ip([0,.08,.4,1.0,1.7],[0,.7,1,.4,0])
def vur(b,g,f=48,h=5):
    u=np.clip(t-b,0,None); return np.sin(2*np.pi*(f*u+.9*(1-np.exp(-u*22))))*np.exp(-u*h)*(t>b)*g
K+=vur(.08,1.5)
for _ in range(190):
    a=.15+1.6*r.rand()**1.5; L=int(sr*r.uniform(.006,.03)); i=int(a*sr); K[i:i+L]+=bp(r.randn(L+400),900,5200)[400:]*np.exp(-np.linspace(0,6,L))*r.uniform(.1,.5)
def suz(a,b,g,f0,f1):
    o=np.zeros(n); m=r.randn(n); 
    for f in np.geomspace(f0,f1,9): c=a+(b-a)*np.log(f/f0)/np.log(f1/f0); o+=bp(m,f*.8,min(f*1.3,20000))*np.exp(-((t-c)/((b-a)/7))**2)
    return o*g
K+=suz(.9,2.05,1.1,250,5000)
def can(b,f,g,h=2.6):
    u=np.clip(t-b,0,None); return sum(np.sin(2*np.pi*f*k*u)*a*np.exp(-u*h*(1+.5*i)) for i,(k,a) in enumerate(((1,1),(2.0,.45),(3.01,.2),(4.2,.1))))*(t>b)*np.clip(u*250,0,1)*g
for j,f in enumerate((587.33,659.25,739.99,880,987.77,1174.66)): Y+=can((46+j*3.2)/30,f,.17)
for j in range(11): b=(66+j*1.9)/30; K+=vur(b,.42,95,20); i=int(b*sr); K[i:i+900]+=bp(r.randn(1300),1200,6000)[400:]*np.exp(-np.linspace(0,6,900))*.25
for j in range(7): b=(88+j*1.9)/30; K+=vur(b,.42,120,20); i=int(b*sr); K[i:i+900]+=bp(r.randn(1300),1500,7000)[400:]*np.exp(-np.linspace(0,6,900))*.22
K+=vur(3.42,1.3,55,3.2)
for f in (146.83,220,293.66,369.99,440,587.33): Y+=sum(np.sin(2*np.pi*f*d*t+f) for d in (.997,1,1.004))*.055*ip([0,2.0,3.42,3.7,4.5,5],[0,0,.55,1,.8,0])
for f,g in ((587.33,.22),(880,.18),(1174.66,.15),(1760,.09)): Y+=can(3.42,f,g,1.5)
Y+=suz(3.5,4.6,.22,2500,11000)
ir=r.randn(int(sr*1.8))*np.exp(-np.linspace(0,8,int(sr*1.8))); ir=bp(ir,200,7000); ir/=np.sqrt((ir**2).sum()); o=K+Y+fftconvolve(Y*.45+K*.05,ir)[:n]
o+=bp(r.randn(n),150,900)*.03; o*=ip([0,.03,4.6,5],[0,1,1,0]); o=np.tanh(o/np.percentile(np.abs(o),99.5)*.9)*.85
h=wave.open('ses.wav','wb'); h.setparams((1,2,sr,0,'NONE','')); h.writeframes((o*32767).astype(np.int16).tobytes()); h.close()
