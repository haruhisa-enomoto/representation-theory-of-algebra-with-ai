"""Exact rank profiles of Horn models by memoized Boolean conditioning.

This is combinatorics on supplied Horn rules, not an algebra/module engine.
It avoids enumerating all closed sets. Unit propagation, unused variables,
and disconnected clause components preserve the cardinality weights exactly.
"""
from functools import lru_cache
from math import comb


def _multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return tuple(result)


def horn_rank_profile(n: int, rules_by_target) -> list[int]:
    """Count Horn-closed subsets by size; a premise is an integer bitmask."""
    if n < 0 or len(rules_by_target) != n:
        raise ValueError("one rule list is required for each of n variables")
    full = (1 << n) - 1
    clauses = set()
    for target, premises in enumerate(rules_by_target):
        for premise in premises:
            if premise < 0 or premise & ~full:
                raise ValueError("premise outside the variable set")
            if not premise & (1 << target):  # Otherwise the rule is tautological.
                clauses.add((1 << target, premise))

    def restrict(current, bit, value):
        return tuple(sorted(set(
            (positive & ~bit, negative & ~bit)
            for positive, negative in current
            if not ((positive if value else negative) & bit))))

    @lru_cache(None)
    def count(active, current):
        if (0, 0) in current:
            return (0,)
        shift = 0
        while True:
            unit = next(((p, m) for p, m in current
                         if (p | m).bit_count() == 1), None)
            if unit is None:
                break
            positive, negative = unit
            bit = positive | negative
            shift += bool(positive)
            active &= ~bit
            current = restrict(current, bit, bool(positive))
            if (0, 0) in current:
                return (0,)
        if not current:
            size = active.bit_count()
            return (0,) * shift + tuple(comb(size, i) for i in range(size + 1))

        involved = 0
        for positive, negative in current:
            involved |= positive | negative
        free = (active & ~involved).bit_count()
        active = involved
        components, remaining = [], active
        while remaining:
            component = remaining & -remaining
            while True:
                expanded = component
                for positive, negative in current:
                    if (positive | negative) & component:
                        expanded |= positive | negative
                if expanded == component:
                    break
                component = expanded
            components.append(component)
            remaining &= ~component
        if len(components) > 1:
            result = (1,)
            for component in components:
                result = _multiply(result, count(component, tuple(
                    (p, m) for p, m in current if (p | m) & component)))
        else:
            # Integer scores only affect branch order, never the result.
            scores = {}
            for positive, negative in current:
                mask = positive | negative
                weight = 1 << (n - mask.bit_count())
                while mask:
                    bit = mask & -mask
                    mask -= bit
                    scores[bit] = scores.get(bit, 0) + weight
            bit = max(scores, key=lambda b: (scores[b], -b))
            zero = count(active & ~bit, restrict(current, bit, False))
            one = count(active & ~bit, restrict(current, bit, True))
            result = [0] * max(len(zero), len(one) + 1)
            for i, value in enumerate(zero):
                result[i] += value
            for i, value in enumerate(one):
                result[i + 1] += value
            result = tuple(result)
        result = _multiply(result, tuple(comb(free, i) for i in range(free + 1)))
        return (0,) * shift + result

    answer = list(count(full, tuple(sorted(clauses))))
    return answer + [0] * (n + 1 - len(answer))
