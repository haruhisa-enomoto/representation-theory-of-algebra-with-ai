# Minimal brick families and generic summands

Date: 2026-09-10T20:59:52+09:00
Agent: /root
Status: proved/agent

## Statement and scope

Let A be a finite-dimensional algebra over an algebraically closed field k,
of arbitrary characteristic. Modules are left modules. Suppose that A has
infinitely many isomorphism classes of bricks of one fixed k-dimension.
Let d be the least dimension with this property.

**Theorem.** A admits a generic brick of endolength at most d.

Here a generic brick is an infinite-dimensional A-module whose endomorphism
ring is a division ring and whose length over that ring is finite. All
endomorphisms below are k-linear unless a larger scalar field is specified.

This proves the brick-continuous ⇒ generic-brick implication in the
Mousavand–Paquette three-way conjecture. It does not prove that brick
infinitude forces brick continuity, or that a generic brick forces brick
continuity. The full recorded pool problem remains unresolved.

The proof has three parts: construct a separating curve, remove all
inter-fibre Hom using minimality of d, and analyze the entire endomorphism
ring of its function-field module. In positive characteristic a direct
summand can be necessary; claiming that the function-field module itself
always has endomorphism ring equal to the function field would be false.

## A curve with nonisomorphic brick fibres

Let X be the reduced open brick locus in the scheme of d-dimensional
representations of A. The group PGL_d acts freely on X, including
scheme-theoretic stabilizers. Indeed the equations for an endomorphism
have a one-dimensional kernel at every brick; locally this kernel is the
scalar line and its invertible part is G_m. This remains true after base
change, so passage from GL_d to PGL_d removes the entire stabilizer.

The free-action quotient Y=X/PGL_d is an algebraic space and X→Y is a
PGL_d-torsor. It is of finite type and quasi-separated: after the cover
X×X of Y×Y its diagonal is the finite-type action morphism
PGL_d×X→X×X. A finite-type quasi-separated algebraic space over a field
has a dense open scheme. Infinitely many brick classes imply infinitely
many geometric points of Y, so some irreducible component of Y has
positive dimension.

Choose an integral curve in the scheme locus of that component, normalize
it and restrict to a smooth affine open C. Let K=k(C). Pullback of X→Y
to Spec K is a PGL_d-torsor. Tsen's theorem gives Br(K)=0, so that torsor
is trivial. A section over K spreads to an open subset of C. It gives
matrices for an A-module family M over C with constant dimension d.
After further shrinking, distinct points of C map to distinct points of
Y and all its fibres M_c are bricks. Thus the M_c are pairwise
nonisomorphic. Trivialize the rank-d vector bundle over another open if
needed. The resulting generic fibre has End_(A⊗K)(M_K)=K.

The standard geometric inputs used here are checked in the Stacks Project:

- [Tag 06PH](https://stacks.math.columbia.edu/tag/06PH): free actions of
  flat finitely presented groups give algebraic-space quotients and torsors.
- [Tag 03JI](https://stacks.math.columbia.edu/tag/03JI): a reasonable
  algebraic space has a dense open scheme; quasi-separated spaces satisfy
  the reasonableness condition used here, as tabulated in
  [Section 68.6](https://stacks.math.columbia.edu/tag/03I7).
- [Tag 03R6](https://stacks.math.columbia.edu/tag/03R6): PGL_d torsors over
  a field correspond to degree-d central simple algebras.
- [Tags 03RD](https://stacks.math.columbia.edu/tag/03RD) and
  [03RC](https://stacks.math.columbia.edu/tag/03RC): a curve function field
  over algebraically closed k is C_1 and has trivial Brauer group.

No stability weight, rationality of C, or tameness of A is required.

## Minimal dimension makes the curve Hom-orthogonal

There are only finitely many bricks of dimension less than d. List them
as B_1,...,B_s. For each B_i define constructible subsets of C:

    Q_i = {c : there is an epimorphism M_c → B_i},
    S_i = {c : there is a monomorphism B_i → M_c}.

Constructibility follows by introducing the matrix of the map, imposing
the linear A-linearity equations and the appropriate full-rank condition,
and projecting. The sets Q_i and S_i are disjoint. If c belonged to both,
the composite M_c→B_i→M_c would be a nonzero endomorphism of rank less
than d, contradicting that M_c is a brick.

A constructible subset of an irreducible curve is finite or contains a
nonempty open subset. Therefore at least one of Q_i,S_i is finite.
Remove that finite set for each i. This leaves a nonempty open U⊆C.

We claim Hom_A(M_c,M_e)=0 for distinct c,e in U. Suppose f is nonzero.
It is not an isomorphism, since the fibres are nonisomorphic, and its
image I has dimension less than d. Choose a nonzero endomorphism h of I
with image B of smallest positive dimension. Then B is a brick: for any
nonzero endomorphism g of B, the composite I↠B→B↪I has image of dimension
at least dim B by minimality, so g is invertible. Both I↠B and B↪I exist
because B is the image of h. Consequently there are an epimorphism
M_c↠B and a monomorphism B↪M_e. This B is one of the B_i, so c∈Q_i and
e∈S_i, impossible after the finite deletions. This proves the claim.

This argument works in arbitrary characteristic and does not require an
uncountable ground field. The passage from nonzero images to bricks is the
same elementary construction recorded in Mousavand–Paquette,
*Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
arXiv:2407.20877v2, source `arxiv-source.tex`, lines 537–550; it is proved
above to specify exactly the simultaneous quotient/subobject property used.

## Endomorphisms of an orthogonal curve family

We now prove a statement independent of minimality. Suppose M is a
rank-d family over a smooth integral curve U with brick fibres and
Hom_A(M_c,M_e)=0 whenever c≠e. Set K=k(U), G=M_K regarded as an
A-module over k, and E=End_A(G). Shrink U to an affine open and trivialize
the family; these operations do not change G. We show that E is simple Artinian.

Write R=K⊗_k K and p=ker(R→K), where the last map multiplies the two
factors. The ring R is a Noetherian domain: it is a localization of the
coordinate ring of U×U. The diagonal is a closed point of Spec R with
residue field K. Its finite infinitesimal neighbourhoods R/p^n are
finite-dimensional over the first copy of K. This also follows by viewing
Spec R as a localization of the smooth curve U_K at its diagonal K-point.

Let H=Hom_k(K,K) with its R-module structure

    ((a⊗b)f)(z) = a f(bz).

After a K-basis choice for G, its k-linear endomorphisms are matrices in H.
For a k-basis a_1,...,a_m of A with action matrices rho_i∈Mat_d(K), the
A-linearity equations are

    F rho_i = rho_i F.

They are finitely many R-linear equations in d² entries of H. Let L be
their matrix over R and put Q=coker(L^t), a finitely presented R-module.
Then, with the natural R-action on endomorphisms by left and right scalar
multiplication,

    E = Hom_R(Q,H).                                      (1)

For every prime q of R, the dual of Q⊗_R κ(q) is the Hom space between
the two generic family representations obtained from the two embeddings
K→κ(q). In particular its support records where such Hom spaces are nonzero.

**Support claim.** Supp_R(Q) is contained in {p}.

To see this without making an assumption about arbitrary operators K→K,
spread the finite presentation of Q over an open subset of U×U. A prime
of R corresponds to the generic point of a subvariety whose two projections
to U are dominant. If such a prime belongs to Supp(Q), the corresponding
closed rank-drop condition holds on its closure. Outside the diagonal,
that closure would contain a k-point (c,e) with c≠e and nonzero Hom between
the two fibres. All denominators may be avoided by shrinking; the two
dominant projections ensure this does not remove the subvariety. This
contradicts the pairwise Hom-orthogonality. The same argument excludes the
generic point of U×U. Thus only the diagonal prime remains.

Since Q is finite over Noetherian R, the support claim implies p^n Q=0
for some n. Consequently Q is finite-dimensional over the first K.
The adjunction

    Hom_R(Q,Hom_k(K,K)) ≅ Hom_K(Q,K)                       (2)

shows that E is finite-dimensional as a left K-vector space. Explicitly,
evaluate a map on 1∈K to obtain the right side; the inverse sends a
K-linear functional lambda to q↦(z↦lambda((1⊗z)q)). This verifies the
adjunction for all k-linear endomorphisms, not just K-linear ones.
Equation (1) also implies p^n E=0. Every left ideal of E is a K-subspace,
so E is a left Artinian ring.

Let J be its Jacobson radical. Left and right multiplication by elements
of K preserve J, so J is an R-submodule of E. Suppose J≠0 and choose the
least r with p^r J=0. A nonzero element f of p^(r−1)J is killed by p.
It therefore commutes with every element of K. Hence

    f ∈ End_(A⊗K)(G)=K.

But every nonzero scalar in K is a unit in E, whereas the proper ideal J
contains no unit. This contradiction proves J=0. Thus E is semisimple
Artinian. Any central idempotent of E commutes with K and belongs to
End_(A⊗K)(G)=K, so it is 0 or 1. Therefore E is simple Artinian:

    E ≅ Mat_r(D)

for a division ring D and a positive integer r.

## Extracting a generic brick and its endolength bound

Matrix units in E give an A-module decomposition G≅B^r with
End_A(B)≅D. Since dim_k G is infinite and r is finite, dim_k B is
infinite. The E-module G has finite length at most d, since each of its
E-submodules is a K-subspace of the d-dimensional K-space G. Applying a
primitive matrix idempotent e gives a D-module eG=B of that same finite
length, by the elementary Morita equivalence for Mat_r(D). Thus

    length_D B = length_E G ≤ d.

This verifies division endomorphism ring, infinite k-dimension and finite
endolength. It proves the theorem after applying the preceding sections
to a curve in the least brick-continuous dimension.

## Two checks on the endomorphism argument

In characteristic p>0, take the two-arrow Kronecker family (1,t^p).
Its finite fibres are pairwise nonisomorphic bricks because Frobenius is
injective on k. With K=k(t) and K_0=k(t^p), its function-field module has
endomorphism ring End_(K_0)(K)≅Mat_p(K_0), not K. It splits into p copies
of the usual generic brick over K_0. This checks why the proof extracts a
summand and does not discard inseparable infinitesimal structure at p.

Pairwise nonisomorphism alone cannot replace pairwise Hom-orthogonality.
Over characteristic-zero k, fix q∈k* with q≠1. For the three-arrow
Kronecker quiver take

    a=I_2,   b=diag(t,qt),   c=E_21.

Every finite fibre with t≠0 is a brick. On K=k(t), the operator
sigma(f(t))=f(qt) gives a nonzero square-zero A-endomorphism with sigma
in its (2,1)-block. Indeed sigma·t=qt·sigma, and the equation for c is
also satisfied. The full endomorphism ring consists of matrices

    [ m_a       0  ]
    [ m_b sigma m_a ]       (a,b∈K),

and has the nonzero square-zero radical given by a=0. Distinct finite
fibres have nonzero Hom along the correspondence parameter_source =
q·parameter_target. This curve fails the required orthogonality and its
endomorphism presentation is supported off the diagonal as well.

Both checks are symbolic proofs; no finite numerical sampling is used.

## Source comparison and canonical implications

The precise three-way question is Mousavand–Paquette, *Biserial algebras
and generic bricks*, arXiv:2209.05696v2, the introduction's conjecture at
source lines 271–278. The checked 2026 Schlegel source, arXiv:2606.23297v1,
`preprint.tex`, lines 680–690, retains it; lines 787–806 prove the
brick-continuous/generic-brick equivalence for tame algebras. The theorem
here supplies one implication for arbitrary finite-dimensional algebras.
It uses no tau-rigidity, tameness or Krull–Gabriel-dimension assumption.

The source catalog was queried by author/title before discovery. A fresh
forward-citation query for arXiv:2209.05696v2 completed OpenAlex's matched
published record with one citing item, the already-read Hom-orthogonal
paper; Semantic Scholar returned HTTP 429. Coverage is incomplete.
Focused public searches found the known tame results and the incidence
algebra work. No claim of publication novelty is made.

Add Claim 16 and update the generic-brick row of the status map. The full
three-way conjecture remains open, and no numbered campaign allocation or
resolution is added. The goal and all exclusions remain unchanged.
No computation, data/ artifact, or manuscript edit is part of this proof.
