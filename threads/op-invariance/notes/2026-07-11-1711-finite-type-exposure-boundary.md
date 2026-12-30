Date: 2026-07-11 17:11 JST
Agent: codex
Type: counterexample

# Finite-type exposure boundary: exact D4 obstructions and a bowtie refutation

## Outcome

This is the FINITE-TYPE DEFECT EXPOSURE follow-up in the approved OP
campaign.  It tests the proposed principle

```text
an A3/bowtie closure defect, once exposed rather than sealed,
forces a Kronecker/affine/Tits obstruction and hence infinite type.
```

That principle is false as stated.  The exact AR-mesh calculation in
`2026-07-11-1553-ar-mesh-lattice-interface.md` exposes the A3 defect after
the two legal unary bowtie attachments: its scalar contraction is

```text
-q^4(2q^2+3q+2) != 0.                                (0.1)
```

Nevertheless both bowtie algebras realizing the resulting seven-object
closure component are representation-finite string algebras.  Thus exposure
of the closure tensor is not, by itself, a representation-type criterion.

There is a sharp theorem behind the two marked hereditary D4 failures,
however.  It consists of two independent mechanisms.

1. A source extension by an indecomposable projective is just a leaf
   attachment to the hereditary graph.  It stays finite exactly while the
   enlarged graph is Dynkin; otherwise it has an explicit nonpositive Tits
   vector.
2. For an arbitrary attaching module, multiplicity at least two of one simple
   in its top gives a generalized-Kronecker quotient.  Dually, repeated
   socle multiplicity obstructs the corresponding coextension.

These two theorems explain exactly the observed D4 wall: the exceptional Q
module `P_0` gives affine `tilde D4`, whereas the exceptional S module, the
highest root `H`, has top `S_0^2` and hence a 2-Kronecker quotient.  The right
replacement for the refuted broad principle is therefore a marked-module
criterion (projective graph growth or repeated top/socle), not the mere
nonvanishing of a closure-transfer defect.

Throughout the proofs below, `k` is algebraically closed and the algebras are
basic and split.  The Kronecker quotient argument itself only needs the
corresponding simple quotient to be split.

## 1. Repeated top multiplicity gives a Kronecker quotient

Let `A` be a finite-dimensional basic split algebra, let `M` be a finite
dimensional right `A`-module, and form the source extension

```text
              [ k  M ]
T=A[M] :=     [ 0  A ].                                  (1.1)
```

For a simple `S_i`, put

```text
m_i=[top_A M:S_i].                                       (1.2)
```

### Proposition 1 (top-multiplicity obstruction)

If `m_i>=2` for some `i`, then `T` has the `m_i`-arrow Kronecker algebra as a
quotient.  In particular, `T` is representation-infinite.

### Proof

Let `epsilon_i:A->k` be the algebra character afforded by `S_i`, and put
`K_i=ker epsilon_i`.  Since `A` is basic split,

```text
M/MK_i = (M/M rad A)e_i = k^(m_i).                       (1.3)
```

The subspace

```text
              [ 0  MK_i ]
J_i :=        [ 0   K_i ]                                (1.4)
```

is a two-sided ideal of `T`: this follows directly from `K_i` being a
two-sided ideal and `(MK_i)A subset MK_i`.  Hence

```text
T/J_i  =  [ k  k^(m_i) ]
           [ 0     k    ],                               (1.5)
```

the path algebra of two vertices joined by `m_i` parallel arrows.  For
`m_i>=2` this is representation-infinite.  Inflation along the quotient map
preserves indecomposability and isomorphism classes, so `T` is
representation-infinite.  This proof automatically includes all relations
in a minimal presentation of `M`; after passage to the simple old quotient
they cannot create a relation among the length-one parallel arrows.  ∎

Taking opposites and vector-space duals gives the precise coextension
analogue: if the marked module has multiplicity at least two of a split
simple in its socle, the corresponding one-point coextension has a generalized
Kronecker quotient.

This proposition is stronger and cleaner than detecting parallel arrows from
a chosen bound-quiver presentation: it constructs the quotient directly from
the triangular algebra.

## 2. Projective attachments are exactly Dynkin leaf attachments

Let `Q` be a connected Dynkin quiver, `A=kQ`, and `P_i=e_iA` the
indecomposable right projective at a vertex `i`.  Let `Q_i^+` be obtained by
adjoining one new source and one arrow

```text
* -> i.                                                   (2.1)
```

### Proposition 2 (projective leaf-attachment dichotomy)

There is an isomorphism

```text
A[P_i] = kQ_i^+.                                         (2.2)
```

Consequently `A[P_i]` is representation-finite if and only if the underlying
tree of `Q_i^+` is Dynkin.  If it is not Dynkin, there is a nonzero vector
`d in N^(Q_0 union {*})` such that its hereditary Tits form satisfies

```text
q_(Q_i^+)(d) <= 0.                                       (2.3)
```

The dual coextension statement adds a new sink and has the same underlying
graph criterion.

### Proof

The module `P_i` has projective presentation `0->0->P_i->P_i->0` and simple
top `S_i`.  The standard quiver presentation of the triangular algebra
therefore adds exactly the arrow (2.1) and no relation, proving (2.2).
Equivalently, paths beginning at `*` identify with the basis paths of
`P_i=e_iA`.

Gabriel's theorem now says that the hereditary algebra `kQ_i^+` is
representation-finite exactly when its underlying graph is Dynkin.  In the
present simply-laced convention its Tits form is

```text
q_(Q_i^+)(a,x)
 = a^2 + q_Q(x) - a x_i
 = sum_v d_v^2 - sum_{edges {u,v}} d_u d_v.             (2.4)
```

For completeness, the promised integer witness follows spectrally.  If `C`
is the adjacency matrix of the enlarged connected tree, then

```text
2 q(d)=d^t(2I-C)d.                                       (2.5)
```

A connected non-Dynkin tree has adjacency spectral radius `rho>=2`.  A
positive Perron vector has nonpositive value in (2.5).  If `rho=2`, the
integral matrix `2I-C` has a positive rational nullvector, which can be scaled
to a positive integral one.  If `rho>2`, a sufficiently close positive
rational approximation has negative value and can again be scaled to an
integral vector.  This proves (2.3).  ∎

The finite/infinite boundary is literal.  Attaching at the central vertex of
the hereditary A3 fork produces Dynkin D4 and remains finite.  Attaching at a
leaf of D4 produces Dynkin D5 and remains finite.  Attaching at the center of
D4 produces the affine four-arm star and exits finite type.

The classical inputs are checkable locally in Auslander--Reiten--Smaloe,
*Representation Theory of Artin Algebras*: the hereditary finite-type/Dynkin
equivalence is at
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr.txt`,
lines 14114--14142, and the quadratic-form characterization of Dynkin and
Euclidean graphs is at lines 14413--14464.

## 3. Exact marked D4 corollary

Take the outward hereditary D4 quiver

```text
0 -> 1,   0 -> 2,   0 -> 3.                              (3.1)
```

The previous amplifier note identified the two modules carrying the unequal
singleton closure cones:

```text
Q-exception: P_0,  dim P_0=(1,1,1,1),
S-exception: H,    dim H  =(2,1,1,1).                    (3.2)
```

### Corollary 3 (the D4 defect wall)

Both direct marked source extensions are representation-infinite, for
different structural reasons.

1. `A[P_0]` is the path algebra of affine `tilde D4`.  With coordinates
   ordered as the new leaf, the old center, and the three old leaves,

   ```text
   delta=(1,2,1,1,1),       q(delta)=0.                  (3.3)
   ```

2. The highest-root module has minimal projective presentation

   ```text
   0 -> P_1+P_2+P_3 -> P_0^2 -> H -> 0,                 (3.4)
   ```

   so `top H=S_0^2`.  Proposition 1 gives a quotient of `A[H]` equal to the
   2-arrow Kronecker algebra.  In bound-quiver language this is exactly the
   quotient obtained by killing the three leaves.

Thus the D4 phenomenon is not evidence for a universal “closure exposure
forces infinite type” theorem.  It is the superposition of the projective
leaf-attachment criterion and the repeated-top criterion.  Both dualize to
the marked coextensions.

## 4. Clean refutation: the exposed bowtie remains finite

The preceding positive theorems do not extend from the marked module to an
arbitrary exposed AR-mesh defect.

The exact mesh calculation in
`2026-07-11-1553-ar-mesh-lattice-interface.md`, Section 5, starts with the A3
two-channel defect `B`, applies the legal unary transfer

```text
U=[[1,q],[0,1+q]],                                       (4.1)
```

on both arms, and obtains `U^t B U`.  Contracting against the free terminal
vector gives the nonzero polynomial (0.1).  That note identifies the extended
peak fragment with the seven-object bowtie component.  Independently, the
exact closure analysis in `results/bowtie_structural_analysis.md` identifies
the same component, common to both bowtie algebras, as

```text
u => x => a,       v => y => b,
t => a,            t => b,
{x,y} => t.                                               (4.2)
```

So this is exposure in the strongest available non-vague sense: the sealed
scalar contraction has become nonzero, and every one of the four joint
boundary channels can be distinguished by legal continuations.

Nevertheless the two bowtie algebras are representation-finite.  The durable
certificates

```text
results/counterexamples/bowtie_cycle_rank_fail.md,
results/counterexamples/bowtie_cross_rank_fail.md
```

verify the string-algebra conditions, absence of a band, and exactly eleven
indecomposable strings.  This certificate is combinatorial and hence not a
finite-field accident.  Both have the non-palindromic 126-closed-set profile

```text
[1,3,7,13,18,22,21,18,12,7,3,1].                        (4.3)
```

Even the relation-count quadratic forms do not show a nonpositive positive
vector.  Write `c` for the central vertex and `u,v` for the leaves, with one
arrow in each direction along each arm.  For the same-arm-cycle relations,

```text
q_cycle
 =3c^2+2u^2+2v^2-2c(u+v)
 =c^2+(c-u)^2+(c-v)^2+u^2+v^2,                          (4.4)
```

which is positive definite.  For the cross-path relations,

```text
q_cross
 =3c^2+u^2+v^2-2c(u+v)+2uv
 =(u+v-c)^2+2c^2,                                      (4.5)
```

which is positive on `N^3-{0}`.  Because these Gabriel quivers have oriented
cycles, (4.4)--(4.5) are only the formal bound-quiver relation-count forms;
the acyclic Tits criterion is not applicable.  This caveat strengthens rather
than weakens the conclusion: a closure-transfer defect does not ensure that a
Tits criterion is even available.

There is also a finite source-extension control containing this exposed old
component.  The certified bowtie projective tail in
`results/op-invariance/one_point_extension_amplifier_probe.md` is a
representation-finite string algebra with 20 indecomposables and a
non-palindromic OP-matching profile.  The old bowtie is a convex full
subcategory after deleting the new source.  Thus adding a one-point tail can
coexist with, rather than force growth from, the already exposed defect.

## 5. Verdict for the campaign

“Exposure” and “representation growth” measure different structures.
Nonzero contraction such as (0.1) says that a scalar Q/S replacement has lost
information and a full boundary tensor is required.  Infinite type is instead
controlled here by the geometry of the attaching module: repeated top/socle,
or a projective leaf attachment that crosses the Dynkin spectral threshold.
Monomial relations can cut every band while leaving the four closure channels
fully exposed, exactly as the bowties demonstrate.

Accordingly, the broad route should be stopped in its present form.  A viable
finite-type theorem can use either of the following checkable hypotheses:

1. `M=P_i` over hereditary Dynkin, giving the exact graph/Tits dichotomy of
   Proposition 2;
2. `[top M:S_i]>=2` (dually repeated socle), giving the exact Kronecker
   quotient of Proposition 1.

Neither hypothesis follows from closure-tensor exposure, and the bowtie shows
that no implication in that direction can be asserted without substantial
additional assumptions.

## Proposed ledger changes

1. Record a `proved/agent` one-point-extension obstruction: repeated simple
   multiplicity in `top M` gives a generalized-Kronecker quotient; dually,
   repeated socle multiplicity obstructs the corresponding coextension.
2. Record the hereditary-projective leaf-attachment dichotomy: `kQ[P_i]` is
   the path algebra obtained by adding a leaf and is finite exactly when the
   enlarged graph is Dynkin; otherwise it admits a nonpositive integral Tits
   vector.
3. Refine the D4 amplifier wall: `P_0` is the projective/affine mechanism and
   `H` is the repeated-top/Kronecker mechanism.
4. Record the broad finite-type exposure principle as refuted by the exact
   bowtie component: the contraction defect (0.1) is nonzero while the two
   realizing bowtie algebras are representation-finite.  Do not infer
   representation type from nonvanishing of the AR closure-transfer tensor.
