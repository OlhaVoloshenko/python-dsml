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
fh = open('test.txt', 'w')
fh.write('first line\nsecond line\nthird line')
fh.close()

fh = open('test.txt', 'r')
lines = fh.readlines()
print(lines)

fh.close()
