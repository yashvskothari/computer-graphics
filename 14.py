# Line Drawing using Slope-Intercept Formula | Line Generation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    x1, y1, x2, y2 = 80, 90, 520, 350
    m = (y2 - y1) / (x2 - x1)
    c = y1 - m * x1
    glColor3f(1, 1, 1)
    glPointSize(3)
    glBegin(GL_POINTS)
    for x in range(x1, x2 + 1):
        y = round(m * x + c)
        glVertex2i(x, y)
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Slope Intercept Line Drawing")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()