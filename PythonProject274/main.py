# задача 416
# Вводиться список чисел. Всі числа списку знаходяться на одному рядку.
# Виведіть ті його елементи, які зустрічаються в списку лише один раз.
# Елементи потрібно виводити в тому порядку, в якому вони зустрічаються в списку.
#
# Вхідні дані:
#
# 4 5 6 6 6 5 4 4 7 4
#
# Вихідні дані:
#
# 7

numbers = list(map(int, input("Enter numbers: ").split()))
unique_numbers = []
for it in numbers:
    count = numbers.count(it)
    if count == 1:
        unique_numbers.append(str(it))
result = " ".join(unique_numbers)
print(result)