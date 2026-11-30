import numpy as np

# --- Задание 1. Первый массив ---
print("=== Задание 1. Первый массив ===")
numbers = list((3, 7, 1, 9, 4))
arr = np.array(numbers)

print("Класс массива:", type(arr))
print("Форма:        ", arr.shape)
print("Размер:       ", arr.size)
print("Сам массив:   ", arr)


# --- Задание 2. Векторная операция: перевод температур ---
print("\n=== Задание 2. Перевод температур ===")
celsius = np.array((0, 10, 20, 30, 40))
fahrenheit = celsius * 9 / 5 + 32

print("Цельсии:   ", celsius)
print("Фаренгейты:", fahrenheit)


# --- Задание 3. Статистика (7 значений времени в секундах) ---
print("\n=== Задание 3. Статистика ===")
times = np.array((120, 95, 88, 102, 77, 110, 85))

print("Среднее время:     ", np.mean(times))
print("Максимум:          ", np.max(times))
print("Минимум:           ", np.min(times))
print("Станд. отклонение: ", np.std(times))
print("Сумма:             ", np.sum(times))


# --- Задание 4. Матрица весов 3 на 3 ---
print("\n=== Задание 4. Матрица весов ===")
weights = np.array((
    (0.2, 0.8, -0.5),
    (0.5, -0.91, 0.26),
    (-0.26, -0.27, 0.17)
))

first_row = weights.take(0, axis=0)
last_col = weights.take(-1, axis=1)

print("Вся матрица:\n", weights)
print("Форма матрицы:    ", weights.shape)
print("Первая строка:    ", first_row)
print("Последний столбец:", last_col)


# --- Задание 5. Маска: отобрать числа больше 50 ---
print("\n=== Задание 5. Маска ===")
randoms = np.random.randint(1, 101, size=100)

mask = randoms > 50
big = randoms[mask]

print("Всего чисел:      ", randoms.size)
print("Чисел больше 50:  ", big.size)
print("Отобранные числа: ", big)


# --- Задание 6. Мини-кейс: оценки студентов ---
print("\n=== Задание 6. Оценки студентов ===")
grades = np.array((
    (5, 4, 3),
    (4, 4, 5),
    (3, 5, 5),
    (4, 3, 4),
    (5, 5, 4)
))

by_student = grades.mean(axis=1)
by_subject = grades.mean(axis=0)

print("Средний балл каждого студента:", by_student)
print("Средний балл по предметам:    ", by_subject)
