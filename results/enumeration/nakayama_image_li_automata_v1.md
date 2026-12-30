# Image/L_I automata v1

- Command: `uv run python experiments/enumeration/nakayama_image_li_automata.py`
- Conventions: A_{n,l} = kA_n/rad^l; x_d = beta_d-(d-1) in {0..l} (capped at the right boundary); alpha relative letters a_d = alpha_d - lo(d); row-states for L_I are relative right-end sets; all counts certified against subcat.thinreps brute force.

## l = 2

- im phi certified vs engine: True; sequence [2, 5, 13, 34, 89, 233, 610, 1597, 4181, 10946, 28657, 75025, 196418, 514229]
- im phi minimal recurrence (2, [3, -1]); charpoly `x**2*(x**2 - 3*x + 1)`
- L_I certified vs engine: True; sequence [2, 8, 28, 100, 356, 1268, 4516, 16084, 57284, 204020, 726628, 2587924, 9217028, 32826932]
- L_I minimal recurrence (2, [3, 2]); charpoly `x**17*(x**2 - 3*x - 2)`

## l = 3

- im phi certified vs engine: True; sequence [2, 5, 15, 47, 150, 481, 1545, 4965, 15958, 51293]
- im phi minimal recurrence (4, [4, -2, -2, 1]); charpoly `x**9*(x - 1)*(x**3 - 3*x**2 - x + 1)`
- L_I certified vs engine: True; sequence [2, 8, 56, 304, 1672, 9328, 51824, 287888, 1599776, 8889280]
- L_I minimal recurrence (4, [4, 6, 14, 4]); charpoly `x**329*(x**4 - 4*x**3 - 6*x**2 - 14*x - 4)`

All certifications pass: **True**
