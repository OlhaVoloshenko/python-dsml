# fh = open("test-file.txt")
# fh.close()

# open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

# fh = open('test.txt', 'w')
# symbols_written = fh.write('hello!')
# print(symbols_written)
# fh.close()

# /////////////////////////////////////////////////////

# fh = open('test.txt', 'w+')
# fh.write('hello!')
# fh.seek(0)

# first_two_symbols = fh.read(2)
# print(first_two_symbols)

# fh.close()

# //////////////////////////////////////
# fh = open('test.txt', 'w')
# fh.write('first line\nsecond line\nthird line')
# fh.close()

# fh = open('test.txt', 'r')
# lines = fh.readlines()
# print(lines)

# fh.close()
# /////////////////////////////////////////////////////

# print(ord('a'))

# print(chr(97))

# //////////////////////////

# s = "Привіт!"

# utf8 = s.encode()
# print(f"UTF-8: {utf8}")

# utf16 = s.encode("utf-16")
# print(f"UTF-16: {utf16}")

# cp1251 = s.encode("cp1251")
# print(f"CP-1251: {cp1251}")

# s_from_utf16 = utf16.decode("utf-16")
# print(s_from_utf16 == s)

# //////////////////////////////
# print(b'Hello world!'.decode('utf-16'))
# print(b'So beatiful!'.decode('utf-16'))
# print(b'You bad girl'.decode('utf-16'))

# /////////////////////////////////
# byte_arrey = bytearray(b'Hello')
# byte_arrey.append(ord('!'))
# byte_arrey_decode = byte_arrey.decode("utf-8")
# print(byte_arrey_decode)

# ///////////////////////////
# words = ["Python", "—", "це", "просто"]
# str = " ".join(words)
# print(str)

# raw_date = "18/12/2026"
# new_raw_date = raw_date.split("/") 
# text = ".".join(new_raw_date)
# print(text)

# ////////////////////////////////
# user_nick = "olga_super_coder"
# new_user_nick = user_nick.split("_")
# new_nick = " ".join(new_user_nick).title()
# print(new_nick)
# /////////////////////////////
# digits = [2, 0, 2, 6]
# new_digits = str(digits).split(", ")
# text = "-".join(new_digits)
# print(text)

# ///////////////////////////

# expected = "так"
# user_answer = "  ТаК  "
# new_user_answer = user_answer.strip()
# casefold_answer = expected.casefold() == new_user_answer.casefold()
# print(casefold_answer)


# ///////////////////////////////PATHLIB//////////////////////////

# from pathlib import PurePath

# p = PurePath("/usr/bin/simple.jpg")
# print("Name:", p.name)  
# print("Suffix:", p.suffix) 
# print("Parent:", p.parent)

# //////////////////////////////

# from pathlib import Path

# # Перетворення відносного шляху в абсолютний
# relative_path = Path("documents/example.txt")
# absolute_path = relative_path.absolute()

# current_working_directory = Path("C:/Users/Olha/python-dsml/lessons4/")
# relative_path = absolute_path.relative_to(current_working_directory)
# print(relative_path)

# //////////////////////////////////

# from pathlib import Path

# directory = Path("./Med")

# for path in directory.iterdir():
#     print(path)


# ///////////////Робота з модулями та створення віртуального оточення. Імпорт пакетів та модулів /////////////

# import math

# sin_pi = math.sin(math.pi)
# print(sin_pi)

# from math import sin, pi

# sin_pi = sin(pi)
# print(sin_pi)
# /////////////////////////////////////////

# from mymodule import say_hello

# print(say_hello("World"))

# /////змінити назву функції//////////

# from mymodule import say_hello as greeting

# print(greeting("World"))

# //////////////////////////////////////

# from mypractice import say_hello as greeting

# print(greeting("World"))

# ///////////////////////////////////
# ///////////SYS///////////////////

# import sys
# import os

# # print(sys.modules["os"])

# # print(sys.modules.keys())

# print(sys.builtin_module_names)

# print(sys.path)
# import json

# print(sys.modules["json"])
# ///////////////////////////////////

