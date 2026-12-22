# text = input("Введіть рядок англійською мовою: ")
#
# count = 0
# for letter in text:
#     if letter.lower() in "aeiou":
#         count += 1
#
# print(f"Кількість голосних літер: {count}")

#2

# text = input("Введіть текст: ")
#
# while True:
#     word = input("Введіть слово для заміни (або EXIT для виходу): ")
#     if word == "EXIT":
#         break
#     text = text.replace(word, word.upper())
#     print("Поточний текст:", text)
#
# print("Результат:", text)

#3

text = input("Введіть текст: ")

count = 0
for char in text:
    if char in ".!?":
        count += 1

print("Кількість речень:", count)