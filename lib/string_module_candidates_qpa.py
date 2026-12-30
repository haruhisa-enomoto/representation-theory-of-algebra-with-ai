"""String-word candidate generation and standard QPA module input records.

Arrow letters are signed one-based arrow indices. Relations are tuples of
zero-based arrow indices in left-to-right path order. This layer builds
the standard string representation; QPA validates relations and performs
all module operations.
"""


def bounded_string_words(rank, arrows, relations, max_length, *, can_extend=None):
    """Yield strings modulo inversion through the bound, with optional prefix pruning.

    ``can_extend(start, end, word)`` may forbid proper extensions. Callers
    using this option must justify the pruning for their search target.
    """
    if max_length < 0:
        raise ValueError("The word-length bound must be nonnegative")
    outgoing = [[] for _ in range(rank)]
    for i, (source, target) in enumerate(arrows):
        outgoing[source].append((i + 1, target))
        outgoing[target].append((-i - 1, source))
    forbidden = set()
    for relation in relations:
        if len(relation) < 2:
            raise ValueError("Relations must have length at least two")
        word = tuple(i + 1 for i in relation)
        forbidden.add(word)
        forbidden.add(tuple(-i for i in reversed(word)))
    lengths = sorted({len(word) for word in forbidden})

    def extend(start, end, word):
        if len(word) == max_length:
            return
        if can_extend is not None and not can_extend(start, end, word):
            return
        for letter, target in outgoing[end]:
            if word and letter == -word[-1]:
                continue
            candidate = (*word, letter)
            if any(candidate[-size:] in forbidden for size in lengths if size <= len(candidate)):
                continue
            if candidate <= tuple(-i for i in reversed(candidate)):
                yield start, candidate
            yield from extend(start, target, candidate)

    for vertex in range(rank):
        yield vertex, ()
        yield from extend(vertex, vertex, ())


def string_module_record(rank, named_arrows, start, word):
    """Return the standard partial-permutation matrices in QPA row convention."""
    vertices = [start]
    for letter in word:
        source, target, _ = named_arrows[abs(letter) - 1]
        if letter < 0:
            source, target = target, source
        if vertices[-1] != source:
            raise ValueError("The letters do not form a walk from the stated vertex")
        vertices.append(target)
    dims = [0] * rank
    indices = []
    for vertex in vertices:
        indices.append(dims[vertex])
        dims[vertex] += 1
    matrices = [[[0] * dims[target] for _ in range(dims[source])]
                for source, target, _ in named_arrows]
    for position, letter in enumerate(word):
        row, column = (position, position + 1) if letter > 0 else (position + 1, position)
        matrices[abs(letter) - 1][indices[row]][indices[column]] = 1
    return {"dimension_vector": dims,
            "arrow_matrices": [(name, matrix) for (source, target, name), matrix in zip(named_arrows, matrices)
                               if dims[source] and dims[target]]}
