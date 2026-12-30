# AR descent for extension middle terms

Date: 2026-09-16T09:57:41+09:00
Agent: /root
Status: proved/agent for the reduction and sufficient lifting criteria;
general AR-only realization remains open.

## Setting and result

Let A be any representation-finite finite-dimensional algebra over an
algebraically closed field k. Let U be a finite module and V a
nonprojective indecomposable. Write its almost split sequence as

```text
α: 0→τV --i→ B --b→ V→0,             B=θV.
```

For a prospective nonsplit middle E define

```text
δ(T)=dim Hom(T,U)+dim Hom(T,V)−dim Hom(T,E),
E′=E⊕τV,
δ′(T)=dim Hom(T,U)+dim Hom(T,B)−dim Hom(T,E′).
```

Then `δ′=δ−e_V`, where e_V is one at V and zero at other
indecomposables. There is a general necessary descent:

```text
0→U→E→V→0 nonsplit
       implies
0→U→E⊕τV→B→0.
```

More precisely, a nonsplit extension with middle E exists if and only
if some class η∈Ext¹(B,U) with middle E⊕τV lies in

```text
im b* = ker(i*:Ext¹(B,U)→Ext¹(τV,U)).                 (1)
```

Condition (1) is an exact reduction, not by itself an AR-only algorithm:
it retains an incidence condition on an extension stratum. Two sufficient
conditions remove that incidence problem and give an exact AR-computable
reduction to the existence of the smaller-defect extension:

```text
(a) dim Ext¹(B,U) = dim Ext¹(V,U) − [U:τV];

(b) δ′(τV)=0.
```

Here [U:τV] is the indecomposable summand multiplicity. If either holds,
then for E≇U⊕V,

```text
E is a middle for (U,V)
  iff E⊕τV is a middle for (U,B).                       (2)
```

No standardness or rigidity assumption is used. All terms in (a) and (b)
are computable from the marked AR quiver by the existing Hom and stable
Hom ladders. Unlike the injective/projective completions, the descent
removes exactly one simple from the defect.

## Proof of descent and the defect identity

Let `0→U→E --p→ V→0` be nonsplit. The map p is not a retraction.
The right almost split property gives h:E→B with bh=p. Form its
pullback along b. Projection of the pullback to E has kernel τV and
the section `e↦(e,h(e))`. Consequently the pullback middle is
E⊕τV. Projection to B gives the descended extension.

Applying Hom(T,−) to α gives

```text
h_(τV)+h_V−h_B=e_V.
```

The quotient at V is End(V)/rad End(V)=k; at all other
indecomposables it is zero. Substitution gives δ′=δ−e_V. In particular
the total defect length decreases by one. A nonsplit extension must have
δ(V)≥1, so the descended defect is nonnegative.

## Proof of the lifting assertion, including the split exception

The long exact sequence obtained by applying Hom(−,U) to α proves
im b*=ker i*. Thus a class η satisfying (1) has a preimage ξ.
If η is nonzero, ξ is nonzero. Since V is indecomposable, its
epimorphism is not a retraction. The preceding pullback argument then
identifies its middle M by

```text
M⊕τV ≅ E⊕τV,
```

and Krull–Schmidt cancellation gives M≅E.

If η is zero, its middle is U⊕B, so E⊕τV≅U⊕B. The AR middle B
does not contain τV: otherwise a component of its left minimal almost
split map would be an irreducible endomorphism of τV. No such
endomorphism exists in a module category of finite-length modules.
Indeed a noninvertible endomorphism of an indecomposable factors through
its proper image, with neither factor split in the direction required
for irreducibility.

It follows that U contains τV. Write U=τV⊕U₀. Cancellation gives
E≅B⊕U₀. The direct sum of α with `0→U₀→U₀→0→0` is the required
nonsplit extension. This also handles arbitrary multiplicity of τV in U.
Thus existence of η in (1) is sufficient even when the available η is
split. Necessity follows from the pullback construction.

## The two numerical lifting criteria

In the same long exact sequence, the kernel of b* is the image of

```text
Hom(τV,U) → Ext¹(V,U),             f ↦ f_*α.
```

The left almost split property says that its kernel is exactly the
categorical radical rad(τV,U). Therefore

```text
dim ker b* = dim Hom(τV,U)/rad(τV,U) = [U:τV],
dim im b*  = dim Ext¹(V,U) − [U:τV].                  (3)
```

Criterion (a) is precisely surjectivity of b*. Every extension with
middle E⊕τV then lies in the required image, proving (2).

For criterion (b), take any η with that middle. Its connecting map

```text
Hom(τV,B) → Ext¹(τV,U),             f ↦ f*η
```

has rank δ′(τV). If that number is zero, it annihilates i in
particular, so η lies in ker i*. The lifting assertion again gives (2).
The easily computed condition Ext¹(τV,U)=0 implies (a), but (3) is
the more precise test.

These criteria identify cases where existence of a descended middle
suffices. They do not replace the class-dependent condition (1) in
the remaining cases.

## General algorithmic use and its limit

Enumerate the bounded necessary middle candidates from H, as in the
existing reconstruction theorem, and handle U⊕V separately. For every
other candidate apply the following operations.

1. Replace `(U,E,V)` by `(U,E⊕τV,B)` and δ by δ−e_V.
2. Apply the general necessary tests, including quotient-flat and
   completion-flat conditions, to the descended triple. Failure rejects
   the original candidate.
3. If a descended middle is certified and (a) or (b) holds, certify the
   original middle by (2).

The flat theorem applies to the possibly decomposable B. In particular,
its realized flat with a unique surviving candidate can certify this
descended middle even when the original flat was ambiguous. Projective
summands of B can be removed exactly: if B=P⊕B₀ with P projective,
existence requires E⊕τV=P⊕F and is equivalent to existence of
`0→U→F→B₀→0`.

There is also a necessary descent for arbitrary right endpoints. For
a chosen indecomposable summand T of the right endpoint, the projection
of the epimorphism to T either splits or factors through its AR map.
In the first case a split identity summand can be cancelled from the
short exact sequence; in the second, replacing that endpoint summand
by θT replaces the middle by its sum with τT and removes e_T from
the defect. A projective T always belongs to the first case. Thus every
actual sequence admits a finite descent to a split sequence: an AR move
strictly decreases total defect, and between such moves identity
cancellations strictly decrease module length. Formal cancellation of
a common summand is only a branch in this necessary search; it is not
automatically valid for an arbitrary chosen sequence.

This does not prove the converse for a formal path of object triples.
For a decomposable right endpoint, a lifted sequence can split off the
chosen endpoint summand and yield a different middle. Even with V
indecomposable, outside (a) and (b) it remains necessary to show that
the stratum

```text
{η∈Ext¹(B,U): middle(η)≅E⊕τV}
```

meets the particular linear subspace im b*. Knowing its defect support
or knowing that it is nonempty does not establish this intersection.
Replacing that incidence problem by a general AR-only test is the current
unresolved step. It is not legitimate to declare independent existence
of the descended extension sufficient without a lifting argument.

## Sources and canonical implications

The proof uses the defining factorization properties of almost split
sequences, pullbacks, Hom/Ext exactness and Krull–Schmidt cancellation.
Iyama, *The relationship between homological properties and
representation theoretic realization of artin algebras*, arXiv
math/0307392v1, local source
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 383–418,
records the τ-sequence conventions, module-category example, quotients,
and ladder framework. The AR-only Ext calculation and flat criteria are
the previously audited inputs in claims 7 and 9. No assertion of
literature novelty is made for the elementary pullback observation.

The owner has redirected the investigation to general representation-finite
algebras over an algebraically closed field and explicitly rejected further
algebra-specific checking as the intended work. Record this general AR
descent and its conditional reversibility, retain the unrestricted
realization problem as open, and focus subsequent work on the AR lifting
incidence condition rather than additional benchmark families.
