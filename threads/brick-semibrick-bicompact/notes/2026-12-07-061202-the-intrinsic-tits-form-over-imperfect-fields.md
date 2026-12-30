# The intrinsic Tits obstruction without separability

Date: 2026-12-07T06:12:02+09:00
Agent: OpenAI Codex, sprint lead.
Status: proved/agent, pending independent audit and owner check.

Let A be basic finite dimensional over an arbitrary field. Write S_i for its simples, d_i=dim_k End(S_i), D=diag(d_i), and define the rational simple resolution matrix B by

    d_i B_ij = δ_ij d_i − dim_k Ext¹_A(S_j,S_i) + dim_k Ext²_A(S_j,S_i).

If A is E-finite, xᵀDBx>0 for every nonzero nonnegative real x. If an integral nonnegative x≠0 violates strict positivity, the slope with numerator g=Bx and denominator the ordinary positive projective weight 1 has infinitely many semistable slopes. We clear a denominator in g as needed. This intrinsic form and the [geometric invariant form](2026-12-07-055850-the-invariant-tits-form-over-nonsplit-fields.md) need not have the same entries over an imperfect field.

Suppose the indicated slope spectrum is finite. The [difference-presentation theorem](2026-12-07-050200-tensor-nilpotence-bounds-all-slopes.md) supplies a two-term complex U of projective bimodules, in homological degrees 1 and 0, of projective class N(g1ᵀ−1gᵀ) in the external projectives Ae_i⊗_k e_jA. Its degree-zero homology M is tensor-nilpotent. The graded algebra Γ=T_A M is therefore finite dimensional. To count minimal relations without a semisimple section over k, introduce the differential graded tensor algebra L=T_A U, giving the whole complex U internal degree one, distinct from its homological degree. Then L is connective in homological degrees and H₀L=Γ. The simples S_i are graded modules in internal degree zero under either augmentation to A.

There is a two-term relative bimodule resolution for the dg tensor algebra, given by the difference of the two multiplications

    L⊗_A U⊗_A L → L⊗_A L → L.

It is exact on the underlying complexes: in each tensor length the terms mark an interior letter or a cut of a word, and the consecutive cut differences span exactly the kernel of the sum of all cuts. The tensors displayed are the derived tensors as well: U is a bounded complex of left and right projectives, each tensor power is again bounded and projective on each side, and direct sums of these complexes are homotopically flat over A. Equivalently apply the same cut sequence to a projective A-resolution of S_j. Tensoring with S_j on the right gives a distinguished triangle of left dg modules. On taking derived Hom into S_i, the part from L⊗_A S_j computes ordinary Ext_A in internal degree zero, and the part from L⊗_A U⊗_A S_j computes derived Hom_A(U⊗_A S_j,S_i) with the extra homological shift by one and with internal degree one. Different internal degrees preclude connecting maps. The complex U⊗_A S_j has projective A-terms: for an external term Ae_l⊗ e_mA only m=j contributes and the result is d_j copies of Ae_l. Pairing with S_i gives d_i d_j for the term (i,j). Consequently in internal degree one the dimension of dg Ext¹ minus that of dg Ext² at (j,i) is N d_i d_j(g_i−g_j). In internal degree zero the two groups give the ordinary Ext¹, Ext² over A. Higher internal degrees contribute to neither group.

The ordinary graded Γ module category is the standard heart of graded dg L modules. For heart objects the first Ext agrees with derived Hom in degree one and the natural map from Yoneda Ext² to degree-two derived Hom is injective, also with any internal shift. Indeed if a first extension of the intermediate image in a two-extension lifts through the neighboring short exact sequence in the derived long exact sequence, it lifts as a first extension in the heart. Thus we have the exact first-arrow dimensions and an upper bound on the second-relation dimensions of Γ in every degree. At the level of the alternating simple-resolution matrix (divide row i by d_i for projective multiplicities), the upper bound is

    B − tN(g1ᵀ−1gᵀ)D.

This comparison does not require the terms of U to be minimal, any splitting of residue algebras, or an admissible path-algebra presentation. Minimal graded projective resolutions exist here by finite dimensionality, with positive grading and semisimple top in degree zero. If H(t)_ij is the polynomial of simple-i multiplicities of Γe_j, the first three terms of those resolutions give, coefficientwise,

    H(t) [B − tN(g1ᵀ−1gᵀ)D] ≥ I.

The polynomial matrices in this inequality have nonnegative Hilbert coefficients before the signed summation, and the potential excess in the third term increases the left side. At t=1/(N 1ᵀDx) the bracket applied to x equals (xᵀDBx)/(1ᵀDx) times 1. A nonpositive value contradicts the positive right side after multiplying by x. Rational and then real vectors follow by scaling, approximation, and the rational kernel on the support of an interior zero of a nonnegative form.

In global dimension at most two this is the full Euler form, hence every E-finite algebra over every field satisfies ext²(X,X)≥c(dim_k X)²+ext¹(X,X)−end(X) for all modules, with c>0 depending on the algebra. For a brick, end(X)≤lcm(d₁,…,dₙ) by Claim 10. Thus in every characteristic, with imperfect and nonsplit ground fields allowed, there are only finitely many bricks with ext²(X,X)≤f(dim_k X) for each subquadratic function f. For bounded dimensions this last assertion uses E-finite brick-discreteness over infinite fields and ordinary finite matrix counting over finite fields.
