# 7 sn deneme sesi: anlatici + kalem hisirtisi + sicak tel (gecici muzik, kodla)
import numpy as np,sys,wave,re
s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=8'))
import yazan
Y='/home/claude/yuksel-tarim-medya/'; q=open('seskur.py').read(); exec(q[q.index('def yuk'):q.index('U,DY=')].replace('import','import') if 0 else "import subprocess\ndef yuk(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.")
sys.path.insert(0,Y+'motor'); import el_ses; W=[x for x in el_ses.kelime_zamanlari(Y+'film/ses2/usta_zaman.json') if x[0][0]!='[']; print(W)
U=yuk(Y+'film/ses2/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean())
hz=np.hypot(np.gradient(yazan.tx),np.gradient(yazan.ty)); hz=np.interp(t,np.linspace(0,8,961),hz); hz/=np.percentile(hz[(t>.6)&(t<4)],90)
k=bp(r.randn(n),1600,7000)*np.clip(hz,0,1.3)*((t>yazan.T0)&(t<yazan.T1))*(.7+.3*np.abs(np.sin(t*31))); ek(D,lp(k,8000),0,.10)
for x,z in ((62,.0),(57,3.5)): ek(M,ped([x-12,x,x+3 if x==62 else x+4,x+7],4.4,.42,.9),z)
for i,m in enumerate((74,77,81,79,77,81,84,86)): ek(M,tel(m,2.4,.24),.5+i*.75)
for _ in range(110): b=2.6+3.2*r.rand(); L=int(.018*sr); ek(D,bp(r.randn(L+300),1200,6000)[300:]*np.exp(-np.linspace(0,6,L)),b,r.uniform(.02,.09))
V=np.zeros(len(D)); i=int((.55-W[0][1])*sr); i=max(i,0); kes=int(3.12*sr); V[i:i+kes]=U[:kes]; j=int((4.45-(3.408-3.12))*sr); V[j:j+len(U)-kes]=U[kes:]
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.45*e); o=o[:int(7*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.1,6.3,7],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('yaz.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close(); print('konusma sonu',.55+W[-1][2]-W[0][1])
