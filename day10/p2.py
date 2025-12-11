import re
import numpy as np
import itertools

def all_bit_combinations(max_pushes):
    return list(itertools.product(*(range(i+1) for i in max_pushes)))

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

def find_max_pushes(btns, joul):
    max_pushes = []
    for b in btns:
        max_pushes.append(min([joul[b[index]] for index in range(len(b))]))
    return max_pushes


def find_min_pushes(btns, joul):    
    # say we need to solve for (a, b, c, ...) where a, b, c are the number of pushes for each button
    # we need to find the minimum sum of a + b + c + ... such that the final joul matches 'joul'
    # Note that a, b, c, ... should be less than max_pushes
    max_pushes = find_max_pushes(btns, joul)
    print("Max pushes per button:", max_pushes)
    all_combs = all_bit_combinations(max_pushes)
    min_pushes = float('inf')
    # print(btns, joul, max_pushes)
    print("Total combinations to check:", len(all_combs))
    for comb in all_combs:
        if sum(comb) >= min_pushes:
            continue
        j_pushed = np.zeros(len(joul), int)
        for i in range(len(comb)):
            # print(btns[i])
            for b in btns[i]:
                j_pushed[b] += comb[i]
        # print(j_pushed, comb)
        if all(j_pushed[i] == joul[i] for i in range(len(joul))):
            # print("FOUND:", j_pushed, comb)
            min_pushes = min(min_pushes, sum(comb))
    return min_pushes

total_pushes = 0
for i in range(len(stat_list)):
    ps = find_min_pushes(btns_list[i], joul_list[i])
    total_pushes += ps
print(total_pushes)
