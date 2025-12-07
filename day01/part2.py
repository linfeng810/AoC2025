import numpy as np
with open("input.txt") as f:
    instructs = [(line.strip()[0], int(line.strip()[1:])) for line in f.readlines()]
insts = [instruct[1] if instruct[0] == 'L' else -1 * instruct[1] for instruct in instructs]
print(np.max(insts), np.min(insts))

pos = 50
code = 0
for inst in insts:
    for i in range(0, inst if inst > 0 else -inst):
        pos += 1 if inst > 0 else -1
        pos = pos % 100
        if pos == 0:
            code += 1
print(code)