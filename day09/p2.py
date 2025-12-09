inp = open("input.txt").read().strip().split("\n")
nums = [(int(x.split(',')[0]), int(x.split(',')[1])) for x in inp]
from tqdm import tqdm
# Find boundaries of polygon
horizontal_boundaries = []
vertical_boundaries = []
for i in range(len(nums)):
    if nums[i][0] == nums[(i + 1) % len(nums)][0]:  # vertical edge
        vertical_boundaries.append(
            (nums[i][0],  # x coordinate
             min(nums[i][1], nums[(i + 1) % len(nums)][1]), # y start
             max(nums[i][1], nums[(i + 1) % len(nums)][1]), # y end
            )
        )
    elif nums[i][1] == nums[(i + 1) % len(nums)][1]:  # horizontal edge
        horizontal_boundaries.append(
            (nums[i][1],  # y coordinate
             min(nums[i][0], nums[(i + 1) % len(nums)][0]), # x start
             max(nums[i][0], nums[(i + 1) % len(nums)][0]), # x end
            )
        )
# print("Horizontal boundaries (xs, xe, y):", horizontal_boundaries)
# print("Vertical boundaries (x, ys, ye):", vertical_boundaries)

# Plot
from matplotlib import pyplot as plt
for hb in horizontal_boundaries:
    plt.hlines(hb[0], hb[1], hb[2], colors='green')
for vb in vertical_boundaries:
    plt.vlines(vb[0], vb[1], vb[2], colors='red')
plt.gca().set_aspect('equal', adjustable='box')

def point_in_polygon(x, y, horizontal_boundaries, vertical_boundaries):
    # Check if (r, c) is inside polygon
    cross_ct = 0
    # Check horizontal boundaries
    for hb in horizontal_boundaries:
        if hb[0] == y and hb[1] <= x <= hb[2]:
            # on boundary
            cross_ct = 1
            return True
        elif hb[0] > y:
            if hb[1] <= x <= hb[2]:
                cross_ct += 1
    if cross_ct % 2 == 1:
        # plt.scatter(x, y, color='blue', s=5, marker='x')
        return True  # inside polygon
    cross_ct = 0
    # Check vertical boundaries
    for vb in vertical_boundaries:
        if vb[0] == x and vb[1] <= y <= vb[2]:
            # on boundary
            cross_ct = 1
            return True
        elif vb[0] > x:
            if vb[1] <= y <= vb[2]:
                cross_ct += 1
    if cross_ct % 2 == 1:
        # plt.scatter(x, y, color='blue', s=5, marker='x')
        return True  # inside polygon
    # outside polygon
    inside = False
    return inside

# Check each cell and see if it's inside polygon
area = 0
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if (abs(nums[i][0] - nums[j][0]) + 1) * (abs(nums[i][1] - nums[j][1]) + 1) < area:
            continue  # skip if area is already smaller
        xmin = min(nums[i][0], nums[j][0])
        xmax = max(nums[i][0], nums[j][0])
        ymin = min(nums[i][1], nums[j][1])
        ymax = max(nums[i][1], nums[j][1])
        # Check a inside point
        x = (xmin + xmax) / 2.
        y = (ymin + ymax) / 2.
        inside = point_in_polygon(x, y, horizontal_boundaries, vertical_boundaries)
        # plt.scatter(x, y, color='blue', s=5, marker='x')
        # print(f"Checking rectangle: ({xmin}, {ymin}) to ({xmax}, {ymax}), inside: {inside}")

        if not inside:
            continue

        # Check if rectangal cross polygon boundaries
        crosses_boundary = False
        # Check horizontal boundaries
        for hb in horizontal_boundaries:
            if hb[0] > ymin and hb[0] < ymax:
                if not (hb[2] <= xmin or hb[1] >= xmax):
                    crosses_boundary = True
                    break
        if crosses_boundary:
            continue
        # Check vertical boundaries
        for vb in vertical_boundaries:
            if vb[0] > xmin and vb[0] < xmax:
                if not (vb[2] <= ymin or vb[1] >= ymax):
                    crosses_boundary = True
                    break
        if crosses_boundary:
            continue
        area = max(area, (xmax - xmin + 1) * (ymax - ymin + 1))

print("Largest area inside polygon:", area)
plt.show()