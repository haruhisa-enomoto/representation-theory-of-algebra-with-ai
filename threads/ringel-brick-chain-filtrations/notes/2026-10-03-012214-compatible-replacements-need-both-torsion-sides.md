# Compatible replacements need both torsion sides

Date: 2026-10-03T01:22:14+09:00
Agent: Codex (Astra, high)
Status: proved/agent and focused constructing-agent self-check.
Not independently audited or owner-checked. No publication novelty is
certified for the criterion or the example.

## Outcome and dependency boundary

The preceding canonical quotient still has the stated exact same-M
realization, and no finite brick sum realizes its kernel, even with
arbitrary finite multiplicities and over an arbitrary field.

The proposed torsion-generator replacement condition remains sufficient,
but is NOT necessary and is not universally available for canonical
quotients. The opposite algebra of that SAME example gives a canonical,
module-realizable quotient retaining DB for which no compatible X
satisfies tors(X)=tors(DB).

A duality-balanced sufficient criterion is proved below: for each
retained brick one may use either a compatible torsion generator or
a compatible torsion-free generator, with the side chosen separately.
The conclusion includes actual inclusion order, not only fibers.
Universal existence of such mixed choices is OPEN.

This work uses the explicit Claim 29 example, the standard
retained-irreducible description of finite complete quotients, and
ordinary torsion-pair duality. It does not assume the refuted internal
label closure or a new general realization theorem.

## Focused self-check of the preceding example

Use A, M, B and q=Q(M) from
[the non-brick test construction](2026-10-03-005256-canonical-quotients-can-require-nonbrick-tests.md).
Thus A has x:a->b, y,z:b->a, t:b->b and
yx=xz=ty=tz=t^2=0. Its retained bricks are

    Sa,Sb,Dy,Dz,B,E,

and its only merge in the ten-element source shadow is 1~5, the
Cx-labelled edge. The realization is

    N=M direct-sum Sa direct-sum Sb direct-sum Dy direct-sum Dz direct-sum E.

### Multiplicities and bricks outside the finite certificate

Any brick D occurring as a summand in a putative realization must
be retained: its own canonical D-cover changes its torsion part
from zero to D. A contracted D-cover cannot be hidden by other
direct summands, since projection onto that summand recovers the
difference. Hence no brick outside the six retained isomorphism
classes can occur.

B cannot occur either, since its part changes on 1~5. The other five
bricks are constant on the retained B-cover 18<50. Additivity gives

    t_T(direct-sum_i D_i^(n_i))
        = direct-sum_i t_T(D_i)^(n_i)

for every choice of nonnegative FINITE integers n_i. Thus every such
brick sum also identifies 18 and 50, contrary to q. This is not a
bounded-support search. Isomorphisms of the whole module transport
torsion parts and do not evade the fixed-summand projections.

### Same-M realization and the order

Each summand of N is constant on q-fibers. The five brick summands
give their own full-membership tests; tors(M)=tors(B) gives the
sixth test. Equality of parts therefore detects the entire retained
set. If the parts at T are included in the parts at U, every retained
brick in T is in U, so q(T)<=q(U). Conversely q(T)<=q(U) implies
q(T meet U)=q(T); constancy and monotonicity give
t_T(N)=t_(T meet U)(N)<=t_U(N). This explicitly proves order reflection
and preservation without assuming equality of kernels is enough.

### Field scope

The explicit submodule list of M is valid over every field. All
fifteen subquotient representatives have partial-permutation matrices,
so their Hom equations are coordinate equalities or coordinate-zero
conditions, with field-independent rank. The seven bricks have
endomorphism ring k. The remaining representatives have either a
nonzero square-zero endomorphism or the displayed direct-sum
decomposition, so they do not become bricks with a larger division
endomorphism ring over a nonsplitting field.

The original QQ, GF(2), GF(5) calculations support these statements;
they do not by themselves prove the arbitrary-field scope. The
symbolic argument does. No gap was found in this focused self-check.
It remains a constructing-agent check, not independent verification.

## A compatible torsion-free generator of B cannot exist

Write F(X) for the smallest torsion-free class containing X.

**Proposition.** There is no q-compatible finite A-module Y with
F(Y)=F(B). In fact, every q-compatible Y in F(B) has injective
y-action, whereas B does not.

The recorded matrices give

    Hom(Sb,B)=0,    Hom(Dz,B)=0.

Both right Hom-orthogonals are closed under submodules and extensions,
so every Y in F(B) satisfies Hom(Sb,Y)=Hom(Dz,Y)=0.

The relations ty=tz=t^2=0 imply that the image of t on Y is a
submodule which is a sum of copies of Sb. Hence Hom(Sb,Y)=0 gives
Yt=0. Such Y is a module over A_0=A/(t), the earlier eight-dimensional
algebra.

Compatibility identifies the Y-parts for tors_A(Sa) and tors_A(Cx),
since their shadows are 1 and 5. On A_0-modules these torsion parts
are those for tors_(A_0)(Sa) and tors_(A_0)(Cx). To justify the
restriction: tors(X)=Filt(Fac X), and any filtration of an
A_0-module has A_0-subquotients; thus the generated torsion class
intersects mod A_0 in the generated torsion class over A_0.

As proved in the old example,

    tors_(A_0)(Sa)=add(Sa),
    tors_(A_0)(Cx)=Fac(P_a^0).

The latter radical is the trace Y e_a A_0. Equality with the former
forces Yx=0. This uses the OLD projective P_a^0 only after restricting
to A_0; it does not assert the false identity over the enlarged algebra.

Now let v be in the kernel of y:Y_b->Y_a. Since x and t act as zero,
the assignments

    Dz at b: 1 |-> v,
    Dz at a: 1 |-> v z

define an A-module map Dz->Y. Hom(Dz,Y)=0 therefore forces v=0.
Thus y is injective on Y.

The class of representations with injective y-action is closed under
submodules and extensions, by the vertexwise exact sequences.
Consequently F(Y) also consists of such modules. But y on B has
rank one on a two-dimensional b-space, so B is not in F(Y).
This contradicts F(Y)=F(B) and proves the proposition for every
field and every finite dimension of Y.

This is a global module-theoretic obstruction, not a failure to find
a representative among the fifteen recorded modules.

## Duality refutes universal torsion-generator replacement

Let D be k-linear duality. It gives an order-reversing correspondence

    tors A -> tors A-op,   T |-> D(T-perp),

and

    t_(D(T-perp))(DX) = D(X/t_T(X)).

Thus Q(DM) is Q(M) with opposite order. DN realizes Q(DM) exactly;
DB is retained. If a compatible X over A-op satisfied
tors(X)=tors(DB), then Y=DX would be q-compatible with F(Y)=F(B),
contradicting the proposition.

Therefore the earlier one-sided replacement criterion is not
necessary even for a canonical quotient already realized by a
completion of the same module. The criterion itself is still a
correct sufficient statement; only universal availability is refuted.

There is an explicit failure of the natural approximation candidate.
Put m_B=left-perp(B). Its shadow is 18. The saved parts give

    N/t_(m_B)(N) = B direct-sum Dy direct-sum Sa^2.

Hence

    t_(tors(DB))(DN) = D(B direct-sum Dy direct-sum Sa^2).

This is a solid submodule of an EXACT realization, generates tors(DB),
and is not compatible: its B component changes on the contracted
Cx fiber. Thus even taking a torsion part of a realizing module
does not automatically produce a compatible replacement.
The obstruction is stronger than the failure for an arbitrary
compatible module.

## Separation using a retained brick that is full on one side and zero on the other

The following lemma is a short consequence of standard retained-
irreducible facts, not a newly claimed piece of lattice machinery.

Let q:tors A->Q be a finite complete quotient. If q(T) is not below
q(U), there is a retained brick B such that

    B in T,       B in U-perp.                             (1)

To prove it, choose a minimal element j<=q(T) not below q(U) in Q.
Then j is join-irreducible and its predecessor j_* is below q(U).
The retained-brick correspondence gives j=q(tors(B)) and
j_*=q(tors(B)*). Write Ubar for the greatest element of the q(U)-fiber.
Minimum-fiber and maximum-fiber properties give

    tors(B)<=T,      tors(B)*<=Ubar,      B not in Ubar.

If some object of Ubar mapped nontrivially to B, its nonzero image I
would lie in Ubar. Every proper quotient of a brick B belongs to
tors(B)*=tors(B) intersect left-perp(B): a nonzero map from a proper
quotient back to B would give a noninvertible nonzero endomorphism
of B. Therefore B/I belongs to Ubar as well, forcing B into Ubar
by extension closure, a contradiction. Thus Hom(Ubar,B)=0, proving
(1).

The retained-irreducible and fiber facts are recorded with proofs in
[the finite-quotient note](2026-10-02-205737-finite-quotient-realization-criterion.md)
and sourced there to DIRRT, arXiv:1711.01785v4,
Lemma quotcomp and Theorems 3.3--3.4. The argument uses no
tau-tilting-finiteness assumption on A.

## A duality-balanced sufficient realization criterion

**Proposition.** For every retained brick B of a finite complete
quotient q, suppose one can choose a q-compatible finite module X_B
satisfying at least one of

    tors(X_B)=tors(B),       or       F(X_B)=F(B).

The side may vary with B. Then the finite sum of the X_B realizes
q with actual inclusion order. Any q-compatible M may be appended
without changing the quotient.

Compatibility makes the observation constant on each q-fiber.
For order reflection take q(T) not below q(U) and B as in (1).

If tors(X_B)=tors(B), its T-part is full and its U-part is not full.
If F(X_B)=F(B), its U-part is zero and its T-part is nonzero.
In either case t_T(X_B) is not included in t_U(X_B). Thus the
whole observation reflects order. Order preservation follows by
the T meet U argument used in the self-check. The observation
therefore has exactly q's fibers and quotient lattice order.

An arbitrary generator of tors(B) only reproduces the FULL-status
predicate; a generator of F(B) only reproduces the ZERO-status
predicate. Neither equality controls intermediate torsion parts.
Compatibility is the additional condition which ensures that the
module does not split a quotient fiber. The example's B itself is
the simplest demonstration of why this extra condition matters.

The original example has a torsion-side substitute M for B but no
torsion-free-side substitute. Its dual has the reverse property.
Thus the side distinction is substantive. There is no claim here
that every canonical quotient admits mixed choices, or that the
mixed criterion is necessary for realization.

## Relation to approximations and torsion reduction

The torsion inclusion t_T(X)->X is the standard minimal right
T-approximation; the torsion-free projection is its left-approximation
counterpart. This is recalled explicitly in Buan--Hanson,
*tau-perpendicular wide subcategories*, arXiv:2107.01141v3,
local source/BuanHanson_final.tex lines 220--231.

The approximation property controls factorization of maps from T.
It does not control equality of torsion parts for two OTHER torsion
classes identified by q. The explicit approximation of DN above
exhibits that gap, so existence of standard torsion approximations
cannot be used as a proof of compatible-replacement existence.

Nor is the class of compatible modules automatically a wide
subcategory. In the example Dy and Dz are compatible, while their
extension B in

    0 -> Dy -> B -> Dz -> 0

is not. The class is additive and summand-closed, but need not even
be extension-closed. The solid-quotient counterexample gives a
separate failure of cokernel closure.

Jasso's tau-tilting reduction concerns wide tau-perpendicular
categories attached to support tau-rigid objects. Buan--Hanson
Definition labelled def:jassoWide and Theorem labelled thm:rank,
local source lines 334--349,
state these hypotheses and the resulting functorially finite wide
category, citing Jasso Theorem 3.8 and DIRRT Theorems 4.12, 4.16.
Those hypotheses and that exact structure do not follow from
q-compatibility. Reduction may help under additional verified
hypotheses, but is not a general replacement construction here.
No claimed novelty relies on identifying the present condition
with an existing reduction theorem.

## Evidence and mathematical assessment

The new verifier reads the pinned existing QPA certificate. It checks
the original and dual observations on all 100 pairs, the componentwise
identity excluding arbitrary finite brick multiplicities, and the
explicit incompatible approximation. It also checks retained full/zero
separation and all 64 choices of side for the six retained labels
(6400 order pairs). The impossibility for all possible generators
is proved above, not inferred from these finite checks.

Script:
experiments/ringel-brick-chain-filtrations/compatible_replacement_duality.py

Result:
results/ringel-brick-chain-filtrations/compatible_replacement_duality.md

Ignored certificate:
data/ringel-brick-chain-filtrations/compatible_replacement_duality.json

The strongest general statement obtained in this cycle is a
duality-balanced sufficient representability criterion with an
actual-order proof. A clean general construction for canonical
quotients has NOT emerged. The line has produced structural
obstructions to brick-only, one-sided-generator and naive-approximation
proofs; it is not just a list of small numerical exceptions.

One further focused question remains worthwhile: can the mixed
criterion always be met for a canonical quotient, using compatible
modules built from the original observation? This should be pursued
as a module-theoretic existence question, not by increasing length
bounds. If no mechanism survives that test, the appropriate next
move is to preserve these distinctions and pivot, rather than
extend a catalogue of examples. The present record does not assert
necessity or universal availability of the mixed criterion.

## Canonical implications

Keep Claim 29's original example and its field scope. Add the dual
obstruction: canonical module realization does not require, and does
not guarantee, a compatible generator for each retained tors(B).
Retire universal one-sided replacement alongside the already-refuted
internal-label closure route. Record the mixed sufficient criterion
and the precise approximation failure in the ledger; maintain the
agent-proof and independent-audit distinction.
