import random
beats = {"камінь": "ножиці",
         "ножиці": "папір",
         "папір": "камінь"}
me = input("Камінь, ножиці чи папір? ")
pc = random.choice(list(beats))
print("Комп'ютер: ", pc)
if me == pc:
    print("Нічия!")
elif beats[me] == pc:
    print("Ти переміг!")
else:
    print("Комп'ютер переміг!")