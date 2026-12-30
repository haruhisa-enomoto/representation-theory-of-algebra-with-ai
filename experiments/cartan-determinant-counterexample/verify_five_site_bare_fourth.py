"""Independent image functionals in HH_3(B,K') on repaired layout 6."""

from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
from runpy import run_path

old = run_path(str(Path(__file__).with_name("verify_five_site_rotated_units.py")))
choices = (
    ("AL",) * 4,
    ("AR",) * 4,
    ("AL", "AR", "DL", "AL"),
    ("AL",) * 4,
    ("DL", "AR", "DL", "DL"),
)
openings = [
    (i, p, d, choices[i][2 * p + d])
    for i, p, d in product((0, 2, 3, 4), range(2), range(2))
]
tops = old["split_core"](openings)
old["opposite_image_actions"](tops, 16)

images = {}
actions = defaultdict(list)
for i, j, slots in tops.values():
    for side, a, image in slots:
        cell = (a[0], j) if side == "L" else (i, (a[0] + a[1]) % 5)
        assert images.setdefault(image, cell) == cell
        actions[image].append((side, a))

top_cells = Counter((i, j) for i, j, _ in tops.values())
image_cells = Counter(images.values())
physical = [[top_cells[i, j] + image_cells[i, j] for j in range(5)] for i in range(5)]
assert physical == [
    [14, 0, 3, 4, 0],
    [38, 10, 37, 12, 8],
    [16, 0, 8, 34, 9],
    [17, 0, 11, 12, 37],
    [45, 13, 2, 14, 16],
]

top_third = sum(len(old["generators"](j, i)) for i, j, _ in tops.values())
image_second = sum(len(old["second_returns"](i, j)) for i, j in images.values())
histogram = defaultdict(Counter)
for image, (i, j) in images.items():
    count = 0
    for word in old["generators"](j, i):
        if all(
            old["extended_class"](word, "L" if side == "R" else "R", a)[1] == 0
            for side, a in actions[image]
        ):
            count += 1
    histogram[(j - i) % 5][count] += 1
free = sum(
    n * m for distribution in histogram.values() for n, m in distribution.items()
)
one_letter = top_third - image_second + free


def unordered_squares(cells):
    diagonals = sum(cells[i, i] * (cells[i, i] + 1) // 2 for i in range(5))
    return diagonals + sum(
        cells[i, j] * cells[j, i] for i in range(5) for j in range(i)
    )


tt = unordered_squares(top_cells)
ti = sum(n * image_cells[j, i] for (i, j), n in top_cells.items())
ii = unordered_squares(image_cells)
assert (top_third, image_second, free, one_letter) == (3276, 888, 776, 3164)
assert (tt, ti, ii) == (515, 263, 762)
print(
    json.dumps(
        dict(
            physical=physical,
            tops=len(tops),
            images=len(images),
            top_third=top_third,
            image_second=image_second,
            number_of_images_by_displacement_and_number_of_readings=histogram,
            independent_image_readings=free,
            one_letter_dimension_at_least=one_letter,
            square_types=[tt, ti, ii],
            ordinary_fifth_upper_bound=2090,
            fourth_elementary_lower_bound=one_letter - tt - ti - 2090,
            fourth_using_known_balanced_square=one_letter - 515 - 2090,
        ),
        indent=2,
    )
)
