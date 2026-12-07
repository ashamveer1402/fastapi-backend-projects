import json
payload={"endpoint": "/items", "ative": True,"tags": ["fast","api"],"note":None}

json_text=json.dumps(payload,indent=2)

print(type(json_text),"\n" + json_text)

parsed=json.loads(json_text)
print(type(parsed),parsed["tags"])