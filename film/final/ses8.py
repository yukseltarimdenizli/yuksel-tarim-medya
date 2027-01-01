# 8. sahne sesi (33-38 sn): disarisi + logo + muzik yukselisi (gecici)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=11'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
WK=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=yuk(Y+'film/ses/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D))
def sinir(a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(U[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
for a,k,t0 in ():
    A=sinir(WK[a-1][2]-.02,WK[a][1]); B=sinir(WK[a+k-1][2]-.02,WK[a+k][1] if a+k<len(WK) else len(U)/sr); q=U[A:B].copy(); q[:260]*=np.linspace(0,1,260); q[-260:]*=np.linspace(1,0,260); i=int((t0-(WK[a][1]-A/sr))*sr); V[i:i+len(q)]+=q; print([w[0] for w in WK[a:a+k]],t0,round(t0+WK[a+k-1][2]-WK[a][1],2))
u=np.arange(int(5.4*sr))/sr; ek(D,bp(r.randn(len(u)),180,1600)*(.8+.2*np.sin(u*1.9)),0,.045)
for b in (.5,.72,3.9,4.1):
    u=np.arange(int(.13*sr))/sr; f0=3100+900*r.rand(); ek(D,np.sin(2*np.pi*np.cumsum(f0+900*np.sin(2*np.pi*11*u))/sr)*np.sin(np.pi*u/.13)**2,b,.02)
# logo: hizlanan havalanma, derin vurus, altin pariltisi
u=np.arange(int(1.5*sr))/sr; ek(D,bp(r.randn(len(u)),250,5200)*(u/1.5)**2.2*np.clip((1.5-u)/.12,0,1),.75,.15)
u=np.arange(int(1.6*sr))/sr; ek(D,np.sin(2*np.pi*(46*u+18*(1-np.exp(-u*9))/9*2))*np.exp(-u*3.2),2.2,.30)
for k,m in enumerate((96,100,103,108)): ek(D,tel(m,1.9,.045),2.22+.07*k)
ek(M,ped([41,53,57,60,65,69],2.3,.58,.25),0); ek(M,ped([36,48,55,60,64,67,72],3.3,.72,.12),2.2)
ek(M,tel(41,3.,.36,.2),0); ek(M,tel(36,3.6,.42,.2),2.2)
for b,m in ((0,89),(.37,93),(.74,96),(1.1,93),(1.47,89),(1.83,91),(2.2,96),(2.2,84),(2.2,88),(2.57,91),(2.94,88),(3.3,91),(3.67,96),(4.04,100),(4.4,96),(4.77,91)): ek(M,tel(m,2.6,.30),b)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+(M*.55+D)*(1-.42*e); o=o[:int(5.4*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,4.9,5.4],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses8.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
