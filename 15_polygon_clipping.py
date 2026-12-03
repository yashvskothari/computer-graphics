# Aim: To implement polygon clipping against a rectangular clipping window
# using the Sutherland-Hodgman polygon clipping algorithm.

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as PolygonPatch

clip_window = [(2, 2), (8, 2), (8, 8), (2, 8)]
subject_polygon = [(1, 3), (5, 1), (9, 4), (6, 9), (3, 7)]


def inside(point, edge):
    x, y = point
    if edge == "left":
        return x >= 2
    if edge == "right":
        return x <= 8
    if edge == "bottom":
        return y >= 2
    return y <= 8


def intersection(p1, p2, edge):
    x1, y1 = p1
    x2, y2 = p2

    if edge in ("left", "right"):
        x = 2 if edge == "left" else 8
        if x2 == x1:
            return (x, y1)
        y = y1 + (y2 - y1) * (x - x1) / (x2 - x1)
        return (x, y)

    y = 2 if edge == "bottom" else 8
    if y2 == y1:
        return (x1, y)
    x = x1 + (x2 - x1) * (y - y1) / (y2 - y1)
    return (x, y)


def clip_polygon(polygon):
    result = polygon[:]

    for edge in ("left", "right", "bottom", "top"):
        if not result:
            break

        input_list = result
        result = []
        previous = input_list[-1]

        for current in input_list:
            current_in = inside(current, edge)
            previous_in = inside(previous, edge)

            if current_in:
                if not previous_in:
                    result.append(intersection(previous, current, edge))
                result.append(current)
            elif previous_in:
                result.append(intersection(previous, current, edge))

            previous = current

    return result


clipped_polygon = clip_polygon(subject_polygon)
print("Clipped polygon vertices:")
for vertex in clipped_polygon:
    print(vertex)

fig, ax = plt.subplots()
ax.add_patch(PolygonPatch(clip_window, closed=True, fill=False,
                          edgecolor="blue", linewidth=2, label="Clip Window"))
ax.add_patch(PolygonPatch(subject_polygon, closed=True, fill=False,
                          edgecolor="red", linewidth=2, label="Original Polygon"))

if clipped_polygon:
    ax.add_patch(PolygonPatch(clipped_polygon, closed=True, fill=False,
                              edgecolor="green", linewidth=2,
                              label="Clipped Polygon"))

ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.set_title("Polygon Clipping")
ax.grid(True)
ax.legend()
plt.show()
