# Finitely presented reflexive completion and the duality analogies

Date: 2026-09-13T21:31:35+09:00
Agent: /root
Status: proved/agent for the completion theorem; classical duality inputs below

The owner questions whether ref_lf is the best construction and asks
whether its triple-iteration identity resembles a dual/triple-dual
identity for infinitely generated modules, perhaps involving purity.
Reconsidering the earlier finite-presentation convention gives a simpler
completion assignment on all Hom-finite categories.

## The finitely presented construction

Let C be essentially small, Hom-finite, additive, idempotent complete
and k-linear. Define

    Ψ(C)=ref_fp C
        ={F∈mod C : F∨∈mod(C^op), δ_F:F→F∨∨ is invertible}.

Here F∨(c)=Nat(F,C(−,c)), with the corresponding covariant definition.
Both finite-presentation requirements are part of the definition.
Without weak cokernels, the second is not automatic. Conjugates are
formed in the large functor categories, which are abelian.

**Theorem.** Ψ(C) is essentially small, Hom-finite, additive and
idempotent complete. Yoneda gives a fully faithful embedding C→Ψ(C),
and the Yoneda embedding Ψ(C)→Ψ²(C) is an equivalence. Moreover

    Ψ(proj A)≃ref A

for every finite-dimensional k-algebra A.

Thus Ψ gives one-step idempotent completion up to equivalence on the
whole Hom-finite domain, without (FI), weak kernels, weak cokernels or
dualizing hypotheses. As before, no extension to arbitrary k-linear
functors or unrestricted reflector/monad assertion is included.

## Proof: finiteness

Finitely presented functors over C have finite-dimensional values.
If h_c→F is epic and G is finitely presented, then

    Nat(F,G) ↪ Nat(h_c,G)=G(c),

so Hom spaces in Ψ(C) are finite-dimensional. Finite presentations
form a set up to isomorphism after choosing a skeleton of C. Finite
direct sums and direct summands preserve finite presentation, the
finite-presentation condition on conjugates, and reflexivity. Hence
Ψ(C) has all the required ambient properties. Representables and their
conjugates are representable, proving the Yoneda inclusion.

## Proof: idempotence

Put E=Ψ(C) and j:C→E. The restriction formulas from the preceding
note apply to any full category of reflexive C-functors containing
representables, independently of the local finiteness convention.
For clarity, the needed formulas are established here.

Right adjoints to restriction on the two sides are

    R(F)(X)=Nat_C(X,F),
    L(G)(X)=Nat_{C^op}(X∨,G),       X∈E.

They send X and X∨ respectively to the contravariant and covariant
representables of X in E. The second assertion follows from the
duality on reflexive functors,

    E(X,Y)≅Nat_{C^op}(Y∨,X∨).

If H is a contravariant functor on E and F=j*H, adjunction gives

    H∨(X)≅Nat_C(F,X),
    j*(H∨)≅F∨,
    H∨∨(X)≅Nat_{C^op}(F∨,X∨)
             ≅Nat_C(X,F∨∨).                           (1)

The final isomorphism is the conjugacy adjunction. Under (1), δ_H
is H→R(F)→R(F∨∨), where the first map is the restriction-adjunction
unit and the second comes from δ_F. This can be checked on the
evaluation pairings, and in particular j*(δ_H)=δ_F.

Suppose now H∈Ψ(E). Choose a finite presentation

    E(−,X₁)→E(−,X₀)→H→0.

Restriction gives X₁→X₀→F→0 in Mod C. Since X₀ and X₁ are
finitely presented, so is their cokernel F. This uses closure of
finitely presented modules under cokernels of maps between them,
which holds even when mod C is not abelian.

Likewise, restrict a finite presentation of H∨ by covariant
representables of E. These restrict to the corresponding X∨,
which are finitely presented by the definition of E. Therefore
j*(H∨)=F∨ is finitely presented. Finally δ_F is invertible by
restriction of δ_H. Thus F∈E.

Formula (1) now gives H≅R(F)=E(−,F), a representable. Conversely
every representable on E and its conjugate are finitely presented
and reflexive. This proves that E→Ψ(E) is an equivalence.

For C=proj A, evaluation at A identifies mod C with mod A. Conjugacy
becomes Hom_A(−,A), and its value on a finite module is finite and
finitely presented. Thus Ψ(proj A)≃ref A, as claimed.

## Interpretation and limits

For the equivalence relation Ψ(C)≃Ψ(C'), the fixed category Ψ(C)
itself is a canonical largest representative under compatible Yoneda
embeddings into the common completion. A general least possibly infinite
representative is not supplied by this theorem.

For Hom-finite C there is a canonical full inclusion Ψ(C)⊆Φ(C),
where Φ=ref_lf. This inclusion can be strict: for finite-support families
of finite vector spaces, Ψ(C)=C, while Φ(C) is the arbitrary-family
category with infinite-dimensional endomorphism spaces.

The locally finite theorem remains correct, but its two-cycle is not
an unavoidable feature of a completion theory extending A↦ref A.
The two-sided finite-presentation convention gives a construction that
already satisfies the desired Hom-finiteness and one-step idempotence.
This does not prove that the two completions agree under (FI) alone,
or settle the earlier finite-presentation realization gap without weak
kernels/cokernels. Idempotent completion and realization over a finite
algebra are separate assertions.

## Ordinary algebraic duals: a retract, not reflexivity

For a module M and the usual algebra dual M*=Hom_A(M,A), evaluation
satisfies the triangle identity

    (δ_M)* ∘ δ_{M*} = id_{M*}.                         (2)

Indeed both sides evaluated on f∈M* and m∈M give f(m). Thus the
canonical M*→M*** is a split monomorphism. It need not be an
isomorphism. The same identity holds for vector-space duality and
character duality, as instances of a contravariant adjunction.

Over a field, an infinite-dimensional vector space W is not
algebraically reflexive. To see failure of surjectivity directly, choose
a basis B of W. The finite-support coordinate functionals form a proper
subspace k^(B)⊊W*=k^B. A nonzero functional on k^B/k^(B), pulled
back to W*, is an element of W** annihilating every coordinate
functional. If it were evaluation at w, all coordinates of w would
vanish, contradicting nonzero-ness. Applying this to W=V* for infinite
V shows that even a dual vector space need not be algebraically reflexive.

## Purity and continuous duality are different relevant memories

For a ring R use character dual M+=Hom_Z(M,Q/Z). Every character
dual is pure-injective. The evaluation M→M++ is pure, and is split
when M is pure-injective. Thus M+ is a direct summand of M+++;
pure-injectivity does not assert equality or ordinary reflexivity.

Checked reference: Zhaoyong Huang, *Duality of Preenvelopes and Pure
Injective Modules*, arXiv:1306.4088v1, Canadian Mathematical Bulletin
57 (2014), 318–325, DOI 10.4153/CMB-2013-023-x. Local source
`references/items/arxiv/1306.4088v1/source/arxiv-source.tex`, lines
331–338, invokes the split-evaluation criterion for pure-injectives;
lines 345–351 state pure-injectivity of character modules. The general
pure-evaluation and equivalence with split evaluation are also stated
and proved in Henning Krause, *Homological Theory of Representations*,
Proposition 12.4.7, publicly available at
https://www.math.uni-bielefeld.de/~hkrause/HomTheRep.pdf.

For the purity assertion one can use (2) directly: the dual of evaluation
is a split epimorphism, so after the tensor–Hom adjunction, every tensor
of evaluation is injective because character duality detects exactness.
Pure-injectivity of M++ then gives the split-evaluation characterization.
Pure-injectivity of a character dual follows by tensor–Hom adjunction
and the injectivity of Q/Z applied to a pure short exact sequence.

The field version replaces character dual by D=Hom_k(−,k); the same
tensor–Hom proofs work for modules over a k-algebra. This D is different
from Hom_A(−,A). In particular purity does not automatically characterize
the finite reflexive A-modules under discussion.

The more literal infinite-dimensional reflexivity statement is Lefschetz
duality. Give a vector space V the discrete topology and V*=Hom_k(V,k)
the topology of pointwise convergence. Then V* is linearly compact,
and its continuous dual is canonically V. In coordinates,

    (⊕_I k)*=∏_I k,
    Hom_cont(∏_I k,k)=⊕_I k.                           (3)

The second equality uses continuity: a continuous functional on a product
of discrete copies of k factors through a finite subproduct. Thus
discrete vector spaces and linearly compact vector spaces are dual,
even in infinite dimension, when topology and continuous maps are kept.

Checked source: Ilaria Castellano and Anna Giordano Bruno, *Topological
entropy for locally linearly compact vector spaces*, arXiv:1701.00676v1,
Topology and its Applications 252 (2019), 112–144, DOI
10.1016/j.topol.2018.11.009, local `source/arxiv-source.tex`,
lines 432–457. This states the continuous dual topology and Lefschetz
biduality, including the discrete/linearly-compact restriction. Only
this background duality is used, not the entropy results.

## The triple iteration in the locally finite construction

The precise analogue for Φ³≃Φ is a polarity. Inside E=Φ(C), for a
full subcategory A define

    A^⊥={X∈E : E(a,X), E(X,a) are finite-dimensional for all a∈A}.

This is order-reversing and satisfies A⊆A^⊥⊥ and A^⊥⊥⊥=A^⊥,
because the finite-Hom relation is symmetric. For intermediate
j(C)⊆A⊆E, the preceding note identifies Φ(A)≃A^⊥. Thus that
triple-iteration identity has a Galois-connection explanation. It is
not a statement that each algebraic dual module is reflexive.

The idempotence of Ψ is instead the finite-presentation restriction
argument above. Its proof uses the enriched Isbell conjugacy adjunction
recorded in Avery–Leinster, *Isbell conjugacy and the reflexive completion*,
arXiv:2102.08290v2, local `source/icrc6_bis.tex`, lines 300–375. No
unqualified appeal to their later Set-valued idempotence theorem is made.

## Canonical implications

Two-sided finitely presented reflexive completion is now proved
idempotent on the whole Hom-finite domain and agrees with ref A on
finite algebras viewed as proj A. It is a better-supported candidate
for the owner's desired one-step Hom-finite completion than ref_lf.
This is an agent assessment of suitability, not an owner designation
of a new program or a claim of literature novelty. Infinite module
duality through topology or purity is relevant background but must not
be conflated with algebraic A-reflexivity or with either categorical
completion assignment.
