

def find_all_squares(x: int, y: int) -> int:
    count = 0
    # dx = 1
    # dy = 0
    for dy in range(y_max - y):
        for dx in range(1, x_max - x):
            if y+dy+dx >= y_max or y+dx >= y_max or x+dx-dy < 0 or x-dy < 0:
                continue
            if trees[y+dy][x+dx] and trees[y+dy+dx][x+dx-dy] and trees[y+dx][x-dy]:
                count += 1
                # print(f"Found a square for pos ({x}, {y}) for {dx=}, {dy=}")
    return count


trees: list[list[bool]] = []

with open("day_03/test.txt") as file:
    for line in file:
        trees.append([])
        for c in line[:-1]:
            trees[-1].append(c == '#')

squares = 0
x_max, y_max = len(trees[-1]), len(trees)

for y in range(y_max):
    for x in range(x_max):
        if trees[y][x]:
            squares += find_all_squares(x, y)

print(squares)
