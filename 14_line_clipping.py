# Aim: To classify a line as fully accepted, partially accepted, or rejected
# using a rectangular clipping window (endpoint-based practical test).

xmin, ymin = 2, 2
xmax, ymax = 8, 8

x1, y1 = 1, 4
x2, y2 = 7, 6

inside1 = xmin <= x1 <= xmax and ymin <= y1 <= ymax
inside2 = xmin <= x2 <= xmax and ymin <= y2 <= ymax

if inside1 and inside2:
    print("Line Accepted")
elif inside1 or inside2:
    print("Line Partially Accepted or Rejected")
else:
    print("Line Partially Accepted or Rejected")

# Note: This reproduces the endpoint-based classification in the notebook.
# It does not calculate the exact clipped intersection points.
