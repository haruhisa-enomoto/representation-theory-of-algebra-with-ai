# Socle-quotient framings and one-module factorization

Date: 2026-09-10T17:52:30+09:00
Agent: /root

Status: proved/agent. The middle bound below is over algebraically
closed fields of characteristic five. The factorization theorem and
the stated indecomposable-middle subfamilies work over every field.
The global bound for the candidate and AUS-047 remain open.

Use right modules over the 28-dimensional A=B[N] from the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
For j=a,b,c put Q_j=P_j/soc P_j, where P_j is an old projective.
Each Q_j has dimension seven and Loewy length three.

**Theorem.** Over an algebraically closed field of characteristic
five, every indecomposable A-module whose old restriction belongs
to add Q_j, for some single j∈{a,b,c}, has α≤2. Every nonprojective
member of its defined τ-orbit also has α≤2.

Over every field, if both the new space and the old restriction
are nonzero and the latter belongs to add Q_a or add Q_c, the
middle is indecomposable. The add Q_b family admits the more
general factorization theorem proved below.

These are additional families with nonzero old length-two path
actions. The theorem does not assert the bound for mixed sums of
different Q_j, or for arbitrary old restrictions.

## Three-arrow framings of Q_b

Write q_ij=x_i x_j, with the appropriate vertex subscripts understood.
The socle of Q_b has basis q_01 at a and q_02,q_12 at b. Direct
inspection of the defining relations gives

    Hom_B(N,Q_b) ≅ k³.

Indeed the image of the a-generator of N must be a multiple of
q_01: its possible degree-one x₂ component is excluded by its
x₀,x₁ annihilation relations. The image of the b-generator must
be a combination of q_02,q_12: its degree-zero component is
excluded by x₂. The attachment relation imposes no further
condition after the old socle is removed.

Consequently a module with old restriction Q_b⊗W is specified by
three row maps F,G,H:V→W, with

    u(v)=q_01⊗F(v),
    w(v)=q_02⊗G(v)+q_12⊗H(v).                           (1)

Call it M(F,G,H). Grade Q_b by path length with its generator in
degree zero, and put V at the new vertex in degree one. Every
module in this family admits this grading. Since End_gr B(Q_b)=k,
this full graded subcategory, denoted C, is equivalent to the
module category of the Kronecker quiver with three arrows V→W. This
is a statement about degree-zero morphisms; ordinary endomorphisms
of Q_b also include maps of positive degree.

For an indecomposable with V,W nonzero,

    im F+im G+im H=W,
    ker F∩ker G∩ker H=0.                                (2)

A complement to the first span gives an old Q_b summand. The
second kernel gives an S_o summand. Define

    d=dim W/(im G+im(F−H)),
    R=M(1,0,1).

Equivalently d=dim Hom_C(M,R): a morphism to R is determined by a
functional on W annihilating im G+im(F−H).

The chosen signs give R=I_c/soc I_c: its framing lifts to the
unique copy of N inside the old P_b underlying I_c. In that lift,
q_01 x₂=q_12 x₀ is the old socle generator. Thus R is one of the
already certified injective-socle-quotient boundary modules.

**Factorization theorem.** Suppose the first condition in (2)
holds. There is a graded epimorphism

    π:τ_A M(F,G,H) → R^d                                (3)

such that every graded map from τ_A M(F,G,H) to an object M′∈C
with no S_o summand factors uniquely through π. When d=0 this
says that every such Hom space is zero. All fields are allowed.

## The presentation and the maps it excludes

Put n=dim V and r=dim W. The minimal graded cover is

    P₀=P_b^r ⊕ P_o⟨1⟩^n.

Its degree-two kernel generators are the n relations
u−Fq_01 at a and the n relations w−Gq_02−Hq_12 at b.
At degree three the kernel is the direct sum of the new socle
space V and the old socle space W, both at c. Multiples of the
degree-two relations span

    (v,−F(v)), (v,−H(v)), (0,G(v))  in V⊕W.

Their cokernel has dimension d. There are no higher generator
degrees, so the minimal presentation has

    P₁=P_a⟨2⟩^n ⊕ P_b⟨2⟩^n ⊕ P_c⟨3⟩^d.             (4)

Project its map to P_b^r. The first two groups of columns have
images −Fq_01 and −Gq_02−Hq_12. Their degree-three multiples
span the full old socle, by im F+im G+im H=W. A graded change
of domain basis therefore makes all P_c⟨3⟩ columns of this
projected map zero, leaving the degree-two columns unchanged.
Let K₂ be the kernel of the map formed by those degree-two columns.
The projected-presentation formula gives

    (τ_A M)|_B = ν_B K₂ ⊕ P_b^d,                        (5)

where P_b^d has its generators in degree zero. As before, ν_B
lowers degrees by three and sends a,b,c to c,a,b.

We need the following vanishing, for every W′:

    Hom_gr B(ν_B K₂,Q_b⊗W′)=0.                          (6)

Here is a direct verification, which does not bound the generator
degrees of K₂. Let e denote a generator of a P_a⟨2⟩ column and
f one of a P_b⟨2⟩ column. Then

    e x₀, e x₁ ∈ K₂ at (b,3),
    f x₂ ∈ K₂ at (a,3).

After ν_B, these lie at a,c in degree zero, where Q_b is zero.
Negative-degree elements also map to zero. A degree-three kernel
element at c becomes a potential degree-zero element at b. Its
x₂ multiple is generated by the displayed f x₂ elements, since
(e x₂)x₂=0. Its image must therefore be killed by x₂. But x₂
is injective on the degree-zero top of Q_b, so this image is zero.

At degree four, the mixed e x₀x₂,e x₁x₂ terms are generated
by e x₀,e x₁; the mixed f x₀x₂,f x₁x₂ terms are generated
by f x₂. The term e x₀x₁ becomes a degree-one element at b,
where Q_b is zero. Only f x₀x₁ could still contribute: it
becomes a degree-one element at c. Its x₂ multiple is generated
by f x₂. The target arrow x₂ from degree-one c to degree-two
b in Q_b is an isomorphism, so that contribution is zero too.
All degree-five elements are generated by the already killed
e x₀,e x₁,f x₂ elements. This proves (6).

## The epimorphism through R

In the changed presentation, project ν_A P₁ onto the d copies
of ν_A P_c⟨3⟩=I_c, graded so that their old P_b generators
are in degree zero and their new spaces in degree one. Compose
τM→I_c^d with the quotient I_c^d→R^d. This defines π.

Its old part is surjective by (5). Its new part is surjective as
well. At the new vertex in degree one, the map ν_A P₁→ν_A P₀
has target S_o^n. The contributions from each of the two unchanged
degree-two column groups have the identity coefficient V→V,
coming from their full presentation components u and w. Thus,
given arbitrary coordinates in the d extra I_c summands, one
can adjust the degree-two-column coordinates to lie in its kernel.
This proves surjectivity of the projection to the d new coordinates.

For a graded map τM→M′, (6) kills the first summand of (5).
On P_b^d the map kills its degree-three socle, since M′ has no
old degree-three space. Therefore the map kills the old part of
ker π. Its value on the new part of ker π is killed by both u′
and w′, so it is zero when M′ has no S_o summand. The map
factors through π, and uniqueness follows from surjectivity.
This proves the factorization theorem.

## A radical criterion for the middle count

We use an elementary observation in a Hom-finite Krull–Schmidt
category over an algebraically closed field. Let

    0→L --a--> E --b--> M→0

be almost split, with E=⊕E_i and component maps a_i,b_i. If
E has at least two summands, each b_i a_i is nonzero modulo
the third power of the radical. More generally, the only scalar
relations among these diagonal products modulo rad³ have all
coefficients equal.

For suppose Σt_i b_i a_i lies in rad³(L,M). The right almost
split property writes this map as b h with h∈rad²(L,E): factor
the last map in each length-three radical product through b.
Exactness then gives

    diag(t_i)a−h=a z  for some z∈End(L).

Each a_i is irreducible, hence t_i−z is noninvertible and its
image in End(L)/rad is zero. All t_i are therefore equal. This
also proves the assertion about individual products.

It follows that if every map L→M factors through copies of a
fixed indecomposable R, L,M are not isomorphic to R, and
dim_k Irr(R,M)≤1 with End(R)/rad=k, then E has at most two
summands. Otherwise R must occur in E, since a radical product
through R can survive modulo rad³ only when R→M is irreducible.
It occurs at most once. Modulo rad³ every product through R is
then a scalar multiple of the corresponding diagonal product
b_R a_R. With at least three summands this contradicts the
scalar-relation observation, by comparing another diagonal product
with b_R a_R and putting coefficient zero on a third summand.

This argument is applied in the graded module category. No ambient
almost split sequence is inferred from an embedding of C.

## The bound for the three-arrow family

In C, the object R corresponds to the regular three-arrow
Kronecker brick of dimension (1,1). It is quasi-simple, so it
has just one irreducible successor, with multiplicity one. In
particular dim Irr_C(R,M)≤1 for every indecomposable M∈C.

The exact literature input is Bo Chen, *Dimension vectors in
regular components over wild Kronecker quivers*,
[arXiv:1209.0612v1](https://arxiv.org/abs/1209.0612v1), source
`arxiv-source.tex`: the field convention is at line 149, the
regular-component diagram at lines 101–110, the quasi-simple
and sectional-chain descriptions at lines 214–226, and the
regular-brick assertion at line 292. The (1,1) vector is imaginary
for the three-arrow form; the preprojective/preinjective real-root
description is at lines 153–163 and 194–210. These inputs apply
over algebraically closed fields, including characteristic five.

Fullness of C in the graded module category implies

    dim Irr_gr A(R,M) ≤ dim Irr_C(R,M) ≤ 1.

Indeed allowing factorizations through more objects enlarges the
square of the radical. The factorization theorem and the radical
criterion now give α_gr A(M)≤2 unless M or τM is R. Those
exceptions lie on the already controlled τ-orbit of the boundary
module R=I_c/soc I_c. Thus the bound holds in characteristic five.
When d=0, Hom_gr(τM,M)=0 already gives an indecomposable middle
over every field.

Gordon–Green's checked forgetful theorems transport the graded
almost split sequence and its indecomposable summands to ordinary
modules, including multiplicities. The source match is in the
[original graded proof](2026-09-10-084150-two-operator-framings-have-indecomposable-middle-terms.md).
This proves the required ordinary bound for add Q_b framings.

## The other two old socle quotients

For Q_a, every framing has w=0 and

    u(v)=q_02⊗F(v)+q_12⊗G(v).

For an indecomposable with both parts nonzero, im F+im G=W
and (F,G) is injective. The minimal presentation has

    P₀=P_a^r⊕P_o⟨1⟩^n,   P₁=P_a⟨2⟩^n⊕P_b⟨2⟩^n.

There are no degree-three generators: the w relations generate
the new socle, while the u relations multiplied by x₀,x₁
generate the old socle by im F+im G=W. The projected map has
images −Fq_02−Gq_12 and zero. Its kernel contains e x₂.
After ν_B this relation lies in degree zero at b, where Q_a is
zero. The remaining degree-zero candidates at a have x₂ multiple
generated by e x₂, and x₂ is injective on the top of Q_a.
The only remaining degree-one candidates arise from e x₀x₁
at b after ν_B; their x₂ multiples are again killed, while
x₂: (Q_a)_(b,1)→(Q_a)_(a,2) is an isomorphism. Degree-two
elements are generated by the killed relations. Thus every old
graded map from τM to M is zero, and injectivity of u kills its
new component. The middle is indecomposable over every field.

For Q_c, the sole framing map is w(v)=q_01⊗F(v), with u=0.
Indecomposability with both parts nonzero forces dim V=dim W=1
and F invertible. Its projected presentation has one nonzero
quadratic column q_01 and a zero column. The nonzero kernel is
generated by x₀,x₁ in degree three, both becoming degree-zero
generators at b after ν_B. Q_c has no degree-zero b-space.
The zero column becomes negatively generated. Thus the old Hom
space is zero, and injectivity of w kills the new component.
Again the middle is indecomposable over every field.

Objects with zero new space are old endpoints; those with zero
old space are copies of S_o. Their bounds were already proved.
Every indecomposable in the stated families is nonprojective:
its old dimension is 0 or a positive multiple of seven, whereas
the old restrictions of indecomposable A-projectives have dimension
three or eight. Finally the characteristic-five boundary and the
translation identity from the construction note propagate each
endpoint bound along its defined nonprojective τ-orbit.

## Canonical implications

This establishes Claim 23 and removes these three separate
socle-quotient framing families from the uncontrolled boundary.
The add Q_b family already contains the full three-arrow
Kronecker problem; the proof does not bound its dimensions or
assume that its matrices commute.

The global α(A)≤2 assertion remains open. Mixed old restrictions
and other proper framings remain. No allocation or resolution is
added. The proof is analytic; scratch graded-cover checks, including
an indecomposable 24-dimensional seed with d=2, a two-dimensional
graded Hom space and an indecomposable 84-dimensional middle,
are only diagnostics. No durable numerical claim or data/ file
is added.
