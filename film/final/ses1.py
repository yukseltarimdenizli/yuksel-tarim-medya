# acilis sesi: anlatici + kalem hisirtisi (gercek cizim hizina gore) + tel muzik (gecici)
import numpy as np,sys,json,wave,os
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=8'))
import subprocess
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
U=yuk(Y+'film/ses/usta.mp3')[:int(3.42*sr)]; U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); U[-900:]*=np.linspace(1,0,900)
L=np.array(json.load(open('/home/claude/film/final/acilis/yol.json'))['yol']); tf=L[:,0]/30; hz=np.hypot(np.gradient(L[:,1]),np.gradient(L[:,2]))*(L[:,3]<.0006); hz=np.interp(t,tf,hz); hz=np.convolve(hz,np.ones(600)/600,'same'); hz=np.clip(hz/np.percentile(hz[(t<2)],85),0,1.6)
ek(D,bp(r.randn(n),1800,7500)*hz**.7*(.65+.35*np.abs(np.sin(t*37))),0,.13)
q=np.interp(t,tf,L[:,3]); 
for i in np.where((q[1:]<.0006)&(q[:-1]>=.0006))[0]: u=np.arange(int(.05*sr))/sr; ek(D,bp(r.randn(len(u)+300),700,3500)[300:]*np.exp(-u*110)*.55,i/sr)
for b,x in ((67,.05),(94,.07),(115.5,.08),(134,.09)): u=np.arange(int(.7*sr))/sr; ek(D,bp(r.randn(len(u)),250,1800)*np.sin(np.pi*u/.7)**2*x,b/30-.35)
ek(M,ped([50,57,62,65],5.4,.34,1.4),0); ek(M,tel(38,3,.30,.2),0)
for b,m in ((.1,74),(1.1,77),(2.0,81),(2.45,69),(3.2,72),(3.9,77),(4.5,81)): ek(M,tel(m,2.6,.30),b)
V=np.zeros(len(D)); i=int(.6*sr)-int(.08*sr); V[i:i+len(U)]=U; e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.40*e); o=o[:int(5.6*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,4.9,5.6],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses1.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
