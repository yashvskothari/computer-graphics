# Sutherland-Hodgman Polygon Clipping | Polygon Clipping

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
xmin, ymin, xmax, ymax = 150, 100, 450, 350
def inside(p, edge):
    if edge == 0:
        return p[0] >= xmin
    if edge == 1:
        return p[0] <= xmax
    if edge == 2:
        return p[1] >= ymin
    return p[1] <= ymax
def intersect(a, b, edge):
    if edge < 2:
        x = xmin if edge == 0 else xmax
        t = (x - a[0]) / (b[0] - a[0])
        return (x, a[1] + t * (b[1] - a[1]))
    y = ymin if edge == 2 else ymax
    t = (y - a[1]) / (b[1] - a[1])
    return (a[0] + t * (b[0] - a[0]), y)
def clip_edge(points, edge):
    if not points:
        return []
    output = []
    s = points[-1]
    for e in points:
        si, ei = inside(s, edge), inside(e, edge)
        if ei:
            if not si:
                output.append(intersect(s, e, edge))
            output.append(e)
        elif si:
            output.append(intersect(s, e, edge))
        s = e
    return output
def draw_polygon(points):
    glBegin(GL_LINE_LOOP)
    for x, y in points:
        glVertex2f(x, y)
    glEnd()
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    poly = [(80,140), (300,400), (520,160), (350,50), (180,60)]
    glColor3f(1, 1, 1)
    draw_polygon(poly)
    for edge in range(4):
        poly = clip_edge(poly, edge)
    glColor3f(1, 0, 0)
    if poly:
        draw_polygon(poly)
    glColor3f(0, 1, 0)
    draw_polygon([(xmin,ymin), (xmax,ymin), (xmax,ymax), (xmin,ymax)])
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Sutherland Hodgman Polygon Clipping")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()