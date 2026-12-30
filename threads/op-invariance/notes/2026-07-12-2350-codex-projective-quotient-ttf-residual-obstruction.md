Date: 2026-07-12 23:50 JST
Agent: codex
Type: proof

# The projective-quotient tilting equivalence crosses Q/S only through the residual normalization

## Outcome

I attacked OP through the distinguished tilting--cotilting module of an
Auslander algebra, using the projective quotient algebra of
Crawley-Boevey--Sauter.  This is a genuinely stronger package than merely
writing

```text
C in L_Q  <=>  _Gamma(Gamma e_C Gamma) is projective,
C in L_S  <=>  (Gamma e_C Gamma)_Gamma is projective.
```

It puts the two projective-dimension-one classes into the two outer halves of
one strong TTF triple.  The resulting same-algebra picture can be computed
exactly.  Its canonical costable-to-stable crossing is not a new OP map: it
is precisely the already known alternating trace/reject residual operation

```text
partial(D)=add(G/t_D(G)),       nabla(F)=add(r_F(G)).       (0.1)
```

More precisely, a Q-closed coordinate quotient is carried by the special
tilting equivalence to a costable module `M_D`; its canonical bistable
quotient has coordinate support `partial(D)`.  Dually, an S-closed coordinate
quotient is carried to a stable module `N_F`; its canonical bistable
submodule has support `nabla(F)`.  The discarded kernel and cokernel lie in
the common middle category of the TTF triple.

This gives a useful conceptual identification: the residual normalization is
the coordinate shadow of the Morita--Tachikawa/special-tilting recollement.
It also closes the standard use of that recollement as an OP proof.  The
coordinate shadow is already noninjective on hereditary `A2`, has image sizes
only `14/24`, `50/192`, and `9/20` on the hereditary A3 fork, hereditary D4,
and the `x^3` lollipop, and the lollipop refutes even graded pairing of the
fibres over corresponding stable residual cores.  Keeping the middle
kernel/cokernel retains noncoordinate extension data; forgetting it is the
collapsing map (0.1).

No OP or weak-OP theorem is claimed.

## 1. Literature input: one strong TTF triple

The source is W. Crawley-Boevey and J. Sauter, *On quiver Grassmannians and
orbit closures for representation-finite algebras*, Math. Z. 285 (2017),
367--395, arXiv:1509.03460v2.  The local TeX source is

```text
references/items/arxiv/1509.03460v2/source/qgpcrepfinite.tex.
```

The exact inputs are:

- the projective quotient algebra `B` and its recollement with the original
  algebra: lines 401--416 and 467--503;
- the intermediate extension `c`, including full faithfulness and preservation
  of monomorphisms and epimorphisms: lines 617--708;
- stable/costable objects and the canonical maps
  `c(eX) -> X` and `X -> c(eX)`: lines 714--783;
- for `G` an additive generator and `C=c(G)`,
  `Gamma=End_B(C)^op`, while `C` is tilting and cotilting: lines 1632--1660;
- the four Brenner--Butler equivalences: lines 1683--1694;
- the strong TTF identities
  
  ```text
  Gen(C) cap Cogen(C)=Add(C),
  Ker Hom_B(C,-)=Ker Hom_B(-,C)=Ker(e):
  ```
  
  lines 1701--1720;
- `D C` is the distinguished Auslander tilting--cotilting module and
  `B=End_Gamma(D C)`: lines 1724--1746.

The source uses left modules.  Applying it to the opposite of the campaign's
right-module algebra gives exactly the campaign convention
`Gamma=End_A(G)^op`; below I suppress that harmless conversion.

## 2. The two transported coordinate quotients

Write

```text
C = direct-sum_(X in ind A) C_X,       C_X=c(X),
C_D = direct-sum_(X in D) C_X,
I_D = Gamma e_D Gamma.
```

The functor `c` is fully faithful, so `add C` is another realization of
`mod A`.  Let

```text
T_D = Tr_(C_D)(C) = sum image(C_D -> C),
M_D = C/T_D,                                           (2.1)
N_D = intersection kernel(C -> C_D),                   (2.2)
U_D = C/N_D.
```

The sums/intersections in (2.1)--(2.2) may be taken over bases of the finite
Hom spaces.

### Lemma 2.1 (trace/reject objects inside the TTF triple)

For every coordinate subset `D`:

```text
T_D and U_D belong to Add(C),
e T_D = t_D(G),
e M_D = G/t_D(G),
e N_D = r_D(G),
e U_D = G/r_D(G).                                      (2.3)
```

Moreover, `M_D` is costable and `N_D` is stable.

#### Proof

`T_D` is a quotient of a sum of copies of `C_D`, hence is in `Gen(C)`; it is
a submodule of `C`, hence is in `Cogen(C)`.  The strong TTF identity therefore
puts it in `Add(C)`.  Similarly, `U_D` is a quotient of `C` and a submodule of
a sum of copies of `C_D`, so it too lies in the intersection `Add(C)`.

Multiplication by the distinguished idempotent `e` is exact.  Full
faithfulness of `c` identifies all maps `C_X -> C_Y` with the corresponding
maps `X -> Y`.  Applying `e` to the defining image and kernel diagrams thus
gives exactly the ordinary trace and reject in (2.3).  Finally, quotients of
`C` lie in `Gen(C)`, the costable class, while submodules of `C` lie in
`Cogen(C)`, the stable class.  QED.

### Proposition 2.2 (the coordinate quotients under special tilting)

If `D` is quotient-closed, then

```text
Hom_B(C,M_D) isomorphic to _Gamma(Gamma/I_D).           (2.4)
```

If `D` is submodule-closed, then, with the natural opposite-side convention,

```text
Hom_B(N_D,C) isomorphic to (Gamma/I_D)_Gamma.           (2.5)
```

Thus `M_D` and `N_D` are exactly the two Brenner--Butler inverse images of the
left- and right-pd-one coordinate quotients.

#### Proof

Suppose first that `D` is quotient-closed.  The trace criterion gives
`t_D(G) in add D`; by (2.3), `T_D in add C_D`.  Apply `Hom_B(C,-)` to

```text
0 -> T_D -> C -> M_D -> 0.
```

The last obstruction is zero because `T_D in add C` and
`Ext^1_B(C,C)=0`.  The image `Hom_B(C,T_D)` inside `End_B(C)` consists
exactly of maps factoring through `add C_D`, hence is the coordinate ideal
`I_D` after the standard `op` identification.  This proves (2.4).

Dually, if `D` is submodule-closed, then `G/r_D(G)` embeds into a sum of
objects of `D`, hence belongs to `add D`; so `U_D in add C_D`.  Apply
`Hom_B(-,C)` to

```text
0 -> N_D -> C -> U_D -> 0.
```

Again `Ext^1_B(U_D,C)=0`.  An endomorphism of `C` restricts to zero on `N_D`
exactly when it factors through `U_D`, hence through `add C_D`.  Its kernel is
therefore the same coordinate ideal `I_D`, proving (2.5).  QED.

For orientation, (2.1) also has the ring-theoretic form

```text
M_D = C tensor_Gamma (Gamma/I_D)
    = C/(C e_D Gamma).                                 (2.6)
```

Projectivity of the appropriate side of `I_D` is what makes (2.6) an object
of the corresponding Brenner--Butler equivalence, rather than merely an
ordinary tensor quotient.

## 3. The canonical crossing is exactly `partial/nabla`

Since `M_D` is costable, the recollement supplies a natural epimorphism

```text
M_D -> c(e M_D),          kernel in Ker(e).             (3.1)
```

Since `N_F` is stable, it supplies a natural monomorphism

```text
c(e N_F) -> N_F,          cokernel in Ker(e).           (3.2)
```

By (2.3), the primitive `add C` supports of the two bistable terms are

```text
supp_addC c(e M_D) = partial(D)=add(G/t_D(G)),
supp_addC c(e N_F) = nabla(F)=add(r_F(G)).              (3.3)
```

Here the generator formula is exact: trace and reject commute with finite
direct sums, and the usual inverse-image/quotient argument shows the two
supports in (3.3) are respectively submodule-closed and quotient-closed.

Consequently the standard special-tilting/TTF recipe gives the coordinate
maps

```text
L_Q(A) --partial--> L_S(A),
L_S(A) --nabla----> L_Q(A).                            (3.4)
```

This is not merely an analogy with the older residual construction: (3.1)--
(3.3) identify it as the precise bistable truncation of the two transported
coordinate quotients.  The middle objects in `Ker(e)` are exactly the
noncoordinate extension data discarded by (3.4).

The other recollement adjoints `ell(e-)` and `r(e-)` do not repair this.
They stay outside `Add(C)` in general.  If one projects them back to the
coordinate summands through the intermediate extension, one returns to
`c(e-)` and hence to (3.4).  Retaining the full adjoint object retains a
noncoordinate module, not a projective coordinate ideal.

## 4. Mandatory controls

### 4.1 The dual numbers: a passing but rank-reversing control

For `A=k[x]/(x^2)`, write `S` for the simple and `P=A`.  The Q- and S-families
are both

```text
empty, {S}, {S,P}.
```

With `G=S+P`, direct calculation gives

```text
partial(empty)={S,P},
partial({S})={S},
partial({S,P})=empty.                                  (4.1)
```

Thus the TTF shadow happens to be bijective in this smallest Nakayama case,
but it reverses ranks `0 <-> 2`; it is not the requested same-support-size
pairing.

### 4.2 The smallest collapse

For hereditary A2, with `0 -> b -> x -> a -> 0`, the exact calculation
already recorded in
`2026-07-11-2203-transpose-coordinate-shadow-obstruction.md` is

```text
partial({b})=partial({a,b})={a}.                       (4.2)
```

The two inputs have different coordinate weights.  Hence even before a
branching mesh, the canonical coordinate crossing is not injective.

### 4.3 Branching and nonhereditary controls

The existing exact GF(2) residual certificates give:

| case | Q states | distinct `partial` outputs |
|---|---:|---:|
| hereditary A3 fork | 24 | 14 |
| hereditary D4 center-source | 192 | 50 |
| `x^3` lollipop | 20 | 9 |

For A3 and the lollipop these counts are read from the distinct
`partial_T_mask` values in
`data/pretorsion_residual_qpa.json` (all 24 and all 20 Q states occur in the
stored partner rows).  The D4 count is the 50 distinct `partial` fields in
`data/residual_bridge_d4_map.txt`.  These artifacts use the full
arbitrary-direct-sum trace and joint-kernel reject, not single-module closure.

There is a stronger aggregate obstruction.  The lollipop has nine paired
stable residual cores, but five corresponding Q/S fibres have different
rank-excess polynomials; the first mismatch is

```text
Q fibre: 1+z+z^2,
S fibre: 1+2z+2z^2+z^3.                               (4.3)
```

Moreover the full bigrading and every permutation of the remaining three
sizes in the first residual square fail.  The exact certificate is
`data/residual_bridge_fiber_excess_test.txt`, lines 5--7; its construction and
interpretation are recorded in
`archive/2026-07-11-structural-reset/agents/codex/2026-07-10-1200-alternating-rejective-normalization.md`.

Thus an equivalence acting only on the common kernel category while holding
the bistable/outer component fixed cannot prove graded OP fibre by fibre.
The missing compensation must move mass across different TTF cores.

## 5. Route verdict

The projective quotient algebra is useful background and supplies a clean
new bridge:

```text
left/right projective coordinate ideals
    -> costable/stable modules over one B
    -> bistable truncation
    -> partial/nabla coordinate supports.              (5.1)
```

But (5.1) has a forced dichotomy.

1. Pass to the bistable coordinate locus: the result is `partial/nabla`,
   which collapses states and whose stable-core fibres do not have matching
   graded profiles.
2. Retain the kernel/cokernel in `Ker(e)`: the special tilting equivalence is
   faithful, but the output is a marked extension or a noncoordinate module.
   No theorem in the recollement selects a right-projective coordinate ideal
   of the same support size from that data.

Asserting the existence of such a selection without an independent rule is
exactly a same-rank pairing of the two coordinate-projective families, hence
target-strength.  Standard Morita--Tachikawa, Brenner--Butler, intermediate
extension, and strong-TTF operations therefore do not by themselves prove
OP.  A viable continuation would need a genuinely aggregate identity on the
middle `Ker(e)` extensions which is allowed to mix different residual cores;
the lollipop shows that a corewise duality is too fine.

## Proposed ledger changes

- Add as `proved/agent` the projective-quotient/TTF interpretation of the
  residual maps: Q coordinate quotients transport to `M_D=C/Tr_(C_D)C` and
  truncate to coordinate support `partial(D)`; S coordinate quotients
  transport to `N_D=intersection ker(C->C_D)` and truncate to `nabla(D)`.
- Record the standard special-tilting/TTF route as blocked for OP: its
  coordinate truncation is noninjective already in A2 and has images
  `14/24`, `50/192`, `9/20` on the hostile A3/D4/lollipop controls; retaining
  the middle defect leaves the coordinate locus.
- Record the sharper lollipop obstruction to any fibrewise TTF-core proof:
  five of nine paired stable-core fibres have unequal rank-excess profiles,
  beginning with `1+z+z^2` versus `1+2z+2z^2+z^3`.
- Keep OP and weak OP open; do not turn the equivalent demand for a
  cross-core aggregate middle-category identity into a claimed reduction.
