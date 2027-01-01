# 9-17. sahne sesi (38-79 sn): anlatici + makine sesleri (muzik muzik.py'den gelir)
import numpy as np,sys,wave,os,subprocess
os.chdir('/home/claude/film/sb'); s=open('kabases.py').read(); exec(s[:s.index('AK=[(38')].replace('T=120','T=43'))
Y='/home/claude/yuksel-tarim-medya/'; sys.path.insert(0,Y+'motor'); import el_ses
yuk=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768.
WK=[x for x in el_ses.kelime_zamanlari(Y+'film/ses/usta_zaman.json') if x[0][0]!='[']; U=yuk(Y+'film/ses/usta.mp3'); U=U*.13/np.sqrt((U[np.abs(U)>.01]**2).mean()); V=np.zeros(len(D))
def sinir(a,b): i,j=int(a*sr),int(max(b,a+.02)*sr); m=int(.02*sr); e=np.convolve(U[i:j+m]**2,np.ones(m),'valid'); return i+int(np.argmin(e))+m//2
SOZ=[]
for a,k,t0 in ((30,3,38.6),(33,2,43.5),(35,2,48.5),(37,2,52.4),(39,2,55.5),(41,2,59.5),(43,2,63.5),(45,2,67.6),(47,2,73.6)):
    t0-=38; A=sinir(WK[a-1][2]-.02,WK[a][1]); B=sinir(WK[a+k-1][2]-.02,WK[a+k][1]); q=U[A:B].copy(); q[:260]*=np.linspace(0,1,260); q[-260:]*=np.linspace(1,0,260); i=int((t0-(WK[a][1]-A/sr))*sr); V[i:i+len(q)]+=q; b=t0+WK[a+k-1][2]-WK[a][1]; SOZ.append((round(t0+38,2),round(b+38,2))); print([w[0] for w in WK[a:a+k]],SOZ[-1])
W=lambda d:np.arange(int(d*sr))/sr; G=lambda u:r.randn(len(u))
# 43-48 pulluk: demir vuruslari + dokulen toprak
for i,b in enumerate((.10,.75,1.25,2.0,2.75)):
    u=W(1.0); f=(212,188,236,201,224)[i]; ek(D,sum(a*np.sin(2*np.pi*f*k*u)*np.exp(-u*(3+k*1.3)) for k,a in ((1,.6),(2.76,.5),(5.4,.35),(8.9,.2))),5+b,.085)
    u=W(1.5); ek(D,bp(G(u),350,3200)*(u/.12).clip(0,1)*np.exp(-u*2.6)*(.55+.45*np.abs(np.interp(u,np.linspace(0,1.5,90),r.randn(90)))),5+b+.08,.15)
for _ in range(150): b=5.3+4.2*r.rand(); u=W(.03); ek(D,bp(G(W(.04)),500,2600)[:len(u)]*np.exp(-u*150),b,r.uniform(.04,.16))
# 48-52 bugday yagmuru: ince tikirtilar
u=W(3.9); ek(D,bp(G(u),2600,9500)*np.sin(np.pi*u/3.9)**.6*(.6+.4*np.sin(u*9)**2),10.05,.028)
for _ in range(420): b=10.2+3.6*r.rand(); u=W(.018); f=r.uniform(2200,5200); ek(D,np.sin(2*np.pi*f*u)*np.exp(-u*330),b,r.uniform(.006,.035))
# 52-55 rotovator: bicak donusu
u=W(2.9); ek(D,bp(G(u),160,1500)*(.35+.65*np.abs(np.sin(np.pi*(9+2.2*u)*u))**3)*np.sin(np.pi*u/2.9)**.5,14.05,.16)
# 55-59 gubre: agir zincir/tambur
u=W(3.8); ek(D,(bp(G(u),90,700)*(.5+.5*np.sin(2*np.pi*6.5*u))+.35*np.sin(2*np.pi*52*u))*np.sin(np.pi*u/3.8)**.5,17.1,.12)
# 59-63 silaj: uguldayan rotor + kiyilmis misir savrulmasi
u=W(3.9); ek(D,(np.sin(2*np.pi*(118*u+5*u*u))*.28+bp(G(u),420,4800)*(.55+.45*np.sin(2*np.pi*24*u)))*(u/.25).clip(0,1)*((3.9-u)/.3).clip(0,1),21.05,.125)
# 63-67 traktor: dizel
u=W(3.9); f=13.5+1.5*u; fa=np.cumsum(f)/sr; ek(D,(lp(G(u),240)*1.6+.6*np.sin(2*np.pi*fa*2))*(.45+.55*(np.sin(2*np.pi*fa)>0))*np.sin(np.pi*u/3.9)**.45,25.05,.17)
# 67-73 saman: kuru hisirti, tutamlar duserken
u=W(5.6); z=np.interp(u,np.linspace(0,5.6,46),.35+.65*r.rand(46)); ek(D,bp(G(u),1500,8200)*z*((u-.1)/.7).clip(0,1)*((5.6-u)/.4).clip(0,1),29.2,.105); ek(D,bp(G(u),180,900)*z*((u-.5)/.7).clip(0,1)*((5.6-u)/.4).clip(0,1),29.2,.07)
# 73-79 romork: hidrolik, en ustte tok vurus
u=W(4.2); ek(D,(np.sign(np.sin(2*np.pi*(150+16*u)*u))*.05+bp(G(u),300,1300)*.35)*np.sin(np.pi*u/4.2)**.4,35.4,.16); u=W(.9); ek(D,np.sin(2*np.pi*62*u)*np.exp(-u*7)+.25*bp(G(u),300,1800)*np.exp(-u*18),39.55,.26)
e=np.convolve((np.abs(V)>.02).astype(float)[::441],np.ones(40)/40,'same'); e=np.interp(np.arange(len(V)),np.arange(len(e))*441,np.clip(e*2,0,1))
o=V+D*(1-.45*e); o=o[:int(41.2*sr)]; o*=np.interp(np.arange(len(o))/sr,[0,.03,40.9,41.2],[0,1,1,0]); o=np.tanh(o*1.1)*.9
h=wave.open('/home/claude/film/final/ses9.wav','wb');h.setparams((1,2,sr,0,'NONE',''));h.writeframes((o*32767).astype(np.int16).tobytes());h.close()
open('/home/claude/film/final/soz9.txt','w').write(repr(SOZ)); print('ses',20*np.log10(np.sqrt((V[np.abs(V)>.01]**2).mean())),'efekt',[round(20*np.log10(np.sqrt((D[int(a*sr):int((a+2)*sr)]**2).mean())),1) for a in (5.5,11,15,18,22,26,30.5,36.5)])
