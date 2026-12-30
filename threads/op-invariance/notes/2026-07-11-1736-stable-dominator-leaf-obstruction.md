Date: 2026-07-11 17:36 JST
Agent: codex
Type: proof

# Stable linear dominators: the exact FL1 leaf problem and the mesh obstruction

## Outcome

This is the FL1 / STABLE-DOMINATOR COUNT route of the approved OP campaign.
It starts from the row and column deletion formulas in
`2026-07-11-1518-faithful-duality-boundary-obstruction.md` and sharpens their
singleton layer.

There is an exact, useful translation.  In the common costable Auslander
boundary algebra

```text
B=Gamma/Gamma i Gamma,
```

put

```text
L_u=p B e_u B       (a coordinate-generated right ideal of pB),
R_u=B e_u B t       (a coordinate-generated left ideal of Bt).
```

A Q outsider `u` linearly dominates `y` precisely when `L_y subset L_u`;
after AR transport, a column outsider `u` dominates `z` precisely when
`R_z subset R_u`.  The faithful relative closures are convex geometries, so
distinct outsiders give distinct ideals.  Therefore

```text
f_Q^1 = number of inclusion-minimal ideals among {L_u},
f_S^1 = number of inclusion-minimal ideals among {R_u}.       (0.1)
```

Thus FL1 is an exact row/column leaf-count theorem for two special coordinate
ideal posets in one algebra.  This is more rigid than the full subspace
hammock description in `2026-07-11-1610-hammock-reliability-obstruction.md`,
but it still does not prove equality.

Three attempted proof shapes were audited.

1. A classical directed-graph dominator tree is impossible: one genuine AR
   mesh gives two incomparable linear dominators of the same object.  The
   bowtie and crossing certificates realize this exact diamond.
2. Objectwise use of Ringel's torsionless duality loses the local dominator
   diagram: in the mesh example every coordinate ideal is projective and is
   zero in `L(B)/P(B)`.  Plain projective duality recovers abstract dual
   modules, but the required images inside `Bt` depend on the embedded map
   diagram.  Keeping that diagram is precisely the extra presentation data
   that Ringel's object bijection does not supply.
3. There is no leaf-count theorem for arbitrary marked finite-type algebras,
   even assuming equal row/column support sizes: a marked hereditary A6 path
   has support sizes `3=3` but leaf counts `1` and `2`.

The exact surviving target is consequently much narrower: prove (0.1) for
the *specific* Ringel-related boundary pair `(p,t)` by a global index which
allows non-tree mesh diamonds.  No such index was obtained here, so FL1
remains open.  The obstruction is not a restatement of FL1: the single mesh
calculation below proves that the standard dominator-tree mechanism cannot
even represent the relevant relation.

## 1. Coordinate ideal posets

Let `B` be a finite dimensional basic algebra with primitive idempotents
`e_x`, and let `p,t` be idempotents.  Put

```text
X_p = {y : p B e_y != 0},
X_t = {z : e_z B t != 0}.                               (1.1)
```

For `u in X_p`, define

```text
L_u=p B e_u B subset pB.                                (1.2)
```

For `u,y in X_p`, say that `u >=_p y` if every morphism from the marked row
`p` to `y` factors, modulo the killed injectives, through `u`:

```text
p B e_y = p B e_u B e_y.                                (1.3)
```

### Proposition 1 (row ideal criterion)

For `u,y in X_p`,

```text
u >=_p y  <=>  L_y subset L_u.                          (1.4)
```

Consequently the Q singleton closure is

```text
cl_p({u})={y : L_y subset L_u}.                         (1.5)
```

### Proof

If (1.3) holds, multiplication on the right gives

```text
L_y=p B e_y B=p B e_u B e_y B subset L_u.
```

Conversely, if `L_y subset L_u`, take the `e_y` component.  Since the
identity `e_y` gives `L_y e_y=pBe_y`,

```text
pBe_y=L_y e_y subset L_u e_y=pBe_uBe_y subset pBe_y,
```

so equality holds.  Equation (1.5) is the singleton case of Q-del.  ∎

The column statement is literally the left-handed analogue.  For `u in X_t`
put

```text
R_u=B e_u B t subset Bt,                                (1.6)
```

and say `u >=_t z` if every map from `z` to the terminal marking `t` factors
through `u`:

```text
e_z B t=e_z B e_u B t.                                  (1.7)
```

Multiplying (1.7) on the left, and conversely taking the `e_z` component,
gives

```text
u >=_t z  <=>  R_z subset R_u,
cl_t({u})={z : R_z subset R_u}.                          (1.8)
```

In an arbitrary marked algebra these relations are preorders.  In the FL1
application they are partial orders.  Indeed `cl_p` and `cl_t` are the
contractions by the closed faithful cores of the quotient-closed and
submodule-closed convex geometries.  Hence they satisfy anti-exchange and
have empty closure of the empty set.  If `L_u=L_y` for distinct `u,y`, then
`y in cl_p({u})` and `u in cl_p({y})`, contradicting anti-exchange at the
empty closed set.  The column argument is identical.

An outsider `u` is singleton-admissible exactly when its singleton is closed.
Equations (1.5) and (1.8) therefore prove (0.1): the admissible coordinates
are exactly the inclusion-minimal coordinate ideals.  Equivalently, they are
the leaves of the linear-domination poset, while killers are its nonleaves.
This includes all direct sums: `pBe_uBe_y` is the full sum of the images of
all compatible factorizations through every copy of `u`.

## 2. Stable Ext form: joint pullback versus joint pushforward

The same criterion has a precise AR-dual form.  Let `P` be an additive
projective generator and `I` an additive injective generator of `mod A`.
Write bars for maps modulo injectives and underlines for maps modulo
projectives.  Every object surviving in `B` is noninjective, so write

```text
u=tau U,       y=tau Y.                                  (2.1)
```

The functorial AR pairing is

```text
D overline_Hom(P,tau Y) = Ext^1(Y,P).                    (2.2)
```

For a stable map `g:U->Y`, naturality says

```text
< (tau g) f, xi >_Y = < f, g^* xi >_U.                  (2.3)
```

Taking the annihilator of the sum of all maps `P->u->y` gives the exact
criterion

```text
u >=_p y
 <=> intersection_(g in underline_Hom(U,Y))
       ker[ Ext^1(Y,P) --g^*--> Ext^1(U,P) ] = 0.        (2.4)
```

Thus a row dominator is a one-object joint-monic family of pullback maps on
the AR defect functor `Ext^1(-,P)`.

For the column marking, write `t=tau I` after omitting the
projective-injective summands, which contribute no Ext.  The pairing

```text
D overline_Hom(z,tau I)=Ext^1(I,z)                       (2.5)
```

is natural in `z`.  Taking annihilators of all compositions `z->u->tau I`
gives

```text
u >=_t z
 <=> intersection_(k in overline_Hom(z,u))
       ker[ Ext^1(I,z) --k_*--> Ext^1(I,u) ] = 0.        (2.6)
```

So the two leaf problems compare distinct joint-injectivity predicates:
pullback on `Ext^1(-,P)` and pushforward on `Ext^1(I,-)`.  Ringel's theorem
matches the numbers of objects on which the two boundary functors are
nonzero.  It does not, by itself, identify the families of kernels in
(2.4)--(2.6).  This is the exact additional datum FL1 needs.

## 3. Mandatory controls

The existing faithful-defect certificates give the following strict Hasse
relations.  The S-side has been transported by `tau` into the common algebra
`B`, so both columns use the notation of (1.2)/(1.6).  An expression
`a>{b,c}>d` means the Hasse arrows `a>b,a>c,b>d,c>d`; unlisted vertices are
isolated.

| case | row ideal poset | transported column ideal poset | minima Q/S |
|---|---|---|---:|
| hereditary A3 fork | discrete on `{1,2,3}` | discrete on `{1,2,3}` | `3/3` |
| hereditary D4 | `1>{9,10,11,12}` | `1>{2,3,4}` | `7/7` |
| lollipop | `1>7` on `{1,2,7}` | `6>5` on `{2,5,6}` | `2/2` |
| crossing | `1>{10,11}>9`, isolates `4,5` | `9>{10,11}>1`, isolates `12,13` | `3/3` |
| bowtie | `3>{10,11}>7` | `7>{10,11}>3` | `1/1` |

These are exact transitive reductions of the stored kill relations, not a
new experiment.  The base certificate is
`data/faithful-coefficient/faithful_defect_hypergraph.json` (case starts:
A3 line 12, D4 line 857, lollipop line 4917, bowtie line 10327); crossing is
in `data/faithful-coefficient/faithful_defect_hypergraph_extended.json`, case
start line 12106.  Conventions and aggregate checks are in the paired
`results/faithful-coefficient/faithful_defect_hypergraph.md` and
`faithful_defect_hypergraph_extended.md`.  All these computations are over
`GF(2)`; no field-independence is inferred from the table.

The table immediately kills a pointwise coordinate theorem.  D4 has the same
root coordinate `1` on both sides but a four-arm row principal ideal and a
three-arm column principal ideal; the displaced coordinate is isolated on
the column side.  Lollipop moves the unique edge to different positions.
Crossing and bowtie instead reverse a whole diamond.  Only the number of
minimal ideals survives all five controls.

## 4. One AR mesh is not a graph dominator tree

Recall the classical flow-graph fact.  Fix a directed graph with start `r`
and call `a` a graph dominator of `y` when every directed path `r->y` passes
through `a`.  The strict dominators of one vertex form a chain.  Indeed, if
`a,b` both dominate `y`, take a simple `r->y` path.  Suppose `a` occurs before
`b`.  If a path from `r` to `b` avoided `a`, appending the suffix from `b` to
`y` of the chosen simple path would give a walk, hence a path, from `r` to
`y` avoiding `a`, a contradiction.  Thus `a` dominates `b`.  This chain
property produces the classical dominator tree and its leaf count.

Now take the four-object mesh category

```text
       a
      / \
     r   y
      \ /
       b
```

with arrows

```text
alpha:r->a,  beta:r->b,  gamma:a->y,  delta:b->y
```

and the mesh relation

```text
gamma alpha + delta beta = 0,                           (4.1)
```

where the two composites are nonzero.  Put `p=e_r`.  Then

```text
pBe_y=k omega,
omega=gamma alpha=-delta beta.                          (4.2)
```

Hence

```text
pBe_y=pBe_aBe_y=pBe_bBe_y.                              (4.3)
```

Both `a` and `b` linearly dominate `y`, although neither dominates the
other.  In ideal form,

```text
L_y proper-subset L_a, L_b proper-subset L_r,
L_a and L_b incomparable.                               (4.4)
```

The linear-dominator poset is a diamond, so it cannot be the dominator poset
of any flow graph.  On the underlying directed graph, in fact, neither `a`
nor `b` dominates `y`, because the other route survives.

The relation is load-bearing.  If (4.1) is removed, the same directed diamond
has two-dimensional `pBe_y`, with the two routes spanning independent lines.
Neither middle vertex then linearly dominates `y`; the row poset is a root
with three incomparable leaves `a,b,y`, rather than the one-leaf diamond
(4.4).  Thus even the number of leaves changes from `3` to `1` while the
directed graph is unchanged.  A graph Laplacian, path dominator tree, or any
unweighted AR adjacency statistic cannot determine FL1's singleton layer.

This is not an artificial category.  In the certified bowtie,

```text
projectives={1,2,3},       injectives={1,2,4},
tau(4)=7,
0 -> 3 -> 10 direct-sum 11 -> 7 -> 0                  (4.5)
```

is the relevant almost-split sequence.  Killing the injectives leaves
`p=e_3`, while `t=e_7`.  The row poset on `{3,10,11,7}` is the diamond
`3>{10,11}>7`; the transported column poset is its reverse
`7>{10,11}>3`.  The crossing certificate contains the same diamond with two
additional isolated coordinates.  Therefore the first non-tree dominator
configuration occurs in the mandatory finite-type controls themselves.

## 5. What Ringel duality sees and forgets on the mesh

The coordinate row ideals `L_u` are right ideals of `B`, hence torsionless
`B`-modules.  It is natural to try Ringel's duality

```text
eta: L(B)/P(B) -> L(B^op)/P(B^op).                      (5.1)
```

The isolated mesh shows the precise limitation of an objectwise use.  In
the category (4.1), multiplication by the unique path from `r` gives

```text
L_r = e_rB,
L_a = alpha B  isomorphic to e_aB,
L_b = beta B   isomorphic to e_bB,
L_y = omega B  isomorphic to e_yB.                      (5.2)
```

Thus every object of the entire row-dominator diamond is projective and is
zero in `L(B)/P(B)`.  The nonprojective part of `eta` sees none of (4.4).

The separate projective duality `Hom_B(-,B)` recovers abstract left
projectives.  To recover the column ideals, however, one must also retain the
embedded maps: for example, dualizing `L_y -> L_a` gives a map

```text
B e_a -> B e_y
```

whose image is the particular column ideal `R_a=B e_a B e_y`.  On the
isolated mesh the whole embedded diagram dualizes to the reverse diamond, so
local compensation works.  But the abstract projective `Be_a` alone does not
remember its image in `Bt`; the image depends on the chosen mesh map and its
relation.  This is exactly why Ringel constructs strongly exact *complexes*
and takes images after `Hom`, rather than obtaining a duality which combines
projective and nonprojective objects functorially.

For FL1 one would have to dualize all overlapping embedded coordinate-ideal
diagrams coherently.  The D4 row/column principal-ideal signatures in the
control table show that no coordinate-preserving anti-equivalence can do so:
the four-arm and three-arm stars are not isomorphic.  Equations (2.4)--(2.6)
state the same obstruction homologically: the needed data are the full
families of joint pullback and joint pushforward kernels, not merely the
objects paired by Ringel's strongly exact duality.  A global signed index on
those diagrams remains possible, but it is additional mathematics; it is not
contained in the object bijection of Ringel's theorem.

## 6. Equal support plus finite type has no general leaf theorem

The special relation between `p` and `t` is indispensable.  Consider the
path algebra `B=kQ` of the Dynkin A6 quiver

```text
0 -> 1 -> 2 <- 3 -> 4 <- 5,                            (6.1)
```

and mark

```text
p=e_0,        t=e_4.                                    (6.2)
```

This is an acyclic representation-finite hereditary algebra.  Its marked
supports have equal size:

```text
X_p={0,1,2},           X_t={3,4,5}.                     (6.3)
```

On the row side the unique paths give a strict chain

```text
L_2 proper-subset L_1 proper-subset L_0,                (6.4)
```

so there is one minimal coordinate ideal.  On the column side,

```text
R_3 proper-subset R_4,
R_5 proper-subset R_4,
R_3 and R_5 incomparable,                               (6.5)
```

so there are two minimal coordinate ideals.  Thus

```text
|X_p|=|X_t|=3,        leaves(L)=1 != 2=leaves(R).       (6.6)
```

This self-contained witness rules out any theorem asserting row/column leaf
equality for an arbitrary finite-type marked algebra from support-size
equality, acyclicity, or unique-path factorization.  It does not refute FL1,
because `(p,t)` in (6.2) is not claimed to be the Ringel-related boundary
pair of an Auslander algebra.  It isolates exactly what a successful theorem
must use beyond the hypotheses already visible in Q-del/S-del.

## 7. Verdict

The stable-dominator formulation is exact and genuinely lower-resolution
than the full faithful polynomial:

```text
FL1 <=> #min{pBe_uB} = #min{Be_uBt}.                    (7.1)
```

But the familiar leaf mechanisms do not prove it.

- Classical dominator trees fail the chain axiom at one AR mesh.
- The directed AR graph does not determine the relation: composition-space
  rank changes the leaf count on the same diamond.
- Objectwise Ringel duality kills the local projective ideal diagram; the
  embedded strongly exact maps needed to recover the column ideals do not
  glue coordinatewise, as D4 certifies.
- Equal marked support sizes in a representation-finite algebra do not force
  equal leaf counts.

A viable continuation would need a non-coordinate index of the full embedded
ideal diagram for the special stable-Auslander pair `(p,t)`, invariant under
strongly exact duality even though individual principal ideals and their
victim sets move.  Constructing that index is the remaining independent
lemma.  Merely asserting (7.1) is FL1 itself, so this route is stopped at the
exact mesh obstruction rather than promoted as a proof.

## Proposed ledger changes

1. Add the `proved/agent` stable linear-dominator lemma: the singleton kill
   relations are reverse inclusions of the coordinate ideals `pBe_uB` and
   `Be_uBt`; anti-exchange makes them posets, and FL1 counts their minimal
   elements.
2. Add the AR-dual joint-monic formulas (2.4)/(2.6): row domination is joint
   injectivity of pullbacks on `Ext^1(-,P)`, while column domination is joint
   injectivity of pushforwards on `Ext^1(I,-)`.
3. Record classical dominator trees as blocked: the bowtie/crossing
   almost-split diamond has two incomparable dominators of one victim, and
   deleting the mesh relation changes the leaf count `1 -> 3` without
   changing the directed graph.
4. Record the marked A6 witness (6.1)--(6.6): equal support size, acyclicity,
   and representation-finiteness do not imply a general row/column leaf
   theorem.  The special Ringel relation between `p` and `t` is load-bearing.
5. Do not claim FL1.  Ringel's object duality does not yet provide the global
   embedded-diagram index required to compare the two minimal-ideal counts.

## Independent audit

The coordinator independently checked the tensor orientation in (2.2)--(2.6):
AR naturality turns factorization `P -> tau U -> tau Y` into the joint pullback
kernels on `Ext^1(-,P)`, and factorization `z -> u -> tau I` into the joint
pushforward kernels on `Ext^1(I,-)`.  The marked A6 ideal inclusions and the
mesh diamond calculation were also rederived directly; no convention change
or correction is required.
