# Aim: To draw an ellipse using the Midpoint Ellipse Drawing Algorithm.

import matplotlib.pyplot as plt


def midpoint_ellipse(xc, yc, rx, ry):
    x, y = 0, ry
    rx2, ry2 = rx * rx, ry * ry
    dx = 2 * ry2 * x
    dy = 2 * rx2 * y

    p1 = ry2 - rx2 * ry + 0.25 * rx2
    xs, ys = [], []

    # Region 1
    while dx < dy:
        for px, py in [(x, y), (-x, y), (x, -y), (-x, -y)]:
            xs.append(xc + px)
            ys.append(yc + py)

        x += 1
        dx += 2 * ry2

        if p1 < 0:
            p1 += dx + ry2
        else:
            y -= 1
            dy -= 2 * rx2
            p1 += dx - dy + ry2

    # Region 2
    p2 = ry2 * (x + 0.5) ** 2 + rx2 * (y - 1) ** 2 - rx2 * ry2

    while y >= 0:
        for px, py in [(x, y), (-x, y), (x, -y), (-x, -y)]:
            xs.append(xc + px)
            ys.append(yc + py)

        y -= 1
        dy -= 2 * rx2

        if p2 > 0:
            p2 += rx2 - dy
        else:
            x += 1
            dx += 2 * ry2
            p2 += dx - dy + rx2

    return xs, ys


xc, yc = 0, 0
rx, ry = 12, 7
x, y = midpoint_ellipse(xc, yc, rx, ry)

plt.scatter(x, y, color="black", s=15)
plt.title("Midpoint Ellipse")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.axis("equal")
plt.grid(True)
plt.show()
