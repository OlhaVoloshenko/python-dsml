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
print(b'Hello world!'.decode('utf-16'))
print(b'So beatiful!'.decode('utf-16'))
print(b'You bad girl'.decode('utf-16'))
