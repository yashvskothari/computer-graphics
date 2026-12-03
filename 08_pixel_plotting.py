# Aim: To plot a pixel at a specified coordinate using Matplotlib.

import matplotlib.pyplot as plt

x = 5
y = 5

plt.scatter(x, y, color="red", s=100)
plt.title("Pixel Plotting")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.show()
