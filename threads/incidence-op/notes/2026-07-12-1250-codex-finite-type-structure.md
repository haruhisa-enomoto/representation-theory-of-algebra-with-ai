Date: 2026-07-12 12:50 JST
Agent: codex
Type: handoff

# Finite-type incidence algebras: exact classification and a tilted-algebra upgrade

## Outcome

The finite-type structural lane produces a stronger theorem than the campaign
mandate anticipated.

> **Structural theorem.** Let `P` be a connected finite poset and `k` a field.
> If `I_k(P)` is representation-finite, then it is l-hereditary and
> representation-directed.  It has a sincere directing indecomposable module.
> Consequently `I_k(P)` is a representation-finite **tilted algebra**.  If `k`
> is algebraically closed, it is also strongly simply connected and
> dismantlable, and its indecomposables are in bijection with the positive
> roots of its Tits form by dimension vector.

The conclusion is componentwise for a disconnected `P`.  The word `tilted` is
load-bearing, but **Dynkin must not be added**: a representation-finite tilted
algebra may be tilted from a Euclidean or wild hereditary algebra.  The fixed
six-point incidence example in the campaign is already a representation-finite
tilted algebra whose Tits/Euler form has corank one, so it cannot be of Dynkin
type.

The exact field-independent finite-type test is Loupias's reduction theorem:
avoid reductions, by induced subposets and connected-fibre contractions, to
the twelve critical frames

```text
A~_3, D~_4, E~_6, E~_7, E~_8, R_1, ..., R_7
```

and their allowed orientations/opposites.  This is a theorem about **all
ordinary incidence modules**, not Kleiner's different nested-subspace problem.

For the algebraically closed campaign scope there is also the useful intrinsic
criterion

```text
I_k(P) is representation-finite
  iff P has no crown and q_P is weakly positive.                 (0.1)
```

In that case dimension vectors give a bijection

```text
ind I_k(P)  <-->  {d in N^P : q_P(d)=1}.                         (0.2)
```

All of these structures commute with `P -> P^op`.  They do not by themselves
prove OP: the same-root pairing is exactly vector-space duality and exchanges
quotients with submodules.  A hereditary `A_3` source/sink already shows that
it need not carry a quotient-closed set to a quotient-closed set.

The main strategic consequence is that the incidence campaign lies inside the
substantially broader named class of **representation-finite tilted algebras**.
That class is a natural next theorem/counterexample target.  No counterexample
was found in this lane.

## 1. Ordinary incidence modules versus subspace representations

Let `P` be a finite poset, regarded as a thin category.  Loupias fixes an
arbitrary commutative field `k` and studies the complete functor category

```text
Hom(P, finite-dimensional k-vector spaces).                      (1.1)
```

Thus her objects are arbitrary covariant diagrams: the structure maps are not
required to be injective.  This is precisely the ordinary module category of
the category/incidence algebra, up to the harmless left/right and opposite-
poset convention.  The original source states (1.1), the arbitrary-field
hypothesis, and the finite-representation-type definition at
`references/derived/text/loupias-indecomposable-representations-finite-ordered-sets.txt:9-50`.
The modern bound-quiver formulation is at
`references/items/arxiv/2407.17965v3/source/Sections/1-prelims.tex:22-28`.

By contrast, a Kleiner or Ringel--Vossieck `P`-space is one ambient vector
space `V_omega` equipped with nested subspaces `V_x subset V_omega`.  In
particular all order maps are inclusions.  Ringel--Vossieck define this exact
category at
`references/derived/text/ringel-vossieck-hammocks.txt:143-163` and their
Corollary 4 classifies finite type for this **subspace category** at lines
`182-194`.  After adjoining a largest point, it identifies with the
socle-projective modules over an incidence algebra, not with the whole module
category; see the explicit embedding at lines `900-917`.  Ringel gives a
particularly clear warning that subspace-finiteness does not imply finite
representation type of the incidence algebra at
`references/derived/text/ringel-bautistas-work-artin-algebras.txt:615-724`.

This exposes a small citation mismatch in the otherwise useful modern paper
of Børve--Grevstad--Rundsveen.  Its field-independence remark cites
Ringel--Vossieck Corollary 4
(`Sections/2.3-taurepfinite.tex:4-6`), but that corollary directly concerns
`P`-spaces.  The asserted field independence for ordinary incidence algebras
is nevertheless correct, for the stronger reason given by Loupias below.

Side convention: Loupias and Bongartz use left modules, while the campaign
uses right modules.  Replacing `P` by `P^op`, together with
`I(P)^op = I(P^op)`, transports every structural assertion.  Nothing below
depends on choosing one side.

## 2. The exact Loupias finite-type criterion

For finite posets define two reductions.

1. A **subtraction** replaces `P` by a subset with its induced order.
2. A **contraction** is a surjective order-preserving map `P -> Q` whose every
   fibre is connected.

Both operations preserve representation-finiteness downward.  Loupias proves
this in Propositions 1.2 and 1.3; the original extracted text is at
`loupias-indecomposable-representations-finite-ordered-sets.txt:196-233`.
The modern account constructs the corresponding fully faithful functors at
`Sections/2.3-taurepfinite.tex:8-55`.

Loupias calls `P` critical when it is representation-infinite but all proper
subtractions and proper contractions are representation-finite.  Her Theorems
1.4 and 1.5 say:

```text
the critical posets are exactly the twelve listed frames (including the
allowed orientations/opposites), and P is representation-finite exactly when
none of them is obtainable from P by subtractions and contractions.         (2.1)
```

The definitions and theorem are visible in the original source at
`loupias-indecomposable-representations-finite-ordered-sets.txt:259-294`;
the clean TeX statement and named list are at
`Sections/2.3-taurepfinite.tex:155-188`.  Bibliographic identity:

```text
M. Loupias, "Indecomposable representations of finite ordered sets",
Representations of Algebras (Ottawa, 1974), LNM 488, Springer (1975), 201-209.
```

Because Loupias begins with an arbitrary field and the right side of (2.1) is
purely combinatorial, `I_k(P)` is representation-finite over one field if and
only if it is so over every field.  This gives the desired uniform
field-independence without passing through the subspace category.

Every reduction commutes with order reversal:

```text
(induced subposet)^op = induced subposet of P^op,
(P -> Q)^op          = (P^op -> Q^op),
connected fibres are unchanged.                                 (2.2)
```

Thus Loupias's finite-type certificate is exactly dual-compatible.

There are two different uses of the word `critical` in this literature.
Loupias means minimal under **both all subtractions and all contractions**.
In the quadratic-form literature, a critical algebra usually means a
preprojective tilted algebra of Euclidean type minimal among proper convex
subcategories.  The two notions must not be substituted for one another.

## 3. Representation-finite incidence algebras are tilted

### 3.1 Incidence algebras are l-hereditary

An algebra is l-hereditary (locally hereditary) if every local submodule of a
projective module is projective.  Equivalently, every nonzero map between
indecomposable projectives is injective.  The equivalence is recorded at
`references/derived/text/ringel-bautistas-work-artin-algebras.txt:725-733` and
`references/items/arxiv/1702.03356v5/source/main.tex:918-923`.

For an incidence algebra this criterion is elementary.  In the left-module
convention the indecomposable projective `A e_x` has interval basis

```text
{e_(z,x) : z <= x}.
```

A nonzero map `A e_x -> A e_y` exists exactly when the appropriate interval
basis element `e_(x,y)` exists, and right multiplication sends distinct basis
elements

```text
e_(z,x) |-> e_(z,y).
```

It is therefore injective.  The right-module proof is the order-reversed
version.  Hence every incidence algebra, over every field and without a
finite-type assumption, is l-hereditary.  Iovanov--Koffi also explicitly
attribute this fact to Bautista at `main.tex:187-189`.

### 3.2 Bautista gives representation-directedness

Bautista's theorem says that every representation-finite l-hereditary Artin
algebra is representation-directed.  Ringel states the theorem verbatim at
`ringel-bautistas-work-artin-algebras.txt:734-741`, under the Artin-algebra and
left-module conventions at lines `118-127`, and identifies the primary source
at lines `791-792`:

```text
R. Bautista, "On algebras close to hereditary Artin algebras",
An. Inst. Mat. Univ. Nac. Autonoma Mexico 21 (1981), 21-104.
```

Combining this with 3.1 proves

```text
representation-finite incidence algebra => representation-directed.        (3.1)
```

In particular its Auslander--Reiten quiver has no oriented cycle.

### 3.3 The canonical sincere directing module

Assume `P` connected.  Define the all-ones diagram `U_P` by

```text
(U_P)_x = k for every x in P,
(U_P)_(x<=y) = id_k for every comparable pair.                (3.2)
```

It is sincere.  An endomorphism is a family of scalars `(lambda_x)`; commutation
with every identity map forces `lambda_x=lambda_y` across every Hasse edge.
Connectedness gives

```text
End(U_P)=k,                                                     (3.3)
```

so `U_P` is indecomposable.  Under (3.1), every indecomposable is directing;
in particular `U_P` is a sincere directing indecomposable.  One may also see
directly that `U_P` is faithful: each interval basis element acts as a distinct
matrix unit on the direct sum of its one-dimensional vertex spaces.

Happel--Ringel's Corollary 8.3 says that a representation-finite algebra with
an indecomposable sincere module is tilted exactly when its Auslander--Reiten
quiver has no oriented cycles.  The paper's statement and right-module
convention are at
`references/derived/text/ringel-tilted-algebras.txt:29-49,2756-2770`.
Equivalently, Assem--Simson--Skowronski Theorem IX.2.6 states that any algebra
having a sincere directing indecomposable is tilted at
`references/derived/text/assem-simson-skowronski-elements-I.txt:27828-27833,28052-28072`.
Applying either theorem to (3.2) proves the structural theorem.

For disconnected `P`, apply this to every connected component.  The incidence
algebra is their direct product, and the statement is componentwise.

### 3.4 Why `Dynkin` is false

The conclusion is only `tilted`; it is not `tilted of Dynkin type`.  A tilting
module over a Euclidean or even wild hereditary algebra can have a
representation-finite endomorphism algebra.  More decisively, Section 7 below
gives a representation-finite incidence algebra whose Euler form is singular.
A Dynkin hereditary Euler form and every integrally equivalent form are
positive definite.  Thus that incidence algebra cannot have Dynkin hereditary
type.

This correction matters strategically: the new canonical ambient class is
`representation-finite tilted`, not merely the already controlled hereditary
Dynkin class.

## 4. Crowns, strong simple connectedness, and dismantling

A crown is a height-two cyclic poset; its incidence algebra is the hereditary
path algebra of an acyclic orientation of an affine `A` cycle, hence is
representation-infinite.  If a representation-finite `P` contained a crown as
an induced subposet, Loupias's subtraction theorem would embed the latter
module category and give a contradiction.  Therefore a representation-finite
incidence algebra has no crown.

For incidence algebras the following are equivalent:

```text
strongly simply connected <=> no crown <=> dismantlable.        (4.1)
```

Assem--Castonguay--Marcos--Trepode record exactly (4.1) at
`references/derived/text/assem-castonguay-marcos-trepode-strongly-simply-connected-schurian.txt:1157-1165`.
Their dismantling definition and the two implications are at lines
`781-867`.  Thus every representation-finite incidence algebra is strongly
simply connected and dismantlable.

Concretely, a connected finite-type poset admits a deletion order in which the
next vertex `x` is **doubly irreducible**: in the current poset it has at most
one lower cover `ell` and at most one upper cover `u`.  Reversing the deletion
order reconstructs `P` from a point by successive two-port insertions:

```text
elements below x = down-set(ell), if ell exists;
elements above x = up-set(u),    if u exists.                    (4.2)
```

If both ports exist, the unique old category morphism `ell -> u` is factored
as `ell -> x -> u`; all competing saturated paths remain identified by the
incidence relations.  Under `P -> P^op`, the lower and upper ports swap.

This is more structured than arbitrary extremal deletion and is a plausible
OP induction order.  It does not erase the collective trace/joint-kernel state
identified in the separate extremal-deletion note, so a transfer theorem is
still required.

## 5. Tits form, finite-type criterion, and root uniqueness

Assume now that `k` is algebraically closed.  For a triangular basic algebra
`A=kQ/I`, Bongartz defines

```text
q_A(d) = sum_x d_x^2
         - sum_(arrows x->y) d_x d_y
         + sum_(x,y) r(x,y) d_x d_y,                            (5.1)
```

where `r(x,y)` is the number of minimal relations from `x` to `y`.  The relation
number is presentation-independent and equals the corresponding `Ext^2`
dimension; see
`references/derived/text/bongartz-algebras-and-quadratic-forms.txt:138-166`.
The form, weak positivity, and roots are defined at lines `214-253`.

For an incidence algebra there is a purely order-theoretic formula.  If the
open interval `(x,y)` is nonempty, let `c(x,y)` be the number of connected
components of its comparability graph, equivalently of its order complex.
Then

```text
r(x,y) = c(x,y)-1;       r(x,y)=0 when (x,y) is empty.           (5.2)
```

Indeed, a relation identifies two saturated paths from `x` to `y`.  Relations
factoring through a proper subinterval identify precisely the paths whose
first/last interior vertices lie in the same component; one independent
difference remains between every two components.  Equivalently,
`Ext^2(S_x,S_y)` is reduced `H^0` of the open interval.  Formula (5.2) also
shows immediately that

```text
q_P(d)=q_(P^op)(d)                                        (5.3)
```

under the identity matching of vertex coordinates: covers reverse, while the
open intervals and their component counts do not change.

Strong simple connectedness implies the separation condition for every convex
subcategory (`assem-liu-strongly-simply-connected-algebras.txt:355-470`).
Bongartz's separating-point criterion then supplies a preprojective component
(`references/derived/text/bongartz-criterion-finite-representation-type.txt:278-330`).
His main quadratic-form theorem gives

```text
A representation-finite <=> q_A weakly positive,                (5.4)
```

provided the connected triangular algebra has such a component, and, in the
finite case, dimension vector is a bijection from indecomposables to roots.
The exact statement is at
`bongartz-algebras-and-quadratic-forms.txt:366-403`.  Combining (4.1) and
(5.4) proves (0.1) and (0.2).  Skowronski also states directly that a strongly
simply connected algebra is representation-finite iff it has no critical
convex subcategory iff its Tits form is weakly positive at
`references/derived/text/skowronski-simply-connected-algebras-polynomial-growth.txt:1054-1135`.

Thus the following pieces are invariant under order reversal:

- the Tits form and positive-root set;
- representation-finiteness;
- the existence/list of critical convex subcategories;
- the dismantling order, after reversing it and swapping the two ports.

For a tilted algebra, global dimension is at most two, so its Tits form equals
its Euler quadratic form.  Bongartz's precise comparison is at
`bongartz-algebras-and-quadratic-forms.txt:258-290`.

## 6. Why roots do not carry quotient closure

By (0.2) and (5.3), for every root `d` there is a unique indecomposable of
dimension `d` over `I(P)` and a unique one over `I(P^op)`.  This sounds stronger
than it is: vector-space duality already sends the first module to the second
with the same dimension vector.  Hence the root pairing is exactly the usual
duality pairing, and it proves only

```text
quotient-closed over P <--> submodule-closed over P^op.          (6.1)
```

It does not give the missing quotient-to-quotient comparison.

The smallest test is the left-module source orientation

```text
2 <- 1 -> 3.
```

Let `M_12` have dimension `(1,1,0)` with its nonzero arrow map the identity.
Then

```text
{M_12,S_1}
```

is quotient-closed: `S_1` is the proper simple quotient of `M_12`.  In the
opposite orientation the unique module with the same root has proper simple
quotient `S_2`, so the label-matched set `{M_12,S_1}` is not quotient-closed.
Under the campaign's right-module convention the two orientations exchange,
and the obstruction is unchanged.

Therefore equality of Tits forms, root sets, or dimension-vector labels is not
an OP mechanism.  Any use of tilted/root structure must act on aggregate
closure data rather than on individual roots.

## 7. The six-point test: weak positivity without positive definiteness

Consider the fixed campaign poset

```text
poset_n6_01_02_03_04_05_14_15_24_34
```

with covers

```text
0->1, 0->2, 0->3, 1->4, 1->5, 2->4, 3->4.
```

There are three saturated paths from `0` to `4`; their two independent
commutativity relations give

```text
q = sum_(i=0)^5 x_i^2
    -(x_0x_1+x_0x_2+x_0x_3+x_1x_4+x_1x_5+x_2x_4+x_3x_4)
    +2x_0x_4.                                                   (7.1)
```

Put `s=x_0+x_4`.  Then

```text
q = s^2+x_1^2+x_2^2+x_3^2+x_5^2
    -s(x_1+x_2+x_3)-x_1x_5,                                   (7.2)
```

the positive-definite Dynkin `D_5` form in the five variables
`(s,x_1,x_2,x_3,x_5)`.  Hence (7.1) is weakly positive on the nonnegative
six-dimensional cone.  Its real symmetric matrix nevertheless has rank five,
with integral radical generated by

```text
e_0-e_4.                                                       (7.3)
```

The radical misses the nonnegative cone except at zero, exactly explaining
how finite type coexists with singularity.  The poset is crown-free (one may
also exhibit a doubly-irreducible dismantling), so (0.1) certifies
representation-finiteness over the algebraically closed campaign field.

There are 20 positive `D_5` roots.  Grouped by their coefficient `s`, their
counts are

```text
s=0: 5,    s=1: 12,    s=2: 3.
```

Each root with coefficient `s` has `s+1` nonnegative lifts
`x_0+x_4=s`.  Thus (0.2) predicts

```text
5 + 2*12 + 3*3 = 38                                           (7.4)
```

indecomposables, agreeing with the completed campaign computation.

Because this algebra is tilted by Section 3 and its Tits form equals its Euler
form, (7.3) proves that its hereditary tilted type is not Dynkin.  It is also a
warning against replacing weak positivity on `N^P` by positive definiteness on
`R^P`.

## 8. What this changes for the OP campaign

The structure audit gives three actionable routes and one closed false route.

1. **Broaden the named target.** Representation-finite tilted algebras are a
   natural canonical class containing every finite-type incidence algebra.
   A theorem there would settle the incidence target; a certified
   counterexample there would satisfy the owner's global stopping condition.
2. **Use dismantling rather than only extrema.** Every finite-type incidence
   poset has a dual-compatible two-port deletion order.  A successful local
   theorem must still retain collective trace/joint-kernel data, but the
   attaching module is much more constrained than for an arbitrary idempotent.
3. **Use Loupias to certify candidates.** Any refutation search can certify
   finite type combinatorially and field-independently, rather than infer it
   from a capped module enumeration.
4. **Do not pursue root relabeling.** The unique same-root pairing is duality
   itself and already fails to preserve quotient closure in `A_3`.

No graded or weak OP counterexample was produced by this audit.

## Proposed ledger changes

- Add `proved/literature`: Loupias's exact field-independent criterion for
  ordinary incidence modules is avoidance, under induced-subposet and
  connected-fibre-contraction reductions, of the twelve critical frames and
  opposites; cite the exact original and modern local locators in Section 2.
- Add `proved/agent` (literature theorems plus the elementary all-ones-module
  argument): every connected representation-finite incidence algebra is
  l-hereditary, representation-directed, and tilted; do **not** append Dynkin.
- Add `proved/literature/application`: in the algebraically closed scope,
  finite type is equivalent to crown-free plus weakly positive Tits form, and
  indecomposables biject with positive roots by dimension vector.
- Add `proved/agent`: finite-type incidence posets are dismantlable and admit a
  dual-compatible doubly-irreducible two-port deletion order.
- Add to Dead ends: the same-root pairing under `P -> P^op` is vector-space
  duality and does not preserve quotient closure, already for the `A_3`
  source/sink test.
- Add to Frontier: test the broader canonical class of representation-finite
  tilted algebras and exploit the two-port dismantling recurrence for the
  incidence subclass.
