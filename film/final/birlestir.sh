# final sahneleri birlestirir. kullanim: bash birlestir.sh <saniye: 28|33|38>
cd /home/claude/film/final; SON=${1:-33}; FO=$(echo "$SON" | awk '{print $1-.6}')
G="format=gbrp,curves=master='0/0 .25/.225 .6/.63 .85/.885 1/1',colorbalance=rm=.025:bm=-.02:rh=.015:bh=-.02,vignette=PI/11,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; C="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -crf 17 -preset veryfast"; N="format=yuv444p,setsar=1,fps=30,settb=1/30"; P="tpad=stop_mode=clone:stop_duration=0.4"
F="/mnt/user-data/outputs/Film - biten kısım.mp4"
printf "file cizgi/a.mkv\nfile cizgi/b.mkv\n" > l5.txt; printf "file kilit/a.mkv\n" > l6.txt; ls kapi/?.mkv 2>/dev/null | sed 's/^/file /' > l7.txt; ls saha/?.mkv 2>/dev/null | sed 's/^/file /' > l8.txt; ls mak/p*.mkv 2>/dev/null | sed 's/^/file /' > l9.txt; ls basak/?.mkv 2>/dev/null | sed 's/^/file /' > l10.txt; ls sevk/s?.mkv 2>/dev/null | sed 's/^/file /' > l11.txt; ls yeni/?.mkv 2>/dev/null | sed 's/^/file /' > l12.txt; ls son/s.mkv 2>/dev/null | sed 's/^/file /' > l13.txt
I="-framerate 30 -i tam/%04d.jpg"; FC="[0:v]trim=end_frame=150,$P,$N[s0];"; n=1
for l in 2 3 4 5 6 7 8 9 10 11 12 13; do [ -s l$l.txt ] && { I="$I -f concat -safe 0 -i l$l.txt"; FC="$FC[$n:v]$P,$N[s$n];"; n=$((n+1)); }; done
OF=(0 5 11 15 19 24 28 33 38 79 92 108 113); DU=(0 0.3 0.4 0.3 0.3 0.3 0.2 0.0334 0.0334 0.0334 0.0334 0.35 0.4); o=s0
for ((i=1;i<n;i++)); do FC="$FC[$o][s$i]xfade=fade:duration=${DU[$i]}:offset=${OF[$i]}[x$i];"; o=x$i; done
A=""; k=0; for p in "ses1 0" "ses2 5000" "ses34 11000" "ses56 19000" "ses7 28000" "ses8 33000" "ses9 38000" "ses10 79000" "muzik 0"; do set -- $p; [ -f $1.wav ] && { I="$I -i $1.wav"; t=""; [ $1 = ses1 ] && t="atrim=0:5.6,"; FC="$FC[$((n+k)):a]${t}adelay=$2[a$k];"; A="$A[a$k]"; k=$((k+1)); }; done
FC="$FC[$o]$G[v];${A}amix=$k:normalize=0:duration=longest,atrim=0:${SON},afade=t=out:st=$FO:d=0.6,volume=${KAZ:-5.2}dB,alimiter=limit=0.84:level=0:attack=4:release=80[s]"
ffmpeg -v error -y $I -filter_complex "$FC" -map "[v]" -map "[s]" $C -t $SON -ar 44100 -c:a aac -b:a 192k -movflags +faststart "$F"
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration -of csv=p=0 "$F"; ls -la "$F"
