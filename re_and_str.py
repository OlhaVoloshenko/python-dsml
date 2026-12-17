# one_line_text = "Textual data in Python is handled with str objects, or strings. Strings are immutable sequences of Unicode code points. String literals are written in a variety of ways: single quotes, double quotes, triple quoted."

# one_line_text = "Textual data in Python is handled with str objects," \
#                 " or strings. Strings are immutable sequences of Unicode" \
#                 " code points. String literals are written in a variety " \
#                 " of ways: single quotes, double quotes, triple quoted."

# ////////////////////////////Пошук у рядку///////////////////////

# s = "Hi there!"

# start = 0
# end = 7

# print(s.find("er", start, end))
# print(s.find("q"))

# ///////////////////////////////////////

# s = "Some words"

# print(s.find("o"))
# print(s.rfind("o"))

# //////////////////////////////SPLIT/JOIN/////////////////////

# text = "hello world"
# result = text.split('')
# print(result)

# text = "apple,banana,cherry"
# result = text.split(',')
# print(result)

# list_of_strings = ["Hello", "world"]
# result = ' '.join(list_of_strings)
# print(result)

# elements = ['earth', 'air', 'fire', 'water']
# result = ', '.join(elements)
# print(result)  # Виведе: 'earth, air, fire, water'

# clean = '      spacious      '.strip()
# print(clean)

# text = "Hello world"
# new_text = text.replace("world", "Python")
# print(new_text) 

# text = "Hello world Hello world Hello world Hello world Hello world Hello world"
# new_text = text.replace("world", "Python", 4)
# print(new_text) 
# ///////////////////////// Практика split + join/////////////

# url_search = "<https://www.google.com/search?q=Cat+and+dog&ie=utf-8&oe=utf-8&aq=t>"

# _, query = url_search.split('?')
# print(query)

# obj_query = {}
# for el in query.split("&"):
#     key, value = el.split('=')
#     obj_query.update({key: value.replace('+', ' ')})
# print(obj_query)

# ////////////////////////////////isdigit()//////////////////
#  для перевірки, чи ввів користувач число
# text = "Number123"
# print(text.isdigit())

# number = "123456"
# print(number.isdigit())

# user_input = input("Введіть число: ")
# if user_input.isdigit():
#     print("Це дійсне число!")
# else:
#     print("Це не є числом!")
# ///////////////////Виконувати перевірку на цифрові символи в рядку.//////////////////
# for char in "Hello123":
#     if char.isdigit():
#         print(f"'{char}' - це цифра")
#     else:
#         print(f"'{char}' - не цифра")

# ///////////////////////приклад використання translate()///////////////////////////
# intab = "aeiou"
# outtab = "12345"
# tranttab = str.maketrans(intab, outtab)

# str = "This is string example"

# print(str.translate(tranttab))
# //////для видалення певних символів із рядка. Для цього передайте в maketrans() третій аргумент - рядок символів, які потрібно видалити.////
# intab = "aeiou"
# tranttab = str.maketrans('', '', intab)

# str = "This is string example for you"

# print(str.translate(tranttab))

# ///////////////////////////////

# symbols = "0123456789ABCDEF"
# code = [
#         '0000', '0001', '0010', '0011', '0100', '0101', '0110', '0111',
#         '1000', '1001', '1010', '1011', '1100', '1101', '1110', '1111'
#         ]

# MAP = {}

# for s, c in zip(symbols, code):
#     MAP[ord(s)] = c
#     MAP[ord(s.lower())] = c

# result = "34 DF 56 AC".translate(MAP)
# print(result)
# //////це розроблення програми, яка перетворює вхідний текстовий рядок на відповідний код мови Морзе.////////////

# morze_dict = {'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
#               'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
#               'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
#               'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
#               'Y': '-.--', 'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
#               '3': '...--', '4': '....-', '5': '.....', '6': '-....', '7': '--...',
#               '8': '---..', '9': '----.'}

# # Перетворення ключів словника на Unicode коди
# table_morze_dict = {}
# for k, v in morze_dict.items():
#     table_morze_dict[ord(k)] = v

# string = "Hello world"

# result = ""

# for ch in string:
#     result = result + ch.upper().translate(table_morze_dict)

# print(result)

# //////////////////////////////////////////

# for i in range(8):
#     s = f"int: {i:d};  hex: {i:#x};  oct: {i:#o};  bin: {i:#b}"
#     print(s)

# /////////////////////////

# price = 19.99
# quantity = 3

# total = f"Total: {price * quantity:.2f}"
# print(total)

# /////////////////////////////
# width = 5
# for num in range(12):
#     print(f'{num:^10} {num**2:^10} {num**3:^10}')

# width_two = 5
# for num in range(12):
#     print(f'{num:^20} {num**2:^20} {num**3:^20}')


# //////////////////Форматування відсотків у f-рядках///////////////////////
# f"{value:<ширина>.<точність>%}"
# completion = 0.756
# formated = f"{completion:.1%}"

# print(formated)
# ///////////////////////////////////////////////////
# progress = 0.5
# formatted = f"{progress:.0%}"
# print(formatted)


# ///////////////////////////////МОДУЛЬ RE//////////////////////////////

# import re

# text = "Вивчення Python може бути веселим."
# pattern = "Python"
# match = re.search(pattern, text)

# if match:
#     print("Знайдено: ", match.group())
# else:
#     print("Не знайдено")

# /////////////////////////////////////////////
# import re

# text = "Код замовлення: #4092"
# m = re.search(r"м\w+", text)

# if m:
#     print(m.group())       # '#4092'
#     print(m.span())        # (16, 21)
#     print(text[m.span()[0]:m.span()[1]])  # '#4092'
# ////////////////////////////////

# import re

# text = "Вивчення Python може бути веселим."
# pattern = r"в\w*м"
# match = re.search(pattern, text, re.IGNORECASE)

# if match:
#     print("Знайдено:", match.group())

# /////////////////////Знаходження електронної адреси в рядку///////////////////

# import re

# text = "Моя електронна адреса: example@example.com"
# pattern = r"\w+@\w+\.\w+"
# match = re.search(pattern, text)

# if match:
#     print("Електронна адреса:", match.group())
# ///////////////////////////////////////

# import re

# email = "username@domain.com"
# pattern = r"(\w+)@(\w+\.\w+)"
# match = re.search(pattern, email)

# if match:
#     user_name = match.group(1)
#     domain_name = match.group(2)
#     print("Ім'я користувача:", user_name)
#     print("Домен:", domain_name)
# //////////////////////////////Метод findall/////////////////////////////////

# import re

# text = "Рік 2023 був складнішим, ніж 2022"
# pattern = r"\d+"
# matches = re.findall(pattern, text)

# print(matches)
# ////////////////////////////////////////

# import re

# text = "Python - це проста, але потужна мова програмування."
# pattern = r"\w+"
# matches = re.findall(pattern, text)

# print(matches)  # Виведе список всіх слів у рядку
# ////////////////////////////////////
# import re

# text = "Контакти: example1@example.com, example2@sample.org"
# pattern = r"\w+@\w+\.\w+"
# matches = re.findall(pattern, text)

# print(matches)  # Виведе всі знайдені електронні адреси
# ////////////////////////////////////RE.SUB/////////////////////////

# import re

# file_name = "Мій документ Python.txt"
# pattern = r"\s"
# replacement = "_"
# formatted_name = re.sub(pattern, replacement, file_name)

# print(formatted_name)  
# # ///////////////////////////Видалимо всі пунктуаційні знаки з рядка.///////////////////////
# import re

# text = "Python - потужна, універсальна; мова!"
# pattern = r"[;,\-:!\.]"
# replacement = ""
# modified_text = re.sub(pattern, replacement, text)

# print(modified_text)  
# /////////////////////////////////////////////

# import re

# phone = """
#         Михайло Куліш: 050-171-1634
#         Вікторія Кущ: 063-134-1729
#         Оксана Гавриленко: 068-234-5612
#         """
# pattern = r"(\d{3})-(\d{3})-(\d{4})"
# replacement = r"(\1) \2-\3"
# formatted_phone = re.sub(pattern, replacement, phone)

# print(formatted_phone)
# ////////////////////////////////////////////////Метод split///////////////////////////

# import re

# text = "Python - це проста, але потужна мова програмування."
# pattern = r"\s+"
# words = re.split(pattern, text)

# print(words)  # Виведе список слів у рядку
# //////////////////////////////////////////////////
# import re

# text = "Python - потужна; проста, універсальна: мова!"
# pattern = r"[;,\-:!\s]+"
# elements = re.split(pattern, text)

# print(elements)  # Виведе список частин, розділених пунктуацією
# ////////////////////////////////////////
import re

text = "apple#banana!mango@orange;kiwi"
pattern = r"[#@;!]"
fruits = re.split(pattern, text)

print(fruits)
