import numpy as np
from collections import deque


def path_exists(universe, start_x, start_y, end_x, end_y):
    # treat black pixels (< 128) as a threshold that splits "closer to black" from "closer to white."
    # If it's 3D, R, G, and B are all the same value. Index 0 is the red channel. ... means "keep all dimensions before the last one"
    black = (universe if universe.ndim == 2 else universe[..., 0]) < 128
    h, w = black.shape

    def ok(x, y):
        return 0 <= x < w and 0 <= y < h and black[y, x]

    if not ok(start_x, start_y) or not ok(end_x, end_y):
        return False
    if (start_x, start_y) == (end_x, end_y):
        return True

    seen = np.zeros((h, w), bool)
    seen[start_y, start_x] = True
    q = deque([(start_x, start_y)])#BFS queue

    while q:
        x, y = q.popleft()
        for nx, ny in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if ok(nx, ny) and not seen[ny, nx]:
                if nx == end_x and ny == end_y:
                    return True
                seen[ny, nx] = True
                q.append((nx, ny))

    return False


def find_path(universe, start_x, start_y, end_x, end_y):
    black = (universe if universe.ndim == 2 else universe[..., 0]) < 128
    h, w = black.shape

    def ok(x, y):
        return 0 <= x < w and 0 <= y < h and black[y, x]

    if not ok(start_x, start_y) or not ok(end_x, end_y):
        return None
    if (start_x, start_y) == (end_x, end_y):
        return [(start_x, start_y)]

    # came_from[y][x] =  dictionary that records how you got to each pixel, so we can reconstruct the path at the end
    came_from = {} 
    came_from[(start_x, start_y)] = None
    q = deque([(start_x, start_y)])

    while q:
        x, y = q.popleft()
        for nx, ny in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if ok(nx, ny) and (nx, ny) not in came_from:
                came_from[(nx, ny)] = (x, y)
                if nx == end_x and ny == end_y:
                    # walk back through came_from to build the path
                    path = []
                    cur = (end_x, end_y)
                    while cur is not None:
                        path.append(cur)
                        cur = came_from[cur]
                    path.reverse()
                    return path
                q.append((nx, ny))

    return None


def find_two_disjoint_paths(universe,
                             start1_x, start1_y, end1_x, end1_y,
                             start2_x, start2_y, end2_x, end2_y):
    """
    Greedy: find path1, block those pixels, thenfind path2.
    If that fails, try the other order.
    """
    def attempt(img, s1x, s1y, e1x, e1y, s2x, s2y, e2x, e2y):
        p1 = find_path(img, s1x, s1y, e1x, e1y)
        if p1 is None:
            return None, None
        blocked = img.copy()
        for x, y in p1:
            blocked[y, x] = 255 # make them  white to block them for the second path
        p2 = find_path(blocked, s2x, s2y, e2x, e2y)
        return (p1, p2) if p2 else (None, None)

    p1, p2 = attempt(universe, start1_x, start1_y, end1_x, end1_y,
                                start2_x, start2_y, end2_x, end2_y)
    if p1:
        return p1, p2
    # try giving path2 priority instead
    p2, p1 = attempt(universe, start2_x, start2_y, end2_x, end2_y,
                                start1_x, start1_y, end1_x, end1_y)
    return p1, p2
