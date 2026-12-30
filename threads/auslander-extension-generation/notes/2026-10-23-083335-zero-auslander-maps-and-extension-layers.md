# Zero-submodule Auslander maps and extension layers

Date: 2026-10-23T08:33:35+09:00
Agent: Codex (constructing agent)

Status: proved/agent, not independently audited or owner-checked. The
construction is an application of known triangulated Auslander theory and
the approximation proof of the coghost lemma. It is not presented as a new
ghost lemma, a generation-time bound, or a solution of an existing conjecture.
There are no computations or data outputs.

## Source checks and relation to existing work

The local catalog supplied both main sources before web discovery:

- Krause, *Morphisms determined by objects in triangulated categories*,
  [arXiv:1110.5625v1](https://arxiv.org/abs/1110.5625v1), local
  `references/items/arxiv/1110.5625v1/source/arxiv-source.tex`, lines 575--610
  (minimal determiners through injective envelopes), 613--710 (Serre duality,
  the Auslander bijection, and the cone determiner), and 714ff (classes of
  determiners). Use only these verified parts. The early module-theoretic
  cokernel formula at lines 305ff has an explicit correction footnote and
  is not used.
- Oppermann--Stovicek, *Generating the bounded derived category and perfect
  ghosts*, [arXiv:1006.3568v2](https://arxiv.org/abs/1006.3568v2), local
  `references/items/arxiv/1006.3568v2/source/arxiv-source.tex`, lines 650--689,
  especially lemma `classic_ghost`: the coghost lemma and its converse
  under a left-approximation hypothesis. Their terminology is covariant
  ghost and their generating class includes shifts. We give the direct
  proof for add M without shifts, where Hom-finiteness supplies approximations.

Focused searches also found the broader classical ghost/ideal literature;
no novelty inference is drawn from search results. Existing repository work
in `enomoto-questions` and `extension-closed-subcategories` already treats
finite AR-quiver reconstruction. The present construction uses actual
morphisms and their composition, so is not a replacement claim for those
results or a claim to reconstruct these maps from a bare quiver.

## 1. The zero submodule is a universal ghost

Let T be an essentially small, idempotent-complete, Hom-finite k-linear
triangulated category with Serre autoequivalence S. Fix M in T and put
Q=S^-1 M. Let G be the ideal of Q-ghosts:

    G(X,Y)={f:X->Y | Hom(Q,f)=0}.

Serre duality gives D Hom(Q,-)=Hom(-,M), naturally, so the condition is
equivalent to Hom(f,M)=0. This change from incoming Hom-tests to outgoing
Hom-tests is essential to the application.

Choose a left add M approximation u_Y:Y->M_Y. It exists because a basis
of the finite-dimensional vector space Hom(Y,M) gives a map to a finite
sum of copies of M through which every map to add M factors. Complete it
to a triangle

    X_Y --gamma_Y--> Y --u_Y--> M_Y -> X_Y[1].

First gamma_Y is a Q-ghost: any map a:Y->M factors through u_Y, so
a gamma_Y=0. Conversely, a Q-ghost f:Z->Y satisfies u_Y f=0 since
M_Y belongs to add M. Exactness of Hom(Z,-) on the triangle yields
f=gamma_Y h. Thus gamma_Y is a universal incoming Q-ghost into Y.

It is also right Q-determined. If every composite f h, for h:Q->Z,
factors through gamma_Y, then each f h is zero, since
Hom(Q,gamma_Y)=0. Hence f is a ghost and factors through gamma_Y.
Its image under Hom(Q,-) is zero, so its right equivalence class is
exactly eta_QY^-1(0) in the Auslander lattice.

This explains concretely why the zero point of an Auslander lattice
usually does not mean the zero morphism. It is a universal morphism
undetected by the chosen test object.

## 2. Iteration measures extension layers

Let B_1=add M. For n>=1, let B_n be the summand closure of n-fold
extensions of B_1. More explicitly, if U*V consists of objects E in
triangles U'->E->V'->U'[1] with U' in U and V' in V, put

    B_n=add(B_1 * ... * B_1), with n factors.

Finite sums are permitted and shifts are not adjoined. Associativity
follows from the octahedral axiom; taking summands between stages gives
the same summand-closed layers by adding split triangles.

Define Y_0=Y, Y_i=X_{Y_(i-1)}, and

    g_n(Y): Y_n --gamma_{Y_(n-1)}--> ... --gamma_Y--> Y.

**Proposition.** The following are equivalent:

1. Y belongs to B_n.
2. Every n-fold composite of Q-ghosts ending in Y is zero.
3. g_n(Y)=0.

Moreover, every such composite factors through g_n(Y).

Proof of universality. For n=1 it was proved above. In a composite of
n ghosts into Y, factor the last arrow through gamma_Y. Compose the
resulting lift with the preceding ghost; this is still a ghost since G
is an ideal. Apply induction to the n-1 ghosts into Y_1. This factors
the full composite through g_n(Y). Finite sums cause no change, since
their factorizations add. This proves (2) iff (3).

Proof that (1) implies (2). All ghosts are annihilated by Hom(-,M),
so they vanish when their target is in B_1. Suppose a target E fits
in a triangle U->E->V->U[1] with U in B_(n-1), V in B_1. The last
ghost in an n-fold composite into E becomes zero after composition
with E->V, hence factors through U. Its lift composed with the
preceding ghost is again a ghost. Induction kills the resulting
n-1-fold composite into U. The assertion passes to finite sums and
summands of targets. This is the standard coghost-lemma argument.

Proof that (3) implies (1). Each gamma_{Y_i} has cone in B_1.
Successive applications of the octahedral axiom imply that a cone of
g_n(Y) is an n-fold extension of B_1. If g_n(Y)=0, its triangle is
isomorphic to the split triangle of the zero map Y_n->Y, so that
cone is isomorphic to Y+Y_n[1]. Hence Y is a summand of an n-fold
extension of B_1. QED.

Consequently the extension- and summand-closed hull of M is

    {Y | G^n(-,Y)=0 for some n depending on Y}.

This is targetwise nilpotence, not a uniform nilpotence claim on all T.
In particular, add M is extension-closed precisely when

    g_2(Y)=0 implies gamma_Y=0 for every Y.

The test is exact but need not be an efficient algorithm: computing
successive approximations and compositions may still be difficult.
The argument does not assert a uniform bound, an enumeration theorem,
or novel generation-time estimates.

## 3. Why one fixed Auslander lattice is not enough

Every g_n(Y) is a ghost, so Im Hom(Q,g_n(Y))=0. If it were right
Q-determined, uniqueness in the Auslander bijection would identify it
up to mutual factorization with gamma_Y. Therefore, whenever

    gamma_Y != 0 but g_n(Y)=0,

g_n(Y) cannot be right Q-determined. Recording only the zero image in
Hom(Q,Y) loses the higher extension-layer information.

There is a systematic way to enlarge the test. Let Z_n be a cone of
g_n(Y). Krause's theorem says that g_n(Y) is right determined by
S^-1 Z_n. By Section 2, Z_n is in B_n, so these determiners belong to
the summand closure of n-fold extensions of Q. They need not be
minimal. Minimal determiners come from the injective envelope of the
defect functor, as in Krause's proposition `pr:min`; reducing this
abstract construction to useful data is a remaining research direction.

## 4. Explicit A2 example

Let T=Db(rep_k(1->2)), over any field. Write S_1,S_2 for the simples
and P_1=(k --1--> k). The ordinary exact sequence is

    0 -> S_2 --i--> P_1 --p--> S_1 -> 0.

Set M=S_1+S_2. The map p is a left add M approximation: Hom(P_1,S_1)=k
and Hom(P_1,S_2)=0. Its derived triangle identifies gamma_{P_1} with
i:S_2->P_1. For Y=S_2 choose the identity approximation; then
gamma_{S_2}:0->S_2 is zero. Thus

    gamma_{P_1}=i != 0,       g_2(P_1)=0.

This certifies P_1 in B_2 but not B_1. It also realizes the obstruction
in Section 3 in a category with only three indecomposable modules.

For the actual determiner, S sends P_1 to its corresponding injective
S_1, and S(S_1)=S_2[1]. Hence

    Q=S^-1 M=P_1+S_1[-1].

Directly, Hom(P_1,S_2)=0, while the map
Ext^1(S_1,S_2)->Ext^1(S_1,P_1) is zero since P_1 is injective. Therefore
Hom(Q,i)=0, in agreement with the general construction. A single
finite-dimensional algebra suffices here; no large-module or phantom
category assertion is involved.

## 5. What would constitute further progress?

The useful application is a bridge from Auslander lattices to extension
closure, with a single map certifying each failed extension-length bound.
The bridge itself is standard approximation theory expressed in Auslander
coordinates. Further progress should extract effective information about
minimal determiners, composition, or finite certificates that is not already
the ghost lemma in different notation.

For derived generation with shifts, the generating class is
add{M[i]: i in Z}, not add M. Existence of approximations to that class
is an extra hypothesis. In Db(mod A) for finite-global-dimension A,
Hom(Y,M[i]) vanishes outside a finite range for each fixed Y, so the
same construction can be made with a finite sum depending on Y.
No uniform range or improvement over Oppermann--Stovicek is asserted.

## Canonical implications

Create this authorized thread with the extension-layer criterion and the
fixed-determiner obstruction as its two claims. Keep known source credit
explicit. Do not modify the existing finite AR-reconstruction claims,
extension-closed-subcategory program, or its research-question list.
