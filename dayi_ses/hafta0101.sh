# 28.12–01.01 haftasının sesleri (v4 Turbo)
set -e
for n in 28 29 30 31 cuma0101; do for k in dayi usta; do python3 motor/el_ses.py dayi_ses/$n/${k}_prompt.txt $k dayi_ses/$n; done; done
