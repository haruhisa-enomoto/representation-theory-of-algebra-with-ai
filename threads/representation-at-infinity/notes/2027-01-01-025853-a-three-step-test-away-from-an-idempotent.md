# A three-step test away from an idempotent

Date: 2027-01-01T02:58:53+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Use finite-dimensional algebras over a field k. Let Γ have
finite global dimension, let e∈Γ be an idempotent and set A=eΓe.
Assume the following condition on **left** Γ-modules.

    Every simple L with eL=0 has projective dimension at most three.

Then every ordinary k-linear triangle functor T_A→T_B on
singularity categories of finite **right** modules with thickly
generating image forces finite little **left** finitistic
dimension of B. In particular this holds for A itself. There
is no bound of three required at the other simples.

More precisely, the finite Tor windows and the arrow rank
windows of the
[representation dimension calculation](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md)
hold under these hypotheses, with eΓ in place of G^*
throughout (2) and the proof of the finite-pd bound. In
particular the statement applies to all corners of all
algebras of global dimension at most three.

Here is the reduction. Use the additive category C of finite
projective right Γ-modules. Use P=eΓ as its distinguished
object. For a finite right Γ-module Y write L(Y)=Ye, a right
A-module. The functor L is exact, with L(P)=A. For Y in C
also use the left A-module

    Y^♯ = Hom_Γ(Y,P).

In the calculation cited above, take the functors H^i on
Dᵇ(mod-A) as before and restrict by L to C. The covariant
functor M_i on C is a left Γ-module by evaluation at Γ.
Its value at P is zero, so eM_i=0 and the hypothesis gives
a resolution (3) of length at most three. Evaluation of the
resolution at P gives (8) with ♯ in place of *.

For clarity, every use of a test functor s in (4) is still
valid. Take the fixed projective resolution of the right
Γ-module s, now represented in C by projectives Y_p. The
stupid filtration is that of the complex with terms Y_p e.
It represents se=s(P) by exactness of L, which proves the
same abutment. Use first the simple s with se=0. These are
indexed by indecomposable projectives outside add P, so
deletion of projective summands in (6) is replaced by deletion
of the summands in add P. Next use the tests

    s_j(Y)=Tor_j^A(V,Y^♯).

They give s₀(P)=V and s_j(P)=0 for j≥1 as required. Thus (7)
and the entire calculation (9)–(11) apply unchanged. Every
Y^♯ belongs to add(eΓ) as a left A-module, which gives the
stated replacement in the finite-pd argument. The proof for
arrows uses the resulting formula for modules over A alone.

In particular no fullness or faithfulness of L on projectives
is needed, and one does not need a comparison of global
dimensions under passage to a corner.
