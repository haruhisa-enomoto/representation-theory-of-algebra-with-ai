# Counting families by components of varieties of nilpotent endomorphisms

Date: 2026-12-23T16:47:33+09:00
Agent: Codex
Evidence: proved/agent

Throughout k is algebraically closed and A is a finite-dimensional unital
k-algebra. Dimension means k-dimension. The following construction uses
Grassmannians and nilpotence, with no isomorphism tests on modules.

## A projective variety and two coefficients

For d≥1 take submodules C⊆Aᵈ of codimension d. Write X=Aᵈ/C.
Over these points take

    Z_d(A) = { (C,[s:f]) | f ∈ End_A X, fᵈ=0, [s:f] ∈ ℙ(k ⊕ End_k X) }.

Use the empty dimension −∞. The submodule condition and the displayed
equations on the tautological quotient are closed. This is projective
even in a family of multiplication tables. Write b_d=dim Z_d−d².
Then

* A is representation-finite iff b_d<0 for every d.
* A is tame (finite type allowed) iff b_d≤0 for every d.
* If A is wild, some a≥1 satisfies b_{an}≥n² for **all** n≥1.

For finite type, the number of components of dimension d²−1 is exactly
the number of indecomposables of dimension d. For tame A let c_d be
the number of components of dimension d² and c₀=1. Let μ_A(d) count
one-parameter families in the minimal covering convention of Atlas §2.1.1.
Then

    Σ_{d≥0} c_d zᵈ = ∏_{n≥1} (1−zⁿ)^(−μ_A(n)).

This is an identity of integer formal series. In particular μ_A(n)
is recovered by multiplying the left side by the factors (1−zⁱ)^μ_A(i)
for i<n and taking coefficient n. The generic count g_A(n) per
endolength follows by subtracting Σ_{i|n, i<n} g_A(i) from μ_A(n)
by Crawley-Boevey, *Tame algebras and generic modules*, Theorem 5.6
(local source,
lines 1087–1154). For the primitive homogeneous convention these
are exactly the counts of primitive families. In the parametrization
of Theorems 5.4–5.6 the first members give the mouths and higher
Jordan blocks the successive quasi-lengths, with distinct generics
giving disjoint families up to finite exceptions. See also
[Claim 18](2026-11-06-184726-problem-7-generic-annihilators.md).
In particular bounded domesticity ≤m means Σ g_A(n)≤m.

## The dimension calculation

Fix M of dimension d, with endomorphism algebra E of dimension e
and r indecomposable summands **with multiplicities**. The choices of
a quotient map Aᵈ→M are a nonempty open in affine d²-space. The nilpotent
cone in E is irreducible of dimension e−r. In fact modulo rad E
there is one matrix algebra of size m for each isoclass of summand
of multiplicity m. Its nilpotent cone is the closure of the regular
nilpotent orbit, of codimension m. Inverse image modulo the radical
preserves nilpotence. Adjoining s and projectivizing leaves dimension
e−r unchanged. The map from these choices to Z_d has fibers the
free changes of quotient identification by Aut M, of dimension e.
The resulting locus is irreducible constructible of dimension d²−r.

More generally let M vary algebraically over an irreducible parameter
variety of dimension p with finite repetitions up to isomorphism and
fixed r. The corresponding dimension on a dense open is d²−r+p,
with irreducible closure. One can stratify by e and use the bundle of
commuting endomorphisms on each constant-rank stratum. Its projective
nilpotent fibers above are geometrically irreducible over the generic
point (compute after algebraic closure) and of the same dimension
on the stratum. The summand counts used here hold geometrically
by constructibility of decompositions, isomorphisms and their negations.
Thus there is just one dominating component on a dense open, and
the fiber dimension theorem gives the formula. The same dimension
is an upper bound over an arbitrary constructible parameter set of
dimension at most p, even if repetition is allowed. Indeed each fiber
of the parametrization over Z_d still contains a full Aut M orbit.
This version follows by finite stratification, so exceptional parameter
sets of smaller dimension do not contribute top components.

Finite type now gives the stated count. In tame type use a minimal
set of polynomial families for each size ≤d. Shrink each parameter
line to a nonempty open where the members are indecomposable, no
class is constant and there is only finite repetition. Indeed the
locus of a fixed class is constructible, so any infinite repetition
would make the family redundant. Also two different families of
the same size can share only finitely many classes, or constructibility
would make both preimages cofinite and one family redundant. Thus
after removing finitely many values all labels are disjoint up to
isomorphism. Collect omitted indecomposables as a finite list of
exceptions.

For a direct sum of r summands the maximal p is r. Equality comes
from choosing each summand in a family, independently, allowing
different parameters on the same line. Repeated classes between
two summands and use of any exceptional summand cost at least
one parameter. Krull–Schmidt gives finite repetition on the open
of independent choices, and different multisets of family labels
give disjoint constructible images. Their closures of dimension d²
are distinct because a dense constructible subset of an irreducible
variety contains a dense open. The remaining pieces have smaller
dimension. This proves the product. Infinite type in the tame case
does give at least one family, by Brauer–Thrall II, or by existence
of a generic and Theorem 5.6.

For wildness restrict a representation embedding to the finite-dimensional
three-arrow Kronecker algebra, using a full exact embedding of its
modules into the free two-generator category (Atlas Theorem 2.12).
This restriction is tensor by the image of the regular module by
presentations. Apply it to representations (1,X,Y) on two n-spaces
with X,Y generating the full matrix algebra. These pairs form a
nonempty open of dimension 2n² (take a diagonal with distinct entries
and a cyclic permutation). The repetitions are exactly simultaneous
conjugacy, of dimension n²−1. The images are indecomposable of some
dimension an by exactness. They vary regularly after trivializing
the constant-rank tensor quotients on charts. Repeating the fiber
calculation, with r=1 and subtracting n²−1 for the repetitions,
gives dimension at least (an)²+n² in Z_{an}. This proves the last
assertion. The tame-wild dichotomy (Atlas Theorem 2.13) finishes
the criteria.

## An equivalent projective-cover calculation

For A basic write P=⊕Pᵢ^{tᵢ} with indecomposable projectives Pᵢ.
Stratify the calculation of quotients of dimension d by the top t.
Use C⊆JP of codimension d **in P**, A-stable, and f∈End_A P
nilpotent with f(C)⊆C. Use ordinary affine f, including zero. Write
Y_{t,d} for this incidence and e_t=dim End_A P. Then

    b_d = max_t (dim Y_{t,d}−e_t).

Moreover the top component counts at relative dimension 0 in tame
type and −1 in finite type are obtained by adding the corresponding
counts for Y_{t,d}. Only 0<Σtᵢ≤d needs to be used. The same formula
applies to any constructible isomorphism-invariant condition on X,
with component counts at its maximal dimension.

Here are details of the comparison. Restrict first to s≠0 in Z_d.
The omitted points are in its closure fiber by fiber by moving s,
so contribute no maximal component. Stratify by dimension vector
and top. Over a stratum add the choice of a projective cover P→X.
This gives a nonempty open of a vector bundle of rank dim Hom(P,X).
In the other direction start with the quotient P/C and a nilpotent
endomorphism on that quotient, and add a surjection Aᵈ→X, an open
of a vector bundle of rank d². The two spaces agree by transporting
endomorphisms via the induced isomorphism of quotients. Nilpotent
endomorphisms of P/C lift through P, with fiber Hom(P,C). Every lift
is nilpotent because its action on the top is nilpotent. These fibers
are locally trivial affine spaces by linear algebra in constant rank.
Their dimensions add to the first rank to give e_t. The comparisons
preserve components of maximal dimension on each stratum, and a
finite disjoint constructible stratification counts every maximal
component on exactly one stratum. This proves the formulas.

## Scope

The fixed-d bad loci b_d>0 are closed in any variety of algebra laws
by projectivity and the fiber dimension theorem. Wildness is their
countable union. This does not assert a uniform cutoff or settle
openness of tameness. The formulas give a finite geometric calculation
per coefficient over an effective algebraically closed field. The
[radical cube calculation](2026-12-23-164733-representation-type-from-the-radical-multiplication-tensor.md) reduces the varieties further without
using indecomposable modules or nilpotent orbits inside their endomorphism
algebras.
