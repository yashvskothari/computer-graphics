# Computer Graphics Lab – Python

A collection of **15 Computer Graphics practical programs implemented in Python 3** using PyOpenGL and GLUT. This repository covers fundamental computer graphics algorithms, 2D transformations, line and shape drawing, clipping techniques, and curve generation.

These programs are Python translations of C++ OpenGL/GLUT practicals, retaining their core algorithms, demonstration coordinates, colors, and window-based drawing approach.

## Technologies Used

- **Python 3**
- **PyOpenGL** – OpenGL bindings for Python
- **PyOpenGL_accelerate** – Performance acceleration
- **GLUT / FreeGLUT** – Window management and graphics interaction
- **OpenGL** – Graphics rendering

## Practical Programs

| No. | Program | Concept |
|:---:|---|---|
| 01 | Basic Transformations with OpenGL | Translation, Rotation, Scaling |
| 02 | Menu-Driven Program with OpenGL | Interactive 2D Transformations |
| 03 | Bresenham's Line Drawing Algorithm | Line Generation |
| 04 | Midpoint Circle Drawing Algorithm | Circle Generation |
| 05 | Midpoint Ellipse Drawing Algorithm | Ellipse Generation |
| 06 | 2D Scaling about an Arbitrary Point | Scaling Transformation |
| 07 | DDA Line Drawing Algorithm | Line Generation |
| 08 | 2D Rotation about an Arbitrary Point | Rotation Transformation |
| 09 | Translation of a Line and Triangle | Translation Transformation |
| 10 | Cohen-Sutherland Line Clipping | Line Clipping |
| 11 | Sutherland-Hodgman Polygon Clipping | Polygon Clipping |
| 12 | Bezier Curve | Curve Generation |
| 13 | B-Spline Curve (Cubic Uniform B-Spline) | Curve Generation |
| 14 | Line Drawing using Slope-Intercept Formula | Line Generation |
| 15 | Generalized Bresenham's Line Algorithm | Generalized Line Generation |

## Installation & Setup

### 1. Prerequisites

Make sure you have the following installed:

- Python 3
- pip (Python package manager)
- OpenGL-compatible graphics environment
- GLUT / FreeGLUT runtime

### 2. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/computer-graphics-python.git
```

Navigate to the project directory:

```bash
cd computer-graphics-python
```

### 3. Install Dependencies

```bash
pip install PyOpenGL PyOpenGL_accelerate
```

**Note:** A working GLUT/FreeGLUT runtime is also required to execute the graphics programs.

## Running the Programs

Each practical is maintained as a separate Python file.

Run any program using:

```bash
python filename.py
```

For example:

```bash
python bresenham_line.py
```

A separate OpenGL graphics window will open displaying the output of the selected program.

## Concepts Covered

- Fundamental OpenGL graphics operations
- 2D Geometric Transformations
- Translation, Rotation and Scaling
- DDA Line Drawing Algorithm
- Bresenham's Line Drawing Algorithm
- Midpoint Circle and Ellipse Algorithms
- Cohen-Sutherland Line Clipping
- Sutherland-Hodgman Polygon Clipping
- Bezier and B-Spline Curves
- Slope-Intercept Line Generation

## Purpose

This repository is maintained for academic learning and practical implementation of fundamental Computer Graphics concepts. It serves as a reference for understanding graphics algorithms and their implementation using Python and OpenGL.

## License

This repository is intended for educational and academic purposes.