def is_perfect_number(n, c=1, t=0):
    if n <= 1:
        return False
    if c == n:
        return t == n
    if n % c == 0:
        t = t+ c
    return is_perfect_number(n, c + 1, t)
n = int(input("Введите число для проверки: "))
print("Число совершенное?", is_perfect_number(n)
