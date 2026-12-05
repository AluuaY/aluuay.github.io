import json 

f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close()
client_counts = {}
for case in cases:
    client = cases.gert("client")
    client_counts[client] = client_counts.get(client, 0) +1

print(client_counts)


