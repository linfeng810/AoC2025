bks = [line for line in open('input.txt', 'r').read().splitlines()]
jot_sum = 0
for bk in bks:
    bt = [int(b) for b in bk]
    if 9 in bt and bt.index(9) + 1 < len(bt):
            sec_digits = max(bt[bt.index(9) + 1:])
            jot = 10 * 9 + sec_digits
    elif 8 in bt and bt.index(8) + 1 < len(bt):
            sec_digits = max(bt[bt.index(8) + 1:])
            jot = 10 * 8 + sec_digits
    elif 7 in bt and bt.index(7) + 1 < len(bt):
            sec_digits = max(bt[bt.index(7) + 1:])
            jot = 10 * 7 + sec_digits
    elif 6 in bt and bt.index(6) + 1 < len(bt):
            sec_digits = max(bt[bt.index(6) + 1:])
            jot = 10 * 6 + sec_digits
    elif 5 in bt and bt.index(5) + 1 < len(bt):
            sec_digits = max(bt[bt.index(5) + 1:])
            jot = 10 * 5 + sec_digits
    elif 4 in bt and bt.index(4) + 1 < len(bt):
            sec_digits = max(bt[bt.index(4) + 1:])
            jot = 10 * 4 + sec_digits
    elif 3 in bt and bt.index(3) + 1 < len(bt):
            sec_digits = max(bt[bt.index(3) + 1:])
            jot = 10 * 3 + sec_digits
    elif 2 in bt and bt.index(2) + 1 < len(bt):
            sec_digits = max(bt[bt.index(2) + 1:])
            jot = 10 * 2 + sec_digits
    elif 1 in bt and bt.index(1) + 1 < len(bt):
            sec_digits = max(bt[bt.index(1) + 1:])
            jot = 10 * 1 + sec_digits
    else:
        jot = 0

    print(bk, jot)
    jot_sum += jot

print(jot_sum)