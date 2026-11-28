# Practical 3: A* Search on 8-Puzzle using two heuristics
import heapq
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 7, 6, 8, 5, 4, 0)

def misplaced(s):
    return sum(1 for i, x in enumerate(s) if x and x != GOAL[i])

def manhattan(s):
    total = 0
    for i, x in enumerate(s):
        if x:
            gr, gc = divmod(GOAL.index(x), 3)
            r, c = divmod(i, 3)
            total += abs(r-gr) + abs(c-gc)
    return total

def neighbours(s):
    z = s.index(0); r, c = divmod(z, 3); out = []
    for dr, dc in ((0,1),(1,0),(0,-1),(-1,0)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nz = nr*3+nc; t = list(s)
            t[z], t[nz] = t[nz], t[z]
            out.append(tuple(t))
    return out

def astar(start, h):
    heap = [(h(start), 0, start)]
    best = {start: 0}; parent = {}; expanded = 0
    while heap:
        _, g, state = heapq.heappop(heap)
        if g != best.get(state): continue
        expanded += 1
        if state == GOAL:
            path = [state]
            while path[-1] in parent: path.append(parent[path[-1]])
            return path[::-1], g, expanded
        for nxt in neighbours(state):
            ng = g+1
            if ng < best.get(nxt, float("inf")):
                best[nxt] = ng; parent[nxt] = state
                heapq.heappush(heap, (ng+h(nxt), ng, nxt))
    return None, None, expanded

def show(s):
    for i in range(0, 9, 3):
        print(" ".join("_" if x == 0 else str(x) for x in s[i:i+3]))

if __name__ == "__main__":
    print("Start board:"); show(START)
    print("Goal board:"); show(GOAL)
    print("Misplaced heuristic:", misplaced(START))
    print("Manhattan heuristic:", manhattan(START))
    for name, h in [("Misplaced", misplaced), ("Manhattan", manhattan)]:
        path, moves, nodes = astar(START, h)
        print(name, "| moves:", moves, "| nodes expanded:", nodes)
