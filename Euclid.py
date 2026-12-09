def nod(a, b):
    if b == 0:
        return a
    r = a % b
    return nod(b, r)
c = int(input("Введите первое целое число: "))
d = int(input("Введите второе целое число: "))
result = nod(c, d)
print("Наибольший общий делитель (НОД):", result)
