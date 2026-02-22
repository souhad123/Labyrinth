from Maze import *
from util_aux import maze_anim
import time

def test_2(nl,nc):
    maze = Maze(nl, nc)
    maze.generation_exhaustive()
    path, path_dir = maze.solve_rh()
    print(len(path))
    maze_anim(maze,[path_dir],["#00ff00"], 0)

test_2(20,20)



