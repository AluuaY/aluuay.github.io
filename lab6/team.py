import json
f = open("../lab4/employees.json", encoding="utf-8")
employees = json.load(f)
f.close()

for e in employees:
    print(e["name"], e["position"])
rich = []
for e in employees:
    if e["salary"] > 600000:
        rich.append(e["name"])
print(rich)
print("Сколько:", len(rich))

by_dept = {}
for e in employees:
    d = e["department_id"]
    by_dept[d] = by_dept.get(d, 0) + 1
print(by_dept)
total = 0
for e in employees:
    total = total + e["salary"]
print("Средняя зарплата:", round(total / len(employees)))
