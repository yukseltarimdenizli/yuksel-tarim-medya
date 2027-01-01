import sys,subprocess,golge; a,b,c=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; V=golge.hazir(''); Y=golge.yazi_hazir(V[5],V[6],V[2])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv444p',c],stdin=subprocess.PIPE)
for n in range(a,b): p.stdin.write(golge.ciz(n/30,V,Y).tobytes())
p.stdin.close(); print(p.wait())
