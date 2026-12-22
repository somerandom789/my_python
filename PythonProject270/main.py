# задача 489
# Вводяться n рядків. Визначити найдовший рядок і вивести його номер на екран.
# Якщо найдовших рядків кілька, то вивести номери всіх таких рядків.
#
# Вхідні дані:
#
# 5
# Thames
# Amazon
# Nile
# Yangtze
# Dnieper
#
# Вихідні дані:
#
# 4
# 5

number = int(input("enter numbers: "))
lines = []
max_length = 0
longest_positions = []
for index in range(number):
    current_line = input("Enter word: ")
    lines.append(current_line)
    current_length = len(current_line)
    if current_length > max_length:
        max_length = current_length
        longest_positions = [index + 1]
    elif current_length == max_length:
        longest_positions.append(index + 1)
for position in longest_positions:
    print(position)