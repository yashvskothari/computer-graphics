# 2D Rotation about an Arbitrary Point | Rotation Transformation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def draw_triangle():
    glBegin(GL_TRIANGLES)
    glVertex2f(120, 100)
    glVertex2f(220, 100)
    glVertex2f(170, 190)
    glEnd()
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1, 1, 1)
    draw_triangle()
    glPushMatrix()
    glTranslatef(120, 100, 0)
    glRotatef(45, 0, 0, 1)
    glTranslatef(-120, -100, 0)
    glColor3f(0, 1, 0)
    draw_triangle()
    glPopMatrix()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Rotation about Arbitrary Point")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()