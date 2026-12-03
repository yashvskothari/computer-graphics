# Aim: To implement point clipping inside a rectangular clipping window.

import matplotlib.pyplot as plt

xmin, ymin = 2, 2
xmax, ymax = 8, 8

points = [(3, 4), (5, 6), (9, 5), (1, 3), (6, 9)]

accepted = []
rejected = []

for x, y in points:
    if xmin <= x <= xmax and ymin <= y <= ymax:
        print((x, y), "Accepted")
        accepted.append((x, y))
    else:
        print((x, y), "Rejected")
        rejected.append((x, y))

# Draw the clipping rectangle and points.
rectangle_x = [xmin, xmax, xmax, xmin, xmin]
rectangle_y = [ymin, ymin, ymax, ymax, ymin]
plt.plot(rectangle_x, rectangle_y, "b-", label="Clipping Window")

if accepted:
    x, y = zip(*accepted)
    plt.scatter(x, y, color="green", label="Accepted Points")
if rejected:
    x, y = zip(*rejected)
    plt.scatter(x, y, color="red", marker="x", label="Rejected Points")

plt.title("Point Clipping")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
