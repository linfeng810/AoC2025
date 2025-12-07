bks = [line for line in open('input.txt', 'r').read().splitlines()]
jot_sum = 0

def find_max_nth_digit(bt, n):
    # n = 11, 11, ..., 1, 0
    for d in range(9, 0, -1):
        if d in bt and bt.index(d) + n < len(bt):
            return d, bt.index(d)

for bk in bks:
    bt = [int(b) for b in bk]
    jot = []
    for n in range(11, -1, -1):
        md, idx = find_max_nth_digit(bt, n)
        jot.append(str(md))
        bt = bt[idx + 1:]
    jot_sum += int(''.join(jot))
    print(bk, ''.join(jot))

print(jot_sum)