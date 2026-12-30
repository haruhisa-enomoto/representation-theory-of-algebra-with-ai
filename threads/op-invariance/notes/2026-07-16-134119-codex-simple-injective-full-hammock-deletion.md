Date: 2026-07-16T13:41:19+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: valid-mesh-reciprocity, one-point-extension, literature

# A simple injective deletes a full composition hammock, not one AR vertex

## Outcome

The mark in the simple-injective sink recurrence has a canonical
representation-theoretic meaning.  Let `A` be basic representation-directed
over an algebraically closed field, let `S=S_i` be a simple injective, and let
`e=e_i`.  Then

```text
R_S={X in ind A : Hom_A(X,S) != 0}
   ={X in ind A : [X:S] != 0}.                              (0.1)
```

Thus `R_S` is the full composition-factor hammock of `S`, with endpoints
`P_i` and `I_i=S`.  Its complement is not an ad hoc residual set:

```text
ind(A/AeA)=ind A - R_S.                                    (0.2)
```

Consequently the marked term in the matrix sink recurrence is exactly the OP
polynomial of the smaller representation-directed algebra `A/AeA`.  In the
kept-size grading, if

```text
Q_S^+(q)=sum q^|E| over E subset ind A-{S}
          with add(E union {S}) quotient-closed in mod A,

S_S^0(q)=sum q^|E| over E subset ind A-{S}
          with add E submodule-closed in mod A,
```

then the exact source-deletion equations are

```text
R_Q(A;q)=R_Q(A/AeA;q)+q Q_S^+(q),
R_S(A;q)=(1+q) S_S^0(q).                                   (0.3)
```

This replaces the invalid induction on single AR vertices by a structural
induction on simple vertices.  The local object which has to be transported is
the entire finite hammock `R_S`, together with its interface to
`mod(A/AeA)`.  Ringel--Vossieck identify this hammock purely combinatorially
with the AR quiver of the category of spaces over a finite representation-finite
poset.  Thus the framed residual is a one-point-extension/poset-space transfer
problem, not an unmarked smaller translation quiver.

This does not prove OP: after applying OP inductively to `A/AeA`, the remaining
identity in (0.3) is still the full-hammock interface identity.  The point is
that the frame is now canonical and indecomposable-number-free.

## 1. The Hom mark is the composition-factor hammock

Because `S` is injective, `Hom_A(-,S)` is exact.  Since the field is
algebraically closed and `A` is basic,

```text
dim Hom_A(S_j,S)=delta_(ij)
```

on simple modules.  Additivity on a composition series therefore gives

```text
dim Hom_A(X,S)=[X:S]                                      (1.1)
```

for every finite-dimensional `A`-module `X`.  This proves (0.1).

An `A`-module is naturally an `A/AeA`-module exactly when `e` acts by zero,
equivalently when it has no composition factor `S_i`.  Hence (0.2) follows.
The quotient algebra remains representation-finite and directed: its
indecomposable modules form a subset of `ind A`, so an oriented cycle among
them would already be an oriented cycle for `A`.

This also identifies the matrix mark from
`2026-07-16-130852-codex-marked-sink-recurrence-and-gale-sign-audit.md`.
There it was

```text
R_S={X != S : Hom_A(X,S) != 0}=supp(H(-,S))-{S}.            (1.2)
```

Equation (1.1) says that it is the nontrivial part of the usual simple
composition hammock.

## 2. Quotient-closed subcategories omitting `S`

Let `C` be quotient-closed in `mod A` and suppose `S` is not in `C`.  If some
`X in C` had `[X:S]>0`, then (1.1) would give a nonzero map `X -> S`.  Since
`S` is simple, this map is epic, forcing `S in C`, a contradiction.  Thus

```text
C subset mod(A/AeA).                                      (2.1)
```

Conversely, a quotient in `mod A` of a module annihilated by `AeA` is again
annihilated by `AeA`.  Hence an additive subcategory of `mod(A/AeA)` is
quotient-closed there if and only if it is quotient-closed in `mod A`.
Therefore

```text
{Q-closed subcategories of mod A omitting S}
  ={Q-closed subcategories of mod(A/AeA)}.                 (2.2)
```

The first equation in (0.3) is now just the partition according as `S` is
omitted or retained.  In the deleted-size version, (2.2) is precisely the
old condition that the entire marked set (1.2), rather than only `S`, must be
deleted.

## 3. Adding the simple injective is free on the submodule side

Let `X` have no direct summand isomorphic to `S`, and let

```text
N -> X direct-sum S^m                                    (3.1)
```

be a monomorphism.  For one copy of `S`, either `N intersect S=0`, in which
case projection embeds `N` into `X`, or `N intersect S=S`.  In the latter
case the inclusion `S -> N` splits because `S` is injective, leaving a
submodule of `X`.  Iteration over `m` shows that every indecomposable summand
of `N` is either `S` or isomorphic to a submodule of `X`.

It follows that for every `E subset ind A-{S}`,

```text
add E is submodule-closed
 iff add(E union {S}) is submodule-closed.                 (3.2)
```

This proves the second equation in (0.3).

## 4. The classical full-hammock model

Ringel--Vossieck prove the exact structure needed to interpret (0.1)
combinatorially.  For a directed algebra and a simple `S_i` with projective
cover `P_i`, let `M_i` be the modules with no `S_i` composition factor and
let `H_i` be the full AR subquiver on the other indecomposables.  They prove

```text
Hom(P_i, mod A) = mod A/[M_i]  equivalent to  E(S_i),
H_i = AR(E(S_i)),                                           (4.1)
```

where `E(S_i)` is the category of spaces over a finite poset `S_i`; for
representation-finite `A`, this poset is representation-finite and `H_i` is
a finite hammock.  Its hammock function is

```text
h_i(X)=dim Hom(P_i,X)=[X:S_i].                              (4.2)
```

The local primary source is Ringel--Vossieck, *Hammocks*,
`references/derived/hammock-axioms/text/ringel-vossieck-hammocks.txt`:
the overview and poset-space realization are at lines 10--24 and 145--181;
the nondegenerate source/sink composition pairing is at lines 188--217; and
the application to a simple of a directed algebra, including (4.1)--(4.2),
is at lines 1115--1225.  In particular, the source is `P_i`, the sink is
`I_i`, finite hammock reversal has the same hammock function, and the whole
frame is recoverable from a representation-finite poset.

This source confirms why deleting only the AR sink is categorically wrong.
The algebra deletion `A -> A/AeA` removes the full support of (4.2).  What
remains to prove is a transfer identity coupling the poset-space hammock to
the quotient algebra along their common approximation interface.

## 5. Exact remaining transfer target

Suppose OP is known for `B=A/AeA`.  Substituting
`R_Q(B;q)=R_S(B;q)` into (0.3) reduces OP for `A` to

```text
R_S(B;q)+q Q_S^+(q)=(1+q)S_S^0(q).                         (5.1)
```

This is not being counted as a reduction in strength by itself: (5.1) is
exactly the remaining source-extension case.  It does, however, specify the
new mechanism which a proof must expose:

1. use the full finite hammock `H_i`, not a sequence indexed by the total
   number of indecomposables;
2. carry the outside closed state in `mod B` as interface data;
3. reverse the poset-space hammock by its source/sink composition pairing;
4. prove the weighted `(1+q)` boundary equation (5.1).

The targeted fixed-control probe in scratch showed that applying ordinary
`Sub`-closure to a capped Q-state does land on the S-side, but its fibers are
large and the identity (5.1) does not hold fiberwise, already on hereditary
`A_3`.  Thus the outside interface cannot be collapsed to a scalar closure
target.  This agrees with the earlier exact common-core fiber obstruction;
the required transfer has to retain the poset-space approximation map (or an
equivalent radical-layer window), not merely its support.

Correctness status:

- (0.1)--(0.3) and the source-deletion proof are `proved/agent`;
- the Ringel--Vossieck hammock/poset-space statements are
  `proved/literature` in the exact directed, algebraically closed scope above;
- (5.1) remains open and OP remains open.

## Proposed ledger changes

1. Refine the marked-sink claim: the Hom mark of a simple injective is the
   entire simple composition hammock, and its complement is
   `ind(A/AeA)`.
2. Record the exact kept-grading source-deletion equations (0.3).
3. Replace single-vertex framed induction by structural induction on simple
   vertices with the Ringel--Vossieck finite-poset hammock as the transfer
   block; keep the full outside approximation interface.
4. Record that scalar `Sub`-closure fibers do not localize (5.1); no
   state-counting-by-number-of-indecomposables route is reopened.
