def convert_to_base(n, b):
    a = "0123456789ABCDEF"
    if n < b:
        return a[n]
    w = n // b
    r = n % b
    l = a[r]
    return convert_to_base(w, b) + l
num = int(input("Введите число : "))
t = int(input("В какую систему перевести ?: "))
an = convert_to_base(num, t)
print("Ответ:", an)
