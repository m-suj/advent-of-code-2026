from enum import Enum


ops: list[str]

with open("day_05/input.txt") as file:
    ops = [x[1:-1] for x in file.readline().split(" ")]


class Operation(Enum):
    MULT = 0,
    DIV = 1,
    APPEND = 2,
    SWAP = 3,
    BKSP = 4,
    OCT = 5

operations: dict = {
    Operation.MULT: [],
    Operation.DIV: [],
    Operation.APPEND: [],
    Operation.SWAP: [],

}

for op in ops:
    # Parsing
    if op[0] == '*':
        operations[Operation.MULT].append(int(op[1:]))
    elif op[0] == '/':
        operations[Operation.DIV].append(int(op[1:]))
    else:
        if op.isnumeric():
            operations[Operation.APPEND].append(int(op))
        elif op.find("->") != -1:
            operations[Operation.SWAP].append(int(op.split("->")))


