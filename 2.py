import numpy as np

# 1. Общие элементы двух массивов
a = np.array([0, 10, 20, 40, 60])
b = np.array([10, 30, 40])
print("1. Общие элементы:", np.intersect1d(a, b))

# 2. Уникальные элементы
arr1 = np.array([10, 10, 20, 20, 30, 30])
arr2 = np.array([[1, 1], [2, 3]])
print("2. Уникальные:", np.unique(arr1))
print("   Уникальные:", np.unique(arr2))

# Второй пример
arr1_2 = np.array([[1, 1], [2, 3]])
unique_2 = np.unique(arr1_2)
print(f"Исходный:\n{arr1_2}")
print(f"Уникальные: {unique_2}")

# 3. Уникальные элементы и частоты
arr3 = np.array([10, 10, 20, 10, 20, 20, 20, 30, 30, 50, 40, 40])
print("3. Уникальные элементы и их частоты:")
unique_elements, counts = np.unique(arr3, return_counts=True)
print(f"Исходный: {arr3}")
print(f"Уникальные: {unique_elements}")
print(f"Частоты: {counts}")
print()

# 4. Повторение массива
arr4 = np.array([1, 2, 3, 4])
print("4. Повторения:")
print("   1 раз:", np.tile(arr4, 1))
print("   2 раза:", np.tile(arr4, 2))
print("   3 раза:", np.tile(arr4, 3))

# 5. Удаление NaN
print("5. Удаление значений NaN:")
arr1 = np.array([200., 300., np.nan, np.nan, np.nan, 700.])
arr2 = np.array([[1., 2., 3.], [np.nan, 0., np.nan], [6., 7., np.nan]])

print(arr1[~np.isnan(arr1)])
print(arr2[~np.isnan(arr2)])

# 6. k наименьших значений
arr6 = np.array([1., 7., 8., 2., 0.1, 3., 15., 2.5])
print("6. 4 наименьших:", np.partition(arr6, 4)[:4])

# 7. Ближайший элемент
arr7 = np.array([0.5, 1.8, 2.1, 3.5, 4.87, 5.13, 6.49])
target = 3.09066280756759
print("7. Ближайший к", target, ":", arr7[np.argmin(np.abs(arr7 - target))])

# 8. Объединение строк
arr8_1 = np.array(['Python', 'PHP'])
arr8_2 = np.array(['Java', 'C ++'])
print("8. Объединение:", np.char.add(np.char.add(arr8_1, ' '), arr8_2))

# 9. Частота буквы 'P'
arr9 = np.array(['Python', 'PHP', 'JS', ' examples', 'html'])
print("9. Количество 'P':", np.char.count(arr9, 'P'))

# 10. Корни полиномов
print("10. Корни:")
print("   a. x^2 - 4x + 7 = 0:", np.roots([1, -4, 7]))

roots_b = np.roots([1, -11, 9, 11, -10])
roots_b_rounded = np.round(roots_b, 6)
print("   b. x^4 - 11x^3 + 9x^2 + 11x - 10 = 0:", roots_b_rounded)