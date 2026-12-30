# bastan uretilen efekt (muzik/telif yok): yer gumburtusu, cakil, metal parilti, vurus
import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000; T=151/30; n=int(sr*T); t=np.arange(n)/sr; r=np.random.RandomState(2)
bp=lambda x,a,b:sosfilt(butter(3,[a,b],'band',fs=sr,output='sos'),x); lp=lambda x,a:sosfilt(butter(4,a,fs=sr,output='sos'),x)
g=r.randn(n); zarf=lambda a,b,c,d:np.interp(t,[0,a,b,c,d,T],[0,0,1,.55,0,0])
o=lp(g,75)*9*zarf(.2,.75,1.8,2.9)+bp(r.randn(n),60,260)*2.0*zarf(.45,.7,1.5,2.5)
v=np.exp(-np.clip(t-.6,0,None)*5)*(t>.6); o+=np.sin(2*np.pi*(44*t+9*np.exp(-(t-.6)*9)*(t>.6)))*v*1.5
for _ in range(210):
    a=.6+2.1*r.rand()**1.7; L=int(sr*r.uniform(.006,.03)); i=int(a*sr); 
    if i+L<n: o[i:i+L]+=bp(r.randn(L+400),900,5200)[400:]*np.exp(-np.linspace(0,6,L))*r.uniform(.15,.7)
w=bp(r.randn(n),300,2600)*np.interp(t,[0,.6,1.6,2.55,2.75,T],[0,0,.5,.95,.05,0]); o+=w*.8
b=2.6; e=np.exp(-np.clip(t-b,0,None)*1.7)*(t>b); 
for f,a in ((523.25,.30),(783.99,.24),(1046.5,.2),(1567.98,.13),(2637,.07)): o+=np.sin(2*np.pi*f*(t-b)+.4*np.sin(5*t))*e*a
o+=np.sin(2*np.pi*55*(t-b))*np.exp(-np.clip(t-b,0,None)*4)*(t>b)*1.4
o+=bp(r.randn(n),120,900)*.09; o*=np.interp(t,[0,.15,T-.5,T],[0,1,1,0]); o=np.tanh(o/np.percentile(np.abs(o),99.6)*.95)*.82
h=wave.open('ses.wav','wb'); h.setparams((1,2,sr,0,'NONE','')); h.writeframes((o*32767).astype(np.int16).tobytes()); h.close()
