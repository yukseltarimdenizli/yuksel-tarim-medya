set -e
cd "$(git rev-parse --show-toplevel)"; git pull --rebase
python3 motor/el_ses.py dayi_ses/mirac0104/dayi_prompt.txt dayi dayi_ses/mirac0104
python3 motor/el_ses.py dayi_ses/mirac0104/usta_prompt.txt usta dayi_ses/mirac0104
ls -la dayi_ses/mirac0104
git add dayi_ses/mirac0104 && git commit -m "Miraç Kandili sesleri (eleven_v4_turbo)" && git push
