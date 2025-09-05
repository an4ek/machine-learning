import numpy as np


print("Введите коэффициенты системы 2x2:")
a11, a12, b1 = map(float, input("a11 a12 b1: ").split())
a21, a22, b2 = map(float, input("a21 a22 b2: ").split())

A = np.array([[a11, a12], [a21, a22]])
b = np.array([b1, b2])

det = np.linalg.det(A)
if abs(det) < 1e-10:
    print("Система не имеет единственного решения!")
else:
    x, y = np.linalg.solve(A, b)
    print("x =", x, "y =", y)