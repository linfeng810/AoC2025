inp = open("input.txt").read().split("\n")
lns = []
for ln in inp:
    a = []
    for c in ln:
        a.append(c)
    lns.append(a)
# for i in range(len(lns) - 1):
#     lns[i] = [c if c != ' ' else '0' for c in lns[i]]
print(lns)

shape = (len(lns), len(lns[0]))
splt = False

nums = [[]]
ops = []
opi = 0
for i in range(shape[1] - 1, -1, -1):
    if (lns[-1][i] == ' ' and not splt) or (lns[-1][i] != ' '):
        # Get number
        n = ''
        for j in range(shape[0] - 1):
            n = n + lns[j][i]
        nums[opi].append(int(n))
        if lns[-1][i] != ' ':
            # Get operator
            splt = True
            ops.append(lns[-1][i])
            opi += 1
            nums.append([])
    else:
        splt = False
nums.pop()
print(nums, ops)

res_sum = 0
for i in range(len(ops)):
    op = ops[i]
    if op == '+':
        res = 0
        for n in nums[i]:
            res += n
        print(res)
        res_sum += res
    elif op == '*':
        res = 1
        for n in nums[i]:
            res *= n
        print(res)
        res_sum += res
print(res_sum)