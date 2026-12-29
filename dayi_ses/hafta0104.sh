# 04-08.01.2027 haftasının sesleri (v4 Turbo): bash dayi_ses/hafta0104.sh 33 34 35
set -e
for n in "$@"; do for k in dayi usta; do python3 motor/el_ses.py dayi_ses/$n/${k}_prompt.txt $k dayi_ses/$n; done; done
