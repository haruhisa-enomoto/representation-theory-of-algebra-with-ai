# Canonical tops as natural endomorphism modules: four GF(2) tests

Date: 2026-09-12T21:37:22+09:00
Agent: /root
Status: verified-computationally, exactly the four presentations below

All four canonical natural modules have projective dimension at most two
and vanishing positive self-Ext. This is a finite diagnostic for a
possible tilting argument, not a proof of the dimension-two GSC case.

## Manifest and conventions

- Program: `experiments/gorenstein-symmetry-proof/canonical-natural-endomorphism-modules.py`
- Command from repository root: `uv run python experiments/gorenstein-symmetry-proof/canonical-natural-endomorphism-modules.py`
- Local output: `data/gorenstein-symmetry-proof/canonical-natural-endomorphism-modules.json`
- Engine: QPA Rust Python bindings, distribution `qpa-rust` version 0.1.0.
- Python: 3.12.11; field: GF(2).
- Modules in QPA are right modules; paths multiply in traversal order.
- T=DA is the sum of the indecomposable right injectives of the basic A.
  Its projective dimension is checked to be exactly two in every case.
  V=Tr(Omega T)=Ext_right-A^2(T,A) is a left A-module, represented by
  QPA over the opposite algebra. Replacing V by its basic version gives
  a Morita-equivalent E=End_left-A(V)^op.
- QPA endomorphism multiplication is row-matrix composition, opposite
  usual map composition. Its natural right module is therefore the
  required V_E. Generator images from the engine's quiver conversion
  construct this action through `BasedRightAlgebraModule.from_actions`.

## Exact inputs

For the first three cases, arrows are a_i:1->2 (0<=i<m) and
b_j:2->3 (0<=j<=r). The only generating relations are

    a_i b_j = sum_l X_j[i,l] a_l b_0,  1<=j<=r.

The matrices, in their stated order, are:

```text
nilpotent: m=2, r=1; X1 = [[0,0],[1,0]].
small:     m=2, r=2; X1 = [[1,0],[0,0]],
                       X2 = [[0,1],[0,0]].
wild:      m=3, r=2; X1 = [[1,0,0],[0,1,0],[0,0,0]],
                       X2 = [[0,0,1],[0,0,0],[0,1,0]].
```

The fourth case, `gentle`, has arrows x:1->1, a:1->2, b:2->3
and relations x^2=ab=0. The case names are input identifiers, not
assertions about representation type.

## Expected invariants

| Case | dim A | basic V over A^op | dim E | dim rad E | pd V_E | Ext_E^1(V,V), Ext_E^2(V,V) |
|---|---:|---|---:|---:|---:|---|
| nilpotent | 9 | (2,2,2) | 2 | 1 | 0 | (0,0) |
| small | 10 | (14,27,11) | 7 | 4 | 2 | (0,0) |
| wild | 12 | (35,46,19) | 30 | 26 | 2 | (0,0) |
| gentle | 7 | (0,0,1) | 1 | 0 | 0 | (0,0) |

The natural-module syzygy vectors, in the engine's E-vertex order, are

```text
nilpotent: (6) -> (0) -> (0)
small:     (19,23,10) -> (0,15,9) -> (0,0,6)
wild:      (32,47,10,11) -> (10,37,74,10) -> (7,14,28,7)
gentle:    (1) -> (0) -> (0).
```

In the two nonprojective cases the second syzygy is projective and
the first is not. Positive self-Ext above degree two therefore vanish.
For degree d=1,2, put M=Omega^(d-1)V and take its projective cover P.
The program uses the exact dimension formula

    dim Ext^1_E(M,V)
      = dim Hom_E(Omega M,V) - dim Hom_E(P,V) + dim Hom_E(M,V).

The respective three Hom dimensions are `(285,361,76)` and
`(60,345,285)` for `small`, and `(652,672,20)` and `(147,799,652)`
for `wild`. The output preserves these counts and every presentation.
The program asserts dimension preservation in the natural-action
conversion, exact pd(T)=2, projectivity of the second syzygy, and both
self-Ext vanishings. This is one engine computation, not independent
software verification.

The [mathematical note](../../threads/gorenstein-symmetry-proof/notes/2026-09-12-213722-canonical-endomorphism-coresolution-and-tilting-test.md)
proves the required regular-E coresolution and explains the finite scope
and the obstruction to using a global-dimension bound on E.
