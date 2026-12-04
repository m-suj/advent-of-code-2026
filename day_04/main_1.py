
barcodes: list[str] = []

with open("day_04/input.txt") as file:
    for line in file:
        barcodes.append(line[:-1])

count = 0

for code in barcodes:
    print("=============")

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
        count += 1
        print("Length:", 1)
        continue
    
    while length <= len(code):
        print(f"  ({length=})")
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
    
    count += length
    print("Length:", length)

print("Total lengths:", count)
