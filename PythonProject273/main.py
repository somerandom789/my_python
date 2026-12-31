# задача 418
# Напишіть програму для доступу до індексу цілочисельних елементів списку.
# Числа списку вводяться на одному рядку через пропуск.
#
# Вхідні дані:
#
# 3 44 6 8 9 12 7
#
# Вихідні дані:
#
# 0 3
# 1 44
# 2 6
# 3 8
# 4 9
# 5 12
# 6 7
#
numbers = list(map(int, input("enter numbers: ").split()))
indexes = range(len(numbers))
for index in indexes:
    value = numbers[index]
    print(index, value)