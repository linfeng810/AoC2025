inp = open("input.txt").read().strip().split("\n")
nums = [(int(x.split(',')[0]), int(x.split(',')[1])) for x in inp]

# mark green cells
rmax = max(x[0] for x in nums)
rmin = min(x[0] for x in nums)
cmax = max(x[1] for x in nums)
cmin = min(x[1] for x in nums)
print(rmin, rmax, cmin, cmax)

import numpy as np
grid = np.zeros((rmax - rmin + 1, cmax - cmin + 1), dtype=bool)
for i in range(len(nums)):
    x1, y1 = nums[i]
    x2, y2 = nums[(i + 1) % len(nums)]
    r1, r2 = min(x1, x2) - rmin, max(x1, x2) - rmin
    c1, c2 = min(y1, y2) - cmin, max(y1, y2) - cmin
    grid[r1:r2 + 1, c1:c2 + 1] = True

# Fill enclosed areas
import numpy as np
from scipy import ndimage

def fill_enclosed_region(grid: np.ndarray) -> np.ndarray:
    """
    grid: 2D numpy bool array (True=1, False=0)
    Returns grid with interior 0s fully enclosed by 1s filled.
    """
    # Invert grid: 0 becomes True (region to label), 1 becomes False
    zero_mask = ~grid

    # Label connected 0-regions
    labeled, num_features = ndimage.label(zero_mask)

    # Find labels that touch the boundary (outside)
    boundary_labels = set()
    boundary_labels.update(np.unique(labeled[0, :]))     # top row
    boundary_labels.update(np.unique(labeled[-1, :]))    # bottom row
    boundary_labels.update(np.unique(labeled[:, 0]))     # left column
    boundary_labels.update(np.unique(labeled[:, -1]))    # right column

    # Fill all 0-regions that do NOT touch boundary
    mask_to_fill = np.isin(labeled, list(boundary_labels), invert=True)
    grid[mask_to_fill] = True

    return grid
grid = fill_enclosed_region(grid)
print(grid.astype(int))

a_max = 0
for i in range(len(nums)):
    x1, y1 = nums[i]
    for j in range(i + 1, len(nums)):
        x2, y2 = nums[j]
        r1, r2 = min(x1, x2) - rmin, max(x1, x2) - rmin
        c1, c2 = min(y1, y2) - cmin, max(y1, y2) - cmin
        all_green = True
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                if not grid[r, c]:
                    all_green = False
                    break
            if not all_green:
                break
        if all_green:
            a_max = max(a_max, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))

print(a_max)