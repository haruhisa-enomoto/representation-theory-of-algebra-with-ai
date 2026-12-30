Date: 2026-07-11 19:01 JST
Agent: codex
Type: proof

# The separated-socle Dynkin theorem over arbitrary fields

## Outcome

Let `A` be a basic finite-dimensional algebra over an arbitrary field `k`,
put `J=rad A` and `S=A/J`, and define the radical two-sided socle

```text
Omega={a in J : Ja=aJ=0}.
```

Form the separated hereditary algebra

```text
H_soc(A) = [ S  Omega ].                                (0.1)
           [ 0    S   ]
```

The main theorem is

```text
A representation-finite  =>  H_soc(A) representation-finite.  (0.2)
```

The proof is constructive.  Every mixed indecomposable

```text
Z=(V,W,phi),       phi:V tensor_S Omega ->> W
```

over `H_soc(A)` gives an indecomposable quotient

```text
Q_Z=P(V)/ker(phi)                                      (0.3)
```

of the projective cover `P(V)` over `A`.  The assignment is injective on
isomorphism classes.  Its load-bearing endomorphism calculation is

```text
Stab_End(P(V))(ker phi) / rad End(P(V))
     isomorphic to End_H(Z).                           (0.4)
```

The radical in (0.4) annihilates `P(V)Omega`, so locality passes first to the
stabilizer and then to `End_A(Q_Z)`.  Thus an infinite family over the
separated species would give an infinite family over `A`.

Since (0.1) is hereditary, (0.2) says that its full separated valued socle
graph is a disjoint union of valued Dynkin diagrams.  This has several sharp
consequences.

1. Write

   ```text
   D_i=e_iAe_i/e_iJe_i,
   Omega_ij=e_i Omega e_j.
   ```

   Every nonzero `Omega_ij` is a **simple** `D_i`--`D_j` bimodule, and

   ```text
   dim_(D_i) Omega_ij * dim (Omega_ij)_(D_j) <= 3.     (0.5)
   ```

   Hence the only rank-two finite possibilities are the valued
   `A2`, `B2/C2`, and `G2` edges.  There is no exception at valuation
   product at least four.
2. In fact

   ```text
   Omega = soc_(A^e)(J).                               (0.6)
   ```

   It is a multiplicity-free semisimple `A`-bimodule, with at most one
   minimal two-sided ideal for each ordered pair `(i,j)`.  Two isomorphic
   copies are impossible, and so are two nonisomorphic simple ideals with the
   same support.
3. If `A` is connected and nonsemisimple, the wider annihilator used in the
   ideal-minimal campaign satisfies

   ```text
   Sigma(A)={a in A:Ja=aJ=0}=Omega.                    (0.7)
   ```

   Thus its entire two-sided socle, not merely its bimodule socle, has the
   Dynkin property.  This removes the possible inseparable/noncentral
   bimodule-thickness loophole.
4. Over a split field every nonzero edge has valuation `(1,1)`.  Consequently
   the separated socle graph is simply-laced Dynkin and

   ```text
   dim_k e_i Sigma(A)e_j <= 1.
   ```

   This recovers both the infinite-field projective-line proof and the
   finite-field companion-graph correction, while adding the global Dynkin
   compatibility between different corners.

For the OP campaign, a dimension-minimal counterexample over an arbitrary
field therefore has a Dynkin forest of valued minimal-ideal bridges.  The
faithful hit criterion and Boolean inclusion-exclusion remain exact, with a
bridge now a `D_i`--`D_j`-balanced top-to-socle map rather than a scalar map.
This is a strict strengthening of the ideal-minimal cage, not a proof of OP:
the all-bridges-hit faithful cell remains the uncancelled term.

## 1. The radical two-sided socle and its separated species

Let `e_1,...,e_n` be primitive idempotents and put

```text
D_i=e_iSe_i=e_iAe_i/e_iJe_i.
```

Because `A` is basic, `S=product_i D_i`.  The space `Omega` is a two-sided
ideal and the actions of `A` on it factor through `S` on both sides.  Hence

```text
Omega=direct-sum_(i,j) Omega_ij
```

as an `S`--`S` bimodule.  No separability of the division algebras or their
centers is assumed.  In particular, `S tensor_k S^op` need not be
semisimple; at this point an `Omega_ij` need not be assumed semisimple as a
bimodule.

The triangular algebra `H=H_soc(A)` in (0.1) is hereditary.  Indeed, both
diagonal algebras are semisimple artin algebras, and `Omega` is projective on
each side because every module over a division ring is free.  Equivalently,
its valued quiver has two copies

```text
i^+   and   i^-
```

of every vertex and arrows only from plus vertices to minus vertices.  The
edge `i^+--j^-` has valuation, up to the conventional order,

```text
(ell_ij,r_ij)
 =(dim_(D_i) Omega_ij, dim (Omega_ij)_(D_j)).          (1.1)
```

There are no oriented paths of length two.

## 2. The projective-kernel transfer

We prove a statement which applies to any finite `S`--`S` subbimodule
`U subset Omega`.  Put

```text
H(U)=[ S U ].                                          (2.1)
     [ 0 S ]
```

A right `H(U)`-module is a triple

```text
Z=(V,W,phi),       phi:V tensor_S U -> W,              (2.2)
```

where `V,W` are finite right `S`-modules.  If `Z` is indecomposable and not a
pure vertex simple, then `phi` is epic.  To see this, split the semisimple
module

```text
W=im(phi) direct-sum C.
```

Then (2.2) splits as

```text
(V,im(phi),phi) direct-sum (0,C,0).
```

Thus a mixed indecomposable has `C=0`.

Fix such a mixed indecomposable and let `P=P(V)` be the projective cover over
`A` whose top is the inflated semisimple module `V`.  Multiplication gives a
natural isomorphism

```text
(P/PJ) tensor_S U  ->  PU,
(p+PJ) tensor u    |-> p u.                            (2.3)
```

It is enough to check (2.3) on one summand `e_iA`, where it is the evident
identification `D_i tensor_(D_i) e_iU=e_iU`; the relation `JU=0` makes it
well-defined.  Choose the identification `P/PJ=V` and use (2.3) to regard

```text
L=ker(phi)
```

as a subspace of `PU`.  Since the right action on `PU` factors through `S`,
the right `S`-submodule `L` is an `A`-submodule.  Moreover

```text
L subset PU subset PJ,                                 (2.4)
```

because `U subset J`.  Therefore

```text
Q_Z=P/L                                                 (2.5)
```

has projective cover `P -> Q_Z` and the same top `V`.

### Proposition 2.1 (locality transfer)

If `Z` is indecomposable, then `Q_Z` is indecomposable.

### Proof

Put

```text
R=End_A(P),       N=rad R,
R_L={g in R:g(L) subset L}.                            (2.6)
```

Reduction on the top gives

```text
R/N isomorphic to End_S(V).                            (2.7)
```

Every element of `N` has image in `PJ`.  Hence, for `p in P` and `u in U`,

```text
g(pu)=g(p)u=0                  (g in N),               (2.8)
```

because `JU=0`.  Thus `N` annihilates `PU`, lies in `R_L`, and is a
nilpotent ideal of `R_L`.

Under (2.3), the residue `G in End_S(V)` acts on `PU` as `G tensor 1_U`.
Every residue endomorphism lifts to `R`, and two lifts have the same action on
`PU` by (2.8).  Consequently

```text
R_L/N
 isomorphic to {G in End_S(V):(G tensor 1)L subset L}. (2.9)
```

Because `phi` is epic, a `G` in the stabilizer induces a unique endomorphism
of `W=(V tensor_S U)/L`, and this is exactly the second component of an
endomorphism of the triple `Z`.  Conversely every endomorphism of `Z`
preserves the kernel.  Hence (2.9) is precisely

```text
R_L/N isomorphic to End_(H(U))(Z).                     (2.10)
```

The right side is local by indecomposability and Fitting's lemma.  A ring
with a nilpotent ideal and local quotient is local, so `R_L` is local.

Finally, every endomorphism of `Q_Z` lifts through its projective cover to an
endomorphism of `P`, and the lift preserves `L`.  This gives a surjection

```text
R_L -> End_A(Q_Z).                                     (2.11)
```

A unital quotient of a local ring is local.  Thus `End_A(Q_Z)` is local and
`Q_Z` is indecomposable.  QED.

### Proposition 2.2 (isomorphisms are reflected)

For mixed indecomposables `Z,Z'`,

```text
Q_Z isomorphic to Q_Z'  =>  Z isomorphic to Z'.        (2.12)
```

### Proof

An isomorphism of the quotients identifies their tops, so their projective
covers are isomorphic.  After making that identification, lift the quotient
isomorphism to `g:P->P`.  Its top map is invertible, hence `g` is an
automorphism.  If `L,L'` are the two kernels and `pi,pi'` the projective-cover
maps, then

```text
pi' g = h pi
```

implies `g(L)=L'`.  By (2.8), the restriction of `g` to `PU` is its residue
`G tensor 1_U`.  Thus `G` carries `L` to `L'` and induces an isomorphism of
the quotient `S`-modules in (2.2).  The resulting pair is an isomorphism
`Z->Z'`.  QED.

Propositions 2.1--2.2 give a field-uniform injection

```text
{mixed indecomposables of H(U)} -> ind A.              (2.13)
```

It is important that `P` may be an arbitrary direct sum of indecomposable
projectives.  This construction is not the one-copy quotient argument that
fails over finite fields.

## 3. The separated-socle Dynkin theorem

### Theorem 3.1

If `A` is representation-finite, then `H_soc(A)` is
representation-finite.

### Proof

The only indecomposable `H_soc(A)`-modules which are not mixed are the
finitely many pure vertex simples.  Every other indecomposable has epic
structure map by Section 2.  If `H_soc(A)` were representation-infinite,
there would therefore be infinitely many pairwise nonisomorphic mixed
indecomposables.  The injection (2.13), with `U=Omega`, would give infinitely
many pairwise nonisomorphic indecomposable `A`-modules, contradicting the
hypothesis.  QED.

The hereditary-artin finite-type theorem now applies over the original
field, without scalar extension: a representation-finite hereditary artin
algebra has valued Dynkin graph.  An exact local source is
Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*,
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
the hereditary finite-type/Dynkin implication around lines 14242--14655 and
the symmetrized Tits-form characterization around lines 14754--14940.  Hence:

### Corollary 3.2 (global Dynkin cage)

The separated valued graph on the vertices `i^+,j^-` with edge bimodules
`Omega_ij` is a Dynkin forest.

There is also a direct infinite-family reading of the edge obstruction.  For
one nonzero bimodule `U=e_iUe_j`, let the two edge valuations be `a,b`, in
either order, and put `c=ab`.  The rank-two Cartan determinant is `4-c`.
When `c>=4`, alternating species reflections give preprojective
indecomposables whose positive-root coordinates are generated by the Coxeter
matrix

```text
T=[ c-1  -a ].                                         (3.1)
  [  b    -1 ]
```

Starting from `(1,0)`, the first coordinates satisfy

```text
x_0=1,       x_1=c-1,
x_(m+2)=(c-2)x_(m+1)-x_m.                              (3.2)
```

For `c=4`, these are `x_m=2m+1`; for `c>4` they grow strictly.  The second
coordinates are positive from the first reflection onward.  These are an
explicit infinite sequence of mixed indecomposables of the rank-two species,
and (0.3) transfers them to an infinite sequence over `A`.  This is the
division-ring analogue of the finite-field companion-graph family.

## 4. Simplicity and the exact valued exceptions

Fix `(i,j)` with `Omega_ij != 0` and put

```text
ell=dim_(D_i) Omega_ij,
r  =dim (Omega_ij)_(D_j).                              (4.1)
```

The full subgraph on `i^+,j^-` is a rank-two subgraph of the Dynkin forest,
so

```text
ell*r in {1,2,3}.                                     (4.2)
```

In particular `ell=1` or `r=1`.  If, for example, `ell=1`, every nonzero
`D_i`--`D_j` subbimodule is a nonzero left `D_i`-subspace of a
one-dimensional left vector space and is therefore the whole space.  The
same argument applies when `r=1`.  Thus `Omega_ij` is simple as a bimodule.

Distinct nonzero components have distinct left/right idempotent support, so
they are pairwise nonisomorphic as `A`-bimodules.  Every minimal two-sided
ideal `I` contained in `J` satisfies

```text
JI=IJ=0:                                               (4.3)
```

`JI` is an ideal contained in `I`; if it equalled `I`, then `J^mI=I` for
all `m`, contradicting nilpotence.  The right-hand equality is dual.
Therefore every such `I` lies in `Omega`.  Conversely every nonzero
`Omega_ij` is now simple and hence minimal.  This proves

```text
Omega=soc_(A^e)(J)                                    (4.4)
```

and the multiplicity-free assertion.

This also answers the original multiplicity question directly.  If a simple
`D_i`--`D_j` bimodule `L` occurred twice, then

```text
U=L direct-sum L
```

would have both left and right dimensions at least two, so its valuation
product would be at least four.  The rank-two transfer would make `A`
representation-infinite.  The same argument applies to two nonisomorphic
simple summands with the same support.  There is no finite-type exception to
multiplicity at least two.

The threshold is sharp for a **single** simple bridge.  Products `1,2,3`
are exactly the rank-two valued types `A2`, `B2/C2`, and `G2`; their
hereditary species occur in finite type.  Products at least four are affine
or indefinite and yield the transferred infinite family above.  A large
`k`-dimension by itself is harmless: a `(1,1)` division bimodule can be large
over `k`.  The invariant which finite type controls is the product of its
left and right division dimensions.

## 5. Why the full annihilator lies in the radical

Suppose now that `A` is connected and nonsemisimple, and put

```text
Sigma(A)={a in A:Ja=aJ=0}.                             (5.1)
```

We prove `Sigma(A) subset J`, which makes (5.1) equal to `Omega`.

Assume that an element of `Sigma(A)` has nonzero image in the `i`-th
division factor of `S`.  Multiplying it on the left and right by suitable
corner elements, one obtains

```text
t in e_i Sigma(A)e_i,       t=e_i+r,       r in e_iJe_i. (5.2)
```

Since `r in J` and `Jt=0`,

```text
0=rt=r+r^2=r(1+r).                                    (5.3)
```

The element `1+r` is invertible, so `r=0` and `t=e_i`.  Hence

```text
Je_i=e_iJ=0.                                          (5.4)
```

Every off-diagonal corner incident with `e_i` lies in `J` and is killed by
(5.4), so `e_i` is a central idempotent.  Connectedness forces `e_i=1`, and
then (5.4) gives `J=0`, contrary to nonsemisimplicity.  Therefore (5.1) lies
in `J` and

```text
Sigma(A)=Omega=soc_(A^e)(A).                          (5.5)
```

For a general basic algebra, apply (5.5) blockwise.  A semisimple connected
block is one division algebra and contributes its single diagonal simple
bimodule.  Thus the full `A^e`-socle of every basic representation-finite
algebra is multiplicity-free; the nonsemisimple radical part is controlled by
the separated Dynkin forest.

## 6. Arbitrary-field bridge localization for OP

Let `A` now be connected, nonsemisimple, basic and representation-finite.
List the nonzero components of `Sigma(A)` as

```text
I_1,...,I_m.
```

They are precisely the minimal nonzero two-sided ideals, one for each edge of
the separated Dynkin forest.  In particular

```text
m <= 2n-1                                               (6.1)
```

when `n` is the number of simple modules and `m>0`, since the forest has
`2n` vertices.  Every separated vertex has degree at most three, with the
stronger valued restrictions of the Dynkin list.

For `I=I_t=e_iIe_j` and a right module `X`, multiplication induces the
balanced valued bridge

```text
beta_I(X): top_i X tensor_(D_i) I -> soc_j X,
(x+XJ) tensor omega                  |-> x omega,       (6.2)
```

where

```text
top_i X=(X/XJ)e_i,
soc_j X={x in Xe_j:xJ=0}.
```

Its image is `XI`.  Since `I` is a simple bimodule, a class `C` kills `I`
exactly when every bridge (6.2), for `X in C`, is zero.  Every nonzero ideal
of the artinian algebra contains a minimal ideal, so

```text
ann(C)=0
 <=> for every edge ideal I_t, some X in C has beta_(I_t)(X) != 0. (6.3)
```

Thus the faithful condition remains a finite edge-cover condition even when
the bridge has `k`-dimension greater than one.

For `T subset {1,...,m}`, put

```text
I_T=direct-sum_(t in T) I_t.
```

Ordinary Boolean inclusion-exclusion of the events `I_t subset ann(C)` gives
the exact arbitrary-field formulas

```text
F_Q(A;q)=sum_T (-1)^|T| R_Q(A/I_T;q),
F_S(A;q)=sum_T (-1)^|T| R_S(A/I_T;q).                 (6.4)
```

Now choose a dimension-minimal OP counterexample over the fixed field.  It is
connected and nonsemisimple, every nonempty `I_T` is a proper quotient, and
all those quotients satisfy OP.  Hence every nonempty term in the difference
of (6.4) cancels, leaving exactly the original faithful discrepancy in the
empty term.  The separated Dynkin theorem therefore strengthens the cage to

```text
minimal counterexample over arbitrary k
  => valued Dynkin forest of minimal-ideal bridges
  => one A2/B2/G2-valued simple bridge per ordered pair
  => exact finite Boolean faithful localization.      (6.5)
```

This does not close OP.  The missing equality is still the all-edges-hit
faithful cell, and using (6.4) as an induction would be the forbidden
equivalent-strength loop.  The valued simple-injective compensation theorem
shows that an isolated extremal `A2/B2/G2` peel is safe; (6.5) leaves the
genuinely coupled nonhereditary Dynkin bridge forest as the hard locus.

## 7. Adversarial audit

1. **Direct sums.**  The transfer uses the projective cover `P(V)`, which may
   contain arbitrary multiplicities of several indecomposable projectives.
   It therefore includes the finite-field graph/companion phenomenon rather
   than reverting to quotients of one projective.
2. **Division rings and inseparability.**  No scalar extension, Galois orbit,
   perfectness, or split-residue assumption occurs.  All dimensions in
   (0.5) are dimensions over the actual residue division rings.
3. **Bimodule thickness.**  We do not assume that
   `S tensor_k S^op` is semisimple.  Simplicity of each `Omega_ij` is deduced
   from the Dynkin valuation bound, so (0.6) is a conclusion rather than a
   separability assumption.
4. **Locality.**  The nilpotent kernel in (0.4) is the full radical of
   `End_A(P(V))`; it annihilates `P(V)Omega` because its image lies in
   `P(V)J`.  The endomorphism ring of (0.3) is a quotient of the resulting
   local stabilizer.
5. **Isomorphism classes.**  Proposition 2.2 prevents different species
   modules from collapsing to the same `A`-module.  Representation-infinity
   is therefore genuinely transferred, not inferred from an unbounded list
   of presentations.
6. **Equivalent-strength filter.**  The Dynkin cage and bridge
   inclusion-exclusion are proved independently of OP.  Equality of the two
   all-hit fibers is not asserted; it remains the target-strength residue.

## Proposed ledger changes

1. Add the separated-socle transfer theorem (Theorem 3.1) as
   `proved/agent`: `A` representation-finite implies the hereditary species
   `[S Omega;0 S]` is representation-finite, by the projective-kernel transfer
   (2.3)--(2.13).
2. Record the global arbitrary-field consequence: the separated two-sided
   socle valued graph is a Dynkin forest; every nonzero corner is one simple
   bimodule of valuation product at most three, and
   `Omega=soc_(A^e)(J)`.
3. Supersede the split-only multiplicity statement by the arbitrary-field
   theorem.  In the split case it recovers one-dimensional corners over every
   field and strengthens them to a simply-laced Dynkin forest.
4. Strengthen the dimension-minimal counterexample cage by (6.5), retaining
   the explicit warning that Boolean inclusion-exclusion leaves the faithful
   empty term and is not an OP induction proof.

## Independent audit addendum

The coordinator independently audited the three load-bearing steps.

1. In Proposition 2.1, the kernel of top reduction
   `End_A(P)->End_S(P/PJ)` is exactly `rad End_A(P)`.  It annihilates `PU`
   because its image lies in `PJ`; epicness of `phi` then identifies the
   residue stabilizer with the full `End_(H(U))(Z)`, not merely a subalgebra.
2. In Proposition 2.2, if `h:Q_Z->Q_Z'` is an isomorphism and
   `pi'g=hpi`, then

   ```text
   g^(-1)(L')=L
   ```

   directly: `pi'g(p)=0` if and only if `hpi(p)=0`, if and only if
   `pi(p)=0`.  Since the top map of `g` is invertible, `g` is a unit, so
   `g(L)=L'`.  No equal-dimension shortcut is needed.
3. The inseparable bimodule step is valid without semisimplicity of
   `S tensor_k S^op`: the Dynkin bound gives `ell*r<=3`, so one of the two
   division-space dimensions is one; any nonzero subbimodule is already the
   whole space on that side.

For (5.5), every minimal two-sided ideal `I` satisfies `JI=IJ=0` by the
nilpotence argument (4.3), whether or not `I` was initially known to lie in
`J`.  Thus `I subset Sigma(A)`; after `Sigma(A) subset J` is proved, all
minimal ideals lie in `Omega`, while every nonzero `Omega_ij` is minimal.
This explicitly justifies `Sigma(A)=soc_(A^e)(A)` in the connected
nonsemisimple case.  No correction to the theorem is required.
