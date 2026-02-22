import turtle
from collections import deque
from turtle import Turtle
import Maze

LARGEUR_LAB = 335
LONGUEUR_LAB = 450
IMAGE_BG = "maze_bg.png"
def rotate_right(d: deque):
    """Méthode pour 'tourner' une deque vers la droite"""
    t = d.popleft()
    d.append(t)


def rotate_left(d: deque):
    """Méthode pour 'tourner' une deque vers la gauche"""
    t = d.pop()
    d.appendleft(t)


def maze_anim(maze:Maze, path: list[list], color=[str], speed=7, ):
    maze.show()
    nl = maze.lig
    nc = maze.col
    turtle.Screen().bgpic(IMAGE_BG)
    lar_cell = LARGEUR_LAB / nl
    long_cell = LONGUEUR_LAB / nc
    cpt = -1
    for pa in path:
        cpt +=1
        t = Turtle()
        t.penup()
        t.goto((-440 / 2) + long_cell/2, (330 / 2) - lar_cell/2)
        t.pendown()
        t.color(color[cpt])
        t.shapesize(1)
        t.speed(speed)
        for p in pa:
            if p == 'S':
                if t.heading() != 270:
                    t.setheading(270)
                t.forward(lar_cell)
            if p == 'N':
                if t.heading() != 90:
                    t.setheading(90)
                t.forward(lar_cell)
            if p == 'W':
                if t.heading() != 180:
                    t.setheading(180)
                t.forward(long_cell)
            if p == 'E':
                if t.heading() != 0:
                    t.setheading(0)
                t.forward(long_cell)
    turtle.Screen().mainloop()


# -220 165
