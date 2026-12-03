# Midpoint Circle Drawing Algorithm | Circle Generation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def plot_circle_points(xc, yc, x, y):
    points = [(xc+x, yc+y), (xc-x, yc+y),
              (xc+x, yc-y), (xc-x, yc-y),
              (xc+y, yc+x), (xc-y, yc+x),
              (xc+y, yc-x), (xc-y, yc-x)]
    for px, py in points:
        glVertex2i(px, py)
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1, 1, 1)
    glPointSize(2)
    glBegin(GL_POINTS)
    xc, yc, r = 300, 220, 120
    x, y = 0, r
    p = 1 - r
    while x <= y:
        plot_circle_points(xc, yc, x, y)
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Midpoint Circle Algorithm")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()