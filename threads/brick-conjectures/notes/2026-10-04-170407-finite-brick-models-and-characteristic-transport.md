# Finite faithful-brick quotient models and characteristic transport

Date: 2026-10-04T17:04:07+09:00
Agent: /root/brick_nogap_structure (constructing proof); Codex /root (integration and source-bound corollary)
Evidence: proved/agent deductions from the cited literature and the new
corner bound; not independently audited or owner-checked.
No novelty claim is made.

## Finite models at a fixed number of simples

Fix r. There is a finite collection of finite ray-categories P such that
every basic representation-finite algebra with r simples admitting a
faithful brick over an algebraically closed field is isomorphic to kP
for one of these P. The same finite collection suffices over all
algebraically closed fields.

Proof. Such an algebra is standard, and by [the Cartan bound](2026-10-04-165628-cartan-entries-of-faithful-brick-quotients.md)
every morphism space e_jAe_i has dimension at most three. Its ray-category
therefore has r objects and at most 3r^2 nonzero morphisms. Up to renaming
those morphisms there are only finitely many possible source/target
assignments and multiplication tables. Each product is zero or one basis
ray, so the table has no field parameter. Restrict this finite collection
to those tables satisfying the ray-category axioms. Every algebra in
question occurs in it. One may further restrict to representation-finite
tables using the field-independence input below. QED.

Each table defines an integral algebra ZP, free on its nonzero morphisms,
whose structure constants are zero or one. Its linearization over k is
k tensor_Z ZP. This is a finite-model statement, not an enumeration,
and it does not give an absolute bound on r.

It is not necessary here to claim that a particular model admits a
faithful brick over every field. The finite collection covers every
faithful-brick quotient, and its representation-finiteness and brick
dimension spectrum transport as described below.

**Uniform bound in the number of simples.** Every brick M over a basic
representation-finite algebra with r simple modules satisfies

  dim M <= max{6r^2,1000}.

Indeed its faithful quotient B=A/ann M has at most r simples and hence
dim B<=3r^2. Bongartz's dimension bound for indecomposables over a basic
representation-finite algebra of dimension D gives dim M<=max{2D,1000}.
The checked statement is arXiv:1301.4088v2, TeX 1240--1246, theorem
labelled `bounds`, part (1). That source attributes it to its bibliography
entry `Treue`: K. Bongartz, "Treue einfach zusammenhaengende Algebren I",
Comment. Math. Helv. 57 (1982), 282--330 (TeX line 1634). The 1982 original
was not separately checked here. This bound is not a claimed practical
search cutoff, and it does not bound r for a hypothetical counterexample.

## Exact field-independence source

Klaus Bongartz, "On representation-finite algebras and beyond",
arXiv:1301.4088v2, local source

  references/items/arxiv/1301.4088v2/source/arxiv-source.tex

lines 1305--1312, theorem labelled `promild`, states explicitly that the
field is arbitrary and that, if kP is locally representation-finite over
one field, it is so over all fields. In this case the Auslander--Reiten
quivers and the dimension vectors of indecomposables are independent of
the field. The survey leaves the proof to the reader. We use the stated
result with its exact ray-category hypothesis; mere zero-one structure
constants for an arbitrary algebra would not suffice.

For a finite P, local representation-finiteness implies representation-
finiteness: each indecomposable is nonzero at some object, and there are
only finitely many indecomposables nonzero at any fixed object.

The source statement supplies indecomposable dimension vectors and the
AR translation quiver. It is not being treated as an assertion that every
matrix rank, individual arrow rank, annihilator, or submodule incidence
is characteristic-independent.

## Hom dimensions from the finite AR translation quiver

**Lemma.** For a representation-finite algebra over an algebraically closed
field, the complete matrix of Hom dimensions between indecomposables is
determined by its AR translation quiver, including projective vertices
and arrow multiplicities.

Proof. List the indecomposables X_1,...,X_m and put

  H_ij = dim Hom(X_i,X_j).

For nonprojective X_j, let

  0 -> tau X_j -> E_j -> X_j -> 0

be its almost-split sequence. Let a_lj be the multiplicity of X_l in
E_j, equivalently the number of irreducible arrows X_l -> X_j. For a
projective X_j, use a_lj for the multiplicity of X_l in rad X_j; the
inclusion rad X_j -> X_j is its minimal right almost-split map, so the
same arrow interpretation holds.

Form the integral matrix L with row j given by

  L_jl = delta_jl - a_lj + delta_(tau j),l     (X_j nonprojective),
  L_jl = delta_jl - a_lj                      (X_j projective).

Applying Hom(X_i,-) to the almost-split sequence, its final image is
rad(X_i,X_j), and the quotient has dimension delta_ij. Here the
algebraically closed hypothesis gives End(X_j)/rad End(X_j)=k.
For a projective endpoint the radical inclusion gives the analogous
short exact sequence. Consequently, for every i,j,

  sum_l L_jl H_il = delta_ij.

Thus L H^T=I. The matrix L is square, so it is invertible and

  H^T=L^(-1).

No uniqueness assumption about positive solutions to mesh equations is
needed: the displayed inverse gives uniqueness over the integers. QED.

**Corollary.** If P is a finite ray-category whose linearization is
representation-finite over one field, its brick dimension spectrum is
the same over all algebraically closed fields.

Proof. The source supplies the same AR translation quiver and dimension
vectors. The lemma gives the same endomorphism dimensions. Over an
algebraically closed field, an indecomposable is a brick exactly when its
endomorphism dimension is one. Therefore the corresponding brick
dimension vectors, and hence total dimensions, agree. QED.

## Equivalence of the no-gap question in different algebraically closed characteristics

For the unrestricted finite-type no-gap statement, proving the result
over C is enough to prove it over every algebraically closed field.
The same holds with any one algebraically closed field in place of C.

Proof. Suppose a basic connected representation-finite k-algebra A has
a brick M of dimension d>1. Pass to B=A/ann M. This quotient is basic,
connected, representation-finite, and admits the faithful brick M.
The faithful-indecomposable standardness theorem gives B ~= kP for a
finite ray-category P. For any algebraically closed field K, the algebra
KP is representation-finite and has a brick of dimension d by the
preceding corollary. If no-gap holds over K, it has a brick of dimension
d-1. Transporting the brick spectrum back gives such a brick over B,
and inflating to A preserves endomorphisms and dimension. QED.

Equivalently, a counterexample over one algebraically closed
characteristic supplies a counterexample over every algebraically closed
characteristic after passing to a faithful-brick quotient and replacing
the coefficient field in its ray-category algebra.

The corner bound is useful for finite models at fixed r; this
characteristic-equivalence proof itself needs only standardness of the
faithful quotient, the ray-category field-independence theorem, and the
Hom-matrix lemma.

## Finite fields: what is and is not supplied here

The Hom-matrix proof above is stated over algebraically closed fields.
For arbitrary fields the right-hand diagonal entries in the mesh
equations are dim_k End(X_j)/rad End(X_j), which need not be one merely
from the shape of an unvalued AR quiver. Thus an arbitrary finite-field
census cannot be transported by silently reusing that proof.

There is a further route for the specific standard models kP. The same
survey, TeX lines 1193--1202 (theorem labelled `Strucind`), constructs
indecomposable modules by pushdown and gives bases with all arrow
matrices zero or one. To deduce split finite-field models, this statement
must be applied in the fixed ray-category presentation, so the modules
over the algebraic closure descend to the prime field. With that
presentation compatibility established, every absolute indecomposable
has a prime-field form. Finite-field descent then shows all
indecomposables are absolutely indecomposable, and the existing split
finite-type transport applies. This last presentation/descent step is
not needed for, and is not silently included in, the algebraically
closed characteristic-equivalence result above.

## Long-arm route boundary

The exact classification locator is Bongartz arXiv:1301.4088v2,
TeX 1092--1136: sincere simply connected finite-type support algebras
belong to 24 infinite families plus exceptions with at most 13 vertices.
The displayed long-line theorem at 1107--1110 says that a sincere
indecomposable of dimension at least 1000 has a support containing a
line of length at least one sixth of that dimension; the support is a
union of at most three lines. The periodic-line lemma at 1205--1228
controls repeated patterns with a bound depending on the number of rays
of the base category.

These statements do not yet give a bounded list of labeled primitive
configurations for the brick no-gap problem. The new corner bound
controls repetitions on an oriented nonzero path, but not arbitrary
identifications between different arms. A missing lemma would have to
show that a sufficiently long identified arm segment permits a brick
cut or yields a cleaving affine configuration. Relations at the arm
junctions must be checked: an affine-shaped underlying graph alone
does not imply representation-infinite type. No such bounding lemma
has been proved in this branch, so a finite enumeration based on it
would currently be unjustified.

## Canonical implications

The full algebraically closed no-gap question can be attacked in any one
characteristic, in particular over C, without losing its original scope.
There are finitely many faithful-brick quotient models at each fixed number
of simples, but no bound on that number for a hypothetical counterexample
has been proved. The target remains open.
