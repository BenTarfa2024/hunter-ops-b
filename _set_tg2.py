import re, requests

p = r'C:\Users\FUJITSU\.config\opencode\.secrets\crypto-secrets.sh'
t = open(p, encoding='utf-8', errors='ignore').read()
new = '1192520733'
t2 = re.sub(r'(export TELEGRAM_CHAT_ID=")[^"]*"', lambda m: m.group(1) + new + '"', t)
open(p, 'w', encoding='utf-8').write(t2)
print('chat id set:', t2 != t)
for line in t2.splitlines():
    if 'TELEGRAM' in line:
        print(line[:90])

tok = '9223581876:AAEJHXgYKw8FH7EsawuxowKlS0I3BXuOCjw'
r = requests.post(f'https://api.telegram.org/bot{tok}/sendMessage',
                  json={'chat_id': int(new), 'text': '✅ hunter-ops-b: Telegram alerts enabled (chat_id set)'}, timeout=20)
print(r.status_code, r.text[:200])
