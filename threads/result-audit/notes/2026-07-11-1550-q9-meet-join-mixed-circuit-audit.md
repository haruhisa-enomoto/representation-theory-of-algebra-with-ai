Date: 2026-07-11 15:50 JST
Agent: codex
Type: proof

# Q9 audit: meet/join, mixed circuits, and splitting pairs

## Overall verdict

**Pass with two minor repairs.**  The five mandated pieces independently
reconstruct:

1. the Nakayama meet theorem;
2. the mixed-circuit root classification and its sharp warnings;
3. the image pincer and splitting-pair theorem;
4. closure commutation, the five-operator diamond, and relative
   co-Krein--Milman;
5. the join geometry and Hom-digraph word criterion.

The repairs are local:

- in the M1 sufficiency proof, choose `K_i` maximal **among submodules
  containing the other selected socle summands** and avoiding `S_i`; arbitrary
  maximality does not imply the containment when isomorphic simple summands
  occur;
- assert `coex(C) != empty` only for nonempty `C`.  The empty quotient-closed
  class is the evident exception; its relative generation statement is
  vacuous and remains correct.

The conditional reading of common words as both-sided strongly-QH total orders
is excluded from this verdict, as mandated.  The arc-poset and staircase-SYT
statements are unconditional and do pass.

## I. Meet theorem

### Mixed-circuit obstruction

A sub-mixed circuit consists of an indecomposable `V`, proper quotients `Q_i`,
and a monomorphism

```text
V -> direct_sum Q_i.
```

In a common deletion word, a proper quotient `Q_i` cannot be deleted before
`V`: at that deletion the quotient-closed suffix would contain `V` and hence
regenerate `Q_i`.  Thus every `Q_i` remains when `V` is deleted.  The
submodule-closed suffix would then contain `V` through the displayed
embedding, a contradiction.  The Fac-mixed argument is dual.

### Non-Nakayama algebras produce a circuit

If a vertex of the valued quiver has at least two arrows out, the corresponding
projective gives

```text
V=P/rad^2(P),
```

a local indecomposable with nonzero semisimple
`rad(V)=soc(V)` of length at least two.  Quotienting by complementary socle
summands produces proper branch quotients whose kernels intersect in zero, so
`V` embeds diagonally into their sum.  Two arrows in give the dual Fac-mixed
circuit.  A basic artin algebra whose valued quiver has in- and out-degree at
most one at every vertex is Nakayama.  Hence absence of mixed circuits forces
Nakayama.

### Nakayama algebras give the convex geometry

For Nakayama `A`, every indecomposable is uniserial.  An indecomposable quotient
of a finite direct sum is a quotient of one summand: the component images are
linearly ordered submodules of the uniserial target.  Dually, an indecomposable
submodule of a finite direct sum embeds into one summand.  Thus quotient and
submodule closure reduce to single-summand descendants.

In arc coordinates `M(i,k)=P_i/rad^k(P_i)`, the proper descendants are

```text
M(i,k')       (k'<=k),
M(i+j,k-j).
```

Bi-closed sets are exactly downsets of the arc poset with covers

```text
(i,k)>(i,k-1),               (i,k)>(i+1,k-1).
```

Downset systems are convex geometries.  Conversely every finite convex
geometry shells completely.  Combining the three directions proves

```text
A Nakayama
  <=> bi-closed sets form a convex geometry
  <=> a full common word exists
  <=> no mixed circuit exists.
```

The standard ideal description also reconstructs: for a bi-closed additive
subcategory `C`, let `I=ann(C)`.  A finite additive generator is faithful over
`A/I`, so `A/I` embeds into a finite power of it; submodule closure puts `A/I`
in `C`, and quotient closure then gives `C=mod(A/I)`.  Thus the bi-closed
lattice is the opposite ideal lattice.

For linear `A_n`, the arc poset is the staircase Ferrers poset.  Its downsets
are counted by `Catalan(n+1)`, and its linear extensions are the standard Young
tableaux of staircase shape `(n,n-1,...,1)`.  These count bi-closed classes and
common words.  No QH interpretation is used here.

## II. Mixed-circuit roots

### Sub-mixed roots

A finite-length module is uniform exactly when its socle is simple.  If `V`
embeds diagonally into proper quotients, all component kernels are nonzero;
uniformity would make their finite intersection nonzero, contradicting
injectivity.

Conversely write

```text
soc(V)=S_1 direct_sum ... direct_sum S_r,        r>=2.
```

For each `i`, start with `sum_{j!=i} S_j` and enlarge it to a submodule `K_i`
maximal subject to containing that sum and having `K_i intersect S_i=0`.
Then

```text
K_i intersect soc(V) = sum_{j!=i} S_j,
intersection_i K_i = 0.
```

The last equality follows because every nonzero finite-length submodule meets
the socle.  Hence `V` embeds into `direct_sum V/K_i`.  Each quotient is proper
and nonzero; replacing a decomposable quotient by its indecomposable summands
preserves the circuit.

This proves that sub-mixed roots are exactly the non-uniform indecomposables.
The dual top argument proves that Fac-mixed roots are exactly the non-local
indecomposables.

The original paper proof needs the boldfaced containment condition above.
Choosing an arbitrary maximal submodule disjoint from `S_i` is insufficient
when the socle has repeated isomorphic summands: a diagonal submodule can be
maximal while omitting another chosen coordinate.

### Sharp warnings

The withdrawn right-serial converse is indeed false.  For the `D_4` subspace
orientation, all projectives are uniserial (out-degree at most one), but the
highest-root indecomposable has a two-copy simple socle and is therefore a
sub-mixed root.

The Fac-prime statement also reconstructs with its stated one-way implication.
Failure of Fac-primality is equivalent to an inclusion-minimal generating
family of at least two generator types, hence to a rooted circuit with at
least two stems.  Taking their trace images in the root produces a Fac-mixed
presentation.  The converse need not hold because Fac-primality allows
arbitrarily many copies of a single generator type.

For the loop example

```text
A=k(1->2, x:2->2)/(x^2),
N=(k^2,k^2; a=I, x=J_2),
```

`End(N)=k[J]`.  Trace-top subspaces are fully invariant, so the only possible
ones are `0`, `ker(J)`, and `k^2`; they form a chain.  Therefore if a family
Fac-generates `N`, one generator type already has full trace top and
Fac-generates `N`: `N` is Fac-prime.  Yet for a line `L` not fixed by `J`, the
proper line-preimage submodule `B_L` has two maps into `N` (inclusion and the
`J`-twist) whose top images span `k^2`, so `B_L^2 -> N` is epic.  Thus `N` is
non-local and a Fac-mixed root, but its mixed presentation is redundant at the
level of generator types.  This agrees with the stored GF(2) trace-top
certificate and is field-independent for the displayed Jordan module.

Consequently

```text
mu_mix(A)=#(non-uniform indecs)+#(non-local indecs)
```

vanishes exactly for Nakayama algebras.

## III. Image pincer and splitting pairs

Let `ind A=C disjoint_union D`, with `C` quotient-closed and `D`
submodule-closed.  If `M` is both a quotient of an `add C` object and a
submodule of an `add D` object, every indecomposable summand of `M` belongs to
both `C` and `D`.  Hence `M=0`.  This is the image pincer.

For an extension `0->X->E->Y->0` with `X,Y in add C`, suppose `E` has a
summand `Z in D`.  Projection of `X` to `Z` has image pinched to zero, so `X`
lies in the complementary summand and `Z` survives as a summand of `Y`, a
contradiction.  Thus `C` is extension-closed; dually `D` is.  Images also give
`Hom(C,D)=0`.

For `0->C_0->E->D_0->0`, decompose `E=E_C direct_sum E_D`.  The pincer makes
the injection land in `E_C`.  Then

```text
D_0 = (E_C/C_0) direct_sum E_D.
```

The first summand is simultaneously a quotient of `add C` and an object of
`add D`, so it is zero.  The extension splits.  Hence these partitions are
exactly splitting torsion pairs.

They are classified by the Hom-digraph.  A torsion part is out-closed because
`Hom(C,D)=0`.  Conversely, if `C` is out-closed, any indecomposable quotient of
a `C`-sum receives a nonzero component from a `C` object and is forced into
`C`; an indecomposable submodule of a complement-sum cannot lie in `C`, since
one projection would produce an edge back to the complement.  Thus the
splitting-pair lattice is the ideal lattice (with orientation chosen
accordingly) of the Hom-SCC DAG.

## IV. Closure interaction

Write `P=cl_Q` and `S=cl_S`.  A submodule of `W/V` is `U/V` for
`V<=U<=W`; the same object is a quotient of the submodule `U` of `W`.
Conversely every quotient of a submodule is a submodule of a quotient.  After
allowing finite sums, both composites are exactly all subquotients of sums:

```text
PS=SP=B.
```

This class is already closed under both operations, and the bi-closed lemma
identifies it with `ind mod(A/ann X)`.

The pointwise meet

```text
J(X)=P(X) intersect S(X)
```

is a closure operator.  Extensivity gives `PJ=P` and `SJ=S`; applying `J` to a
`P`- or `S`-closed set gives `JP=P` and `JS=S`; commutation gives `B=PS=SP`,
and all remaining products collapse.  The generated operator poset is exactly

```text
        B
       / \
      P   S
       \ /
        J
        |
       id.
```

For relative co-Krein--Milman, restrict the `S`-closure to a quotient-closed
ground subset `C` by `X |-> S(X) intersect C`.  Anti-exchange restricts
directly.  Its extreme points at the top are precisely the relatively split
injectives `coex(C)`, and finite Krein--Milman says they Sub-cogenerate `C`
inside `C`.  If `C` is nonempty, `coex(C)` is nonempty.  The source theorem's
unqualified nonemptiness assertion needs this minor repair for `C=empty`.

## V. Join geometry and words

The join closure is `J=P intersect S`.  Its closed sets are exactly
intersections `C intersect D` with `C` quotient-closed and `D` submodule-closed:
arbitrary intersections of members of the two Moore families combine into one
member from each.  Anti-exchange can also be checked directly.  If mutual
exchange held for `x,y` under `J`, then for each of `P,S` either both points
would already lie in the old closure or both would lie outside it; the latter
is forbidden by that geometry's anti-exchange, while the former for both
operators puts `x,y` in the old `J`-closure.

At the top, `x` is `J`-extreme exactly when it is `P`-extreme or `S`-extreme,
so the top extremes are

```text
ind(proj A) union ind(inj A).
```

As a finite convex geometry, the join always has deletion words; at every step
one deletes a relatively split projective or relatively split injective.

A bipartition word has every prefix submodule-closed and every suffix
quotient-closed, so every cut is a splitting pair.  In Hom-digraph terms its
successive suffixes are out-closed.  A singleton-step full chain exists exactly
when every Hom-SCC is a singleton, i.e. when there is no Hom-cycle among
distinct indecomposables.  In that case the words are exactly the linear
extensions of the resulting Hom-preorder (with the deletion orientation).

## Dependency and scope audit

The convex-geometry status of `L_Q,L_S` and their extreme-point description is
owner-checked background (OC-01).  All further facts used here were rederived:
the ideal lemma, trace restriction, join anti-exchange, pincer, and Hom-digraph
classification.  Iyama/Tsukamoto inputs are unnecessary because the
strongly-QH translations are outside Q9.  No computation is used as a proof;
the inline scans and the loop certificate are calibration.

## Proposed ledger changes

- Record Q9 as **pass with minor repair** and advance to Q10.
- Add independent Q9 provenance to `two-geometries` rows 3, 5--8, and 10--13,
  recording the two repairs explicitly.
- In `qh-bridge`, mark only the representation-theoretic meet theorem and
  unconditional arc/SYT enumeration as independently verified; preserve the
  unverified/conditional both-sided QH clauses.
