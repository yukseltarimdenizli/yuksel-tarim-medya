# anlatici + dede sesi yerlestirme, muzik kisma -> son.wav
import sys,subprocess,wave,numpy as np
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses; sr=44100
def yuk(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
U,DY=yuk(Y+'film/ses/usta.mp3'),yuk(Y+'film/ses/dayi.mp3'); w=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if not x[0].startswith('[')]
#      (ilk kelime sirasi, kelime sayisi, filmdeki sn)
PL=[(0,7,.6),(7,8,11.3),(15,3,16.3),(18,5,19.9),(23,5,24.4),(28,2,28.6),(30,3,38.6),(33,2,43.5),(35,2,48.5),(37,2,52.4),(39,2,55.5),(41,2,59.5),(43,2,63.5),(45,2,67.6),(47,2,73.6),(52,2,92.6),(54,3,96.7),(57,2,100.9),(59,2,104.7),(61,5,109.2),(66,2,115.6),(68,3,117.1)]
V=np.zeros(sr*120); 
def sinir(x,a,b):  # iki kelime arasinda en sessiz nokta
    i,j=int(a*sr),int(max(b,a+.02)*sr); n=int(.02*sr); e=np.convolve(x[i:j+n]**2,np.ones(n),'valid'); return i+int(np.argmin(e))+n//2
def koy(s,t): i=int(t*sr); n=int(.006*sr); s=s.copy(); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); V[i:i+len(s)]+=s[:len(V)-i]
rms=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean()); g=.13
son=0
for a,n,t in PL:
    A=sinir(U,w[a-1][2]-.02,w[a][1]) if a else 0; B=sinir(U,w[a+n-1][2]-.02,w[a+n][1]) if a+n<len(w) else len(U); s=U[A:B]*g/rms(U); bas=w[a][1]-A/sr; koy(s,t-bas); b=t+w[a+n-1][2]-w[a][1]; print(f"{t:6.1f}-{b:6.1f}",' '.join(q[0] for q in w[a:a+n]),'!!' if t-bas<son-.05 else ''); son=b
def ek_(kl,t0,bol=None):
    z=[x for x in el_ses.kelime_zamanlari(Y+f'film/{kl}/usta_zaman.json') if x[0][0]!='[']; x=yuk(Y+f'film/{kl}/usta.mp3'); x=x*g/rms(x)
    if bol: i,t1=bol; c=(z[i-1][2]+z[i][1])/2; koy(x[:int(c*sr)],t0-z[0][1]); koy(x[int(c*sr):],t1-(z[i][1]-c))
    else: koy(x,t0-z[0][1])
    print(kl,t0,z[-1][2]-z[0][1])
ek_('ses2',79.55,(4,83.45)); ek_('ses3',89.3)
koy(DY*g*1.08/rms(DY),5.62)
h=wave.open('kaba.wav'); M=np.frombuffer(h.readframes(h.getnframes()),np.int16)/32768; M=M[:len(V)]
e=np.convolve(np.abs(V),np.ones(sr//5)/(sr//5),'same')[::441]; e=(e>.004).astype(float); k=np.concatenate([np.ones(12),np.zeros(1)]); e=np.convolve(e,np.ones(45)/45,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*1.6,0,1))
o=V+M*.62*(1-.55*e); o=np.tanh(o*1.1)*.9; h=wave.open('son.wav','wb'); h.setparams((1,2,sr,0,'NONE','')); h.writeframes((o*32767).astype(np.int16).tobytes()); h.close()
for a,b in ((0,28),(43,79),(91,113)): 
    q=slice(a*sr,b*sr); m=e[q]>.9; print(a,'ses',round(20*np.log10(rms(V[q][m])),1),'muzik',round(20*np.log10(np.sqrt(((M*.62*(1-.55*e))[q][m]**2).mean())),1))
