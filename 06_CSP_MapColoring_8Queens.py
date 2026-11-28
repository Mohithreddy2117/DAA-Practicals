# Practical 6: Constraint Satisfaction - Map Colouring and 8-Queens
REGIONS = ["A", "B", "C", "D", "E"]
NEIGHBOURS = {
    "A":["B","C"], "B":["A","C","D"], "C":["A","B","D","E"],
    "D":["B","C","E"], "E":["C","D"]
}
COLOURS = ["Red", "Green", "Blue"]

def valid_colour(region, colour, assigned):
    return all(assigned.get(n) != colour for n in NEIGHBOURS[region])

def map_colouring():
    assigned = {}
    def backtrack():
        if len(assigned) == len(REGIONS): return True
        region = next(r for r in REGIONS if r not in assigned)
        for colour in COLOURS:
            if valid_colour(region, colour, assigned):
                assigned[region] = colour
                if backtrack(): return True
                del assigned[region]
        return False
    return backtrack(), assigned

def queens_valid(cols, row, col):
    for r, c in enumerate(cols):
        if c == col or abs(c-col) == abs(r-row): return False
    return True

def solve_queens(n=8):
    cols = []
    def backtrack(row):
        if row == n: return True
        for col in range(n):
            if queens_valid(cols, row, col):
                cols.append(col)
                if backtrack(row+1): return True
                cols.pop()
        return False
    return cols if backtrack(0) else None

if __name__ == "__main__":
    solved, colours = map_colouring()
    print("Map Colouring:")
    for region in REGIONS: print(region, "->", colours.get(region))
    print("Solved?", solved)
    solution = solve_queens()
    print("\n8-Queens column positions:", solution)
    print("Chessboard:")
    for row in range(8):
        print(" ".join("Q" if solution[row] == col else "." for col in range(8)))
