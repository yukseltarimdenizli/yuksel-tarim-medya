# 7. sahne sesi (28-33 sn): anlatici + kapi + disarisi + muzik (gecici)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=11'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
WK=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=yuk(Y+'film/ses/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D))
def sinir(a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(U[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
for a,k,t0 in ((28,2,.62),):
    A=sinir(WK[a-1][2]-.02,WK[a][1]); B=sinir(WK[a+k-1][2]-.02,WK[a+k][1] if a+k<len(WK) else len(U)/sr); q=U[A:B].copy(); q[:260]*=np.linspace(0,1,260); q[-260:]*=np.linspace(1,0,260); i=int((t0-(WK[a][1]-A/sr))*sr); V[i:i+len(q)]+=q; print([w[0] for w in WK[a:a+k]],t0,round(t0+WK[a+k-1][2]-WK[a][1],2))
# kapi: mandal, ahsap gicirti, hafif vurus
def tik(b,f0,g0,uz=.05): u=np.arange(int(uz*6*sr))/sr; ek(D,(np.sin(2*np.pi*f0*u)+.6*np.sin(2*np.pi*f0*2.7*u)+.8*r.randn(len(u))*np.exp(-u*160))*np.exp(-u/uz*1.4),b,g0)
tik(.05,700,.10,.04)
u=np.arange(int(2.1*sr))/sr; fr=46+34*np.sin(np.pi*u/2.1)+7*np.sin(2*np.pi*1.7*u); fa=np.cumsum(fr)/sr; di=(fa%1<.12).astype(float)*(.7+.5*r.rand(len(u))); ek(D,bp(di,420,2400)*np.sin(np.pi*u/2.1)**.8*(.45+.55*np.sin(2*np.pi*.9*u+.4)**2),.22,.16); tik(2.5,95,.16,.07)
# isik ve disari: ruzgar, kuslar
u=np.arange(int(5.3*sr))/sr; ek(D,bp(r.randn(len(u)),180,1600)*np.clip(u/2.2,0,1)**1.5*(.8+.2*np.sin(u*1.9)),0,.045)
for b in (1.9,2.15,2.45,3.3,3.5,4.2,4.38,4.6):
    u=np.arange(int(.13*sr))/sr; f0=3100+900*r.rand(); ek(D,np.sin(2*np.pi*np.cumsum(f0+900*np.sin(2*np.pi*11*u))/sr)*np.sin(np.pi*u/.13)**2,b,.022+.012*r.rand())
u=np.arange(int(1.6*sr))/sr; ek(D,bp(r.randn(len(u)),250,4200)*np.sin(np.pi*u/1.6)**2,2.5,.07)
ek(M,ped([41,53,57,60,65],2.4,.44,.35),0); ek(M,ped([43,55,59,62,67],1.5,.48,.4),2.0); ek(M,ped([36,48,60,64,67,72],2.6,.60,.25),3.2)
for b in (0,2.0,3.2): ek(M,tel({0:41,2.0:43,3.2:36}[b],3.,.34,.2),b)
for b,m in ((.05,77),(.45,81),(.85,84),(1.3,89),(1.7,84),(2.0,83),(2.35,86),(2.7,91),(3.2,88),(3.2,84),(3.6,91),(4.0,96),(4.4,91),(4.8,88)): ek(M,tel(m,2.6,.30),b)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.42*e); o=o[:int(5.4*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,4.9,5.4],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses7.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
