p = r'C:\tmp\opencode\work\remote_ci_b\cloud_digest.py'
t = open(p, encoding='utf-8').read()
t = t.replace('important.append("⚠️ فشل run: "', 'important.append("🔥⚠️ فشل run: "')
t = t.replace('important.append("📉 هبوط TVL', 'important.append("🔥📉 هبوط TVL')
t = t.replace('important.append("🐋 whale_flows', 'important.append("🔥🐋 whale_flows')
t = t.replace('text = "🚨 hunter-ops-b — تنبيه مهم', 'text = "🔥 hunter-ops-b — تنبيه مهم')
open(p, 'w', encoding='utf-8').write(t)
print("patched")
for l in t.splitlines():
    if 'important.append' in l or 'text = ' in l:
        print(l.strip()[:100])
