def input_list(n):
    """Вводить n цілих чисел і повертає список."""
    lst = []
    for i in range(n):
        while True:
            try:
                lst.append(int(input(f"  Елемент {i + 1}: ")))
                break
            except ValueError:
                print("  Помилка: введіть ціле число!")
    return lst

def product_positive(lst):
    """Повертає добуток додатних елементів списку.
    Якщо додатних елементів немає, повертає None."""
    product = 1
    found = False
    for x in lst:
        if x > 0:
            product *= x
            found = True
    return product if found else None

def read_size(prompt):
    """Вводить кількість елементів (натуральне число)."""
    while True:
        try:
            n = int(input(prompt))
            if n > 0:
                return n
            print("Кількість має бути більшою за 0.")
        except ValueError:
            print("Помилка: введіть ціле число!")

def show_result(number, lst, result):
    print(f"Список {number}: {lst}")
    if result is None:
        print(f"  У списку {number} немає додатних елементів.")
    else:
        print(f"  Добуток додатних елементів = {result}")

print("Введення першого списку")
n1 = read_size("Кількість елементів: ")
list1 = input_list(n1)

print("\nВведення другого списку")
n2 = read_size("Кількість елементів: ")
list2 = input_list(n2)

res1 = product_positive(list1)
res2 = product_positive(list2)

print("\n=== Результати ===")
show_result(1, list1, res1)
show_result(2, list2, res2)
