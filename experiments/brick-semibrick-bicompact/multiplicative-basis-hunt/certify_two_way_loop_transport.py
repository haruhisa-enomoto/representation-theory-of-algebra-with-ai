"""Coordinate quotients for mutually transported loop parameters in arbitrary dimension."""

from itertools import combinations

from certify_intertwined_crossings import difference, equal_actions
from certify_residual_endpoint_tables import emit
from certify_small_leaf_blocks import a, b, c, d, x, z, u, v, zero, build, classify
from certify_pure_crossing_actions import endpoint, words_of


def run():
    row = [difference(a+u,a+v),difference(d+u,d+v)]
    lower = row + [zero(a+u*2),zero(d+u*2)]
    algebra = build(lower)
    assert algebra.total_dim() == 29
    words = words_of(algebra)
    lengths = {}
    for w in words:
        ends = endpoint(w)
        lengths[ends] = max(lengths.get(ends,0),len(w))
    assert max(lengths.values()) == 5
    paths = [a,b,c,d]
    while paths:
        w = paths.pop()
        if len(w) < lengths[endpoint(w)]:
            assert w in words
        if len(w) < 5:
            paths.extend(w+arrow for arrow in (a,b,c,d) if endpoint(w)[1] == endpoint(arrow)[0])
    yield {"label": "last surviving degree by source and target",
           "degrees": [[lengths[i,j] for j in range(3)] for i in range(3)]}
    yield classify("canonical quotient",lower,"missing")
    truncated = row + [zero(x*3),zero(z*3),zero(v*3)]
    assert build(truncated).total_dim() == 35
    for word in (u*2+b,v*2+b):
        record = classify(["coordinate quotient",word],truncated+[zero(word)],"finite")
        assert record["max_brick_length"] <= 12
        if word == v*2+b:
            walls = set()
            for cone in record["cones"]:
                for i, j in combinations(cone, 2):
                    s, t = record["rays"][i], record["rays"][j]
                    normal = (s[1]*t[2]-s[2]*t[1],s[2]*t[0]-s[0]*t[2],s[0]*t[1]-s[1]*t[0])
                    walls.add(tuple(map(abs,normal)))
            assert (5,4,3) in walls
        yield record
    for record in equal_actions():
        if record["label"] == "nonzero ratio in a socle line":
            assert all(sum(map(abs,normal)) <= 12 for normal in record["normals"])
            yield {"label": record["label"],"max_brick_length": max(sum(map(abs,n)) for n in record["normals"])}



if __name__ == "__main__":
    emit("doubled-line-two-way-loop-transport", list(run()))
