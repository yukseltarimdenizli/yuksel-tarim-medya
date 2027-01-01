# 5-6. sahne sesi (19-28 sn): anlatici + kalem + anahtar + kilit + muzik (gecici)
import numpy as np,sys,wave,os,subprocess
sys.path.insert(0,'/home/claude/film/final/cizgi'); os.chdir('/home/claude/film/final/cizgi'); import buyu as by
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=11'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
WK=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=yuk(Y+'film/ses/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D))
def sinir(a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(U[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
for a,k,t0 in ((18,5,.95),(23,5,5.35)):
    A=sinir(WK[a-1][2]-.02,WK[a][1]); B=sinir(WK[a+k-1][2]-.02,WK[a+k][1]); q=U[A:B].copy(); q[:260]*=np.linspace(0,1,260); q[-260:]*=np.linspace(1,0,260); i=int((t0-(WK[a][1]-A/sr))*sr); V[i:i+len(q)]+=q; print([w[0] for w in WK[a:a+k]],t0,round(t0+WK[a+k-1][2]-WK[a][1],2))
# kalem
for (t_,Q) in by.YOL: a,b=t_[0]/30,t_[-1]/30; u=np.arange(int((b-a)*sr))/sr; ek(D,bp(r.randn(len(u)),1700,7000)*(.6+.4*np.abs(np.sin(u*40)))*np.sin(np.pi*u/(b-a))**.3,a,.055)
# anahtar pariltisi, deligen girme, tik, don, kilit dili
for m,g0 in ((98,.05),(103,.035)): ek(D,tel(m,1.6,g0),4.05)
def tik(b,f0,g0,uz=.05): u=np.arange(int(uz*6*sr))/sr; ek(D,(np.sin(2*np.pi*f0*u)+.6*np.sin(2*np.pi*f0*2.7*u)+.8*r.randn(len(u))*np.exp(-u*160))*np.exp(-u/uz*1.4),b,g0)
u=np.arange(int(.75*sr))/sr; ek(D,bp(r.randn(len(u)),1200,5200)*np.sin(np.pi*u/.75)**2*(.5+.5*np.abs(np.sin(u*70))),5.35,.05); tik(6.13,1900,.05); tik(6.55,900,.05,.03); tik(6.9,1300,.05,.03); tik(7.28,520,.22,.06); tik(7.33,1700,.07,.04)
u=np.arange(int(1.9*sr))/sr; ek(D,bp(r.randn(len(u)),300,5500)*(u/1.9)**2.4,7.3,.15)
ek(M,ped([46,53,58,62],4.9,.36,1.0),0); ek(M,ped([41,53,57,60],2.5,.36,.5),4.7); ek(M,ped([48,55,60,64,67],2.9,.46,.4),7.1); ek(M,tel(36,3.4,.30,.2),7.3)
for b,m in ((.2,65),(.75,70),(1.3,74),(1.85,77),(2.4,79),(2.95,82),(3.3,86),(4.1,81),(4.9,77),(5.6,72),(6.3,77),(7.3,84),(7.7,79),(8.1,84),(8.5,88)): ek(M,tel(m,2.6,.28),b)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.42*e); o=o[:int(9.4*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,8.9,9.4],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses56.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
