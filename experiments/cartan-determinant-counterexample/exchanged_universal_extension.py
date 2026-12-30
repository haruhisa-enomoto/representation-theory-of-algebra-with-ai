"""Check only the integer Cartan arithmetic from the proved GF(16) incidence table."""
from sympy import Matrix

modules = ["T3", "T4", "E", "F", "Ptheta", "Ptheta_inv", "Pprime", "Pprime_g"]
for index in range(1, 10):
    modules += [f"D{index}", f"H{index}"]
cyclic = set(modules[4:])
swaps = {"E": "F", "F": "E", "Ptheta": "Ptheta_inv", "Ptheta_inv": "Ptheta",
         "Pprime": "Pprime_g", "Pprime_g": "Pprime"}


def dim_p(label):
    return 2 if label.startswith("D") else 3


def coordinate_lines(label):
    if label in ("Ptheta", "Ptheta_inv"):
        return 2
    return int(label in ("Pprime", "Pprime_g"))


def hom(a, b):
    if a in ("T3", "T4"):
        if b in ("T3", "T4"):
            return {"T3": [9, 12], "T4": [9, 13]}[a][int(b == "T4")]
        return 6 if b in ("E", "F") else 1 + dim_p(b)
    if a in ("E", "F"):
        if b in ("T3", "T4"):
            return 13
        if b in ("E", "F"):
            return 10 if a == b else 11
        return 3 * dim_p(b)
    if b in ("T3", "T4"):
        return 4 + coordinate_lines(a)
    if b in ("E", "F"):
        if a in ("Ptheta", "Ptheta_inv"):
            return 5
        if a in ("Pprime", "Pprime_g"):
            hits_quotient = (a == "Pprime") == (b == "E")
            return 4 if hits_quotient else 5
        return 3
    contains = a == b or (a.startswith("H") and b == "D" + a[1:])
    return dim_p(b) + int(contains)


cartan = Matrix([[hom(a, b) for b in modules] for a in modules])
assert all(hom(a, b) == hom(swaps.get(a, a), swaps.get(b, b)) for a in modules for b in modules)
orbits = [[a] if a not in swaps else [a, swaps[a]] for a in modules
          if a not in swaps or modules.index(a) < modules.index(swaps[a])]
pairs = [orbit for orbit in orbits if len(orbit) == 2]
fixed = Matrix([[sum(hom(orbit[0], b) for b in target) for target in orbits] for orbit in orbits])
anti = Matrix([[hom(orbit[0], target[0])-hom(orbit[0], target[1]) for target in pairs]
               for orbit in pairs])
dets = [int(m.det(method="domain-ge")) for m in [cartan, fixed, anti]]
assert dets == [1, -1, -1]
print("Physical, fixed, anti ranks:", cartan.rows, fixed.rows, anti.rows)
print("Physical, fixed, anti determinants:", *dets)
print("Anti matrix:", anti.tolist())
