# 2D Scaling about an Arbitrary Point | Scaling Transformation

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def draw_shape():
    glBegin(GL_POLYGON)
    glVertex2f(100, 100)
    glVertex2f(180, 100)
    glVertex2f(180, 160)
    glVertex2f(100, 160)
    glEnd()
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1, 1, 1)
    draw_shape()
    glPushMatrix()
    glTranslatef(100, 100, 0)
    glScalef(1.5, 1.5, 1)
    glTranslatef(-100, -100, 0)
    glColor3f(1, 0, 0)
    draw_shape()
    glPopMatrix()
    glFlush()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 450)
    glutCreateWindow(b"Scaling about Arbitrary Point")
    glClearColor(0, 0, 0, 1)
    gluOrtho2D(0, 600, 0, 450)
    glutDisplayFunc(display)
    glutMainLoop()
main()