# Aim: To draw a circle using the Midpoint Circle Drawing Algorithm.

import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, radius):
    x, y = 0, radius
    p = 1 - radius
    xs, ys = [], []

    while x <= y:
        points = [
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x),
        ]

        for px, py in points:
            xs.append(px)
            ys.append(py)

        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

    return xs, ys


xc, yc, radius = 0, 0, 10
x, y = midpoint_circle(xc, yc, radius)

plt.scatter(x, y, color="black", s=15)
plt.title("Midpoint Circle")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis("equal")
plt.grid(True)
plt.show()
