# задача 481
# У рядку через кому перераховані слова. Сформувати з цих слів новий рядок. Слова мають
# бути відсортовані за спаданням (від Z до A) без урахування регістру і записані через пропуск.
#
# Вхідні дані:
#
# horse, cat, parrot, goldfish, dog
#
# Вихідні дані:
#
# parrot horse goldfish dog cat
#
words = list(map(str, input("enter text: ").lower().split()))
sorted_words = sorted(words)
reversed_words = list(reversed(sorted_words))
result = " ".join(reversed_words)
print(result)