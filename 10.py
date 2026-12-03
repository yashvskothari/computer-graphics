# Cohen-Sutherland Line Clipping | Line Clipping

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
LEFT, RIGHT, BOTTOM, TOP = 1, 2, 4, 8
xmin, ymin, xmax, ymax = 150, 100, 450, 350
def compute_code(x, y):
    code = 0
    if x < xmin:
        code |= LEFT
    elif x > xmax:
        code |= RIGHT
    if y < ymin:
        code |= BOTTOM
    elif y > ymax:
        code |= TOP
    return code
def clip_line(x1, y1, x2, y2):
    c1, c2 = compute_code(x1, y1), compute_code(x2, y2)
    while True:
        if not (c1 | c2):
            return x1, y1, x2, y2
        if c1 & c2:
            return None
        out = c1 if c1 else c2
        if out & TOP:
            x = x1 + (x2-x1) * (ymax-y1) / (y2-y1)
            y = ymax
        elif out & BOTTOM:
            x = x1 + (x2-x1) * (ymin-y1) / (y2-y1)
            y = ymin
        elif out & RIGHT:
            y = y1 + (y2-y1) * (xmax-x1) / (x2-x1)
            x = xmax
        else:
            y = y1 + (y2-y1) * (xmin-x1) / (x2-x1)
            x = xmin
        if out == c1:
            x1, y1 = x, y
            c1 = compute_code(x1, y1)
        else:
            x2, y2 = x, y
            c2 = compute_code(x2, y2)
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(0, 1, 0)
    glBegin(GL_LINE_LOOP)
    for p in [(xmin,ymin), (xmax,ymin), (xmax,ymax), (xmin,ymax)]:
        glVertex2f(*p)
    glEnd()
    x1, y1, x2, y2 = 60, 60, 530, 390
    glColor3f(1, 1, 1)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()
    clipped = clip_line(x1, y1, x2, y2)
    if clipped:
        glColor3f(1, 0, 0)
        glBegin(GL_LINES)
        glVertex2f(clipped[0], clipped[1])
        glVertex2f(clipped[2], clipped[3])
        glEnd()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Cohen Sutherland Line Clipping")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()