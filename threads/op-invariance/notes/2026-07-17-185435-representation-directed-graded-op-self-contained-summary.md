Date: 2026-07-17T18:54:35+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP audit
Related strands: Coxeter mesh words, Hom-matrix closure

# Representation-directed graded OP: self-contained audited summary

## Present status

The graded OP conjecture is proved at `proved/agent` status for
finite-dimensional representation-directed algebras over an algebraically
closed field. A complete independent audit on 2026-07-17 found no unresolved
gap. This is not an owner-checked proof and is not a literature theorem.

The general OP conjecture for arbitrary representation-finite algebras remains
open, as does an extension of this proof to arbitrary base fields.

## 1. Statement

Work with finite-dimensional right modules. An algebra is
representation-directed here if it is representation-finite and its
Auslander--Reiten quiver has no oriented cycle. Replacing an algebra by its
basic algebra does not change the problem, because Morita equivalence preserves
indecomposable modules, exact sequences, quotient closure, and submodule
closure.

Let `Omega=ind A` be a set of representatives of the indecomposable
`A`-modules and put `N=|Omega|`. A subset `C subset Omega` is
quotient-closed if

```text
ind Fac(add C)=C;
```

this includes quotients of arbitrary finite direct sums. Define
submodule-closed dually, and set

```text
R_Q(A;q)=sum_(C quotient-closed) q^|C|,
R_S(A;q)=sum_(C submodule-closed) q^|C|.
```

The audited theorem is the following.

> **Theorem.** Let `A` be a basic finite-dimensional
> representation-directed algebra over an algebraically closed field. There
> are a finite simple graph `Delta`, its Coxeter system `W(Delta)`, and a
> reduced word `R` of length `N` spelling an element `w_A`, such that
>
> ```text
> R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)).
> ```
>
> Here `<=` is Bruhat order. Quotient-closed subcategories are the
> complements of the greedy-left reduced supports of `u` in `R`, while
> submodule-closed subcategories are the complements of the greedy-right
> supports. Hence
>
> ```text
> Omega-left_R(u)  ->  Omega-right_R(u)
> ```
>
> is an explicit cardinality-preserving bijection.

The graph `Delta` need not be Dynkin, so `W(Delta)` can be infinite. The
interval `[e,w_A]` is nevertheless finite by the Coxeter subword theorem.

## 2. The Auslander--Reiten word

Partition the vertices of the Auslander--Reiten quiver `Gamma` into
`tau`-orbits. Each orbit begins at a projective and ends at an injective. The
nonzero middle of every almost-split sequence gives a directed path between
successive members of one orbit, so each orbit is totally ordered by the path
order.

Translation pairs arrows into alternating ladders. Between any two adjacent
`tau`-orbits there is exactly one such ladder. Two parallel ladders would
produce a directed cycle after translating the earlier boundary arrow; two
oppositely oriented ladders would combine with the two orbit paths to produce
a directed cycle. There are no loops, and there are no multiple AR arrows in
the representation-finite algebraically closed scope. Thus the graph `Delta`
whose vertices are the `tau`-orbits and whose edges are the ladders is finite
and simple.

After indexing two adjacent orbits from their projective ends, their unique
ladder has the form

```text
a_r -> b_r -> a_(r+1).
```

Their two-letter occurrence sequence therefore alternates except possibly at
its two ends.

Choose a linear extension of the arrow order of `Gamma` and write the orbit
label of each vertex. This gives the word `R`. Any two incomparable vertices
have nonadjacent labels, so changing the linear extension only commutes
adjacent commuting generators.

## 3. The inverse Hom matrix and actual closure

Let

```text
H_(X,Y)=dim Hom_A(X,Y),        K=H^(-1).
```

Almost-split sequences show that a nonprojective column of `K` is

```text
[tau Y]-[middle Y]+[Y],
```

and a projective column is `[P]-[rad P]`. Thus `K` is exactly the AR mesh
matrix.

For a kept set `E` and its complement `D`, block `H` as

```text
H = [ A  B ],        S=F-CA^(-1)B.
    [ C  F ]
```

Then `E` is quotient-closed exactly when

```text
A^(-1)B>=0,          S>=0;
```

dually, submodule closure is characterized by

```text
CA^(-1)>=0,          S>=0.
```

The forward implication uses the full trace of `add E` in a module and hence
includes quotients of direct sums. For the converse, a failure at the old
projective boundary constructs `T in add E` with the same dimension vector as
an indecomposable `Y notin E` and with

```text
dim Hom(X,T)<=dim Hom(X,Y)
```

for every `X`. Zwara's Hom-order theorem produces a degeneration. Since a
directing indecomposable has endomorphism ring `k`, orbit dimensions force
`T` and `Y` to be isomorphic, a contradiction. Iyama's strict
`tau`-category theorem identifies the remaining principal inverse with the
factor-category Hom matrix.

Equivalently, put

```text
G_D=K_DD^(-1),          N_D=K_(D^c,D)G_D.
```

Then

```text
D^c is quotient-closed  iff  G_D>=0 and N_D<=0.          (1)
```

The transpose predicate gives submodule closure.

## 4. Interval-alternating word meshes

Suppose first that the old orbit-label subword on `D` is reduced. Split every
old `tau`-orbit at the omitted vertices; each maximal selected run becomes a
new Coxeter label. The resulting split word is reduced, its two-letter
projections are interval-alternating, and its local mesh matrix is exactly the
principal AR matrix `K_DD`.

For an interval-alternating word `Q=(i_1,...,i_m)`, define its inversion roots

```text
beta_r=s_(i_1)...s_(i_(r-1))(alpha_(i_r)).
```

If `Q` is reduced, these are positive. Between two consecutive occurrences of
one label, the reflection telescope is precisely the mesh identity

```text
beta_p+beta_q=sum_(middle positions r) beta_r.
```

At a first occurrence, the boundary defect is a nonzero sum of positive
roots. Root height is therefore a positive right additive function on the
finite word-mesh category. Iyama's theorem makes this mesh category strict,
and its homogeneous mesh resolutions identify

```text
K_Q(t)^(-1)
```

with a graded Hom matrix. It is coefficientwise nonnegative.

Conversely, the first nonreduced position gives a negative cancellation root.
Pairing the corresponding inverse column with the positive root-height vector
forces a negative entry. Hence

```text
Q is reduced
  iff K_Q(1)^(-1)>=0
  iff K_Q(t)^(-1) is coefficientwise nonnegative.        (2)
```

For the full word, `K_R(1)^(-1)=H>=0`, so `(2)` proves that `R` itself is
reduced. For every reduced support `D`, the split-word argument gives

```text
G_D>=0.                                                   (3)
```

## 5. Greedy supports and the off-diagonal sign

It remains to interpret `N_D<=0` in `(1)`. Solving the triangular equation

```text
N_D K_DD=K_(D^c,D)
```

produces a root automaton. Starting at an unused position, a deleted position
applies the corresponding mesh reflection; a kept position zeros its
coordinate; an adjacent coordinate is omitted when its orbit does not meet
the current mesh interval.

Compare this pruned automaton with the honest Coxeter root walk. A
difference-of-products expansion expresses the pruned output as the honest
output minus positive multiples of pruned walks started at each zeroing or
omission event. The correct output formula includes the omission at the
output position itself. At a first Coxeter cancellation all omission terms
vanish: by the two-orbit ladder theorem, a missing adjacent orbit lies wholly
on one side, so its coordinate either never starts or is frozen; a nonzero
frozen coordinate cannot end in a simple root.

At a cancellation position `x` the formula becomes

```text
phi_u(x)=-1-sum_e c_e phi_e(x),       c_e>0.              (4)
```

The triangular equations identify `N_D[u,x]=-phi_u(x)` for unused `u`, and
identify an internal walk with an entry of `G_D`.

Three consequences follow.

1. If `D` is reduced but not greedy-left, strong exchange supplies a
   cancelling unused start. Formula `(4)` forces a positive entry of `N_D`.
2. If `D` is nonreduced and `G_D>=0`, the deletion property supplies an
   internal cancellation. Formula `(4)` again forces a positive entry of
   `N_D`.
3. If `D` is greedy-left and reduced, adjoining any unused position to the
   selected suffix gives a reduced word. Applying `(3)` and block inversion
   gives `N_D<=0`.

Together with `(1)`, these statements prove

```text
D^c quotient-closed  iff  D is greedy-left and reduced.   (5)
```

Applying `(5)` to the opposite algebra reverses the word and gives

```text
D^c submodule-closed iff D is greedy-right and reduced.   (6)
```

## 6. Bruhat formula and bijection

The reduced subwords of the reduced word `R` spell precisely the elements in
the Bruhat interval `[e,w_A]`. Every element `u` has one greedy-left and one
greedy-right support, each with `ell(u)` positions. Equations `(5)` and `(6)`
give the theorem and the bijection. Taking complements converts the deleted
length `ell(u)` into the kept rank `N-ell(u)`.

Disconnected algebras follow by multiplying the component formulas.

## 7. Audit outcome and limits

The complete audit checked the direct-sum convention, right-module
handedness, passage to `A^op`, boundary columns, absence of multiple arrows,
the two ladder orientations, the interval-mesh strictness hypotheses, the
first-cancellation sign, and the missing output term in the event expansion.
No unresolved step remains.

The exact nonhereditary fifteen-object `D5` certificate was rerun and again
produced 492 compatible reduced words and 840 closed sets on each side. That
finite calculation checks conventions but is not used in the proof.

The result remains limited to the representation-directed algebraically
closed case. General representation-finite OP remains open. The proof remains
`proved/agent` until the owner checks it.

## 8. Permanent proof records

- Main proof synthesis:
  `2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`.
- Ladder correction:
  `2026-07-17-170853-opposite-orbit-ladders-exclusion-correction.md`.
- Event-expansion correction:
  `2026-07-17-171410-event-expansion-output-index-correction.md`.
- Complete independent audit and reproof:
  `2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`.
- Exact fixed-control computation:
  `results/op-invariance/representation_directed_d5_bruhat_control.md`.

Some intermediate phase notes cited an ignored scratch directory that is no
longer present. The complete audit rederives the affected arguments and is the
permanent evidence to use in place of those scratch paths.

## Proposed ledger changes

- Add this self-contained synthesis as an owner-readable entry point to claim
  124, subordinate to the detailed audit note.
- Retain `proved/agent` and the exact algebraically closed
  representation-directed scope.
- Add no new open gap or opportunity to the theorem package.
