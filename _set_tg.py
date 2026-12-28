import re
p = r'C:\Users\FUJITSU\.config\opencode\.secrets\crypto-secrets.sh'
t = open(p, encoding='utf-8', errors='ignore').read()
new = '9223581876:AAEJHXgYKw8FH7EsawuxowKlS0I3BXuOCjw'
t2 = re.sub(r'(export TELEGRAM_BOT_TOKEN=")[^"]*"', lambda m: m.group(1) + new + '"', t)
if t2 == t:
    # try unquoted form
    t2 = re.sub(r'(export TELEGRAM_BOT_TOKEN=)[^\s"\']+', lambda m: m.group(1) + new, t)
open(p, 'w', encoding='utf-8').write(t2)
print('changed', t2 != t)
for line in t2.splitlines():
    if 'TELEGRAM' in line:
        print(line[:100])
