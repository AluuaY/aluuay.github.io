import json

f = open("../cases.json", encoding="utf-8")
cases = json.load(f)
f.close() 

astana_numbers = []
for cases in cases:
    if cases.get("court") == "Astana":
        astana_numbers.append(cases.get("number"))
print(astana_numbers)
