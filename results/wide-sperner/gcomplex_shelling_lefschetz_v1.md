# g-complex shelling/Lefschetz first-contact certificates

Conventions: Delta(A) is the support-tau-tilting g-complex; facets are ordered by a linear extension of tors(A); restriction monomials are indexed by the corresponding wide subcategories and graded by semibrick cardinality. The face ring is reduced by the displayed l.s.o.p.; order-compatible means multiplication has zero coefficient unless W is included in W'.

Exact verdict: the canonical construction is order-raising and strong Lefschetz in hereditary A3 and A4. It fails on the 32-wide out-fork: for the natural g-vector l.s.o.p. every supported class has singular middle Lefschetz map, while for the explicit seed-1 generic l.s.o.p. the forbidden-coefficient system has rank 8 and only the zero class.

Reproduction:

```bash
SHELLING_CASE=all bash tools/uv-run python experiments/wide-sperner/gcomplex_shelling_lefschetz_probe.py
```

### a4_natural

```
counts 10 42 42 42 42
shelling/rank check PASS {0: 1, 1: 10, 2: 20, 3: 10, 4: 1}
restriction q-rays []
g vectors {'1': [1, -1, 0, 0], '2': [0, 1, -1, 0], '3': [0, 0, 1, -1], '4': [0, 0, 0, 1], 'a': [1, 0, -1, 0], 'b': [0, 1, 0, -1], 'c': [0, 0, 1, 0], 'a*b': [1, 0, 0, -1], 'b*c': [0, 1, 0, 0], 'a*b*c': [1, 0, 0, 0]}
g determinant set [1]
quadratic nonfaces 35
degree2 dims 55 20 35 55
M12 shape/rank (20, 10) 10
degree3 dims 220 210 10
M23 shape/rank (10, 20) 10
ell^2 A1->A3 determinant -3072
support system equations/rank/kernel 300 5 5
support kernel basis [[0, 0, 1, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 1, 0, 0, 1, 0], [1, 0, 0, 0, 1, 0, 0, 1, 0, 1]]
support-compatible ell^2 determinant 384*p0**2*p1**2*p3**5*p4**5*(p0**2 - 2*p0*p2 - 2*p1*p2 + p2**2)**3
degree4 dims 715 714 1
M34 Matrix([[0, 0, 0, 0, 1, 0, 1, 0, 1, 1]])
ell^4 top coefficient 24
```

### outfork_natural

```
counts 8 32 32 32 32
shelling/rank check PASS {0: 1, 1: 8, 2: 14, 3: 8, 4: 1}
restriction q-rays []
g vectors {'1': [1, -1, 0, 0], '2': [0, 1, -1, -1], '3': [0, 0, 1, 0], '4': [0, 0, 0, 1], 'a': [1, 0, 0, 0], 'b': [0, 1, 0, -1], 'c': [0, 1, -1, 0], '!b*c': [0, 1, 0, 0]}
g determinant set [1]
quadratic nonfaces 22
degree2 dims 36 14 22 36
M12 shape/rank (14, 8) 8
degree3 dims 120 112 8
M23 shape/rank (8, 14) 8
ell^2 A1->A3 determinant 0
support system equations/rank/kernel 158 4 4
support kernel basis [[0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0], [1, 0, 0, 0, 1, 0, 0, 0], [-1, 1, 0, 0, 0, 1, 1, 1]]
support-compatible ell^2 determinant 0
degree4 dims 330 329 1
M34 Matrix([[0, 1, 0, 0, 0, 1, 1, 1]])
ell^4 top coefficient 24
```

### outfork_generic_seed1

```
counts 8 32 32 32 32
shelling/rank check PASS {0: 1, 1: 8, 2: 14, 3: 8, 4: 1}
restriction q-rays []
g vectors {'1': [1, -1, 0, 0], '2': [0, 1, -1, -1], '3': [0, 0, 1, 0], '4': [0, 0, 0, 1], 'a': [1, 0, 0, 0], 'b': [0, 1, 0, -1], 'c': [0, 1, -1, 0], '!b*c': [0, 1, 0, 0]}
g determinant set [1]
random lsop seed/coeff/dets 1 [[1, 1, 0, 2, -2, -2, 1, -2], [-3, 3, -2, 1, 3, 1, -2, 0], [1, -1, 3, 1, -1, 0, -1, 2], [1, 1, 2, -3, 0, 3, 3, 3]] [-1, -1, -3, 3, 3, 3, -5, 3, -9, 1, -11, -11, -3, 3, -13, 7, -1, -3, -28, -17, -23, -8, -7, -21, 9, 21, 5, 61, -6, -6, -72, 3]
quadratic nonfaces 22
degree2 dims 36 14 22 36
M12 shape/rank (14, 8) 8
degree3 dims 120 112 8
M23 shape/rank (8, 14) 8
ell^2 A1->A3 determinant -205735171128259/16328466
support system equations/rank/kernel 158 8 0
support kernel basis []
support full-rank row certificate indices (23, 46, 51, 54, 60, 67, 90, 91)
support full-rank row certificate labels [('1->2', ('1',), ('3', 'a')), ('1->2', ('2',), ('b', 'c')), ('1->2', ('2',), ('1', 'b')), ('1->2', ('a',), ('1', 'b')), ('1->2', ('a',), ('1', 'c')), ('1->2', ('b',), ('3', 'c')), ('2->3', ('1', '3'), ('3', '4', 'a')), ('2->3', ('1', '4'), ('3', '4', 'a'))]
support full-rank row certificate matrix Matrix([[-8/3, 0, 0, 0, -4/3, 0, 0, 0], [0, -7/33, 0, 0, 0, -1, -9/11, 0], [0, 1/3, 0, 0, 0, -1, 0, 0], [-4/3, 0, 0, 0, -5/3, 1, 0, 0], [-1/3, 0, 0, 0, 1/3, 0, 1, 0], [0, 8/3, 0, 0, 0, -8, 0, 4/3], [48/7, 0, -8/7, 0, 24/7, 0, 0, 0], [24/5, 0, 0, 8/5, 4, 0, 0, 0]])
support full-rank row certificate determinant 1024/385
support-compatible ell^2 determinant 0
```

Full exact stdout and the A3 matrix are in `data/wide-sperner/gcomplex_shelling_lefschetz_v1.json`.
