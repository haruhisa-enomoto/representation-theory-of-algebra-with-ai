Date: 2026-07-11 21:27 JST
Agent: codex
Type: proof

# At q=1 split Hall multiplicativity kills the joint quotient, and no diagonal regularization repairs it

## Outcome

This note audits three genuinely count-only mechanisms for weak OP.  The first
one has a sharp answer.

Over the complex numbers, equip the vector space on module isomorphism classes
with split direct-sum multiplication and the subobject coproduct weighted by
compactly supported Euler characteristic.  The coproduct is multiplicative:
the usual obstruction from mixed submodules disappears by localization for
the torus which scales one direct summand.  However, that same localization
also destroys the direct-sum quotient information which defines `L_Q`.

For the hereditary fork `1 -> 2 <- 3`, the kernels of epimorphisms

```text
x direct-sum y ->> t
```

with kernel `b` form `G_m`.  Hence their finite-field Hall number is `Q-1`
and their Euler characteristic is zero.  Consequently the set

```text
C={a,c,x,y}
```

is a coordinate right coideal after q=1/Euler specialization even though it
is not quotient-closed: the missing joint quotient is `t`.  Thus the q=1
split Hall bialgebra does not encode the weak-OP state set.

There is no diagonal renormalization escape.  Any rescaling of the module
basis which is multiplicative for direct sums and makes every nonempty exact
sequence coefficient finite and nonzero at `Q=1` gives incompatible
valuation equations in the same fork; they reduce to `1=0`.

Two further count-only routes stop at equally precise interfaces.

1. Finite-field image/coimage duality sends the join semilattice
   `{sum pBe_uB}` anti-isomorphically to a **meet** semilattice of annihilators
   in `D(pB)`.  The native S-side object `{sum Be_uBt}` is another join
   semilattice.  Identifying it with the annihilator family would make the two
   faithful lattices anti-isomorphic, which is impossible in hereditary D4:
   their certified full-flag counts are `4032` and `3360`.
2. Hom-orthogonality does descend through Fac on the left and Sub on the
   right, but its induced closed-state incidence matrix is singular already
   in A2: it has rank five rather than six.

These results block bare Hall augmentation, pure annihilator transpose, and
formal-concept double counting.  They do not prove or refute weak OP.  A Hall
continuation would have to retain vanishing orders at `Q=1` or use a
non-diagonal higher operation; a finite-field transpose continuation would
need an aggregate theorem which is not an annihilator identification.

## 1. Euler-characteristic split Hall bialgebra

Let `A` be a representation-finite complex algebra.  For modules `L,N,M`,
write

```text
Sub_(L,N)(M)={U <= M : U isomorphic to L, M/U isomorphic to N}.
```

On the vector space with basis `[M]`, define

```text
[M] dot [N]=[M direct-sum N],

Delta_chi[M]=sum_(L,N) chi_c(Sub_(L,N)(M)) [L] tensor [N].      (1.1)
```

The sum is finite in representation-finite type.  Flag varieties give
coassociativity.  More importantly, (1.1) is multiplicative for the split
product.

### Proposition 1.1 (q=1 split multiplicativity)

```text
Delta_chi[M direct-sum N]=Delta_chi[M] Delta_chi[N].            (1.2)
```

### Proof

Let `G_m` act on `M direct-sum N` by scaling the first summand and fixing the
second.  It preserves every locally constructible stratum
`Sub_(L,R)(M direct-sum N)`.  A fixed submodule is exactly

```text
U=U_M direct-sum U_N
```

with `U_M<=M` and `U_N<=N`: invariance under all diagonal scalars gives the
two weight-space decomposition.  Its quotient decomposes in the same way.
For a complex variety with an algebraic `G_m` action,

```text
chi_c(X)=chi_c(X^(G_m)).
```

Therefore the coefficient of `[L] tensor [R]` in the left side is the sum,
over all decompositions `L=L_M direct-sum L_N` and
`R=R_M direct-sum R_N`, of the products of the corresponding coefficients
for `M` and `N`.  This is precisely the coefficient in the right side.  QED.

With the zero module as unit and counit and composition length as a connected
grading, this is a commutative connected bialgebra and hence has an antipode.
So q=1 really does repair the support-level failure of split
multiplicativity from the finite-field Hall calculation.  The next section
shows why that repair is unusable for weak OP.

## 2. The mandatory A3 joint quotient has Euler weight zero

Use right modules for `1 -> 2 <- 3` and write

```text
a=S1, b=S2, c=S3,
x=M12, y=M23, t=M123.
```

There are exact sequences

```text
0 -> b -> x -> a -> 0,
0 -> b -> y -> c -> 0,
0 -> x -> t -> c -> 0.                                  (2.1)
```

In `x direct-sum y`, the center space is `k^2`.  A submodule isomorphic to
`b` is a line in that center.  The quotient is `t` exactly when neither
coordinate of the line is zero.  Consequently

```text
Sub_(b,t)(x direct-sum y)
  = P^1 minus {the two coordinate points}
  isomorphic to G_m.                                    (2.2)
```

Thus

```text
#Sub_(b,t)(x direct-sum y)(F_Q)=Q-1,
chi_c(Sub_(b,t)(x direct-sum y))=0.                     (2.3)
```

Now take

```text
C={a,c,x,y}.
```

Every quotient of any single member of `C` has its indecomposable summands
in `C`.  Hence the coordinate split subalgebra `V_C` is a right coideal for
`Delta_chi`: this is checked on the four polynomial generators and then
follows for all direct sums from Proposition 1.1.  But `C` is not
quotient-closed in the OP sense, because (2.2) supplies

```text
x direct-sum y ->> t,        t notin C.                (2.4)
```

This is exactly the ledger's direct-sum trap.  At q=1 it is not repaired; it
is assigned coefficient zero.  More generally, any additive multiplicative
motivic measure with `mu(A^1)=1` has

```text
mu(G_m)=mu(A^1)-mu(point)=0,
```

so the obstruction applies to every ordinary `L -> 1` motivic
specialization, not only topological Euler characteristic.

## 3. No multiplicative diagonal regularization

One might divide coefficients by powers of `Q-1` before specializing.  The
fork itself proves that no diagonal basis rescaling can do this while keeping
the split product and every exact-sequence support.

Let `r_M(Q)` be nonzero rational functions and put

```text
e_M=r_M(Q)[M].
```

Assume the rescaling is compatible with the split product:

```text
r_(M direct-sum N)=r_M r_N.                            (3.1)
```

Let `v_M` be the order of `r_M` at `Q=1`.  In the rescaled coproduct, a Hall
coefficient `g_(L,N)^M(Q)` has order

```text
v_M + ord_(Q=1)(g_(L,N)^M) - v_L - v_N.               (3.2)
```

Demanding a finite nonzero limit makes (3.2) zero for every nonempty exact
sequence stratum.  The first, second, and third sequences in (2.1), whose
Hall coefficients are one, give

```text
v_x=v_b+v_a,
v_y=v_b+v_c,
v_t=v_x+v_c.                                          (3.3)
```

The mixed sequence (2.2), whose coefficient is `Q-1`, gives

```text
v_(x direct-sum y)+1=v_b+v_t.                         (3.4)
```

By (3.1), `v_(x direct-sum y)=v_x+v_y`.  Substitute (3.3) into
(3.4):

```text
v_x+(v_b+v_c)+1=v_b+(v_x+v_c),
```

hence `1=0`, a contradiction.

### Proposition 3.1 (diagonal q=1 no-go)

There is no diagonal rescaling of the Hall basis which

1. is multiplicative for split direct sum, and
2. makes every nonempty exact-sequence coefficient finite and nonzero at
   `Q=1`.

This does not rule out a non-diagonal Rees construction or higher
operations.  It shows that such a construction must retain more than bare
augmentation and cannot be obtained by assigning a compensating scalar to
each module isomorphism class.

## 4. What finite-field image/coimage duality actually proves

Return to the faithful boundary normal form over an arbitrary field.  Put

```text
L_u=pBe_uB <= pB,
K_p={L_U=sum_(u in U)L_u : U subset X_p}.              (4.1)
```

For a finite-dimensional space `M=pB`, annihilator duality gives an
order-reversing bijection

```text
Ann: Sub(M) -> Sub(D_k M),
Ann(sum_(u in U)L_u)=intersection_(u in U) Ann(L_u).   (4.2)
```

It follows unconditionally that `K_p` has the same cardinality as the meet
semilattice generated by the subspaces `Ann(L_u)`.  The native S-side
semilattice, however, is

```text
K_t={R_V=sum_(v in V) Be_vBt : V subset X_t},          (4.3)
```

another **join** semilattice.  Image/coimage duality alone supplies no map
from the intersections in (4.2) to the sums in (4.3).

Indeed, an isomorphism `D_k(pB) -> Bt` carrying the annihilator family in
(4.2) onto `K_t` would anti-isomorph `K_p` and `K_t`.  This is ruled out by
the certified hereditary D4 boundary over `GF(2)`: both semilattices have
`104` elements and the same rank profile, but their full saturated-flag
counts are

```text
4032  versus  3360.                                   (4.4)
```

Their cover profiles also differ, beginning at ambient rank seven.  Exact
source: `data/op-invariance/weakop_faithful_filter_probe.json`, case
`D4_hereditary`; conventions and summary are in
`results/op-invariance/weakop_faithful_filter_probe.md`.

The small controls explain why the false identification is tempting.  In A2
the faithful semilattices are both two-element chains.  In the `x^3`
lollipop the same certificate gives six states and three full flags on each
side, with matching tested incidence profiles.  D4 is the mandatory first
branching obstruction.  This section does not rule out a theorem comparing
only the two cardinalities; it proves that ordinary image/coimage duality,
whose output is the annihilator anti-isomorphism (4.2), is not that theorem.

## 5. Hom-orthogonality formal concepts are singular in A2

There is a canonical compatibility which is worth isolating.  For arbitrary
sets of modules `C,D`,

```text
Hom(Fac(add C),add D)=0
  iff Hom(add C,add D)=0
  iff Hom(add C,Sub(add D))=0.                         (5.1)
```

For the left equivalence, a map from a quotient to `D` injects after
precomposition with the epimorphism; for the right equivalence, a map into a
submodule remains nonzero after composition with its monomorphism.  Hence the
zero-Hom relation factors through `cl_Q` in its first argument and `cl_S` in
its second.  It is the most economical formal-concept kernel available.

It is nevertheless degenerate.  For A2 `1 -> 2`, use the Q-state order

```text
empty, {b}, {a}, {a,b}, {a,x}, {a,b,x}
```

and the S-state order

```text
empty, {b}, {a}, {a,b}, {b,x}, {a,b,x}.
```

The nonidentity nonzero Hom spaces are `b -> x` and `x -> a`.  The matrix
whose `(C,D)` entry is `1[Hom(C,D)=0]` is

```text
[ 1 1 1 1 1 1 ]
[ 1 0 1 0 0 0 ]
[ 1 1 0 0 1 0 ]
[ 1 0 0 0 0 0 ]
[ 1 1 0 0 0 0 ]
[ 1 0 0 0 0 0 ].                                    (5.2)
```

It has rank five over `Q`: the fourth and sixth rows coincide, while the
upper-left `5 x 5` minor has determinant `-1`.  Conceptually,
`{a,b}` and all of `ind A` have the same right Hom-orthogonal, namely zero.
Thus Hom formal concepts already identify distinct quotient-closed states.
This is independent of, and even smaller than, the previously recorded
pretorsion-incidence singularity.

## Route verdict

At q=1 the Hall obstruction does not merely persist: it changes form.  Torus
localization makes split multiplication exact by erasing every moving mixed
stratum, and the first erased stratum is precisely the direct-sum-only
quotient in hereditary A3.  Retaining it requires vanishing-order or stacky
data, but Proposition 3.1 shows that no multiplicative diagonal
regularization suffices.

The faithful semilattice normal form remains the sharp count-only target.
Pure linear annihilator duality lands on the wrong (meet) family, and a
coordinate identification with the native column joins is excluded by D4.
Hom-orthogonality and pretorsion incidence both lose states even earlier.

No weak-OP theorem or counterexample is claimed.

## Proposed ledger changes

1. Record Proposition 1.1 together with the A3 loss-of-support theorem:
   Euler-characteristic q=1 makes the subobject coproduct multiplicative for
   split direct sum, but the mixed joint-quotient stratum is `G_m` and has
   weight zero, so coordinate coideals no longer encode `L_Q`.
2. Record Proposition 3.1 as a sharp Hall-augmentation obstruction: no
   split-multiplicative diagonal basis rescaling gives finite nonzero q=1
   limits for all exact-sequence coefficients.
3. Record the exact scope of image/coimage duality: it anti-isomorphs `K_p`
   with an annihilator meet semilattice, not with native `K_t`; D4 flag counts
   exclude identifying those families.
4. Record the A2 zero-Hom formal-concept matrix (5.2), of exact rank five, as
   the smallest obstruction to an orthogonality-incidence proof of weak OP.
