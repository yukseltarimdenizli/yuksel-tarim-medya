# 2. sahne sesi: dedenin sozu + duvara yazan kalem + tel muzik (gecici)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=8'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
W=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/dayi_zaman.json') if x[0][0]!='[']; print(W)
U=yuk(Y+'film/ses/dayi.mp3'); U=U*.14/np.sqrt((U[np.abs(U)>.01]**2).mean())
for a,b in ((.75,1.15),(1.15,1.6),(1.85,2.45)): u=np.arange(int((b-a)*sr))/sr; ek(D,bp(r.randn(len(u)),1500,6500)*np.abs(np.sin(u*26))**.6*np.sin(np.pi*u/(b-a))**.4,a,.05)
ek(M,ped([46,53,58,62],6.4,.34,1.2),0); ek(M,tel(34,3,.30,.2),0)
for b,m in ((.2,70),(1.2,74),(2.1,77),(2.7,69),(3.5,74),(4.3,77),(5.0,82)): ek(M,tel(m,2.6,.28),b)
V=np.zeros(len(D)); i=int((.62-W[0][1])*sr); q=U[max(0,-i):]; i=max(0,i); V[i:i+len(q)]=q[:len(V)-i]; e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.42*e); o=o[:int(6.6*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,5.7,6.5],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses2.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
