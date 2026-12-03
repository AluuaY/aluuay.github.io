import sqlite3
mrp = 4325

con = sqlite3.connect("project.db")
sql = "SELECT services.name, services.days, services.cost_mrp, agencies.name FROM services JOIN agencies ON services.agency_id = agencies.id"
rows = con.execute(sql)

count = 0
free = 0
total_days = 0
for row in rows:
    print( row[0], "-", row[3])
    if row[1] == 0:
        print ( " срок: в тот же день")
    else:
        print ( " срок: ", row[1], " раб. дн.")
    if row[2] == 0:
        print( "бесплатно ")
        free = free + 1
    else:
        print( " стоимость: " , row[2], "МРП, это", 
    round(row[2] * mrp, 2), "тенге")
    count = count + 1        
    total_days = total_days + row[1]

print("Всего услуг:", count)
print(" Бесплатных: ", free)
print(" Платных:", count - free)
print( " Средний срок", round( total_days / count, 1), "раб. дн,")
con.close()


