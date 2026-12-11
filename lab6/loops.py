def fee(amount):
    result = amount * 0.01
    if result < 2000:
        return 2000
    return result

for i in range(1, 11):
    amount = i * 100000
    print(amount, fee(amount))

try:
    debt =int(input("Сумма долга: "))
    pay = int(input("Платеж в месяц: "))
    month = 0
    while debt > 0:
        month = month +1
        debt = debt - pay
        if debt < 0:
            debt = 0
            print("Месяц", month, "осталось", debt)
        print("Выплачено за", month, "мес.")
except ValueError:
    print("Нужно ввести число")



count = 0
total = 0
biggest = 0 
while True:
    fine = int(input("Сумма штрафа (0 выход): "))
    if fine == 0:
        break
    count = count + 1
    total = total + fine
    if fine > biggest:
        biggest = fine 
print("Штрафов: ", count)
print("Сумма: ", total)
print("наибольший: ", biggest)
