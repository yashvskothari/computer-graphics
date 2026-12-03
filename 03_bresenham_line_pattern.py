# Aim: To draw a line pattern using Bresenham's line drawing algorithm.

import matplotlib.pyplot as plt


def bresenham(x1, y1, x2, y2):
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    error = dx - dy

    while True:
        points.append((x1, y1))
        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * error
        if e2 > -dy:
            error -= dy
            x1 += sx
        if e2 < dx:
            error += dx
            y1 += sy

    return points


lines = [
    (0, 0, 10, 10),
    (0, 0, 10, 5),
    (0, 0, 5, 10),
    (0, 10, 10, 0),
    (0, 5, 10, 0),
    (5, 0, 5, 10),
]

for line in lines:
    points = bresenham(*line)
    x, y = zip(*points)
    plt.plot(x, y, marker="o", label=str(line))

plt.title("Line Pattern Using Bresenham Algorithm")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
