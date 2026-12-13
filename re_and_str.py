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
