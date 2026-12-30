# Rigid modules over toral truncated extensions

Date: 2026-09-13T08:03:18+09:00
Agent: /root
Status: proved/agent. Checked by the constructing agent; not independently
audited or owner-checked. Publication novelty is not certified.

## 1. Statement

Let k be any field, R a finite-dimensional Z^r-graded k-algebra,
λ=(λ_1,...,λ_r)∈(k×)^r, and φ the automorphism

    φ(a)=λ_1^(v_1)...λ_r^(v_r) a for a∈R_v.

The grading need not be positive or connected. For n≥2, put

    B=R[t;φ]/(t^n),           ta=φ(a)t.

Use finite ordinary LEFT modules. A module M is rigid if
Ext¹(M,M)=0. Define induction I(X)=B tensor_R X.

**Theorem.** Induction gives a bijection on isomorphism classes of rigid
modules from R to B. Its inverse is M↦M/tM. In particular every rigid
B-module is isomorphic to I(M/tM). The bijection preserves and reflects
indecomposability and projectivity. For any finite R-module X,

    pd_B I(X)=pd_R X,                                           (1)

including infinity. If X is rigid, then for every i≥0 there are
vector-space isomorphisms

    Ext_B^i(I(X),I(X)) ≅ Ext_R^i(X,X)^(⊕n),
    Ext_B^i(I(X),B) ≅ Ext_R^i(X,R)^(⊕n).                        (2)

No assertion about multiplication in the first isomorphism is intended.
Consequently ARC(R) holds if and only if ARC(B) holds over the same
field. If R is Frobenius, so is B, and Tachikawa II also holds for one
if and only if it holds for the other.

**Corollary.** For every field, all integers a_i≥2 and all nonzero
parameters q_ij, every finite rigid module over

    A=k<x_1,...,x_s>/(x_i^(a_i), x_i x_j−q_ij x_j x_i for i<j)

is projective. Thus for quantum complete intersections the first
self-Ext alone suffices; no second or higher vanishing is required.

The main theorem is not a universal resolution of ARC: it transfers
the assertion without proving it for an arbitrary starting algebra R.
The corollary strengthens the finite test for the family in claim 164.

## 2. Rigidity and connected automorphisms

We first establish the precise invariance needed below, without
requiring a grading on the module or an equivariant linearization.

Let C be a finite-dimensional algebra over an algebraically closed
field, with a connected algebraic group H acting algebraically by
automorphisms. A rigid C-module M is isomorphic to each of its twists
by elements of H.

Indeed, at a representation of dimension dim M, the tangent space to
the representation scheme modulo the tangent space to its change-of-
basis orbit is Ext_C¹(M,M). The stabilizer is the open unit group in
End_C(M), and hence is smooth. When Ext¹ is zero, local dimension,
tangent dimension and orbit dimension coincide, so the orbit is open
in a neighbourhood of the representation. Every twist of M is rigid
as well. Pulling back the change-of-basis orbits to H therefore
partitions H into open subsets. The subset belonging to M is nonempty;
it is also closed because its complement is a union of the other open
subsets. Connectedness makes it all of H.

For an arbitrary k and a split torus action, extend scalars to an
algebraic closure. Ext¹ commutes with this extension, so the preceding
argument gives the required isomorphism there. If the automorphism
and module are defined over k, the isomorphism is defined over some
finite extension L/k. Restricting scalars gives M^[L:k]≅(twist M)^[L:k]
as C-modules, so Krull–Schmidt cancellation gives an isomorphism already
over k. Separability is not needed.

In our setting the grading torus acts on R and extends to B by fixing
t. It commutes with φ. In particular define the automorphism β of B by

    β(a)=φ^(-1)(a) for a∈R,       β(t)=t.

For a left B-module M, β^j M denotes the twist with action
b·m=β^j(b)m. If M is rigid, then

    β^j M≅M for every j∈Z.                                    (3)

Similarly a rigid R-module is isomorphic to all its φ-twists. These
are individual module isomorphisms; compatible choices are not used.

## 3. An explicit two-step induced resolution

This section works for an arbitrary automorphism φ of R. No torus
hypothesis is needed until section 4.

Let M be a B-module, U its restriction to R, and d the action of t
on its underlying vector space. Thus d^n=0 and

    d(a u)=φ(a)d(u).

Put

    P_0=B tensor_R U,
    P_1=B tensor_R Res_R(βM),
    Q=β^n M.

There is a natural exact sequence of B-modules

    0→Q --ι→ P_1 --∂→ P_0 --ε→ M→0,                           (4)

with maps

    ε(t^j tensor u)=d^j u,
    ∂(1 tensor u)=t tensor u−1 tensor d u,
    ι(u)=Σ_(j=0)^(n−1) t^j tensor d^(n−1−j)u.                  (5)

The map ∂ is extended B-linearly. Its defining map on βU is R-linear:
ta=φ(a)t, or at=tφ^(-1)(a), gives exactly the β-twist required in
P_1. The action of a∈R on the j-th component of P_1 is φ^(-(j+1))(a).
This agrees with the action on the j-th term of ι(φ^(-n)(a)u).
Also tι(u)=ι(du), with the two missing endpoint terms zero by t^n=d^n=0.
Thus all maps in (5) have the stated B-linearity.

The augmentation ε is surjective. The coefficient of t^(n−1) in
ι(u) is u, so ι is injective. Telescoping gives ∂ι=0 and ε∂=0.
For a direct check of the remaining exactness, write an element of
P_1 as Σ_j t^j tensor u_j. Its image under ∂ has coefficients

    −d u_0 in degree zero,
    u_(j−1)−d u_j in degree j,        1≤j≤n−1.

It is in the kernel precisely when
u_j=d^(n−1−j)u_(n−1), hence precisely when it lies in im ι.
Now dim im ∂=(n−1)dim M=dim ker ε, proving exactness throughout.

Both short exact sequences obtained from (4) are split on restriction
to R. The first augmentation has the R-linear section u↦1 tensor u;
the injection ι has the R-linear retraction extracting the t^(n−1)
coefficient. Iterating (4) on β^n M gives the familiar twisted
two-periodic relative resolution. The proof below only needs the
displayed finite sequence, not any comparison of higher relative
and ordinary Ext groups.

## 4. The dimension argument forces induction

Assume that M is rigid and βM≅M. Then Q=β^n M≅M. Set K=ker ε and

    e=dim_k End_B(M),        h=dim_k End_R(U).

Adjunction and βM≅M give

    dim Hom_B(P_0,M)=h=dim Hom_B(P_1,M).                         (6)

Apply Hom_B(−,M) to 0→K→P_0→M→0. Since Ext_B¹(M,M)=0, its
initial exact sequence ends in a surjection onto Hom_B(K,M). Thus

    dim Hom_B(K,M)=h−e.

Next apply Hom_B(−,M) to 0→Q→P_1→K→0. The image of
Hom_B(P_1,M)→Hom_B(Q,M) has dimension

    h−dim Hom_B(K,M)=e=dim Hom_B(Q,M).

The restriction map is therefore surjective. An isomorphism Q→M
extends to P_1; composing with its inverse gives a retraction of ι.
Consequently M is a direct summand of the induced module P_1.

This proves relative projectivity using ordinary Ext¹ only. In
particular there is no inference that higher relative Ext embeds in
ordinary Ext, and no assumption that P_0 or P_1 is ordinarily projective.

We now identify the summands of induced modules. For any finite
R-module X, reduction modulo t gives a surjective ring homomorphism

    End_B(I(X))→End_R(X).

Surjectivity follows by inducing an endomorphism of X. An element of
the kernel sends I(X) into tI(X); B-linearity then sends t^j I(X)
into t^(j+1)I(X). A product of n such endomorphisms is zero. Thus the
kernel is nilpotent, and I(X) is indecomposable whenever X is.
Also I(X)/tI(X)≅X, so distinct indecomposables remain distinct.
Krull–Schmidt decomposition of any finite X shows that every direct
summand of I(X) is induced. Its inducing module is recovered uniquely
by reduction modulo t.

By (3), the dimension argument applies to every rigid B-module.
Therefore each is I(X) with X=M/tM. Section 5 shows that this X is
rigid and that induction of every rigid R-module is rigid, completing
the asserted bijection.

## 5. Ext, projective dimension and ARC

As a right R-module B is free with basis 1,t,...,t^(n−1).
Induction is exact and preserves projectives. Restriction gives

    Res_R I(Y)≅⊕_(j=0)^(n−1) φ^(-j)Y,

where the twist is a↦φ^(-j)(a). Derived adjunction consequently gives,
for arbitrary finite R-modules X,Y and every i≥0,

    Ext_B^i(I(X),I(Y))
       ≅⊕_(j=0)^(n−1) Ext_R^i(X,φ^(-j)Y).                     (7)

For rigid Y, section 2 identifies every target twist with Y. In
particular induction preserves rigidity. Conversely the j=0 summand
of (7) shows that rigidity of I(X) implies rigidity of X. Taking X=Y
proves the first assertion in (2).

As a left R-module B is a direct sum of n twisted regular modules,
each isomorphic to R. Thus adjunction also gives the second assertion
of (2), in fact for arbitrary X. Restriction preserves projectives,
and Res_R I(X) contains X. Inducing and restricting projective
resolutions proves the two inequalities in (1).

Suppose ARC(R) holds and M satisfies its full Ext hypothesis over B.
It is rigid, hence M≅I(X) for a rigid X. Equations (2) give
Ext_R^{>0}(X,X⊕R)=0, so X and then M are projective. Conversely,
an ARC input X over R induces an ARC input over B by (2). If ARC(B)
holds, (1) makes X projective. This proves same-field equivalence.

If R is Frobenius with functional η, a Frobenius functional on B is

    Σ_j t^j a_j ↦ η(a_(n−1)).

Its pairing has nondegenerate anti-diagonal blocks, with the intervening
φ-twists invertible. Thus B is Frobenius. Over Frobenius algebras the
regular-Ext part of ARC is automatic, giving the stated Tachikawa-II
equivalence. No finite projective-dimension assumption is used.

## 6. Quantum complete intersections

Order the generators of A and construct it one generator at a time.
At the j-th stage the earlier algebra carries its fine free-abelian
grading. The commutation rule for x_j is precisely an automorphism
scaling its homogeneous generators by nonzero scalars, and its
truncation exponent is a_j. Thus each stage satisfies the theorem.

Start with k, whose finite modules are projective and rigid. Repeated
application of the rigid-module bijection and (1) shows that every
rigid A-module is projective. Equivalently, every nonprojective finite
A-module has nonzero Ext_A¹(M,M). This holds in every characteristic,
for arbitrary module dimensions and parameters, without a supplied
module grading. It proves the corollary.

The argument is independent of the earlier rigid-gradability,
bicharacter untwisting and even-degree complete-intersection proof.
The earlier theorem for fine-graded modules with a single vanishing
even self-Ext remains a distinct assertion, since it does not assume
rigidity.

## 7. The disconnected-twist boundary

One cannot omit the twist-invariance step from the argument. Let
R=k^s with s≥2 and let φ cyclically permute its primitive idempotents.
For n=2 the algebra B=R[t;φ]/(t²) is the radical-square-zero oriented
cycle on s vertices. Each simple L is rigid, is not induced from R,
and has

    Ext_B^i(L,L)≅k if s divides i, and zero otherwise, i>0.

Indeed its syzygies are the successive simples around the cycle.
The identity component of an algebraic automorphism group cannot
nontrivially permute the finitely many simple-module types, so this φ
does not satisfy the torus hypothesis. This example is not a
Tachikawa-II counterexample; it identifies the missing condition in
the proof and permits arbitrarily delayed first positive self-Ext
as s increases.

The original T_2(Γ) construction has just such a block exchange in its
Nakayama functor, already when Γ=k. For general Γ its off-diagonal
dual bimodule also need not be an invertible bimodule. Therefore the
present theorem does not prove the universal induced-module target.
Scalar rescaling of off-diagonal entries alone does not turn the block
exchange into a connected automorphism.

## 8. Source comparison and canonical implications

René Marczinzik, *Gendo-symmetric algebras, dominant dimensions and
Gorenstein homological algebra*, arXiv:1608.04212v2, explicitly asks
whether a quantum complete intersection can have a nonprojective
module with vanishing first self-Ext. The checkable locator is
`references/items/arxiv/1608.04212v2/source/arxiv-source.tex`,
lines 1034–1044, the second item of `Open Questions`. The source's
commutation convention changes the nonzero scalar parameters, not
the class of algebras. The official arXiv record still lists v2,
dated 2 September 2021, as the current version at this check.

The forward-citation command
`uv run python tools/reference_citations.py arxiv:1608.04212v2 --json`
completed both providers: Semantic Scholar returned 22 works and
OpenAlex nine, with 22 after deduplication. Both resolved the requested
arXiv paper. This was a discovery check, not a full-text priority audit
of every citing work, and its coverage is not claimed exhaustive.

The corollary gives an agent-proof negative answer to that question.
It is not a replacement of the owner's universal target, and no
additional campaign resolution is counted. The general induction
theorem and its proof are recorded here without a priority claim.

Claim 169 records the rigid-module classification and ARC equivalence.
Claim 164 is strengthened to the first-degree quantum test, retaining
its separate twist-invariance and fine-graded even-degree statements.
The universal class in claim 27 remains unresolved. No computation,
new data/ output, manuscript edit or independent-agent audit is used
as evidence for this note.
