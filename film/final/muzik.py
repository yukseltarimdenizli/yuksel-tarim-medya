# kaba videodaki heyecanli muzik (kullanici 01.01.2027: "sahaya girerken heyecan ureten muzik guzeldi"): ayni ritim, ayni yerde.
# yalniz yukselis (26,4 sn) + ritim bolumu; eski gecici efektler (kalem, anahtar, gicirti) cikarildi. 29. sn'de vurus baslar.
import os,re,sys
sys.path.insert(0,'/home/claude/film/sb'); os.chdir('/home/claude/film/sb'); K=open('kabases.py').read()
ol='np.percentile(np.abs(o),99.7)'; g={}
if not os.path.exists('kaba_olcek.txt'):
    exec(K.replace("h=wave.open('kaba.wav','wb')","h=wave.open('/tmp/_k.wav','wb')").replace("o=np.tanh(o/"+ol,"OLC="+ol+"; o=np.tanh(o/"+ol),g); open('kaba_olcek.txt','w').write(str(g['OLC']))
OLC=float(open('kaba_olcek.txt').read())
bas=K[:K.index('# 0-28 hikaye')]; yuk=K[K.index('AK=[(38'):K.index('# 0-28 hikaye')]+K[K.index('MEL=['):K.index('for k in range(26)')]+K[K.index('# 28 kapi'):K.index('# kesme vuruslari')]+K[K.index("h=wave.open('/home/claude/film/logo5/ses.wav')"):K.index('ir=r.randn(int(1.9*sr))')]; yan=K[K.index('ir=r.randn(int(1.9*sr))'):K.index("h=wave.open('kaba.wav'")]
kes="for b in (33,38,43,48,52,55,59,63,67,73): u=np.arange(int(.55*sr))/sr; ek(D,bp(r.randn(len(u)),700,7000)*np.sin(np.pi*u/.55)**2*.20,b-.38)\n"
g={}; exec(bas+yuk+kes+yan.replace(ol,'OLC_'),dict(OLC_=OLC) if 0 else g.update(OLC_=OLC) or g); np,o,sr,wave=g['np'],g['o'],g['sr'],g['wave']
# anlatici konusurken kisilir (film saniyeleri)
SOZ=[(28.62,29.7)]+(eval(open('/home/claude/film/final/soz9.txt').read()) if os.path.exists('/home/claude/film/final/soz9.txt') else [])+(eval(open('/home/claude/film/final/soz10.txt').read()) if os.path.exists('/home/claude/film/final/soz10.txt') else [])
t=np.arange(len(o))/sr; d=np.zeros(len(o))
for a,b in SOZ: d=np.maximum(d,np.clip((t-a+.25)/.25,0,1)*np.clip((b+.30-t)/.30,0,1))
o=o*.78*(1-.50*d); o[t<26.3]=0
h=wave.open('/home/claude/film/final/muzik.wav','wb'); h.setparams((1,2,sr,0,'NONE','')); h.writeframes((o.clip(-1,1)*32767).astype(np.int16).tobytes()); h.close()
k=wave.open('kaba.wav'); E=np.frombuffer(k.readframes(k.getnframes()),np.int16)/32768
for a,b in ((26.4,28),(29,31),(31,33),(33,38),(43,50)): r=lambda x:round(20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-9),1); print(a,b,'eski',r(E*.62),'yeni',r(o))
