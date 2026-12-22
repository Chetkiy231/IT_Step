# word = input("Введіть слово: ")
# index = int(input("Введіть індекс: "))
#
# result = word[:index] + "*" + word[index + 1:]
#
# print(result)
from operator import and_

#2
word = input("Введіть слово: ")

result = word[0].upper() + word[1:-1] + word[-1].upper()

print(result)

#3
matches = []

while True:
    word = input("Введіть слово (або END для завершення): ")

    if word == "END":
        break

    if word and word[0].lower() == word[-1].lower():
        matches.append(word)
print("Результат:", matches)