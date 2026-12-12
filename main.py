#print("Hello, my beautiful Olha!")

#x = int(input("X: "))
#y = int(input("Y: "))

#if x == 0:
 #   print("X can`t be equal to zero")
  #  x = int(input("X: "))

#result = y / x
#print(result)
# ///////////////////////////////////////////////////
# def get_quarter(x, y):
    
#     if x >= 0:
#         if y >= 0: # x > 0, y > 0
#             print("Перша чверть")
#         else: # x > 0, y < 0
#             print("Четверта чверть")
#     else:
#         if y >= 0: # x < 0, y > 0
#             print("Друга чверть")
#         else: # x < 0, y < 0
#             print("Третя чверть")

# get_quarter(-25, 12)
# get_quarter(0, 0)
# get_quarter(0, -15)
# //////////////////////////////////
# is_nice = True
# state = "nice" if is_nice else "not nice"

# print(state)
# //////////////////////////////////

# fruit = "banana"

# match fruit:
#     case "apple":
#         print("This fruit is an apple.")
#     case "banana":
#         print("This fruit is banana.")
#     case "orange":
#         print("This fruit is orange.")
#     case _:
#         print("Fruit unknown.")

# print(fruit)
# //////////////////////////////////////////

# def check_point(x, y):

#     match (x, y):
#         case (0, 0):
#             print("Точка в центрі координат")  
#         case (0, y):
#             print(f"Точка лежить на осі Y: y={y}")  
#         case (x, 0):
#             print(f"Точка лежить на осі X: x={x}") 
#         case (x, y):
#             print(f"Точка має координати:  x={x}, y={y}") 
#         case _:
#             print("Це не точка")

# check_point(10, -10)
# check_point(+0.0, -0.0)
# check_point(-0.0, -15)
# check_point(-True, False)

#////////////////////////////////////////////

# alphabet = "abcdefghijklmnopqrstuvwxyz"
# for char in alphabet:
#     print(char, end=" ")

# some_iterable = ["f", "u", "c", "k"]

# for i in some_iterable:
#     print(i)
# /////////////////////////////////////////////////////////
# user_input = input("Напишіть свою какахо-думку: ")

# total_chars = len(user_input) #загальна кількість символів у рядку
# space_count = 0 #кількість пробілів

# for char in user_input:
#     if char == " ":
#         space_count += 1

# # Виведення результатів

# print(f"Загальна кількість символів у рядку: {total_chars}")
# print(f"Кількість пробілів у рядку: {space_count}")

# /////////////////////////////////////////////////////////

# a = 0
# while a < 6:
#     a = a + 1
#     if not a % 3:
#         continue
#     print(a)
# ///////////////////////////

# for i in range(1, 10):
#     if i % 2 == 0:
#        print(f"{i} є парним числом.")
#     else:
#       print(f"{i} є непарним числом.")

# ////////////////////////////////////////////////

# for i in range(5): #range
#     print(i)

# some_list = ["apple", "banana", "cherry"]
# for index, value in enumerate(some_list):
#     print(index, value) #enumerate , value an index - These are words I came up with myself.

# list1 = ["зелене", "стигла", "червоний"] #function ZIP
# list2 = ["яблуко", "вишня", "томат"]
# for number, letter in zip(list1, list2):
#     print(number, letter)

# list1 = [1, 2, 3]
# list2 = ['a', 'b', 'c', 'd', 'e']

# for number, letter in zip(list1, list2):
#     print(number, letter)

# list1 = [1, 2, 3]
# list2 = ['a', 'b', 'c', 'd', 'e']

# for number, letter in zip(list1, list2):
#     print(number, letter)

# ////////////////////////////////////////////////////

# val = 5
# try:
#     val = int(val)
# except ValueError:
#     print(f"val {val} is not a number")
# else:
#     print(val > 0)
# finally:
#     print("This will be printed anyway")

# ////////////////////////////////////////////////
# age = input("How old are you? ")
# try:
#     age = int(age)
#     if age >= 18:
#         print("You are adult.")
#     else:
#         print("You are infant")
# except ValueError:
#     print(f"{age} is not a number")
# ////////////////////////////////////////////////////
#

# //////////////////////////////////FUNCTION AND LEGB///////////////////////////////////

# def hello_Maks():
#     print("Maks, you good!")

# hello_Maks()

# //////////////////////////////////////

# def print_max(a, b):
#     if a > b:
#         print(a, "максимальне")
#     elif a == b:
#         print(a, "дорівнює", b)
#     else:
#         print(b, "максимальне")

# print_max(-10, -0.11)# пряма передача значень

# # передача змінних, як аргументи
# x = 5
# y = 10
# print_max(x, y)

# //////////////////////////////////////////////////////
# def add_numbers(num1: int, num2: int) -> int:
#     sum = num1 + num2
#     return sum

# result = add_numbers(11, 21.1)
# print(result)

# /////////////////////////////////////////////////////
# flotanit tuplestr (float, int, tuple, str) - незмінні типи
# def modify_string(original: str) -> str: 
#     original = "змінено"
#     return original

# str_var = "оригінал"
# print(modify_string(str_var))
# print(str_var)

# Dict Setelist - Змінні типи

# def modify_list(lst: list) -> None:
#     lst.append(4)

# my_list = [1, 2, 3]
# modify_list(my_list)
# print(my_list)

# //////////////////////////////////////////////////////////

# def string_to_codes(string: str) -> dict:
#     #Ініціалізація словнику для зберігання кодів
#     codes = {}
#     # Перебір кожного символу в рядку
#     for ch in string:  
#         #Перевірка, чи символ вже є в словнику
#         if ch not in codes:
#             #додавання пари символ-код до словнику
#             codes[ch] = ord(ch)
#     return codes

# result = string_to_codes("Hello World!")
# print(result)

# ///////////////////////////LEGB (Local, Enclosing, Global, Built-In)/////////////////////////////
# x = 50

# def func() -> None:
#     x = 2
#     print('Зміна локального x на', x)  # Зміна локального x на 2

# func()
# print('Глобальний x як і раніше', x)  # x як і раніше 50
# ////////////////////////////////////////

# def outer_func():
#     enclosing_var = "Я змінна в функції, що охоплює"
    
#     def inner_func():
#         print("Всередині вкладеної функції:", enclosing_var)

#     inner_func()

# outer_func()
# //////////////////////////////////////////
# def func_outer():
#     x = 2

#     def func_inner():
#         nonlocal x
#         x = 5

#     func_inner()
#     return x

# result = func_outer()  # 5
# print(result)

# x = 50

# def func():
#     global x
#     print("х дорівнює", x) #x дорівнює 50
#     x = 2
#     print("Змінюємо глобальне значення х на", x) #Змінюємо глобальне значення х на 2

# func()
# print("Значення х складає", x) # Значення х складає 2


# //////////////////////////////////////////Ключові аргументи функції

# def func(a, b=5, c=10):
#     print('a дорівнює', a,', b дорівнює', b,', а c дорівнює', c)

# # a дорівнює 3, b дорівнює 7, а c дорівнює 10
# func(3, 7)

# # a дорівнює 25, b дорівнює 5, а c дорівнює 24
# func(25, c=24)

# # a дорівнює 100, b дорівнює 5, а c дорівнює 50
# func(c=50, a=100)

# ////////////////////////////////////

# def real_cost(base: int, discount: float = 0) -> float:
#     return base * (1 - discount)

# price_bread = 15
# price_butter = 50
# price_sugar = 60

# current_price_bread = real_cost(price_bread)
# current_price_butter = real_cost(price_butter, 0.05)
# current_price_sugar = real_cost(price_sugar, 0.07)


# print(f'Нова вартість хліба: {current_price_bread}')
# print(f'Нова вартість масла: {current_price_butter}')
# print(f'Нова вартість цукру: {current_price_sugar}')

# def concatenate(*strings) -> str:
#     result = ""
#     for arg in strings:
#         result += arg
#     return result
# print(concatenate("Hello", " ", "world", "!"))

# def full_func(*args, **kwargs):
#     print("Позиційні аргументи:", args)
#     print("Ключові аргументи:", kwargs)
# full_func(1, 2, 3, name="Olha", character="Best Woman")

# ////////////////Розпакування списків та словників/////////////
# my_list = [1, 2, 3]
# a, b, c = my_list

# print(a, b, c)

# Приклад від ШІ
# my_list = [1, 2, 3]
# a, *rest = my_list

# print(a)
# print(rest)

# my_list = [1, 2, 3]
# *rest, c = my_list

# print(c)
# print(rest)

# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# middle = my_list[3:6]

# print(middle)

# /////////////////////////////////////////////

# def greet(name, age):
#     print(f"Hello {name}, you are {age} years old.")

# person_info = {"name": "Alice", "age": 25}
# greet(**person_info)
# ////////////////////////Рукурсія///////////////////////////

# def factorial(n):
#     if n == 0: #базовий випадок
#         return 1
#     else:
#         return n * factorial(n - 1) #рекурсивний випадок
# print(factorial(5)) 
# factorial(5) просить порахувати 5 * factorial(4)
# factorial(4) просить порахувати 4 * factorial(3)
# factorial(3) просить порахувати 5 * factorial(2)
# factorial(2) просить порахувати 4 * factorial(1)
# 5*4*3*2*1 
# або
# factorial(1) отримує 1 -> 1 * 1
# factorial(2) отримує 1 -> 2 * 1
# factorial(3) отримує 2 -> 3 * 2
# factorial(4) отримує 6 -> 4 * 6
# factorial(5) отримує 24 -> 5 * 24

# /////////////////////////////////////////ЧИСЛА ФІБОНАЧІ//////////////////////////////
# def fibonacci(n):
#     if n <= 1: #базовий випадок
#         return n
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2) #рекурсивний випадок
# print(fibonacci(10))
# fibonacci(2) = fibonacci(0) + fibonacci(1) = 1 + 0 = 1
# fibonacci(3) = fibonacci(2) + fibonacci(1) = 1 + 1 = 2
# fibonacci(4) = fibonacci(3) + fibonacci(2) = 2 + 1 = 3
# fibonacci(5) = fibonacci(4) + fibonacci(3) = 3 + 2 = 5
# fibonacci(6) = fibonacci(5) + fibonacci(4) = 5 + 3 = 8
# fibonacci(7) = fibonacci(6) + fibonacci(5) = 8 + 5 = 13
# fibonacci(8) = fibonacci(7) + fibonacci(6) = 13 + 8 = 21
# fibonacci(9) = fibonacci(8) + fibonacci(7) = 21 + 13 = 34
# fibonacci(10) = fibonacci(9) + fibonacci(8) = 34 + 21 = 55

# ////////////////////////////стек викликів рекурсії///////////////////////////

def factorial(n):
    print("Виклик функції factorial з n = ", n)
    if n == 1:
        print("Базовий випадок, n = 1, повернення 1")
        return 1
    else:
        result = n * factorial(n-1)
        print("Повернення результату для n = ", n, ": ", result)
        return result

print(factorial(5))
