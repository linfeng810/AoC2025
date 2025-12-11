import re
import numpy as np
import itertools

def all_bit_combinations(n):
    return list(itertools.product([0, 1], repeat=n))

inp = open("input.txt").read().strip().split("\n")

stat_list = []
btns_list = []
joul_list = []
for ln in inp:
    # Extract status (bool list), buttons (list of lists), and joule (list)
    status_match = re.search(r'\[(.*?)\]', ln)
    buttons_match = re.findall(r'\((.*?)\)', ln)
    joule_match = re.search(r'\{(.*?)\}', ln)
    
    status = list(status_match.group(1)) if status_match else []
    status = [True if s == '#' else False for s in status]
    buttons = [list(map(int, b.split(','))) for b in buttons_match] if buttons_match else []
    joule = list(map(int, joule_match.group(1).split(','))) if joule_match else []
    
    # print(f"Status: {status}")
    # print(f"Buttons: {buttons}")
    # print(f"Joule: {joule}")
    stat_list.append(status)
    btns_list.append(buttons)
    joul_list.append(joule)

def apply_button(stat, button):
    new_stat = stat.copy()
    for idx in button:
        new_stat[idx] = not new_stat[idx]
    return new_stat

def find_min_pushes(stat, btns, joul):    
    # say we need to solve for (a, b, c, ...) where a, b, c are the number of pushes for each button
    # we need to find the minimum sum of a + b + c + ... such that the final state matches 'stat'
    # Note that a, b, c, ... can only be 0 or 1 (push or not push) (double push cancels out)
    all_combs = all_bit_combinations(len(btns))
    min_pushes = float('inf')
    for comb in all_combs:
        if sum(comb) >= min_pushes:
            continue
        init_stats = np.zeros(len(stat), bool)
        for b in range(len(btns)):
            print(init_stats, comb, btns[b])
            if comb[b] == 1:
                init_stats = apply_button(init_stats, btns[b])
        if all(init_stats[i] == stat[i] for i in range(len(stat))):
            min_pushes = min(min_pushes, sum(comb))
    return min_pushes

total_pushes = 0
for i in range(len(stat_list)):
    ps = find_min_pushes(stat_list[i], btns_list[i], joul_list[i])
    total_pushes += ps
print(total_pushes)
