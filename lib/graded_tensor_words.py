"""Finite graded-Hom support arithmetic for tensor-word searches."""


def highest_degrees(profiles, first_degree=-1):
    return [[next((first_degree + d for d in range(len(profile) - 1, -1, -1)
                   if profile[d]), None) for profile in row] for row in profiles]


def tensor_highest_degree(highest, source, target):
    if len(source) != len(target):
        raise ValueError("tensor words must have the same length")
    total = 0
    for i, j in zip(source, target):
        value = highest[i][j]
        if value is None:
            return None
        total += value
    return total


def shifted_words_compatible(highest, source, source_shift, target, target_shift):
    """All positive cross-Hom vanishes in both directions, by graded Künneth."""
    forward = tensor_highest_degree(highest, source, target)
    reverse = tensor_highest_degree(highest, target, source)
    return ((forward is None or forward <= target_shift - source_shift)
            and (reverse is None or reverse <= source_shift - target_shift))
