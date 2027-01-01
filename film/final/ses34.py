# 3-4. sahne sesi: anlatici + toprakta catirti + filiz cikisi + sabah kuslari + muzik (gecici)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=10'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
W=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=yuk(Y+'film/ses/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D))
def sinir(a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(U[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
for a,k,t0 in ((7,8,.35),(15,3,5.0)):
    A=sinir(W[a-1][2]-.02,W[a][1]); B=sinir(W[a+k-1][2]-.02,W[a+k][1]); q=U[A:B].copy(); q[:260]*=np.linspace(0,1,260); q[-260:]*=np.linspace(1,0,260); i=int((t0-(W[a][1]-A/sr))*sr); V[i:i+len(q)]+=q; print([w[0] for w in W[a:a+k]],t0,round(t0+W[a+k-1][2]-W[a][1],2))
for _ in range(170): b=1.15+2.6*r.beta(1.6,1.1); L=int(r.uniform(.006,.022)*sr); ek(D,bp(r.randn(L+300),500,3800)[300:]*np.exp(-np.linspace(0,6,L)),b,r.uniform(.03,.15))
u=np.arange(int(.35*sr))/sr; ek(D,bp(r.randn(len(u)),250,2600)*np.exp(-u*13)*.5,3.42)
# kuslar
for b0,f0,g0 in ((4.35,3300,.018),(4.6,3900,.014),(5.9,3050,.013),(6.9,3600,.018),(7.15,4100,.013)):
    for k in range(r.randint(2,4)): u=np.arange(int(.085*sr))/sr; ek(D,np.sin(2*np.pi*(f0*u+900*np.sin(2*np.pi*9*u)/56))*np.sin(np.pi*u/.085)**2,b0+k*.12,g0)
ek(M,ped([43,50,55,58],4.3,.34,1.2),0); ek(M,ped([50,57,62,66],4.8,.42,.5),3.5); ek(M,tel(38,3.4,.30,.2),3.5)
for b,m in ((.3,67),(1.0,70),(1.75,74),(2.4,70),(3.0,74),(3.5,78),(4.1,81),(4.7,74),(5.4,78),(6.1,81),(6.8,86),(7.4,81)): ek(M,tel(m,2.6,.28),b)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.42*e); o=o[:int(8.5*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,7.7,8.5],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses34.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
