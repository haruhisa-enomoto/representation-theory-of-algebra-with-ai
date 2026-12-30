# Regular Ext over nonsplit square-zero extensions

Date: 2026-12-05T04:41:32+09:00
Agent: OpenAI Codex, arithmetic discovery assignment.
Status: proved/agent, without independent or owner check.

Let 0→I→A→D→0 be an extension of finite-dimensional algebras over a finite field, where I²=0 and D has finite global dimension g. Let S be a simple left A-module, regarded as a D-module. If T_n=Tor_n^A(D,S) is a projective left D-module for all sufficiently large n, then Ext_A^h(S,A)≠0 for some h≥0. In particular GNC holds for A if I is projective as a D-D-bimodule, with no splitting assumed. A further sufficient condition for a particular S is that I_D be projective and all sufficiently late I^{⊗_D n}⊗_D S be projective on the left over D.

Let P_•→S be a finite-termwise projective A-resolution and put Q=D⊗_A P. Its terms are finite projective D-modules and H_n(Q)=T_n. The exact sequence of complexes

    0 → I⊗_D Q → P → Q → 0

is a sequence of left A-modules. In each degree it is the product-ideal sequence of a projective. Its connecting morphism identifies T_{n+1} with H_n(I⊗_D Q) for n≥1, and for n=0 as well because I acts by zero on S. If I_D is projective the latter group is I⊗_D T_n, proving the claimed tensor-power formula for every n. Projectivity over D^e implies I_D is projective and that I⊗_D(-) takes every finite left module to a D-projective: check this on the free bimodule D⊗_k D and pass to summands. More generally, when T_n is D-projective above a fixed degree, the hyper-Tor spectral sequence Tor_p^D(I,T_q)⇒H_{p+q}(I⊗_D Q) identifies the edge I⊗_D T_n with that target for all large n. Rows with q small have p≤g, and the other positive-p terms vanish. Thus for all large n

    δ_n:T_{n+1} ≅ I⊗_D T_n.

For any finite left D-module V the hyper-Ext spectral sequence Ext_D^p(T_q,V)⇒H^{p+q}Hom_D(Q,V), with the same finite-strip and eventual projectivity argument, identifies evaluation on cycles with an isomorphism

    Ext_A^n(S,V) ≅ Hom_D(T_n,V)

for all sufficiently large n. The bound on n is uniform in V. Derived restriction is valid since Hom_A(P,V)=Hom_D(Q,V). Both spectral sequences have finite filtrations on each diagonal.

Assume RHom_A(S,A)=0. The connecting morphisms Ext_A^n(S,D)→Ext_A^{n+1}(S,I) for the coefficient extension are isomorphisms. Under the preceding identifications and δ_n, each one is the map

    Hom_D(T_n,D) → Hom_D(I⊗_D T_n,I),   f ↦ I⊗_D f

up to the convention on the sign of connecting maps. Indeed take a cocycle Q_n→D inducing f on homology, and lift the composite P_n→Q_n→D to an A-map u:P_n→A by projectivity. The connecting cocycle is u d_{n+1}, valued in I and hence factoring through Q_{n+1}. For a cycle z in Q_{n+1}, lift to an element x in P_{n+1}. The element d x belongs to I P_n; its class is δ_n[z]. On I P_n the lift u is multiplication after I⊗_D(Q_n→D), proving the formula. This also proves compatibility with every summand of the regular D-module, by postcomposition with its projector.

Set F=I⊗_D(-). The functorial map Hom_D(T_n,V)→Hom_D(FT_n,FV) is therefore an isomorphism for V=D, and then for every finite projective V by additivity and direct summands. Choosing V=T_n gives End_D(T_n)≅End_D(T_{n+1}) in all sufficiently high degrees. Bounded endomorphism dimension bounds the number of indecomposable summands of the projective T_n, and thus their vector-space dimensions. With R=D/rad D=A/rad A, the hyper-Tor spectral sequence Tor_p^D(R,T_q)⇒Tor_{p+q}^A(R,S) now gives bounded dimensions of Tor_n^A(R,S); in fact the high terms are R⊗_D T_n. Hence the terms, and therefore the syzygies, of a minimal A-projective resolution of S have bounded dimensions.

Over a finite field only finitely many A-module isomorphism classes have these bounded dimensions. A repeated syzygy contradicts RHom_A(S,A)=0. Explicitly if N_i=Ω^i S, then the exact dual of the minimal resolution gives a minimal projective resolution 0→P_0^*→...→P_{i-1}^*→N_i^*→0, so pd_{right A} N_i^*=i−1 for every i≥1. The resolution cannot terminate because a nonzero finite-pd module has nonzero top regular Ext (and a nonzero projective has nonzero Hom into A). This proves the theorem.

## What a deformation of Tang's ordinary coefficient would require

The source algebra D=B×E and its returning coefficient X has only off-diagonal bimodule components. In D^e the four central factor idempotents separate D, supported diagonally, from X, supported off-diagonally. Thus HH²(D,X)=0 and all square-zero extensions with these fixed data split. A diagonal component is needed to introduce the Hochschild class. If all added and existing coefficients are projective over D^e, the nonsplit theorem above still rules out a simple failure.

A small example shows that a visibly inhomogeneous return is allowed by the stronger theorem. Use the quiver 1⇒2⇒3→1, with arrows a,a':1→2, b,b':2→3 and c:3→1. Kill paths with two occurrences of c and impose

    b a = b' a c b a'.

Over the quotient D by c we have b a=0, with gldim D≤2. Every surviving path has zero or one c, and replacing b a inside a one-c path kills it. The displayed replacement in a zero-c path produces a one-c path with neither side containing b a, so it gives a basis of normal paths. Then I=(c)≅De₁⊗_k e₃D is projective over D^e. Both outer spaces have dimension six; D has dimension ten, hence dim A=46. Its square-zero extension is genuinely nonsplit. Any section fixing the vertex idempotents would lift the arrows by elements of I; lifting b a changes b' a c b a' only by b(e₂ I e₁)+(e₃ I e₂)a. In the displayed tensor bimodule these boundary terms have first tensor word ending in b or second tensor word starting in a, whereas b' a⊗b a' has neither property. General sections can first be conjugated by a unit congruent to 1 modulo I so that the complete lifted primitive idempotents agree. The displayed relation also admits no strictly positive weight assignment to these named arrows: w(b')+w(a')+w(c)=0 would be required. No stronger nongradability statement is used.

## A shorter field-independent theorem for a left-projective coefficient

Over any field, if I is projective as a left D-module and D has finite global dimension, then GNC holds for A. For a finite projective left D-module V, choose its projective A-lift rather than an algebra section: for V=D e one lifts the idempotent to A. The kernel of the projection is I e=I⊗_D V, naturally as an inflated D-module. Thus the operation F:V↦I⊗_D V takes finite projectives to projectives under the left-projectivity hypothesis. Fix indecomposable D-projectives V_1,...,V_t, and write M_{ij} for the multiplicity of V_j in F(V_i).

Suppose a simple S satisfies RHom_A(S,A)=0. Put (u_h)_i=dim Ext_A^h(S,V_i). The long exact sequence for each lifted projective gives u_h=M u_{h+1} for h≥0. Its beginning gives M u_0=0, because each F(V_i) embeds in an A-projective and Hom_A(S,A)=0. For every h, iteration puts u_h in the stable image of M on ℚ^t. On this finite-dimensional stable image M is invertible. It follows successively that u_0,u_1,... all vanish. Inflating a finite D-projective resolution of S then gives RHom_A(S,S)=0, a contradiction. This argument covers the 46-dimensional example and all D^e-projective coefficients without restricting the field. The preceding eventual-projectivity-of-Tor theorem applies separately to a particular S even when I itself is not left projective.
