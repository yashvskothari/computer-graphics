# B-Spline Curve (Cubic Uniform B-Spline) | Curve Generation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
control = [(60,100), (130,350), (240,80),
           (350,360), (470,130), (540,300)]
def bspline(t, p0, p1, p2, p3):
    t2, t3 = t*t, t*t*t
    b0 = (-t3 + 3*t2 - 3*t + 1) / 6
    b1 = (3*t3 - 6*t2 + 4) / 6
    b2 = (-3*t3 + 3*t2 + 3*t + 1) / 6
    b3 = t3 / 6
    x = b0*p0[0] + b1*p1[0] + b2*p2[0] + b3*p3[0]
    y = b0*p0[1] + b1*p1[1] + b2*p2[1] + b3*p3[1]
    return x, y
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(6)
    glColor3f(0, 1, 0)
    glBegin(GL_POINTS)
    for p in control:
        glVertex2f(*p)
    glEnd()
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINE_STRIP)
    for p in control:
        glVertex2f(*p)
    glEnd()
    glColor3f(1, 0, 0)
    glBegin(GL_LINE_STRIP)
    for i in range(len(control) - 3):
        for j in range(51):
            t = j / 50
            p = bspline(t, *control[i:i+4])
            glVertex2f(*p)
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Cubic B-Spline Curve")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()