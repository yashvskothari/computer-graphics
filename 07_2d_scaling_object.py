# Aim: To implement 2D scaling on a object.

import matplotlib.pyplot as plt

# Define vertices of a 2D object (e.g., a triangle)
n = int(input("Enter number of vertices: "))
vertices = []

for i in range(n):
    x = float(input(f"Enter x{i+1}: "))
    y = float(input(f"Enter y{i+1}: "))
    vertices.append((x, y))

sx = float(input("Enter scaling factor sx: "))
sy = float(input("Enter scaling factor sy: "))

# Apply 2D scaling to each vertex
scaled_vertices = [(x * sx, y * sy) for x, y in vertices]

print("Original vertices:", vertices)
print("Scaled vertices:", scaled_vertices)

# Close the polygon loop by repeating the first vertex at the end
orig_x = [v[0] for v in vertices] + [vertices[0][0]]
orig_y = [v[1] for v in vertices] + [vertices[0][1]]

scal_x = [v[0] for v in scaled_vertices] + [scaled_vertices[0][0]]
scal_y = [v[1] for v in scaled_vertices] + [scaled_vertices[0][1]]

plt.plot(orig_x, orig_y, marker="o", color="blue", label="Original Object")
plt.plot(scal_x, scal_y, marker="o", linestyle="--", color="red", label="Scaled Object")

plt.title("2D Scaling of an Object")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()