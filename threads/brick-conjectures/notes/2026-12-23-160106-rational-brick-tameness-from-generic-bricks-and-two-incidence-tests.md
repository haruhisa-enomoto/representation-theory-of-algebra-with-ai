# Detecting rational brick-tameness by generic bricks and their submodule and quotient occurrences

Date: 2026-12-23T16:01:06+09:00
Agent: Codex
Status: proved/agent

This gives a criterion for the research problem in
[Mousavand–Paquette](https://arxiv.org/abs/2209.05696v2),
TeX line 1302.
It applies to any finite-dimensional algebra A over an algebraically
closed field k, in all characteristics. We use left modules. We can
replace dimension d throughout by a fixed dimension vector, grading by
composition length after passage to a basic algebra.

Brick-tameness here means that in each dimension finitely many **rational**
one-parameter families cover the finite-dimensional bricks up to isomorphism
and finitely many exceptions. A rational family is defined on a nonempty
open of the affine line. One can require pairwise nonisomorphic brick
fibres on that open. See the [convention check](2026-12-06-173257-six-negative-results-proof-audit.md#i-ringels-dichotomy).
Requiring polynomial entries with finitely many exceptional parameters
allowed gives the same covering condition. Indeed a finite-dimensional
A-module over k(t) has an A-stable free k[t]-lattice. Take the A-span of
a basis over k[t], understood as the sum of the translates of the
standard lattice, and use freeness of finitely generated torsion-free
modules over the PID. It gives the same family after shrinking.

## The criterion

Fix Ω an algebraic closure of k(t). Conjugation means the action on
A⊗Ω-modules of all k-automorphisms of Ω, acting on matrix entries.
All sets of modules below are up to isomorphism.

Take the generic bricks G of A for which F=End_A(G) is a commutative
field of transcendence degree one over k. Thus G is infinite over k
and has finite dimension e over F, called its endolength. The field
is automatically finitely generated, as proved below. Choose any
embedding F→Ω and let B=Ω⊗_F G, an e-dimensional brick over Ω.

For a d-dimensional brick M over Ω let I(M) be the set of conjugates
of B that embed in M, and Q(M) those that are quotients of M. Use the
following set of d-dimensional bricks over Ω, depending on G.

    S_G(d) = { M | B ∈ I(M), I(M) finite, Q(M) nonempty }
           ∪ { M | B ∈ Q(M), Q(M) finite, I(M) nonempty }.

In particular the specified copy B is fixed on the side tested for
finiteness. The other side can use any conjugate. A different embedding
of F only conjugates this test.

**Theorem.** A is brick-tame iff the following hold.

1. In each endolength there are finitely many G as above, and each has
   F rational over k.
2. For each such G and each d≥2e, the set S_G(d) is finite and all its
   members are defined over a rational subfield k(u) of Ω, where u can
   depend on the member.

Omitting rationality on both lines characterizes coverage by finitely
many **arbitrary algebraic curves** and finitely many exceptions per
dimension. For tests through dimension D only e≤D in (1) and 2e≤d≤D in
(2) are needed. Thus (2) only looks at larger bricks with a specified
occurrence of a generic brick of at most half their dimension, together
with another occurrence of that same generic brick on the other side.
There is no quantification over noncommutative division rings.

More precisely, the distinct one-parameter families in dimension d
(counting their irreducible images in the space of brick classes once)
fall into two disjoint sets.

* The first set is in bijection with the G of endolength d.
* For the second set, take the union of the S_G(d), 2e≤d, and identify
  conjugates, including across the different G. Each family meets each
  individual S_G(d) in only finitely many classes.

Thus when coverage exists the sum of these two counts is the minimum
number of families required. The second test is necessary even if A has
only one generic brick of **any** division-ring type. See the
[example with elliptic parameters](2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md).

## Curves and conjugates

Use the reduced brick locus in the variety of d-dimensional
representations and its free PGL_d quotient Y. This is a finite-type
quasi-separated algebraic space, with a PGL_d-torsor over it. As in
[the earlier curve construction](2026-09-10-205952-minimal-brick-families-and-generic-summands.md#a-curve-with-nonisomorphic-brick-fibres),
the scalar-line stabilizer calculation is scheme-theoretic. Use
Noetherian induction and the dense open scheme theorem to stratify Y
into finitely many integral locally closed schemes. We may use affine
strata. We rely on the geometric inputs there, in particular
[free action quotients](https://stacks.math.columbia.edu/tag/06PH),
[dense open schemes](https://stacks.math.columbia.edu/tag/03JI)
and [Tsen's theorem](https://stacks.math.columbia.edu/tag/03RD).

A brick over Ω is constant (defined over k) or represents a point on a
stratum with residue field L of transcendence degree one. In the latter
case L is the function field of the closure of that point in the stratum.
All embeddings L→Ω are conjugate because Ω is an algebraic closure of
each image. Moreover the torsor has a section over L by Tsen. This gives
an L-model, unique up to isomorphism by the torsor property, which
spreads out over an open of the normalized curve. Distinct points there
give nonisomorphic modules after shrinking. It follows that nonconstant
conjugacy orbits correspond exactly to the distinct curves of brick
classes. Here a curve is specified by its generic point, independently
of stratification.

The field L is rational iff the Ω-module descends to some k(u)⊂Ω with
u transcendental. In one direction use the L-model, in the other use
L⊂k(u) from the point of Y and Lüroth's theorem. Thus even allowing
noninjective families cannot improve rational coverage.

There are finitely many such curves in dimension d iff the strata have
dimension at most one. A higher dimensional affine stratum contains
infinitely many distinct curves by Noether normalization and inverse
images of lines. Conversely a finite union of curves plus finitely many
points covers all classes when all strata have dimension at most one.
Each irreducible family covers at most one of the curves generically.
This proves the counting and rationality assertions once the two kinds
of orbit are identified.

## The orbits with no maps between different conjugates

Suppose an orbit consists of pairwise Hom-orthogonal bricks. Take the
model V over L just constructed. We claim that

    End_A(V restricted to k) = L.

Here it matters that L is the residue field in the quotient. An arbitrary
parameter field could include a purely inseparable extension.

For precision let R=L⊗_k L and p the diagonal ideal. Form the matrix
of the intertwining equations on d by d matrices for the two copies
of V over R, with the first factor on the target and the second on
the source. Let Q be the cokernel of the transpose. Thus solutions with
entries in any R-module H form Hom_R(Q,H). In particular for ground-field
endomorphisms take H=Hom_k(L,L), with (a⊗b)f(z)=a f(bz).
This is the construction in
[the earlier endomorphism argument](2026-09-10-205952-minimal-brick-families-and-generic-summands.md#endomorphisms-of-an-orthogonal-curve-family).

The ring R is a localization of a smooth affine curve over L, hence a
Noetherian regular domain of dimension at most one. At each closed prime
the residue field is finite over the first L. Off the diagonal, its
two embeddings into an algebraic closure give distinct conjugates
of the point, so the corresponding Hom space vanishes. To see also
that the generic prime cannot belong to the support, there exist
off-diagonal primes. For example an embedding moving a chosen
transcendental x in L to x+1 extends into Ω and together with the
original embedding gives such a prime. Hence Q is supported at p.
Its residue dimension is one, so Q is cyclic of finite length at
this DVR.

If its length were at least two, over R/p² the intertwining equations
would admit a lift of the identity. Indeed the generator of Q can be
sent to any lift of its value modulo p. This invertible intertwiner
would identify the two maps Spec(R/p²)→Y. But they factor through
Spec L→Y, the inclusion of a point of a locally closed scheme, which
is a monomorphism. They differ since p/p² is a one-dimensional
L-space. Thus Q=R/p up to isomorphism. The solutions in H form just
one L-line as H[p]=End_L(L)=L, proving the claim in every characteristic.
It follows that restriction gives the required G with F=L.

Conversely let G be as in the test. In an F-basis the matrices of a
k-basis of A generate a subfield F₀ over k. If F₀ were proper, acting
in all coordinates by an arbitrary F₀-linear endomorphism of F would
give nonscalar k-endomorphisms of G. This proves finite generation.
The Ω-module B is a brick by scalar extension of the linear equations.
Its point of Y has residue field L⊂F. Over L the torsor splits, including
if L=k. The corresponding L-model extends to G as an F-representation,
by the torsor property. The same endomorphism argument forces F=L,
so B is nonconstant.

If two different conjugates had a nonzero map, put its entries and the
two copies of F into a common finite extension of each inside Ω.
Restricting the map to k gives a nonzero map between finite direct sums
of G, obtained by choosing bases over the two copies of F. Consequently
it intertwines the two actions of every element of the abstract field
F, since each entry between copies of G commutes with F. But the two
embeddings differ, impossible for a nonzero linear map over the common
extension. Finally conjugate Ω-modules determine the same k-module G
by the unique model over the residue field. This proves the bijection.

## All remaining orbits

Take a nonconstant brick M over Ω with a nonzero map between distinct
conjugates. Among all such maps take one of least rank e and let B be
its image. We have 0<e<d. A nonzero map between any two conjugates of
B induces a map of the same rank between conjugates of M by composing
with the quotient and inclusion from the defining maps. Its endpoints
cannot be isomorphic since the rank is less than d. Minimality forces
rank e. Hence B is a brick and its distinct conjugates are Hom-orthogonal.
This strengthens the familiar use of a minimal image to get a brick
quotient and subobject. Compare
[Mousavand–Paquette](https://arxiv.org/abs/2407.20877v2), lines 537–550.

The brick B occurs as both a submodule and a quotient of conjugates of
M. It cannot be constant, for then it would occur both ways in M, giving
a singular nonzero endomorphism. Thus it arises from a generic brick G
as above. The sets I(M) and Q(M) are nonempty and disjoint. Any composite
from an embedded copy through M onto a quotient copy is zero by
orthogonality. This proves 2e≤d.

Parametrize the conjugates of B by the Ω-points over the generic point
of its model curve. The embedding and quotient conditions are
constructible, by introducing matrices of full rank and projecting.
Thus on these points each of I(M) and Q(M) is finite or cofinite.
The parameter set is infinite and the two subsets are disjoint, so at
least one is finite. Conjugate the whole diagram to arrange that a
member on the finite side is the specified copy of B. This puts the
orbit in the second list. Conversely a member of that list gives by
conjugation a nonzero map of rank e between conjugates of M. These
conjugates are distinct, so the two lists are disjoint.

Finally fix the orbit of M and the generic brick G. In the product of
their model curves over k take the constructible incidence set for
embedding B in M. If the embedding side is finite on conjugates, the
incidence cannot be dense. A dense constructible subset would contain
an open, giving cofinitely many conjugates over a generic M. Thus its
dimension is at most one, so over the fixed generic B only finitely
many M occur. The same argument applies to quotients. This proves
finiteness within each individual orbit and completes both criteria.
