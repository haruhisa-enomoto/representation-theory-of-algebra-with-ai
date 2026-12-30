"""Certify the three faithful-image tests for the five-arrow doubled line."""

import hashlib
import json

import sympy

import certify
import engine
import qpa_bridge


def hub_model(m, n):
    # Vertex order is y, x, z. Each of the three tests has zero mixed parameter.
    a, b, c, d, ell = range(5)
    u, v = (b, a), (c, d)
    arrows = [(1, 0), (0, 1), (0, 2), (2, 0), (2, 1)]
    zero = [(d, b), (a,) + u * m, (d,) + v * n, (ell, a)]
    if m == 2:
        zero.append((a,) + u + v)
    relations = [[(1, path)] for path in zero]
    relations.append([(1, (c, ell)), (-1, u * m + (b,))])
    algebra, info = qpa_bridge.build(arrows, relations)
    assert info["dim"] == 6 * m + 8 * n + 6
    return algebra


def main():
    certify.setup_loopless_arithmetic()
    pencils = []
    for m, n, weight in [(2, 1, (-2, 0, 3)), (1, 2, (-1, -1, 2))]:
        proof = certify.certify(hub_model(m, n), weight, 732)
        assert proof["ok"] and proof["method"] == "pencil"
        pencils.append((m, n, weight, proof))

    algebra = hub_model(1, 1)
    fan = engine.close_fan(algebra, max_ch=100, K=10, norm_cap=24)
    assert fan["closed"] and fan["chambers"] == 38
    rays = sorted(fan["rays"])
    cones = sorted(tuple(sorted(rays.index(g) for g in cone)) for cone in fan["chamber_list"])
    certify.check_cover(rays, cones)
    pairs = certify.pairs_for(cones)
    minors = [
        certify.integral_minors(algebra, rays[i], rays[j], 20261127184700 + index, allow_extension=True)
        for index, (i, j) in enumerate(pairs)
    ]
    maximum = 0
    for cone in cones:
        dual = sympy.Matrix([rays[i] for i in cone]).inv()
        maximum = max(maximum, *(sum(abs(int(x)) for x in column) for column in (dual.col(i) for i in range(3))))
    assert (len(rays), len(pairs), maximum) == (21, 135, 7)
    record = {"rays": rays, "cones": cones, "minors": minors}
    digest = hashlib.sha256(json.dumps(record, separators=(",", ":")).encode()).hexdigest()
    assert digest == "9b3999f36f74f35e0183dbe95563cbd3255d3f2a36742ecc8183e8a0c8235f69"
    print(json.dumps({"pencils": pencils, "finite_fan": record, "max_c_vector_length": maximum},
                     separators=(",", ":")))


if __name__ == "__main__":
    main()
