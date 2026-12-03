# Aim: To perform 2D translation on a triangle.

import matplotlib.pyplot as plt

triangle = [(1, 1), (4, 1), (2, 4), (1, 1)]

tx = float(input("Enter translation in x direction: "))
ty = float(input("Enter translation in y direction: "))

translated = [(x + tx, y + ty) for x, y in triangle]

original_x, original_y = zip(*triangle)
new_x, new_y = zip(*translated)

plt.plot(original_x, original_y, "bo-", label="Original Triangle")
plt.plot(new_x, new_y, "ro-", label="Translated Triangle")
plt.title("2D Translation")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
