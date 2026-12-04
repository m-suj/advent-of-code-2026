
code: str = ""

with open("day_04/test.txt") as file:
    for line in file:
        code += line[:-1]

print(code)

count = 0
length = 0
code_map = {}

for pos in range(len(code)):
    c: chr = code[pos]
    if c != '?':
        if not code_map.get(c):
            length += 1
            code_map[c] = []
        code_map[c].append(pos)

if length < 2:
    length = 1

while length <= len(code):
    # print(f"  ({length=})")
    can_occur: bool = True
    for c in code_map:
        for pos in code_map[c]:
            pos -= length
            while pos >= 0:
                if code[pos] != '?' and code[pos] != c:
                    can_occur = False
                    break
                pos -= length
            if not can_occur:
                break
        if not can_occur:
            break
    if can_occur:
        break
    length += 1

print("Length:", length)
