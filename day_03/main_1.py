

def find_all_squares(x: int, y: int) -> int:
    count = 0
    s = 1
    while x+s < x_max and y+s*2 < y_max and x-s >= 0:
        if trees[y][x+s] and trees[y+s][x] and trees[y+s][x+s]:
            count += 1
        s += 1    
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
