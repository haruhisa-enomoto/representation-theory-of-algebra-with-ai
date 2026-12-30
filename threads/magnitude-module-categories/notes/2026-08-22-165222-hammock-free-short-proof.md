# A hammock-free short proof of the magnitude conjecture

Date: 2026-08-22T16:52:22+09:00
Agent: Codex (GPT-5.6)

## Result

Let `Lambda=kQ/I` be a representation-finite bound path algebra of rank `n`
over an algebraically closed field. Then

```text
chi(Lambda-mod) >= n,
```

with equality if and only if `Lambda` is special biserial.

This note repairs and replaces the directed-deletion part of
[`2026-08-22-102028-short-covering-proof.md`](2026-08-22-102028-short-covering-proof.md).
It does not use the Ringel--Vossieck theory of finite hammocks, its length
inequality, or its no-strong-hook theorem. The two replacements are:

1. standard mesh grading plus Iyama's realization by poset subspaces gives
   the grading and the intrinsic Euler inequality;
2. a Schur-complement calculation with a direct crossing cancellation gives
   the exact deletion identity, without the old formula
   `r=x-(p-1)`.

At the boundary, Hoshino's elementary torsion-class argument proves that the
raw rejection adjoint of an ambient sink is already the minimal relative
sink. One `Ext^1` connecting map then injects new meshes into new arrows.

The proof was subjected to a fresh hostile audit after these replacements.
The auditor found no counterexample or remaining fatal gap. The corrections
requested by that audit are written explicitly below: the grading, the
incidence bridge, both crossing orientations, and the relative minimality
argument.

Dependency clarification (2026-08-23): inverse-Hom, mesh-matrix,
radical-layer, strict-factor, and Schur-complement identities below do not use
directedness or standardness.  Local standardness is load-bearing only for the
grading of the actual factor category.  The exact hypothesis map is recorded
in
[`2026-08-23-145148-directedness-standardness-dependency-audit.md`](2026-08-23-145148-directedness-standardness-dependency-audit.md).

## 1. Surplus and the two lemmas

For a representation-finite algebra `A`, let `N_A`, `A_A`, and `E_A` be the
numbers of indecomposables, Auslander--Reiten arrows, and almost-split meshes,
with multiplicity. Since `E_A=N_A-rank(A)`, the inverse-Hom formula in the
source paper gives

```text
S(A):=chi(A-mod)-rank(A)=2E_A-A_A.                       (1)
```

We prove the theorem from the following two lemmas.

### Directed deletion

Let `A` be representation-directed, let `E` be simple with primitive
idempotent `e`, and put `B=A/AeA`. Let

```text
Q=(A-mod)/[B-mod].
```

If `phi` is the mesh matrix of `Q`, and `c` and `r` count the irreducible
arrows and meshes newly created in `B-mod`, then

```text
S(A)-S(B)=epsilon(Q)+c-r,                                (2)
epsilon(Q)=1^T phi 1-1>=0,             c-r>=0.           (3)
```

Moreover, `epsilon(Q)=0` exactly when every indecomposable `A`-module
containing `E` has composition multiplicity one at `E`.

### Finite-local covering average

Let `Abar` be a standard representation-finite algebra and let `e` be
primitive. There are finite representation-directed algebras `D_j`,
primitive idempotents `e_j`, and an integer `m>0` such that

```text
S(Abar)-S(Abar/Abar e Abar)
  =(1/m) sum_j (S(D_j)-S(D_j/D_j e_j D_j)).              (4)
```

The second lemma is the finite-local covering statement proved in
[`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md).
Its proof is recalled in Section 5. Sections 2--4 give the new, hammock-free
proof of directed deletion.

## 2. The intrinsic factor category

Keep the directed-deletion setup. Write

```text
C=ind(B-mod),
H=ind(A-mod) minus C={X | d_X:=[X:E]>0}.
```

The category `B-mod` is both submodule- and quotient-reflective in `A-mod`:
the two adjoints to its inclusion are

```text
L(X)=X/X(AeA),                 R(X)={x in X | x(AeA)=0}. (5)
```

Thus it is two-sided rejective. Iyama's factor and rejective-subcategory
results make `Q` a finite strict tau-category. Its surviving indecomposables
are precisely `H`. If `P=P(E)` and `I=I(E)`, then

```text
F=Q(P,-),                       d_X=dim_k F(X).           (6)
```

The functor `F` is faithful. Indeed, if `F(f)=0` for `f:X->Y`, then `f`
kills the trace of `P` in `X`, hence factors through
`X/X(AeA)`, a `B`-module; so `f=0` in `Q`.

There is a nonzero map from `P` to every surviving object and from every
surviving object to `I`.  The finite category `Q` has nilpotent radical, so
successive factorization through irreducibles turns each such nonzero radical
morphism into a nonzero path in its Auslander--Reiten quiver.  Since `Q`
inherits directedness from `A-mod`, an arrow into `P`, or out of `I`, would
complete an oriented cycle.  Hence `P` and `I` are respectively the unique
source and the unique sink of the Auslander--Reiten quiver of `Q`.  This step
uses directedness but not standardness.

The composition function is additive on meshes. The von Hohne coordinate
estimate for a representation-directed algebra says

```text
[X:E]<=1                         for X projective or injective,
|[X:E]-[tau_A X:E]|<=1           when tau_A X is defined. (7)
```

Consequently `d=1` on every tau-projective and every tau-injective object of
`Q`. Iyama's radical-layer recurrence reconstructs the Hom matrix of `Q` as
`phi^(-1)` and gives

```text
phi^T d=e_P,                     phi d=e_I.              (8)
```

The endomorphism ring of every indecomposable is `k`: a noninvertible
endomorphism would be an oriented cycle, and a finite-dimensional division
algebra over the algebraically closed field is `k`. Thus Iyama's length
functions in this application are ordinary `k`-dimensions.

### The grading without no-strong-hooks

A representation-directed algebra is standard, so `ind(A-mod)` is its mesh
category. Mesh relations are homogeneous of path length two. The resulting
path-length grading is therefore a grading of the whole category.

The ideal `[B-mod]` is homogeneous. To see this, decompose the two factors of
a map through a `B`-object into homogeneous components; each homogeneous
component of their composite still factors through that object. Hence `Q`
inherits the positive path-length grading.

It remains to show that this grading is a grading of the AR quiver, rather
than merely of its Hom spaces. A nonzero homogeneous class of degree at least
two is represented by a linear combination of paths of that length. Terms
whose first intermediate vertex lies in `C` vanish in `Q`; the sum of the
remaining terms factors through a direct sum of objects of `H`. It therefore
lies in `rad_Q^2`. Thus `rad_Q/rad_Q^2` is concentrated in degree one, and
every AR arrow has a homogeneous degree-one representative.

We now show that every indecomposable is concentrated in one degree. The
tau-projectives other than `P` form an incidence category. Indeed, for two
such objects `P_s,P_t`, faithfulness and the unit boundary values give

```text
Q(P_s,P_t) -> Hom_k(F(P_s),F(P_t))=k,
```

so the Hom space has dimension at most one. A composite of nonzero maps is
nonzero because its image under `F` is a composite of nonzero scalars.
Directedness makes the reachability relation antisymmetric. After normalizing
the maps by their action under `F`, composition is literal. We obtain a finite
poset `T`, with

```text
|T|=p-1,                                                (9)
```

where `p` is the number of tau-projectives of `Q`.

Iyama's `mod_sp` realization now identifies `Q` with the category of
`T`-spaces

```text
(V;(V_t)_(t in T)),             V_s subset V_t if s<=t, (10)
```

and identifies `F` with the total-space functor. Concretely, `V_t` is the
image of

```text
Q(P_t,X) -> Q(P,X)                                      (11)
```

under precomposition with the unique nonzero map `P->P_t`.

Write the inherited path grading as

```text
Q(P,X)=direct-sum_j V^(j).
```

The map `P->P_t` is homogeneous because its Hom space is one-dimensional.
Therefore (11) shifts degree by a fixed amount and every `V_t` is a graded
subspace:

```text
V_t=direct-sum_j (V_t intersect V^(j)).                 (12)
```

Equations (10)--(12) split the `T`-space `X` as the direct sum of its degree
pieces. If `X` is indecomposable, exactly one piece is nonzero. Finally,
choose the homogeneous degree-one representative of an AR arrow `X->Y`.
Faithfulness makes its action on `F` nonzero. Hence the unique degrees satisfy

```text
level(Y)=level(X)+1.                                    (13)
```

This proves the required AR grading directly. There is no appeal to a
no-strong-hook theorem.

### The thin-peak Euler inequality

Let the levels be `Q_0,...,Q_L`, with `P` at level zero and `I` at level
`L`. Let `G_j` be the bipartite multigraph of arrows from `Q_j` to
`Q_(j+1)`.

A tau-projective object other than `P` is a leaf on its entering slice:
additivity and its value one say that the sum of the positive values on its
immediate predecessors is one. Dually, a tau-injective object other than `I`
is a leaf on its leaving slice.

The graph `G_0` is a tree: every object of `Q_1` is tau-projective and is
joined once to `P`. If `G_(j-1)` is a tree, remove its tau-injective leaves
in `Q_(j-1)`. Translation identifies the remaining graph with the part of
`G_j` ending at non-tau-projective objects. The other objects of
`Q_(j+1)` are tau-projective leaves, which are then attached. Deleting leaves
from a tree and attaching leaves preserves a tree. Thus every `G_j` is a
tree.

If `v_j=|Q_j|` and `a_j` counts the arrows of `G_j`, then

```text
a_j=v_j+v_(j+1)-1.
```

Writing `N,A_H,p` for the numbers of objects, arrows, and tau-projectives of
`Q`, summation gives

```text
A_H=2N-L-2.                                             (14)
```

There is one mesh for each non-tau-projective object, so

```text
epsilon(Q)=1^T phi 1-1
          =N-A_H+(N-p)-1
          =L-(p-1).                                    (15)
```

Choose a linear extension of `T`. Growing the support of a one-dimensional
`T`-space one element at a time gives `p-1` nonisomorphisms from the empty
space `P` to the full space `I`, with nonzero composite. Hence

```text
L>=|T|=p-1.                                             (16)
```

If `T` has width at most two, it is the union of two chains. Two filtrations
of a finite-dimensional vector space admit a common adapted basis, so every
`T`-space is a direct sum of one-dimensional `T`-spaces. Therefore the
existence of an indecomposable with `d_X>1` forces a three-element
antichain.

Place such an antichain consecutively in a linear extension. On it there is
the chain

```text
(k;0,0,0)
 -> (k;k,0,0)
 -> (k^2;ke_1,ke_2,k(e_1+e_2))
 -> (k;k,k,0)
 -> (k;k,k,k),                                         (17)
```

whose composite is nonzero. For the middle map take `e_1->1` and
`e_2->-1`; in characteristic two the image of `e_1+e_2` is still zero.
Inserting the other elements of `T` gives a nonzero radical composite of
length `|T|+1`, so

```text
d not identically one  implies  L>=p.                  (18)
```

Conversely, when every `d_X=1`, a nonisomorphism between indecomposable
`T`-spaces strictly enlarges its support. A path from empty to full support
therefore has length at most `|T|`; together with (16), this gives
`L=p-1`.

Equations (15)--(18) prove

```text
epsilon(Q)>=0,
epsilon(Q)=0  iff  d_X=1 for every X in H.             (19)
```

## 3. The exact deletion identity without a crossing-hammock count

Let `D_A=(dim Hom_A(X,Y))` and `K=D_A^(-1)`. Order the indecomposables as
`C,H` and write `K` in blocks.  The minimal projective resolutions of the
simple functors identify `K` with the ambient mesh matrix, without a
directedness or standardness hypothesis.  Iyama's strict-factor recurrence
identifies

```text
K_HH=phi.                                               (20)
```

The `CC` block of `D_A` is the Hom matrix of `B-mod`. The block inverse
formula therefore gives its mesh matrix as

```text
K^B=K_CC-K_CH phi^(-1)K_HC.                            (21)
```

We need two elementary counts.

### Crossing entries cancel

Consider an ambient irreducible arrow `M->Y` with `M in C` and `Y in H`.
The module `M` is not injective. Otherwise an irreducible map out of it would
be epic, and its quotient `Y` could not acquire the composition factor `E`.
Put `p=tau_A^-(M)`. Additivity on the ambient almost-split sequence starting
at `M` gives

```text
d_p=sum_(M->Z) multiplicity(M,Z)d_Z>0.
```

Thus `p in H`; (7) gives `d_p=1`. The displayed sum is therefore one, so
there is exactly one arrow occurrence from `M` into `H`, its multiplicity is
one, and its target has value one. Conversely, every translation pair
`M in C`, `tau_A^-(M) in H` gives this unique crossing arrow.

Dually, an arrow `Y->M` from `H` to `C` cannot end at an ambient projective:
an irreducible map to a projective would be monic, and a submodule of a
module in `C` cannot contain `E`. The mesh ending at `M` and (7) then give a
unique crossing arrow for the crossing pair `tau_A(M) in H`, `M in C`.

In the mesh matrix every crossing arrow has coefficient `-1`, while every
crossing translation pair has coefficient `+1`. The two bijections, including
multiplicity, prove

```text
1_C^T K_CH 1_H + 1_H^T K_HC 1_C=0.                    (22)
```

### The Schur correction is new arrows minus new meshes

An ambient irreducible arrow whose endpoints lie in `C` remains irreducible
in `B-mod`: a factorization inside the full subcategory would already be an
ambient factorization. If an ambient almost-split mesh has both endpoints in
`C`, composition-factor additivity puts every middle summand in `C`; the
same sequence is almost split in `B-mod`. Thus all old internal arrow and
mesh entries cancel when one compares `K_CC` with `K^B`.

A new `B`-arrow contributes `+1` to `K_CC-K^B`, and a new `B`-mesh
contributes `-1`. This remains true when several events occupy the same
matrix coordinate, because we take the total entry sum. Hence

```text
1_C^T(K_CC-K^B)1_C=c-r.                                (23)
```

Using (20)--(23), expanding the total sum of the two inverse Hom matrices,
and subtracting the rank difference one gives

```text
S(A)-S(B)
 =1_H^T phi 1_H-1+c-r
 =epsilon(Q)+c-r.                                      (24)
```

This establishes the exact deletion identity without the old
crossing-hammock formula.

## 4. Boundary compensation without hammock sides

It remains to prove `c>=r`. Let

```text
0 -> M -> U -> N -> 0                                  (25)
```

be a new almost-split sequence in `B-mod`, and put

```text
p=tau_A^-(M),                    q=tau_A(N).             (26)
```

Both markers lie in `H`; `p` is tau-projective and `q` tau-injective in
`Q`. Iyama's rejection resolution identifies `(q,p)` as a Nakayama pair.
In the `T`-space realization, the corresponding projective and injective
objects represent a subspace and its complementary quotient:

```text
Q(p,X)=X_t,                       Q(X,q)=D(X/X_t).        (27)
```

The total space of `E` is one-dimensional. Maps between `E` and a
`B`-module vanish, so factor-category and ambient Hom agree at these
positions. Consequently

```text
Hom_A(p,E)!=0   iff   Hom_A(E,q)=0.                     (28)
```

Call (25) plus when the left side is nonzero and minus otherwise.

### The relative sink really is minimal

We first record the elementary torsion argument omitted from the preceding
short proof. The subcategory `B-mod` is a torsion class in `A-mod`; its
torsion radical is the maximal `B`-submodule `R` in (5). Let

```text
0 -> q -> V -> N -> 0                                  (29)
```

be the ambient almost-split sequence. Applying `R` gives a right
almost-split map `R(V)->N`: every nonretraction from a `B`-module to `N`
factors through `V`, and its lift lands in `R(V)`.

Here is the no-cancellation point. Put `Q_0=q/R(q)`. Torsion orthogonality
gives `Hom_A(N,Q_0)=0`; Auslander--Reiten duality therefore gives

```text
D Ext_A^1(Q_0,q)=stable-Hom_A(N,Q_0)=0,                (30)
```

Applying `Hom_A(-,q)` to `0->R(q)->q->Q_0->0` shows that restriction is
surjective:

```text
End_A(q) -> Hom_A(R(q),q)=End_A(R(q)).                 (31)
```

The last equality holds because every map from a torsion object to `q`
lands in its maximal torsion submodule. Since `End_A(q)` is local, (31)
makes `End_A(R(q))` local; hence `R(q)` is indecomposable. It is nonzero
because `N` is not projective in the extension-closed category `B-mod`:
a nonzero `Ext_B^1(N,Z)=Ext_A^1(N,Z)` and AR duality produce a nonzero map
from a `B`-module `Z` to `q`, whose image lies in `R(q)`.

The right-almost-split map `R(V)->N` is epic, since a nonsplit projective
cover of the nonprojective `N` factors through it. Its kernel is `R(q)` by
left exactness. A right-almost-split epimorphism with nonzero indecomposable
kernel is right minimal: otherwise it is isomorphic to `(g,0)` on a
decomposition of its domain, and its kernel decomposes; the only alternative
makes `g` an isomorphism and the map a retraction. Thus

```text
0 -> R(q) -> R(V) -> N -> 0                            (32)
```

is the almost-split sequence in `B-mod`.

This is Hoshino's general torsion-class lemma, reproduced here because it is
short and load-bearing. It also follows from the mechanism of Iyama's minimal
rejective resolution, but Iyama II, Lemma 6.3.1 by itself does not identify
the raw term `R(V)` before the argument above.

### One connecting map supplies the new arrow

Assume (25) is plus. The injective marker has `[q:E]=1`, while `[N:E]=0`.
Write the middle of (29) as

```text
V=V_0 direct-sum Y,             V_0 in B-mod,           (33)
```

where `Y` is the unique middle summand containing `E`, and `[Y:E]=1`.
By (28), `Hom_A(E,q)=0`. Applying `Hom_A(E,-)` to (29) gives

```text
Hom_A(E,Y)=0.                                           (34)
```

Put `R_Y=R(Y)` and `T=Y/R_Y`. The nonzero socle of `Y` contains no copy of
`E` by (34), so it lies in `R_Y`; in particular `R_Y!=0`. On the other hand,
`T` contains the unique copy of `E` and has no nonzero `B`-submodule. Indeed,
the inverse image of such a submodule would be an extension of two
`B`-modules, hence a `B`-module because `(AeA)^2=AeA`, and would be a larger
`B`-submodule of `Y`. Therefore `E` lies in
`soc T` and

```text
Hom_A(E,T)!=0.
```

The connecting map for `0->R_Y->Y->T->0`, together with (34), is injective:

```text
0!=Hom_A(E,T) -> Ext_A^1(E,R_Y).                        (35)
```

Choose an indecomposable summand `Z` of `R_Y` with
`Ext_A^1(E,Z)!=0`. From (32)--(33), every summand occurrence of `R_Y`
survives in the minimal relative middle term, beyond the inherited summands
of `V_0`; hence it supplies a new irreducible arrow

```text
Z -> N.                                                 (36)
```

Auslander--Reiten duality, with the correct stable-Hom convention, gives

```text
D Ext_A^1(E,Z)
  =stable-Hom_A(tau_A^-(Z),E)!=0.                       (37)
```

Thus the source marker of (36) is also plus.

If (25) is minus, (28) says `Hom_A(E,q)!=0`. Apply the plus argument to the
dual mesh over `A^op`. After dualizing back, one obtains a new arrow

```text
M -> Z'.                                                (38)
```

Choose (36) for every plus mesh and (38) for every minus mesh. Different
plus meshes have different targets, and different minus meshes have
different sources. An arrow chosen for a plus mesh has a plus source marker
by (37), while an arrow chosen for a minus mesh starts at `M`, whose marker
`p` is minus. The same arrow cannot have both labels. This defines an
injection from new meshes, with multiplicity, to new arrows. Hence

```text
c>=r.                                                    (39)
```

Together, (19), (24), and (39) prove directed deletion.

## 5. The finite-local covering average

For completeness, here is the exact role of covering. Let `Abar` be standard
and representation-finite. Its universal mesh cover has the form

```text
Abar=Atilde/G,
```

where `Atilde` is locally representation-finite and directed, and the free
group `G` is residually finite.

Fix a lift `x` of the primitive idempotent being deleted. Only finitely many
indecomposable `Atilde`-modules are nonzero at `x`. Starting from this finite
set, take enough two-sided Hom-neighbourhoods to contain:

1. every ambient source and sink term affected by the deletion;
2. every indecomposable summand of the two rejection adjoints;
3. every object through which one of the affected maps can factor; and
4. the complete almost-split meshes and projectivity witnesses needed in the
   equality argument.

Each neighbourhood is finite by local representation-finiteness. Every
intermediate quotient module category is a full exact subcategory of the
ambient locally bounded module category. Earlier orbit deletions therefore
only select objects and summands from this same finite list; they do not
create a new ambient indecomposable. There are only finitely many relevant
deletion patterns, so one finite convex window controls every stage and every
ordering. Extension by zero preserves the selected source/sink maps because
all possible factorization witnesses and projectivity flags were included.

Residual finiteness supplies a finite-index normal subgroup `N<=G` which
separates every translate of this entire control package, including all Hom
interactions. Put `m=[G:N]`. Delete the `m` lifts of `x` successively in
`Atilde/N`. Each local change is the deletion cost in a finite convex
representation-directed algebra `D_j`.

Gabriel's theorem is applied separately to the free actions of `N` and `G`.
The finite group `G/N` then acts freely on the vertices of the quotient
translation quiver: if `gN` fixes `Nv`, then `gv=nv`, and freeness of `G`
gives `g=n`. Thus vertices, arrows with multiplicity, meshes, and projective
flags occur in exact `m`-element fibres before and after deleting the full
lifted orbit. Telescoping the `m` local changes and dividing by `m` gives
(4).

This formulation uses no asserted universal radical radius. The detailed
finite-pattern proof and covering locators are in
[`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md).

## 6. Completion and equality

Every representation-finite algebra `Lambda` has a standard form `Abar`
with the same Auslander--Reiten translation quiver. Hence it has the same
rank, surplus `S`, and maximum number `beta` of nonprojective middle
summands. Apply (4), directed deletion, and induction on rank:

```text
S(Lambda)=S(Abar)>=S(Abar/Abar e Abar)>=0.              (40)
```

This avoids the characteristic-two trap: the primitive quotient is taken
from the standard form, while induction applies to the quotient as an
arbitrary representation-finite algebra. We do not assert that a nonstandard
presentation and its primitive quotient share one standard covering.

Suppose `S(Lambda)=0`. For every primitive `e`, induction makes
`S(Abar/Abar e Abar)>=0`, whereas (4) and directed deletion make
`S(Abar)-S(Abar/Abar e Abar)>=0`. Since `S(Abar)=0`, both quantities and the
covering average are zero. Every directed summand in that average is
nonnegative, so each is zero.

Now prescribe a lift `x` of `e` and run the covering construction with `x`
as the first orbit deletion. Its first finite convex window `D_1` contains
the entire finite composition support at `x`. The first directed cost is
zero, so its intrinsic term is zero. By (19), every indecomposable
universal-cover module containing the simple at `x` has multiplicity one at
`x`. The lift `x` was arbitrary; consequently every
indecomposable module in the universal cover is composition-multiplicity-
free.

Every finite convex subcategory then has only multiplicity-free
indecomposables. Pogorzaly--Skowronski, Proposition 1 makes it biserial, and
the finite-type result of Skowronski--Waschbusch makes it special biserial.
Choose the convex window large enough to contain a lifted almost-split mesh,
all its middle terms, and the factorization and projectivity witnesses which
keep it almost split. Its middle has at most two nonprojective summands.
Covering preserves arrow multiplicities, so `beta(Lambda)<=2`. The criterion
used in the source paper now makes `Lambda` special biserial.

Conversely, the source paper proves that a representation-finite special
biserial algebra has `chi(Lambda-mod)=rank(Lambda)`. For a disconnected
algebra, surplus is additive and nonnegative componentwise, so equality is
equivalent to equality, hence special biseriality, on every connected
component. This completes the proof.

## 7. Source and audit locators

- Iyama II, Lemma 6.3.1 and Remark 6.3.3: minimal rejection resolutions and
  the new Nakayama pair;
  `references/derived/text/iyama-tau-categories-II.txt`, lines 1587--1737.
- Iyama IV, Section 5.3, especially the paragraph before Proposition 5.4:
  a finite artinian factor by a rejective subcategory of a strict
  tau-category is again strict;
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 1296--1309
  and 1358--1362.
- Iyama IV, Theorem 3.4 and Theorem 4.3: the `mod_sp` realization and
  reconstruction of Hom from the tau recurrence;
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 707--736
  and 882--896.
- Standardness of a representation-directed module category: Ringel,
  *Tame Algebras and Integral Quadratic Forms*, 2.4(10)--(11), printed
  pp. 79--80.  This is used only to transfer the mesh path grading to the
  actual category; the direct Ringel source, not Ringel--Vossieck, is the
  dependency.
- Hoshino, *On splitting torsion theories induced by tilting modules*,
  Lemma 2(2): the torsion radical of an ambient AR sequence is the AR
  sequence in the torsion class;
  `references/derived/text/hoshino-splitting-torsion-theories.txt`, lines
  231--332.
- The unit tau-boundary and crossing bijections are supplied without von
  Hohne by
  [`2026-08-23-135659-hammock-free-zero-end-boundary.md`](2026-08-23-135659-hammock-free-zero-end-boundary.md),
  using the support-local Ringel/Euler argument and the classical schurian
  boundary recorded there.
- The covering and equality sources, with exact locators, are catalogued in
  [`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md)
  and the preceding complete proof note.

The fresh audit classified the proof as complete after the local revisions
now included here. In particular, it independently checked the homogeneous
quotient grading, the graded-subspace splitting, the two crossing
orientations, the Schur correction sign convention, Hoshino's AR-duality
orientation, and the covering scaling guard.

## Canonical implications

- Claim 21 has a complete hammock-free proof at `proved/agent` status.
- Claim 9's boundary injection should cite Hoshino's torsion-class lemma for
  the no-cancellation step; Iyama II, Lemma 6.3.1 alone does not identify the
  raw adjoint middle term.
- The main proof no longer depends on Claims 3 or 5, the
  Ringel--Vossieck length inequality, or the crossing formula
  `r=x-(p-1)`.
- The remaining substantial inputs are now separated explicitly: the local
  standardness needed for the actual grading, the directed zero-end and
  incidence-boundary package, Iyama's realization/rejection machinery, and
  the later finite-local covering package.  None is a finite-hammock input.
