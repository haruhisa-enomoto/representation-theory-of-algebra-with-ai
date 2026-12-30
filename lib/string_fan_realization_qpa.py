"""Find exact module witnesses for prescribed complete fans of a string algebra.

The caller supplies an admissible string presentation. QPA computes every
module operation. The finite string-length bound comes from the positive
part of a presilting g-vector and the dimensions of the projectives.
"""

from functools import lru_cache
from itertools import combinations

from lib.g_fan_realization_qpa import verify_convex_fan_realization
from lib.string_module_candidates_qpa import bounded_string_words, string_module_record


def find_string_fan_realization(algebra, named_arrows, relations, fans, *, prune_prefixes=True):
    """Return a verified realization, or exhaust all string assignments for the targets.

    Relations use zero-based arrow-index words. Target fans use the actual
    ordered projective coordinates of ``algebra``. All module options for
    each ray are retained; no injectivity theorem for g-vectors is assumed.
    """
    rank = len(algebra.simple_modules())
    if not fans:
        raise ValueError("At least one target fan is required")
    negative = {tuple(-int(i == j) for j in range(rank)): i for i in range(rank)}
    wanted = {v for rays, _ in fans for v in rays if v not in negative}
    if any(not any(x > 0 for x in v) for v in wanted):
        raise ValueError("A module ray needs a positive coordinate")
    pdims = [p.dimension for p in algebra.indecomposable_projectives()]
    bounds = {v: sum(max(x, 0) * d for x, d in zip(v, pdims)) for v in wanted}
    bound = max(bounds.values()) - 1
    tops = {tuple(max(x, 0) for x in v) for v in wanted}
    candidates = {v: [] for v in wanted}
    records, modules, translates = [], [], []
    statistics = {"word_bound": bound, "strings_tested": 0, "prefixes_pruned": 0}

    @lru_cache(maxsize=128)
    def module_data(start, word):
        record = string_module_record(rank, named_arrows, start, word)
        module = algebra.module_from_integer_matrices(record["dimension_vector"], record["arrow_matrices"])
        return record, module, tuple(module.top().dimension_vector)

    def can_extend(start, end, word):
        _, _, top = module_data(start, word)
        # In a standard string representation, a right extension can remove
        # a top basis vector only at the current endpoint. All other old
        # positions persist. QPA computes the top used in this lower bound.
        lower = tuple(max(0, x - int(i == end)) for i, x in enumerate(top))
        allowed = any(all(a <= b for a, b in zip(lower, target)) for target in tops)
        statistics["prefixes_pruned"] += not allowed
        return allowed

    @lru_cache(maxsize=None)
    def compatible(i, j):
        return not modules[i].hom_basis_to(translates[j]) and not modules[j].hom_basis_to(translates[i])

    def assignment(fan):
        rays, cones = fan
        required = [i for i, v in enumerate(rays) if v not in negative]
        if any(not candidates[rays[i]] for i in required):
            return None
        adjacent = {i: set() for i in range(len(rays))}
        for cone in cones:
            for i, j in combinations(cone, 2):
                adjacent[i].add(j)
                adjacent[j].add(i)
        options = {}
        for i in required:
            absent_vertices = [negative[rays[j]] for j in adjacent[i] if rays[j] in negative]
            options[i] = [m for m in candidates[rays[i]]
                          if all(modules[m].dimension_vector[v] == 0 for v in absent_vertices)]
            if not options[i]:
                return None
        order = sorted(required, key=lambda i: (len(options[i]), -len(adjacent[i]), i))
        selected = {}

        def search(depth):
            if depth == len(order):
                return dict(selected)
            i = order[depth]
            for m in options[i]:
                if all(j not in adjacent[i] or compatible(min(m, n), max(m, n))
                       for j, n in selected.items()):
                    selected[i] = m
                    result = search(depth + 1)
                    if result is not None:
                        return result
                    del selected[i]
            return None

        return search(0)

    arrows = [(i, j) for i, j, _ in named_arrows]
    for start, word in bounded_string_words(rank, arrows, relations, bound,
                                            can_extend=can_extend if prune_prefixes else None):
        statistics["strings_tested"] += 1
        record, module, top = module_data(start, word)
        if top not in tops:
            continue
        g = tuple(x - y for x, y in zip(top, module.first_syzygy().top().dimension_vector))
        if g not in candidates or module.dimension > bounds[g]:
            continue
        tau = module.d_tr()
        if module.hom_basis_to(tau):
            continue
        assert module.is_indecomposable is True
        candidates[g].append(len(modules))
        modules.append(module)
        translates.append(tau)
        records.append({**record, "string_start": start, "string_word": word})
        for fan_index, fan in enumerate(fans):
            selected = assignment(fan)
            if selected is None:
                continue
            witnesses = {i: records[m] for i, m in selected.items()}
            verification = verify_convex_fan_realization(algebra, fan, witnesses)
            return {**statistics, "status": "realized", "fan_index": fan_index,
                    "witnesses": witnesses, "verification": verification,
                    "exhausted": False}
    return {**statistics, "status": "no-realization", "exhausted": True,
            "found_ray_vectors": [v for v, options in candidates.items() if options]}
