#Bresenham's Line Drawing Algorithm | Line Generation 

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1, 1, 1)
    glPointSize(3)
    glBegin(GL_POINTS)
    x1, y1, x2, y2 = 80, 80, 520, 360
    dx, dy = x2 - x1, y2 - y1
    p = 2 * dy - dx
    x, y = x1, y1
    for i in range(dx + 1):
        glVertex2i(x, y)
        if p >= 0:
            y += 1
            p += 2 * (dy - dx)
        else:
            p += 2 * dy
        x += 1
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Bresenham Line Algorithm")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()