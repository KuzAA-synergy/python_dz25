# 01 Генератор квадратов

def square_gen():
    num = 0
    while True:
        yield num ** 2
        num += 1

g = square_gen()
print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))