import json

f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close()

count = 0
for case in cases:
    if case.get("client") =="ТОО Омега":
        count += 1 
print("Дел у ТОО Омега: ", count)
