import math

def series_sum(x, n=9):
    """Обчислює суму ряду: sum_{k=1..n} (sin(2kx) + 0.2) / (2k + 5).

    x - значення аргументу (в радіанах);
    n - верхня межа суми (за варіантом n = 9).
    """
    s = 0.0
    for k in range(1, n + 1):
        s += (math.sin(2 * k * x) + 0.2) / (2 * k + 5)
    return s

def read_float(prompt):
    """Вводить дійсне число з перевіркою коректності."""
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Помилка: введіть число!")

x = read_float("Введіть x (в радіанах): ")
result = series_sum(x, 9)
print(f"S({x}) = {result:.6f}")
