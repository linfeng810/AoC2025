inp = open("input.txt").read().strip().split("\n")
lns = []
for line in inp:
    lns.append([j for j in line.split(" ") if j != ''])

import numpy as np
numbers = np.array(lns[:-1], dtype=int)
ops = lns[-1]

res = np.zeros(numbers.shape[1], dtype=int)
for j in range(len(ops)):
    if ops[j] == '+':
        for i in range(numbers.shape[0]):
            res[j] += numbers[i, j]
    elif ops[j] == '*':
        res[j] = 1
        for i in range(numbers.shape[0]):
            res[j] *= numbers[i, j]
print(res.sum())