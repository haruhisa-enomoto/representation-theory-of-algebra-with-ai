Date: 2026-09-09T10:51:35+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# Combining orthogonal extension endpoints

Let A be a finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic. All modules are finite-dimensional
right modules. Let S be a brick, so End_A(S)=k. Let V_1,...,V_t be nonzero
indecomposables with Hom_A(S,V_i)=0 and Hom_A(V_i,V_j)=0 for i≠j.
Write R_i=End_A(V_i), E_i=Ext_A¹(V_i,S), and d_i=dim_k E_i.

The corrected detector exists if, after reindexing, one of the following
holds:

- d_1,d_2≥2;
- d_1≥2 and d_2,d_3≥1;
- d_1,d_2,d_3,d_4≥1.

Here a detector means indecomposable U,V with Hom_A(U,V)=0 and a
nonuniserial End(U)-End(V) bimodule Ext_A¹(V,U). This is a sufficient
criterion, not an exhaustive list of possible configurations. No vanishing
of Ext between the V_i, or of Hom(V_i,S), is assumed.

## One universal extension

If some E_i is already nonuniserial as a right R_i-module, the pair S,V_i
is a detector. Thus in the first two cases we may assume all the E_i
under consideration are uniserial. Put P=D E_1 and p=d_1. This is a left
R_1-module, dual to the right action on E_1. Form the extension

0→S⊗P→W→V_1→0

whose class is the canonical tensor in E_1⊗D E_1 corresponding to
the identity of E_1. This definition is independent of a chosen dual basis.

An endomorphism of W preserves S⊗P because Hom(S,V_1)=0. If its
quotient action is b∈R_1 and its kernel action is a∈End_k(P), extension
compatibility with the canonical tensor is equivalent to
a=D(−·b), the natural left action of b on P. In particular a is uniquely
determined by b, and every b occurs by Yoneda lifting. We obtain a
surjective algebra map End(W)→R_1 with square-zero kernel
Hom_A(V_1,S⊗P). Hence End(W) is local and W is indecomposable. Its
action on the kernel coefficient space P is precisely the R_1-action;
the square-zero kernel acts trivially there.

For j≠1, Hom(W,V_j)=0 follows from Hom(V_1,V_j)=Hom(S,V_j)=0.
Applying Hom(V_j,−) to the extension gives an injection

i_j: P⊗E_j=Ext_A¹(V_j,S⊗P) → Ext_A¹(V_j,W),

because Hom(V_j,V_1)=0. Its image is stable under End(W) and R_j:
the former preserves the displayed kernel, and naturality of pushout and
pullback identifies its action with the R_1-action on P. The map
End(W)→R_1 is surjective with nilpotent kernel, so radical actions on
this image are exactly the R_1 and R_j radical actions on P⊗E_j.

## Two extension spaces of dimension at least two

Assume p≥2 and d_2≥2. The uniserial left R_1-module P and right
R_2-module E_2 each have one-dimensional nonzero radical layers. Let
Λ=R_1⊗R_2^op, a local algebra with residue k. On P⊗E_2 its radical
acts as

J_Λ(P⊗E_2)=J_(R_1)P⊗E_2 + P⊗E_2 J_(R_2).

The quotient of this radical by its square action is the direct sum

(J_(R_1)P/J_(R_1)²P)⊗(E_2/E_2 J_(R_2))
  ⊕ (P/J_(R_1)P)⊗(E_2 J_(R_2)/E_2 J_(R_2)²),

of dimension two. Thus P⊗E_2 is nonuniserial. Its stable image under
i_2 supplies a nonuniserial subbimodule of Ext(V_2,W), and W,V_2 is
the desired pair. The family construction then gives lengths
q(p length(S)+length(V_1)+length(V_2)) for every q≥1.

## One large extension space and two additional endpoints

Assume d_1≥2 and d_2,d_3≥1. If d_2 or d_3 is at least two, the
preceding case applies. We may therefore assume d_2=d_3=1. Their
right endpoint actions are scalar residue actions. Continue with the
universal extension W and P above. Choose x∈P outside J_(R_1)P;
it generates the uniserial left R_1-module P. Using a nonzero basis
of E_2, form the extension

0→W→Z→V_2→0

with nonzero class i_2(x). Since W,V_2 are indecomposable and
Hom(W,V_2)=0, its middle term Z is indecomposable by the elementary
nonsplit-extension argument. Also Hom(Z,V_3)=0.

Every endomorphism of Z preserves W, since Hom(W,V_2)=0. Its
restriction to W induces some r∈R_1; its quotient action on V_2
acts on the one-dimensional E_2 by a scalar λ. Extension compatibility,
and injectivity of i_2, imply r x=λx. Thus its action on P preserves
both kx and J_(R_1)P. The latter is preserved by every element of R_1.
Since P has simple top and dimension at least two, this is a decomposition

P=kx ⊕ J_(R_1)P

into two nonzero submodules for the actual restricted action of End(Z).
No commutativity of R_1 is needed; preserving the line kx is enough.

The map Ext(V_3,W)→Ext(V_3,Z) is injective because Hom(V_3,V_2)=0.
Composing it with i_3 embeds P (after choosing a basis of E_3) as a
stable End(Z)-R_3 subbimodule. The right R_3-action is scalar, so the
displayed two summands remain subbimodules. This image is nonuniserial,
and therefore the ambient Ext(V_3,Z) is nonuniserial. This proves the
detector Z,V_3. Its families have lengths
q(p length(S)+length(V_1)+length(V_2)+length(V_3)).

## Four nonzero extension spaces

This case does not require the E_i to be uniserial. For i=1,2,3,4,
choose a nonzero e_i in a one-dimensional simple right R_i-submodule
of E_i. Thus e_i rad(R_i)=0. Put

v_1=(1,0), v_2=(0,1), v_3=(1,1) in k².

Form the extension

0→S²→W→V_1⊕V_2⊕V_3→0

whose components are e_i⊗v_i for i=1,2,3. Hom(S,V_i)=0 ensures
preservation of S² by every middle endomorphism. Mutual Hom orthogonality
gives End(V_1⊕V_2⊕V_3)=R_1×R_2×R_3. Compatibility for an endomorphism
with kernel matrix a and quotient actions b_i is

a v_i=bar(b_i) v_i,  i=1,2,3,

where bar(b_i) is its residue scalar. The three distinct lines force
a=λI and bar(b_1)=bar(b_2)=bar(b_3)=λ. The compatible-pair algebra
is therefore the subalgebra of R_1×R_2×R_3 with equal residues, which
is local with radical rad(R_1)×rad(R_2)×rad(R_3). The map from End(W)
onto this algebra is surjective with square-zero kernel, again by
Yoneda lifting and factorization through the quotient and kernel.
Thus W is indecomposable, and rad End(W) acts by zero on S².

We have Hom(W,V_4)=0, and Hom(V_4,V_1⊕V_2⊕V_3)=0 gives an
injection Ext(V_4,S²)→Ext(V_4,W). The image of k e_4⊗k² is a
two-dimensional stable subbimodule killed by both endpoint radicals.
Hence W,V_4 is a detector. The families have lengths
q(2 length(S)+Σ_(i=1)^4 length(V_i)). The three lines used above remain
distinct in characteristic two.

## Relation to the finite torsion reduction

The finite torsion reduction supplies Hom(S_f,V_i)=0 automatically for
all quotient indecomposables when its supported set contains f. The
additional hypotheses here are mutual Hom orthogonality and the displayed
Ext-dimension patterns. Whenever they occur in that finite list, the
construction assembles suitable larger indecomposable endpoints. It does
not prove that one of these patterns occurs for every distributive
minimal infinite algebra.

All arguments are Yoneda lifting, nilpotent endomorphism ideals, elementary
tensor filtrations, and the previously proved extension-family construction.
There is no no-gap, BT, standardness, covering, classification, or computation
input, and no characteristic restriction.

## Canonical implications

The three sufficient configurations give a partial extraction theorem for
the [finite torsion description](2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md).
They do not exhaust its possible endpoint configurations. Universal
nonuniserial-extension detection remains open. The
[independent audit](2026-09-09-105135-independent-audit-of-orthogonal-extension-amalgamation.md) verifies all
three constructions, their actual endpoint actions, and their branch-specific
family lengths in every characteristic.
