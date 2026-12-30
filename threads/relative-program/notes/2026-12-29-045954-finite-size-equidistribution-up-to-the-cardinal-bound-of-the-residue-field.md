# Finite-size equidistribution up to the cardinal bound of the residue field

Date: 2026-12-29T04:59:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## Statement

Let C be essentially small and idempotent-complete, extriangulated
and Hom-finite over a commutative Artinian ring R, with R-bilinear
extensions, enough projectives and injectives, and AR–Serre duality
as in the full-hull theorem.
Write Q for closure under targets of deflations, S for closure
under sources of inflations, and H for the smallest subcategory
closed both ways. Count full replete additive subcategories by
their numbers of indecomposable isomorphism classes. Include the
closure conditions arising from zero.

**Theorem.** Suppose that for each local factor of R with residue
field k, the corresponding factor of C has at most

    κ = max(ℵ₀, |k|)

indecomposable types. Then for **every finite n ≥ 0** the number
of Q-closed families of size n equals the number of S-closed
families of size n.

In particular the conclusion holds for exact categories under
the stated hypotheses with a projective generator or an injective
cogenerator. Only one of these two finiteness conditions is needed
in the exact case.

There is also an assertion without a cardinality bound, stated
over a local base. For each finite n let aₙ,bₙ be the two counts.
Then

    min(aₙ,κ) = min(bₙ,κ).

If a hull occurs on just one side with a finite input of size n,
the opposite side has κ distinct labels, any subset of which gives
a closed family together with the objects forced on that side by
zero. In particular both counts are at least κ at that size
whenever the side with that input is the larger one.

## 1. A family in the opposite direction

Suppose R is local. Put Z=Q(0) and Z′=S(0). The partial suspension
matches them by [the size-one argument](2026-12-27-165731-closed-singletons-and-simple-objects.md).
If their common size is infinite there are no finite families.
Otherwise denote that size by r.

Let T be finite Q-closed with H(T) not functorially finite.
Take a projective p deflating onto a generator of T, and put

    A = T/[Z],       W = D Hom_C(p,−)|T,

where A is viewed as a category of projectives and D is Artin
duality. By [the reduction by Z](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md),
W is a sincere contravariant module on A and its left
Hom-perpendicular is noncompact. In particular |T|>r.

After passing to the residue algebra and the central socle of W
this remains true by [central reduction, §5](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#5-passing-through-the-central-radical).
Apply [the missing-weight theorem](2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md) to the full cone of
this reduced module. The [splitting and descent theorem](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
gives κ nonisomorphic indecomposable two-term projective complexes
fᵢ over A evaluating injectively on W. Every triangle among
two-term complexes evaluating injectively on W with middle a sum
of the fᵢ splits. This includes the lifting back to R.

Now use [minimal lifts and the diagonal argument](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).
Its proof works over the Artinian base by the descent theorem, §6.
There are κ distinct indecomposable types Xᵢ in H(T) outside Z′
such that

    add(Z′, Xᵢ for i in J)

is S-closed for every subset J. The size conclusion uses finite
fibers of the passage from complexes to objects, so it holds for
singular cardinals too. By taking subsets of any given positive
finite size we obtain at least κ families at **every** finite
size greater than r on that side. Duality gives the reverse
assertion starting from S.

## 2. Comparing the totals

In each functorially finite hull the finite counts agree at every
size by the full-hull theorem.
These matchings can be taken together since the hull of a family
is unique. By [the torsion class test](2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md)
a hull with finite inputs on both sides is always of this kind.

If aₙ>bₙ there must be a Q-closed T of size n with a hull that
is not functorially finite. By §1, bₙ≥κ. The reverse inequality
of the counts gives the dual conclusion. This proves the
truncated equality. Under the cardinality bound neither count
can exceed κ since only finite subsets are being counted, so
strict inequality is impossible.

In fact it suffices that the collections of inputs with hulls
that are not functorially finite have cardinal at most κ on
both sides at the size considered. In a strict discrepancy the
matched part is at most the smaller count, which is already
infinite and at least κ.

## 3. Exact categories and the base

In an exact category with a projective generator P, Hom_C(P,−)
embeds C fully faithfully in the finite modules over End_C(P).
For clarity, for each X take a deflation P₀→X and a deflation
P₁ onto its kernel with P₀,P₁ in add P. Evaluation gives a module
presentation. A module map from this presentation to Hom_C(P,Y)
gives a map P₀→Y killing P₁→P₀. Since P₁ deflates onto the kernel
and deflations are epic, it kills the kernel and descends uniquely
to X. Faithfulness also follows from P₀→X epic. There are at
most κ isoclasses of finite modules over this Artin algebra over
a local base, by finite presentations and the cardinal bound κ
on each Hom group. Dualize for the injective version.

For general R split the central idempotents of its local factors,
as in [the descent argument, §6](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting).
Off-diagonal Hom and extension groups vanish. The AR hypotheses
pass to each factor, as does either finite generation condition.
The full counts are the convolution of the local counts, proving
the asserted equality.

## Scope

The theorem compares total counts. Even for exact categories with
both generators the [relative Kronecker example](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md)
rules out a general hull-preserving bijection. The argument in §3
uses epimorphic deflations in the exact case. In the general
extriangulated case the cardinal bound in the first assertion is
an explicit hypothesis. For a local base and no such bound, any
strict discrepancy must be between infinite cardinals with the
larger count strictly greater than κ.
