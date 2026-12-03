# Midpoint Ellipse Drawing Algorithm | Ellipse Generation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def plot4(xc, yc, x, y):
    for px, py in [(xc+x, yc+y), (xc-x, yc+y),
                   (xc+x, yc-y), (xc-x, yc-y)]:
        glVertex2i(px, py)
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1, 1, 1)
    glPointSize(2)
    glBegin(GL_POINTS)
    xc, yc, rx, ry = 300, 220, 180, 100
    rx2, ry2 = rx * rx, ry * ry
    x, y = 0, ry
    dx, dy = 0, 2 * rx2 * y
    p1 = ry2 - rx2 * ry + 0.25 * rx2
    while dx < dy:
        plot4(xc, yc, x, y)
        x += 1
        dx += 2 * ry2
        if p1 < 0:
            p1 += ry2 + dx
        else:
            y -= 1
            dy -= 2 * rx2
            p1 += ry2 + dx - dy
    p2 = ry2 * (x + 0.5)**2 + rx2 * (y - 1)**2 - rx2 * ry2
    while y >= 0:
        plot4(xc, yc, x, y)
        y -= 1
        dy -= 2 * rx2
        if p2 > 0:
            p2 += rx2 - dy
        else:
            x += 1
            dx += 2 * ry2
            p2 += rx2 - dy + dx
    glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Midpoint Ellipse Algorithm")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()