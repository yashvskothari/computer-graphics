# Aim: To implement visible surface detection using the Z-buffer algorithm.

import numpy as np

# Initialize a 5 x 5 depth buffer with infinity.
z_buffer = np.full((5, 5), float("inf"))
frame = np.zeros((5, 5), dtype=int)

# Two surfaces overlap at every pixel.
# Smaller Z value is considered closer to the viewer.
surfaces = [
    {"name": "Surface 1", "z": 5, "color_id": 1},
    {"name": "Surface 2", "z": 3, "color_id": 2},
]

for surface in surfaces:
    z = surface["z"]
    color_id = surface["color_id"]

    for y in range(5):
        for x in range(5):
            if z < z_buffer[y, x]:
                z_buffer[y, x] = z
                frame[y, x] = color_id

print("Visible Surface Frame:")
print(frame)
print("\nFinal Z-Buffer:")
print(z_buffer)
print("\nLegend: 1 = Surface 1, 2 = Surface 2")
