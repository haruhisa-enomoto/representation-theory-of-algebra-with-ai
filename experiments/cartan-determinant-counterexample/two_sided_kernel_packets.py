"""Exact kernel and derivative tests for positive elementary padding, over Z[y]."""
from collections import defaultdict
from sympy import Poly, ZZ, symbols

y = symbols("y")
F = Poly(1 - 2*y**2, y, domain=ZZ)
H = Poly(1 + 2*y**2 - 4*y**4, y, domain=ZZ)
ZERO = Poly(0, y, domain=ZZ)
Y = Poly(y, y, domain=ZZ)


def sequence(left):
    """One triple (target, source, multiplicity) adds multiplicity*y*source."""
    packets = []
    u, v = ("v", "u") if left else ("u", "v")
    packets += [("a1", v, 1), ("a1", u, 2)]
    packets += [(f"a{j}", f"a{j-1}", 1) for j in range(2, 6)]
    packets += [(v, u, 2), (u, v, 1)]
    for n, coefficient in enumerate((-1, 1, -1, 2, -2)):
        target = u if coefficient > 0 else v
        packets.append((target, f"a{n+1}", 2*abs(coefficient)))

    def add_y(target, source, coefficient):
        direct = source if coefficient > 0 else source[::-1]
        for t, s in zip(target, direct):
            packets.append((t, s, abs(coefficient)))

    def add_polynomial(target, source, terms):
        for degree, coefficient in terms:
            temporary = [source]
            for i in range(1, degree):
                helper = (f"tmp{i}+", f"tmp{i}-")
                add_y(helper, temporary[-1], 1)
                temporary.append(helper)
            add_y(target, temporary[-1], coefficient)
            for i in range(len(temporary)-1, 0, -1):
                add_y(temporary[i], temporary[i-1], -1)

    old = ("u", "v")
    new = ("A", "B")
    if left:
        # gamma = y+3*y^4; gamma^(-1) = 24*y^2-16*y (mod F).
        add_polynomial(new, old, [(1, 1), (4, 3)])
        add_polynomial(old, new, [(1, 16), (2, -24)])
    else:
        # 2*y^2 equals 1 (mod F).
        add_polynomial(new, old, [(2, 2)])
        add_polynomial(old, new, [(2, -2)])
    return packets


def swap(vertex):
    return {"A": "B", "B": "A"}.get(vertex, vertex)


def balanced_sequences():
    programs = {False: sequence(False), True: sequence(True)}
    arrows = defaultdict(int)
    for left, program in programs.items():
        for i, j, multiplicity in program:
            pair = (j, i) if left else (i, j)
            arrows[pair] += multiplicity
    extra = {False: [], True: []}
    for (i, j), count in list(arrows.items()):
        mate = (swap(i), swap(j))
        missing = count - arrows[mate]
        if missing <= 0:
            continue
        a, b = mate
        left = b not in ("A", "B")
        target, source = (b, a) if left else (a, b)
        assert source in ("A", "B")
        extra[left].append((target, source, missing))
        arrows[mate] += missing
    assert all(count == arrows[swap(i), swap(j)] for (i, j), count in arrows.items())
    return {left: extra[left] + programs[left] for left in programs}


def apply(left):
    vector = defaultdict(lambda: ZERO)
    u, v = ("v", "u") if left else ("u", "v")
    vector[u] = -Y**2
    vector[v] = Y**0
    packets = balanced_sequences()[left]
    for target, source, multiplicity in packets:
        assert target != source and multiplicity > 0
        vector[target] += multiplicity * Y * vector[source]
    for vertex, value in vector.items():
        if vertex not in ("A", "B"):
            assert value.rem(F).is_zero, (vertex, value)
    assert (vector["A"] + vector["B"]).rem(F).is_zero
    assert (vector["A"] - vector["B"]).rem(H).is_zero
    return vector["A"].rem(F), packets


def second_degree_witness():
    programs = balanced_sequences()
    direct = [(j, i, n) for i, j, n in reversed(programs[True])] + programs[False]
    first, second = defaultdict(int), defaultdict(int)
    # Both a1 and A,B are added vertices. The old H_1,H_2 make no
    # contribution between them in degree two, so L*R suffices here.
    for i, j, n in direct:
        second[j] += first[i]*n
        if i == "a1":
            first[j] += n
    return second["A"], second["B"]


if __name__ == "__main__":
    right, right_packets = apply(False)
    left, left_packets = apply(True)
    assert (8*right*left + 1).rem(F).is_zero
    print("Inverse right packets:", len(right_packets), "coordinate A at F:", right.as_expr())
    print("Inverse transpose left packets:", len(left_packets), "coordinate A at F:", left.as_expr())
    print("8 times the product at F:", (8*right*left).rem(F).as_expr())
    second = second_degree_witness()
    assert second == (0, 2)
    print("Degree-two entries a1 to A,B:", second)
