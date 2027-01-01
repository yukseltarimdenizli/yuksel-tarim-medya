# 79-120 sn sesi: anlatici + kalem/filiz/tir/harita/Datca/kapi efektleri (muzik muzik.py'de)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=44'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
nr=lambda U:U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D)); SOZ=[]; B0=79
def koy(s,t): i=int((t-B0)*sr); n_=int(.006*sr); s=s.copy(); s[:n_]*=np.linspace(0,1,n_); s[-n_:]*=np.linspace(1,0,n_); V[i:i+len(s)]+=s[:len(V)-i]
def sinir(x,a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(x[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
w=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=nr(yuk(Y+'film/ses/usta.mp3'))
for a,k,t0 in ((52,2,92.6),(54,3,96.7),(57,2,100.9),(59,2,104.7),(61,5,109.0),(66,2,115.6),(68,3,117.1)):
    A=sinir(U,w[a-1][2]-.02,w[a][1]); B=sinir(U,w[a+k-1][2]-.02,w[a+k][1]) if a+k<len(w) else len(U); koy(U[A:B],t0-(w[a][1]-A/sr)); SOZ.append((t0,round(t0+w[a+k-1][2]-w[a][1],2))); print([q[0] for q in w[a:a+k]],SOZ[-1])
def dosya(kl,t0,bol=None):
    z=[x for x in el_ses.kelime_zamanlari(Y+f'film/{kl}/usta_zaman.json') if x[0][0]!='[']; x=nr(yuk(Y+f'film/{kl}/usta.mp3'))
    if bol: i,t1=bol; c=(z[i-1][2]+z[i][1])/2; koy(x[:int(c*sr)],t0-z[0][1]); koy(x[int(c*sr):],t1-(z[i][1]-c)); SOZ.extend([(t0,t0+z[i-1][2]-z[0][1]),(t1,t1+z[-1][2]-z[i][1])])
    else: koy(x,t0-z[0][1]); SOZ.append((t0,t0+z[-1][2]-z[0][1]))
    print(kl,[q[0] for q in z],SOZ[-2:])
dosya('ses2',79.55,(4,83.45)); dosya('ses3',89.3)
W=lambda d:np.arange(int(d*sr))/sr; G=lambda u:r.randn(len(u)); e_=lambda x,t,g:ek(D,x,t-B0,g)
u=W(.55)
for b in (92,96,100,104): e_(bp(G(u),700,7000)*np.sin(np.pi*u/.55)**2,b-.38,.16)
# 92 yuklu tir: dizel + cakil
u=W(3.9); f=11+1.3*u; fa=np.cumsum(f)/sr; e_((lp(G(u),210)*1.9+.5*np.sin(2*np.pi*fa*2))*(.5+.5*(np.sin(2*np.pi*fa)>0))*np.sin(np.pi*u/3.9)**.45,92.05,.17); e_(bp(G(u),900,4800)*(.4+.6*np.interp(u,np.linspace(0,3.9,120),r.rand(120)))*np.sin(np.pi*u/3.9)**.6,92.05,.045)
# 96 gece: yaklasan tir + circir bocegi
e_(bp(G(u),70,900)*(u/3.9)**1.8*((3.9-u)/.25).clip(0,1),96.05,.30)
for k in range(26): z=W(.055); e_(np.sin(2*np.pi*4300*z)*np.sin(np.pi*z/.055)**2*(.6+.4*np.sin(2*np.pi*60*z)),96.1+k*.15,.011)
# 100 harita: her yol ucunda ince can
for n_,m in enumerate((77,81,84,86,89,91,93,96,98,101,103,105,108,110,113)): e_(tel(min(108,m),1.5,.05),100.5+.11*n_+.6,1); 
u=W(2.6); e_(bp(G(u),500,5200)*np.sin(np.pi*u/2.6)**2,100.3,.075)
# 104 Datca: kus, el freni, sinyal tiki
for b in (104.3,104.5,105.2,105.38,106.4,106.62,107.2): z=W(.13); f0=3100+900*r.rand(); e_(np.sin(2*np.pi*np.cumsum(f0+900*np.sin(2*np.pi*11*z))/sr)*np.sin(np.pi*z/.13)**2,b,.028)
z=W(.5); e_(bp(G(z),1800,8500)*np.exp(-z*7),104.25,.13)
for k in range(5):
    for d_,f0 in ((0,1500),(.345,1150)): z=W(.03); e_(np.sin(2*np.pi*f0*z)*np.exp(-z*200),104.17+k*.69+d_,.05)
# 108 kalem
def kal(b,d,g): z=W(d); e_(bp(G(z),1700,7200)*(.6+.4*np.abs(np.sin(z*39)))*np.sin(np.pi*z/d)**.35,b,g)
kal(108.95,1.15,.045); kal(110.5,.55,.08)
for b,d in ((111.28,.26),(111.60,.24),(111.86,.24),(112.14,.32)): kal(b,d,.07)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+D*(1-.45*e); o=o[:int(41*sr)]; o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses10.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
open('/home/claude/film/final/soz10.txt','w').write(repr([(float(a),float(b)) for a,b in SOZ]))
