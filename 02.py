# Menu-Driven Program with OpenGL | Interactive 2D Transformations

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
choice = 1
def draw_triangle():
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.5, -0.4)
    glVertex2f(0.5, -0.4)
    glVertex2f(0, 0.5)
    glEnd()
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    glColor3f(0.2, 0.8, 1.0)
    glPushMatrix()
    if choice == 1:
        glTranslatef(0.3, 0, 0)
    elif choice == 2:
        glRotatef(45, 0, 0, 1)
    elif choice == 3:
        glScalef(1.5, 1.5, 1)
    draw_triangle()
    glPopMatrix()
    glFlush()
def menu(option):
    global choice
    if option == 0:
        raise SystemExit
    choice = option
    glutPostRedisplay()
def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 600)
    glutCreateWindow(b"Menu Driven Transformations")
    glClearColor(0, 0, 0, 1)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1, 1, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glutDisplayFunc(display)
    sub = glutCreateMenu(menu)
    glutAddMenuEntry(b"Translate", 1)
    glutAddMenuEntry(b"Rotate", 2)
    glutAddMenuEntry(b"Scale", 3)
    glutCreateMenu(menu)
    glutAddSubMenu(b"Transformations", sub)
    glutAddMenuEntry(b"Exit", 0)
    glutAttachMenu(GLUT_RIGHT_BUTTON)
    glutMainLoop()
main()