# Aim: To draw a line pattern using the DDA (Digital Differential Analyzer) algorithm.

import matplotlib.pyplot as plt


def dda(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        return [x1], [y1]

    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    xs, ys = [], []

    for _ in range(steps + 1):
        xs.append(round(x))
        ys.append(round(y))
        x += x_inc
        y += y_inc

    return xs, ys


# Six line segments from the handwritten practical.
lines = [
    (0, 0, 10, 10),
    (0, 0, 10, 5),
    (0, 0, 5, 10),
    (0, 10, 10, 0),
    (0, 5, 10, 0),
    (5, 0, 5, 10),
]

for line in lines:
    x, y = dda(*line)
    plt.plot(x, y, marker="o", label=str(line))

plt.title("Line Pattern Using DDA")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
