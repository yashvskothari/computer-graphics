# Aim: To implement 2D scaling on a point.

import matplotlib.pyplot as plt

x = float(input("Enter x coordinate: "))
y = float(input("Enter y coordinate: "))
sx = float(input("Enter scaling factor sx: "))
sy = float(input("Enter scaling factor sy: "))

x1 = x * sx
y1 = y * sy

print("Original point:", (x, y))
print("Scaled point:", (x1, y1))

plt.scatter(x, y, color="blue", label="Original Point")
plt.scatter(x1, y1, color="red", label="Scaled Point")
plt.title("2D Scaling")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
