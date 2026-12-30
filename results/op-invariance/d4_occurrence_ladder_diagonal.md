# D4 occurrence-labelled Iyama ladder and wall diagonal

Script: `experiments/op-invariance/d4_occurrence_ladder_diagonal.py`

Command: `uv run python experiments/op-invariance/d4_occurrence_ladder_diagonal.py`

This is one fixed hereditary D4 mechanism control, not an indecomposable-count sweep.

## Complete occurrence ladder

For `X=4=P1`, the exact positive-part recurrence gives:

- `theta_0=4=P1`
- `theta_1=5+6+7`
- `theta_2=2*8`
- `theta_3=9+10+11`
- `theta_4=0 (vertex label 0)`
- `theta_5=zero object`

Before the positive part which creates `theta_2=2*8`, the three copies are labelled by their predecessor arms: `8_5+8_6+8_7`. The removed copy is the diagonal `1 |-> (1,1,1)`. Source deletion distinguishes the hammock arm `5`; subtracting that coordinate gives

```text
q = [-1  1  0]
    [-1  0  1].
```

Its kernel is `[1, 1, 1]`, its maximal minors are `[1, -1, 1]`, and it is equivariant for the swap of the two old arms. Its rows follow the translation chains `6=P0 -> 10 -> 2=I0` and `7=P2 -> 11 -> 3=I2`; the anchor follows `5 -> 9=I1 -> 1`.

Thus the two occurrences of vertex `8` acquire an integral, arm-equivariant end-wall labelling before minimalization. In the standard mesh category, if `p_i` is the path `8 -> i -> 4` and `r_5,r_6,r_7` are the preceding arrows starting at `9,10,11`, then `p_5+p_6+p_7=0` and `p_5r_5=p_6r_6=p_7r_7=0`. Choosing `b_2=[p_6,p_7]`, the ladder differential is

```text
a_2 = [-r_5  r_6   0 ]
      [-r_5   0   r_7],
```

and `b_2 a_2=0` follows directly from those mesh relations. Its occurrence coefficient matrix is `q`.

## Forced diagonal carrier

Retaining the first-wave virtual closure states determines the arm action of the debt. It is trivial in bidegrees `(4,4),(5,4),(4,5)` and the sign action in bidegree `(5,5)`. Therefore the primitive equivariant carrier is degree-dependent:

```text
trivial degree:  1 |-> (1, 1),
sign degree:     1 |-> (1,-1).
```

The top sign is integral: its virtual tail is `T-P=-Sign`, using `0 -> T_diagonal -> P -> Sign -> 0`. Both maps are injective after base change to every field. The target `2N` is an explicit eight-mask Boolean square: choose arm `6=P0` or `7=P2`, omit the opposite arm, and freely toggle `4=P1` and hammock anchor `5`. For the debt series `N=x**4*z**4*(x + 1)*(z + 1)`, the remaining positive complement is `x**3*z**3*(x + 1)*(z + 1)*(x + z + 2)`. After applying the degree-dependent carrier, the cokernel has series `x**3*z**3*(x + 1)*(z + 1)*(x*z + x + z + 2)`, again coefficientwise nonnegative.

## Nonminimal source Koszul resolution

Equivariant cancellation of the three lower tails leaves `Omega-{1,2,3}` at `(4,4)` and two occurrence-labelled copies of `Omega-{2,3}` at the middle bidegrees. Together with the unminimalized top presentation `Omega-{9} -> (Omega-{3})+(Omega-{2})`, these splice to

```text
0 -> T --[1;1]--> T^2
     --[[1,-1],[1,-1]]--> P
     --[1,-1]--> Sign -> 0.
```

This sequence is exact integrally and after base change to every field. The middle map factors through the fixed top state: first take the difference of the two middle occurrences, then apply the diagonal into the top permutation pair. Minimalizing the top pair to `Sign` before assembly would make every equivariant map from a trivial middle lattice vanish.

Every mask in these four signed source tails contains both vertices `4` and `5`. Consequently the source factor `(1+x)(1+z)` is not a literal toggle square: it is created by signed tail (Stokes/Koszul) cancellation. The target wall square, by contrast, literally toggles vertices `4` and `5`. The missing comparison must therefore transport a tail resolution to a selection square, not identify masks term by term.

## Target gate incidence and the nonminimal comparison

Resolving the eight target masks through the wall layer `[9,10,11]` shows that each is Q-admissible but S-inadmissible, while its base after deleting that layer is both Q- and S-admissible. Selecting arm `6` and omitting arm `7` forces the `C1` failure at wall `11`; selecting arm `7` forces the symmetric failure at wall `10`. Omitting anchor `5` adds the common wall-`9` failure, while toggling `4=P1` changes no `C1` gate. The inclusion edges are therefore the ordinary signed Boolean incidence square on toggles `4,5`, tensored with the two arm channels `P`.

Let the target differentials be `[I;I]:P->P^2` and `[I,-I]:P^2->P`. The source-to-target maps are the diagonal `T->P` at the bottom, its block diagonal on the two middle occurrences, and the identity `P->P` on the unminimalized top occurrence pair. Both chain squares commute integrally. More generally an equivariant top lift `[[a,b],[b,a]]` must satisfy `a+b=1`; requiring a primitive sign-quotient map after every base change leaves only the identity and the arm swap. The occurrence labels select the identity.

Thus the effective top `Sign` is transported as the quotient `P/diagonal(T)`, not by first embedding it as the anti-diagonal submodule of `P`. The anti-diagonal factorization kills the mesh diagonal and fails the target chain equation. This is the concrete target-side form of totalization before minimalization.

## Exact boundary of the certificate

This certifies the occurrence-labelled integral carrier, the exact source resolution, the target C1-gate incidence square, and their nonminimal integral chain comparison at closure-state level. It does not yet realize that comparison functorially between the categorical Q/S gate or coordinate-resolution complexes, nor prove its occurrence-local analogue on an arbitrary directed AR ladder.
