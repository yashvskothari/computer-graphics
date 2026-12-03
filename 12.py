# Bezier Curve | Curve Generation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def bezier(t, p0, p1, p2, p3):
    u = 1 - t
    b0, b1 = u**3, 3*t*u**2
    b2, b3 = 3*t**2*u, t**3
    x = b0*p0[0] + b1*p1[0] + b2*p2[0] + b3*p3[0]
    y = b0*p0[1] + b1*p1[1] + b2*p2[1] + b3*p3[1]
    return x, y
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    p0, p1, p2, p3 = (80,100), (180,400), (400,20), (520,330)
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINE_STRIP)
    for p in [p0, p1, p2, p3]:
        glVertex2f(*p)
    glEnd()
    glColor3f(1, 0, 0)
    glLineWidth(3)
    glBegin(GL_LINE_STRIP)
    for i in range(101):
        glVertex2f(*bezier(i / 100, p0, p1, p2, p3))
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Bezier Curve")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()