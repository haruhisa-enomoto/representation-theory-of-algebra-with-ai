# The first stationary step of the Gabriel filtration

Date: 2026-12-22T10:11:34+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use [D⁰=0 and 𝒢(α)=𝒢/D^α](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md), so a
stationary step α means that 𝒢(α) has no simple objects.
Let A be finite-dimensional E-finite over a field k,
t a torsion class in mod A, h_t its small HRS heart in
degrees −1,0 and H_t=Ind h_t. Let

    𝒢=Ind(h_t/S),     S any Serre subcategory of h_t,
    κ=|k|^ℵ₀,          μ=max(ℵ₀,|k|).

## The dichotomy

There are two cases.

* If every simple of 𝒢 is finitely presented, 𝒢 is
  equivalent to the modules over a finite-dimensional
  algebra, and 𝒢(1)=0.
* Otherwise every 𝒢(α) for α countable, including zero,
  has **exactly κ simple types**. For α>0 it contains
  the module categories of all algebras of at most
  countable dimension over the center field L of any
  chosen surviving family, by full exact embeddings
  closed under subquotients. The stationary quotient is
  nonzero. When k is **countable or algebraically closed**
  the first stationary step is **exactly ω₁**. For arbitrary
  k it is at most the successor cardinal μ⁺.

In particular at S=0 the second case occurs exactly at
the torsion classes which are not functorially finite.
None of the categories in the second case has a Gabriel
dimension, since stationarity does not exhaust the category.
This concerns localizing subcategories of the **large**
heart, distinct from the length filtration by Serre
subcategories of the small heart.

The first stationary step and nonexhaustion assertions in
the second case also hold for the hereditary category
B_s(t) of the surviving infinite family, with the same
field hypotheses. In any localizing quotient of any of
these categories there are at most κ simple types and
their endomorphism division rings have cardinality at most
μ. In the second case at each nonzero countable step
one may obtain κ simple types with any one prescribed
division endomorphism algebra of at most countable
dimension over L with L in the center. At zero the
same multiplicity holds for locally finite-dimensional
division algebras of this kind.

## Lower bounds and the length case

If a family survives, use [realization at every countable
step](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md) and [observable persistence](2026-12-22-101022-observable-persistence-after-every-gabriel-step.md).
For the simple count at nonzero countable steps one can
use B the free L-algebra on countably many generators
and all one-dimensional characters. More generally,
tensor B with the opposite of the prescribed division
algebra and use the characters on B and the regular
module on that opposite algebra. The character values
in the center distinguish these simples.

For the same multiplicities at step zero one may work
inside U_L-Mod using the following standard type of
direct limit. Take tensor powers of the matrix algebra
of size two over the field, with the unital inclusions,
and tensor their union with the opposite of the prescribed
division algebra. This is still locally finite-dimensional
and of at most countable dimension provided the division
algebra itself is locally finite-dimensional. Use the
same simple column at stage n with coefficients in
the opposite division algebra and embed into the next
by tensoring with (1,c_n) for an arbitrary sequence of
scalars c_n∈L. The limit is simple since each stage
column is simple there. An endomorphism is determined
by the image of the initial vector, represented already
at some finite stage. The projections to the specified
lines fix that image in all earlier tensor factors,
so it is the same vector with a right coefficient.
This gives the prescribed endomorphism division ring.
A nonzero map between limits forces eventual equality
of all the lines: at every later stage the corresponding
line projection must fix the nonzero image of the initial
vector. There are κ sequences distinct even up to eventual
equality, by repeating every entry infinitely often.
Use the [matrix realization](2026-12-22-100614-realizing-an-abelian-category-inside-one-union-of-matrix-algebras.md) to include
these modules in U_L-Mod. Thus the count is attained
at zero as well, with **local finite dimensionality
required** for prescribed division algebras at this step.

For the first case write h_t/S=h_b/W by [change of heart](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md),
where W is a length Serre subcategory in degree zero.
Every large simple at b outside the kernel remains simple
with finite presentation reflected by the [lifting result](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
The kernel consists of degree-zero modules, so kills
no infinite shifted simple there. Thus b is functorially
finite by the [infinite simple criterion](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
in the first case. The small heart h_b is a finite module
category, and so is its Serre quotient, by removing
simple types with an idempotent corner. This proves
the dichotomy except for the upper bounds.

## A countable-dimensional ring bound

By the [matrix embedding for all the hearts](2026-12-22-100654-one-matrix-algebra-detects-e-finiteness-and-entire-hearts-in-one-family.md)
we can work inside U_k-Mod with all subobjects, quotients
and colimits preserved. The same applies to B_s(t).
Such inclusions preserve the Gabriel steps by the
subcategory argument. For an arbitrary localization
of the smaller category one can also localize the larger
one. Take the localizing subcategory generated there by
the given kernel. Its intersection with the smaller
category is just the given kernel. Indeed the generated
class consists of transfinite filtrations with factors
from that kernel, by subquotient closure in the larger
category. Any such filtration of an object of the smaller
category already lies entirely in it. Thus the quotient
still embeds fully faithfully with all subobjects and
quotients.

Write U=U_k. In a localizing quotient of U-Mod a simple
can be represented by a cyclic U-module M with no
nonzero torsion subobject, where torsion means killed
by the given localization. Take a nonzero cyclic submodule
of its right section. There are at most κ left ideals
of U since each has a countable basis. In a fraction
representing an endomorphism of the simple no division
by a subobject of M in the target is necessary. The
source can be shrunk to any nonzero cyclic submodule
of the domain of the fraction by simplicity and absence
of torsion in M. The choice of a generator and its
image uses only a pair in M. This gives the asserted
bound μ on cardinality.

For stationarity we can refine the bound. Let ν be
any infinite cardinal such that for each countable
subfield k₀⊆k the action of Aut(k/k₀) on finite tuples
in k has at most ν orbits. We can always take ν=μ.
For countable k take ν=ℵ₀. This also works for
algebraically closed k. The polynomial relations of a
tuple over k₀ are determined by a finitely generated
ideal. Two tuples with the same relations give an
isomorphism of the generated fields taking one tuple
to the other, which extends to an automorphism of k
by transcendence bases and algebraic closure. This
also covers finite transcendence degree.

Put γ=ν⁺ as an initial ordinal. Suppose the quotient
of U-Mod at step γ still has a simple. Choose M=U/I
representing it as above. Every nonzero x∈M has

    M/Ux ∈ D^γ,

by simplicity. In fact each of these quotients belongs
to some D^α with α<γ. It has a transfinite filtration
with factors from the earlier stages by the union test.
There are only countably many strict increases in a
well-ordered chain of subspaces in a countable-dimensional
space, by choosing independent vectors at the increases.
Thus the factors have a common earlier bound by regularity
of γ. The localizing subcategory at that bound contains
the whole quotient.

Now choose k₀ countable containing all the coefficients
in a basis of I in the matrix stages. Each automorphism
over k₀ acts semilinearly on U and preserves I. Its
twist autoequivalence preserves every term of the Gabriel
filtration. Thus membership for M/Ux is constant on
the orbits of representatives of x given by finite tuples
of matrix entries. There are at most ν such orbits.
By regularity of γ we obtain a **single** α<γ with
M/Ux∈D^α for all nonzero x. Then M already has simple
image at step α: every subobject lifts, and every
nonzero submodule maps onto its image in the sense
that the quotient of M by that submodule vanishes.
This puts M in D^{α+1}⊆D^γ, a contradiction.

Thus there are no simples at step γ. The proof only
uses the countable matrix description for the upper
bound and does not assume the torsion class t descends
to a prescribed subfield.
