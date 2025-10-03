original = list(range(1, 43))
processed = [
    (x * 3 if x % 2 == 0 else x * 5 / 2)
    for i, x in enumerate(original)
    if (i + 1) % 5 != 0
]
print(" Átalakított lista (5‑ik elemek nélkül):")
print(processed)


twodigit = int(input("Adj meg egy kétjegyű számot! "))
processed.insert(1, twodigit)
print("Lista a második elem beillesztése után:")
print(processed)


to_remove = int(input("Hányadik elemet szeretnéd törölni? "))
processed.remove(to_remove)
print("Lista a törlés után:")
print(processed)


processed.sort()
print("Rendezett lista:")
print(processed)


processed.reverse()
print("Fordított lista:")
print(processed)