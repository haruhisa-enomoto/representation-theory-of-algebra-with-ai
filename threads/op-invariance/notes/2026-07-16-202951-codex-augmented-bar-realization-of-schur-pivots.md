Date: 2026-07-16T20:29:51+09:00
Agent: codex
Type: theory
Campaign: representation-directed graded OP
Strand: mesh reciprocity
Related strands: directed mesh surplus, characteristic gate realization, Iyama ladders

# Augmented factorization bars realize every Schur pivot before realizability

## Outcome

The formal principal restrictions in the two-boundary cross-identity have a
canonical categorical realization even when the restricted valid mesh is not
the AR mesh of an algebra.  One must not regard an entry of the inverse
restricted mesh as a Hom dimension.  It is the Euler characteristic of a
finite augmented factorization-bar complex in the original directed module
category.

Adding one selected vertex gives a short exact sequence of these complexes.
The quotient is the shifted tensor product of its left and right residual bar
complexes, so its Euler characteristic is exactly the outer product in the
rank-one Schur downdate.  Repeated pivots are therefore already totalized by
one canonical multfiltered bar complex; different pivot orders are its
different filtrations and the square signs are the usual tensor/Koszul signs.

This corrects the temporal order proposed in
`2026-07-16-201501-codex-double-boundary-schur-pivot-and-pre-ladder-obstruction.md`.
A bare numerical pivot need not first reach a nonnegative Hom window.  The
mesh-relation/Iyama correction is part of the chain-level pivot quotient
itself.  The viable mechanism is

```text
original directed category
 -> augmented factorization-bar filtration
 -> mesh-ladder resolutions of its left/right pivot quotients
 -> aggregate Boolean/Koszul totalization
 -> two endpoint Euler terms.
```

The remaining comparison of the two boundary-filtered totalizations is still
OP-strength.  But global pivot paths, their order independence, and the
categorical meaning of the formal negative entries are no longer missing.

## 1. The augmented factorization-bar complex

Let `C=add(ind A)` for a representation-directed algebra over an
algebraically closed field, and choose a Hom-compatible order on its
indecomposables.  Thus `End_C(x)=k`, and every nonzero radical morphism moves
strictly forward in the order.  Let `H_(a,b)=dim_k C(a,b)`, put `K=H^(-1)`,
fix `E subset ind A`, and write `W=(ind A)-E`.

For `a,b in W`, define the finite homological complex
`B_E(a,b)` by

```text
B_0 = C(a,b),

B_n = direct_sum_(e_1,...,e_n in E)
      C(a,e_1) tensor rad C(e_1,e_2) tensor ...
      tensor rad C(e_(n-1),e_n) tensor C(e_n,b)       (n>=1).
```

The differential is the alternating sum of all adjacent compositions,
including the augmentation

```text
B_1 -> B_0,             f tensor g |-> gf.
```

Directedness makes the complex finite: a nonzero summand with `n>=2` has
`e_1<...<e_n`.  Its degree-zero homology is visibly

```text
H_0 B_E(a,b) = C(a,b)/[E](a,b).                       (1)
```

Let `R_E=H_(E,E)-I`.  Termwise dimensions give

```text
dim B_n = (H_(a,E) R_E^(n-1) H_(E,b))                 (n>=1).
```

Since `R_E` is nilpotent,

```text
chi B_E(a,b)
 = H_(a,b)-H_(a,E)(I-R_E+R_E^2-...)H_(E,b)
 = H_(a,b)-H_(a,E)H_(E,E)^(-1)H_(E,b).               (2)
```

The right side is the `(a,b)` entry of the Schur complement `H/H_(E,E)`.
Block inversion therefore gives the matrix identity

```text
(chi B_E(a,b))_(a,b in W) = (K_(W,W))^(-1).           (3)
```

Thus every inverse principal mesh block has a categorical *Euler*
realization in the original category, regardless of whether the principal
restriction itself is AR-realizable.

There is also a useful exactness control.  If `E` is quotient-closed, the
trace `t_E(b)` belongs to `add E`, `C(E,t_E(b))->C(E,b)` is an isomorphism,
and the left `E`-module in the bar is representable.  Co-Yoneda and the
monomorphism `t_E(b)->b` make `B_E(a,b)` exact above (1).  Dually, if `E` is
submodule-closed, the epic left approximation `a->ell_E(a)` makes the right
`E`-module representable, with the same conclusion.  Hence in either closed
case (2) is the actual factor-Hom dimension, recovering the Schur statement
of claim 92 at chain level.  For a nonclosed state, the higher homology is
precisely the relation surplus which a negative Euler entry can conceal.

For one selected object `E={x}`, there are no internal radical chains, and
(2) specializes to

```text
dim C/[x](a,b)
 = H_(a,b)-H_(a,x)H_(x,b)
   + dim ker(C(a,x) tensor C(x,b) -> C(a,b)).          (4)
```

So a scalar Schur pivot subtracts the full composition tensor, whereas the
actual ideal quotient subtracts only its image.  Formula (4) identifies the
first Iyama correction exactly: it is the composition kernel, not an
unspecified extra wall term.

## 2. The chain-level rank-one pivot

Put `E=E_0 union {x}`.  Chains using only `E_0` form a termwise subcomplex

```text
B_(E_0)(a,b) -> B_E(a,b).                              (5)
```

Every surviving chain in the quotient contains `x` exactly once.  It splits
uniquely at that occurrence into a chain from `a` to `x` through selected
vertices below `x` and a chain from `x` to `b` through selected vertices
above `x`.  Let these two one-sided residual bar complexes be
`L_x^(E_0)(a)` and `R_x^(E_0)(b)`, with degree-zero terms `C(a,x)` and
`C(x,b)` respectively.

The differential which composes across `x` lands in (5), hence is zero in
the quotient.  Every other differential acts on exactly one side of `x`.
Consequently there is a canonical short exact sequence

```text
0 -> B_(E_0)(a,b) -> B_E(a,b)
  -> Tot(L_x^(E_0)(a) tensor R_x^(E_0)(b))[1] -> 0.    (6)
```

Its Euler identity is

```text
chi B_E(a,b)
 = chi B_(E_0)(a,b)
   - chi L_x^(E_0)(a) chi R_x^(E_0)(b).                (7)
```

The two one-sided Euler characteristics are the `(a,x)` and `(x,b)`
entries of the old Schur block.  The diagonal `(x,x)` entry is one.  Hence
(7), simultaneously for all `a,b`, is exactly the full outer-product
downdate

```text
S_E = (S_(E_0))_(W,W)
      -(S_(E_0))_(W,x)(S_(E_0))_(x,W),                (8)
```

where `S_(E_0)=H/H_(E_0,E_0)` and `W=(ind A)-E`.

For the double-boundary ordering `(omega,F,z)`, (3) reads

```text
(chi B_E(a,b))_(a,b in {omega} union F union {z})
 = [1  v  rho]
   [0  G   u  ].                                      (9)
   [0  0   1 ]
```

Therefore `G,u,v,rho` in the two-boundary gate are Euler characteristics of
actual complexes.  Formula (8) gives at once the full identities

```text
G_0=G-pq,       u_0=u-pu_x,
v_0=v-v_xq,     rho_0=rho-v_xu_x,                     (10)
```

with the deleted coordinates omitted.  These are the strengthened identities
verified by `double_boundary_schur_pivot.py`.

## 3. Canonical global totalization

Filter `B_E(a,b)` by the support of its selected internal vertices.  For any
linear extension of the Hom order, the successive quotients are the shifted
left/right tensor products in (6).  For two vertices, the two filtrations of
the common quotient form the usual tensor bicomplex; the interchange sign is
the Koszul sign.  Thus:

1. the scalar edge weight `rho_F-rho_(F-{x})=u_xv_x` is the Euler shadow of
   (6), and hence an exact Boolean-lattice one-cochain;
2. square and cube path independence is realized before taking Euler
   characteristics by one multfiltered complex, rather than by a chosen
   pivot algorithm; and
3. the composition-kernel surplus in (4) and its iterates are exactly the
   directed bar surpluses of claim 90, which standardness and Iyama's finite
   radical ladders resolve.

This supplies the categorical object to which the occurrence-pushout and
characteristic-cycle Koszul constructions of claims 106--108 attach.  It
also avoids treating a non-AR-realizable principal restriction as a module
category: all terms live in the original `C`, while the restricted mesh
appears only as their Euler matrix.

## Status and next gate

Proved here:

1. the augmented factorization-bar Euler formula (2)--(3);
2. exactness above degree zero on either closed shore;
3. the one-object composition-kernel correction (4);
4. the chain-level pivot sequence (6), with outer-product Euler law (8); and
5. canonical order-independent totalization of repeated pivots by the
   support filtration.

The open statement is now narrower.  Equip the aggregate bar complex with
the selected-set grading and the two endpoint gate filtrations.  Resolve its
one-sided factors by the finite Iyama characteristics, attach the Boolean
Koszul complexes of claims 106--108, and construct a filtered comparison
whose two boundary Euler modules are the two sides of claim 110's cross
identity.  The pivot filtration supplies the source and all overlap signs;
it does not by itself identify the Q and S gate subquotients.

## Proposed ledger changes

1. Add a claim after claim 110 for the augmented-bar realization of every
   principal Schur block and the chain-level outer-product pivot sequence.
2. Replace the tentative `pivot -> nonnegative Hom window -> ladder` order by
   the simultaneous bar-pivot/mesh-ladder totalization above.
3. Record that nonrealizability of endpoint principal restrictions is no
   longer a categorical blocker: the original category realizes their
   entries virtually, but the boundary-filtered Q/S comparison remains open.
