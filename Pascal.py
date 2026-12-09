def pascal_triangle(n):
    if n <= 0:
        return []
    if n == 1:
        return [[1]]
    t = pascal_triangle(n - 1)
    l= t[-1]
    nr = [1]
    for i in range(len(l) - 1):
        nr.append(l[i] + l[i + 1])
    nr.append(1)
    t.append(nr)
    return t
l = int(input("Введите количество уровней треугольника Паскаля : "))
result = pascal_triangle(l)
print("Треугольник Паскаля:")
for r in result:
    print(r)
