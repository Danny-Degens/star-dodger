import json
import traceback

try:
    with open(r'D:\Agent Heartbeat\heartbeat_log.jsonl', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    with open('c:/agent-domains/recent_logs2.txt', 'w', encoding='utf-8') as f:
        for l in lines[-10:]:
            try:
                d = json.loads(l)
                if 'llama3.1' in d.get('result', ''):
                    f.write(f"[{d.get('heartbeat_id')}] RESULT:\n{d.get('result')[:4000]}\n------\n")
            except Exception as e:
                pass
except Exception as e:
    with open('c:/agent-domains/recent_logs2.txt', 'w', encoding='utf-8') as f:
        f.write(str(e))
