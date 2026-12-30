"""Incidence counts and Cartan arithmetic for the localized two-stage construction."""

from itertools import product
import json

from sympy import Matrix, zeros


def profile(merged=False):
    coefficient = zeros(5)

    def add(x, y, multiplicity):
        coefficient[x % 5, y % 5] += multiplicity

    double_run_tops = 8 if merged else 16
    for x in range(5):
        if x != 1:
            add(x - 1, x + 1, double_run_tops)
            add(x - 1, x, 16)
        else:
            add(x + 1, x - 1, double_run_tops)
            add(x, x - 1, 16)
        if x != 0:
            add(x, x + 2, 4)
            add(x, x + 1, 4)
        else:
            add(x + 2, x, 4)
            add(x + 1, x, 4)
        for step in (-1, 1):
            if x != 0 and (x - step) % 5 != 1:
                add(x, x - step, 1)
            else:
                add(x - step, x - 2 * step, 1)

    # At root 0, four pairs of old words share an action image, and four
    # further words each use one new independent image.
    add(0, 0, 4)
    add(1, 1, 8)
    add(1, 0, 8)
    for x in (1, 2, 3, 4):
        anchor = 2 if x == 1 else x
        add(anchor, anchor, 12)
    ordinary = Matrix([[5 if i == j else 2 for j in range(5)] for i in range(5)])
    return coefficient, ordinary - coefficient



def quartic_families():
    colors = list(product(range(2), repeat=2))
    plus = [[(-1, b), (1, a), (1, 1-a), (1, a)] for a, b in colors]
    plus.append([(1, 0), (1, 0), (1, 1), (-1, 0)])
    minus = [[(1, b), (-1, a), (-1, 1-a), (-1, a)] for a, b in colors]
    return {(1, 3): plus, (1, 4): minus[:3], (3, 0): plus[:3], (4, 2): minus[:1]}


def summarize(merged, additions):
    kernel, signed = profile(merged)
    base_determinant = int(signed.det())
    for (source, target), count in additions.items():
        assert source != 0 and target != 1 and (target-source) % 5 in (2, 3)
        signed[source, target] -= count
        kernel[source, target] += count
    assert signed.det() == -1
    cofactors = list(map(int, signed.cofactor_matrix()[4, :]))
    return {
        'old_determinant': base_determinant,
        'kernel': kernel.tolist(),
        'signed_matrix': signed.tolist(),
        'last_row_cofactors': cofactors,
        'leading_minors': [int(signed[:i, :i].det()) for i in range(1, 6)],
    }


def legal(first, second):
    if first[0] == second[0]:
        return first[1] != second[1]
    return first[0] == 1


def main():
    words = quartic_families()
    for (source, target), block in words.items():
        assert len({tuple(w) for w in block}) == len(block)
        for word in block:
            assert (source+sum(s for s, _ in word)) % 5 == target
            bonds = [legal(a, b) for a, b in zip(word, word[1:])]
            assert bonds[1] and (bonds[0] or bonds[2])
            if (source, target) in ((1, 3), (3, 0)):
                signs = tuple(s for s, _ in word)
                assert signs != (1, 1, -1, 1)
                assert signs != (1, 1, 1, -1) or word[0][1] == word[1][1]
    result = {
        'separate_tops': summarize(False, {(4, 2): 3, (1, 3): 77, (1, 4): 165}),
        'separate_tops_small_unit': summarize(False, {(1, 3): 1, (1, 4): 20, (2, 0): 14, (4, 2): 19}),
        'merged_tops': summarize(True, {p: len(block) for p, block in words.items()}),
        'fresh_quartics': [{'source': r, 'target': c, 'words': block}
                           for (r, c), block in words.items()],
    }
    print(json.dumps(result, default=int, indent=2))


if __name__ == '__main__':
    main()
