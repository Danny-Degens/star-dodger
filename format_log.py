import json
with open(r'D:\Agent Heartbeat\heartbeat_log.jsonl', 'r', encoding='utf-8') as f:
    lines = f.readlines()
with open('c:/agent-domains/recent_logs.txt', 'w', encoding='utf-8') as f:
    for l in lines[-10:]:
        try:
            d = json.loads(l)
            if 'llama3.1' in d.get('result', ''):
                f.write(f"[{d.get('heartbeat_id')}] RESULT:\n{d.get('result')[:2000]}\n------\n")
        except Exception as e:
            pass
