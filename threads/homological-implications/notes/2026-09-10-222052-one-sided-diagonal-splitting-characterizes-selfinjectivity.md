# One-sided split diagonal coresolutions already force selfinjectivity

Date: 2026-09-10T22:20:52+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; independent full proof audits recorded in the linked audit note.

Audit: [Independent proof checks](2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md); mathematical text frozen at 21:51:47.

## 1. The precise extra structure under test

Let A be a nonzero finite-dimensional algebra over an arbitrary field k. Write A^e=A tensor_k A^op, and identify left A^e-modules with A-bimodules in the usual way. As a bimodule, A^e is A tensor_k A with left action on the first factor and right action on the second.

The active conjecture says diagonal Gorenstein-projectivity is invariant under derived equivalence. The proposed extra input was that a complete projective bimodule resolution of the diagonal should be split exact after restriction to each ordinary module side, allowing one to remove the degree shift after two-sided tilting.

This note separates the two halves of such a resolution. The projective-resolution half is indeed split exact on each ordinary side. The coresolution half has a much stronger requirement: even its first ordinary left splitting forces selfinjectivity of A. Thus this cannot be treated as automatic extra structure of a hypothetical nonselfinjective diagonal-GP algebra.

## 2. The first-splitting theorem and its actions

The following are equivalent:

1. A is selfinjective.
2. There is a finite projective A^e-module P and a bimodule map eta:A->P admitting a left A-linear retraction.
3. There is such a map admitting a right A-linear retraction.

In statements 2 and 3, the retraction is not required to be bimodule-linear. Its existence already makes eta monic.

Here is a direct proof of 2=>1. Choose a bimodule split inclusion P->(A tensor_k A)^r and compose eta with it. A left retraction still exists, so it suffices to handle this free target. Write the j-th component as

    eta_j(1)=sum_i x_ji tensor y_ji.

The bimodule condition is exactly

    sum_i a x_ji tensor y_ji
      =sum_i x_ji tensor y_ji a        for every a in A. (1)

For psi in DA, set

    f_j(psi)=sum_i x_ji psi(y_ji).

Use the LEFT action (a psi)(y)=psi(ya) on DA. Applying a functional to the second tensor factor in (1) proves

    f_j(a psi)=a f_j(psi).

Thus each f_j: _A DA -> _A A is left A-linear. Conversely every such map determines a centralizing tensor by the same vector-space duality.

Every left A-linear map r_j:A tensor_k A->A has the form

    r_j(x tensor y)=x g_j(y)

for a k-linear map g_j:A->A. Express g_j(y)=sum_l psi_jl(y) a_jl using a basis of DA and coefficients a_jl in A. A left retraction gives

    1=sum_j r_j eta_j(1)
     =sum_j,l f_j(psi_jl) a_jl.                        (2)

Let tau_L be the trace of _A DA in _A A, the sum of the images of all left A-linear maps DA->A. It is a two-sided ideal: right multiplication on A preserves left A-linearity. Equation (2) therefore gives 1 in tau_L. Hence a finite direct sum of DA admits an epimorphism onto A. Since _A A is projective, that epimorphism splits. DA is injective, so _A A is injective. For finite-dimensional algebras this is selfinjectivity on both sides.

Conversely, if A is selfinjective, the finite injective cogenerator DA has a finite sum containing _A A as a summand. Choose left maps f_j:DA->A and elements psi_j in DA with sum_j f_j(psi_j)=1. Let eta_j(1) be the centralizing tensor corresponding to f_j. Set

    r_j(x tensor y)=x psi_j(y).

Then sum_j r_j eta_j is the identity of _A A. This proves 1=>2 without a splitness, separability, or Frobenius-form assumption on the chosen algebra. Applying the argument to A^op proves equivalence with 3.

The trace used here is tau_L. It is not silently identified with the right trace tau_R from HI99; the opposite proof uses tau_R.

## 3. The two halves of an actual complete resolution

Suppose the diagonal A is Gorenstein-projective over A^e. Fix a complete resolution by finite A^e-projectives. Its coresolution half has short exact sequences

    0 -> Z_i -> P_i -> Z_(i+1) -> 0,
    Z_0=A,                 i>=0.                       (3)

If A is not selfinjective, neither ordinary restriction of the first sequence in (3) splits, by Section 2. More precisely, on the left the connecting homomorphism

    Hom_A(A,A) -> Ext_A^1(Z_1,A)

sends the identity to that nonsplit extension class. Consequently Ext_A^1(Z_1,A) is nonzero. Since the P_i are projective as left A-modules, dimension shifting and the length-i truncated projective resolution give, for every i>=1,

    pd_A Z_i=i,
    Ext_A^i(Z_i,A)=Ext_A^1(Z_1,A) !=0.                 (4)

The opposite argument gives simultaneously

    pd_(A^op) Z_i=i.                                   (5)

No minimality of the complete resolution is needed. The proof of (4)–(5) uses only an infinite projective bimodule coresolution, not its additional Hom(-,A^e)-exactness. It recovers the familiar finitistic-dimension obstruction, rather than resolving it.

In contrast, the projective-resolution half ending in A is split on both ordinary sides. The first epimorphism onto A splits because A is projective on each side; its kernel is then projective on each side, and the same argument continues inductively. Extending this correct statement to the opposite half would overlook precisely the nonzero extension class above.

If A is selfinjective, every sequence in (3) does split on each ordinary side: start with Z_0 projective-injective and induct. Thus the distinction is exact, not a failure to choose a sufficiently convenient complete resolution.

## 4. The relative exact-category test

Let B(A) be the full subcategory of finite A-bimodules that are projective as both left and right A-modules. Equip it with the inherited exact sequences. These sequences split on each ordinary side because their quotients are ordinary projectives.

B(A) has enough projectives, and its projective objects are exactly the finite A^e-projectives: take an A^e-projective epimorphism onto an object of B(A); its kernel remains in B(A) by the ordinary splittings. This also proves the assertion about projective objects by a relative splitting.

The diagonal can be a cycle of a complete projective resolution INSIDE this exact category only if its first coresolution map A->P has cokernel in B(A). That gives a left splitting and forces A selfinjective by Section 2.

Conversely, if A is selfinjective, then A^e is selfinjective: D(A^e)=DA tensor_k D(A^op) is projective over A^e because its two factors are projective over their respective algebras. A complete projective A^e-resolution of A exists. The induction in Section 3 puts every cycle in B(A), and Hom into finite A^e-projectives is exact. Hence it is a complete resolution inside B(A).

Therefore

    diagonal A is Gorenstein-projective inside B(A)
      iff A is selfinjective.                          (6)

The proposed relative exact-category improvement is consequently stronger than the available ordinary A^e-GP input by exactly the unresolved selfinjectivity conclusion of the Gorenstein bimodule conjecture. No nonselfinjective diagonal-GP algebra is constructed here; no strict separation of these classes is claimed.

## 5. Bounded conclusion and prior-state comparison

This is a direct first-step obstruction to the particular degree-cancellation argument. Two-sided tilting may transport a bounded GP representative, but the complete source resolution has not been shown to live in the category of bimodules projective on both ordinary sides. Its negative/projective-resolution half does; its positive/coresolution half would already force selfinjectivity if it did.

The trace ideals and their distinction are already recorded in HI99 and `notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md`. The source characterization of diagonal GP, and the known finite-findim implication, are in Cruz–Marczinzik arXiv:2508.18398v2, `source/Bimodules_and_dominant_dimension.tex`, lines 1145–1163 and 1229–1238. This note adds the explicit ordinary-splitting test and exact relative-category boundary for the current transport attempt; it does not claim a new finitistic-dimension implication or settle derived invariance.

No literature acquisition, QPA computation, data output, or canonical edit was made in this bounded follow-up.

## Canonical implications

HI140 records the one-sided splitting equivalence and the exact ordinary projective dimensions of the cosyzygies. It closes the proposed side-split transport argument for diagonal Gorenstein-projectivity. Derived invariance and the Gorenstein bimodule conjecture remain open. The [full independent audit](2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md) passed Sections 1–5.
