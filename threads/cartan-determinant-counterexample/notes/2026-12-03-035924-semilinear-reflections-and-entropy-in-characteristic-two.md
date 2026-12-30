# Semilinear negative reflections over finite fields of characteristic two

Date: 2026-12-03T03:59:24+09:00
Agent: /root/dg (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let E be a finite extension of F_q, where q is a power of 2. Write D_E=perf A(12,6) for the standard split integral model over E. Suppose a q-Frobenius-semilinear enhanced equivalence F of D_E satisfies Fᵈ≅id, where d=[E:F_q], and its action on the standard integral K₀ is a negative rank-one Euler reflection. Then the absolute degree [F_q:F₂] must be odd. The result also holds if F has any finite order as a semilinear functor, by using a finite multiple of d in the norm calculation. No stable tilting hypothesis is needed. A geometric Galois form is covered when its enhanced equivalence to the standard higher Auslander category and cyclic descent have been defined over a finite splitting extension as above.

## The volume scalar of an arbitrary linear equivalence

Let K be a field of characteristic zero, A=A(12,6)_K, and let L be any linear enhanced autoequivalence. Write ε for its scalar on the line of fractional Serre trivializations S¹³→[36]. Use the trace convention of the [secondary-trace calculation](2026-12-03-033541-secondary-trace-excludes-involutive-negative-reflections.md), reversing ε everywhere if needed. Over an algebraic closure of K, secondary trace gives a perfect complex W=Tr(L) and an automorphism T with supertrace one, T¹³=ε, and Euler dimension tr(L|K₀). Choosing α¹³=ε and a primitive thirteenth root ζ gives

    α⁻¹=Σ_{j=0}^{12} m_j ζʲ,       Σ m_j=tr(L|K₀).

The m_j are signed integral multiplicities. For L⁻¹ the volume scalar is ε⁻¹, so we may choose α⁻¹ as thirteenth root, giving α=Σ n_j ζʲ. Thus α is an algebraic integer unit in the cyclotomic field J=Q(ζ), even if L has infinite order and its graph homology occupies many degrees. Its ambiguity is a thirteenth root of unity. If L acts by our reflection, α≡−1 at (1−ζ), because 922≡−1 modulo 13. If ε is a root of unity, so is α, and the roots of unity in J are ±ζʲ. Reduction modulo (1−ζ) then gives α=−ζʲ and ε=−1. On the other hand, the [Witt-pairing calculation](2026-12-03-035924-the-witt-class-of-the-middle-serre-pairing.md) proves that ε must be a square in K whenever the numerical reflection has an odd fixed middle-Serre class, as all of these do.

## Unramified lifting of the semilinear norm equation

Take R=W(E), K=Frac R, σ the lift of q-Frobenius on coefficients, and C_σ its standard semilinear functor. Write the special F as L₀ C_σ with L₀ linear. Its kernel lifts to a bounded projective-bimodule complex P over R, using the usual Ext²(P₀,P₀)=HH²(A_E)=0 differential calculation. For its inverse one may lift the inverse kernel too and compare both products to the identity via Ext¹(Δ,Δ)=HH¹=0. Consequently P induces a generic linear equivalence L. The product of the lifted kernels P,σP,…,σ^(d−1)P reduces to the kernel of Fᵈ≅id and hence is itself isomorphic to the integral diagonal by the same Ext¹ comparison and derived Nakayama. The argument works for any multiple of d for which the semilinear power is the identity. Its generic consequence, using the standard fractional Serre line defined over the prime field, is

    ∏_{j=0}^{d−1} σʲ(ε(L))=1.

The comparison of Euler ranks over the DVR identifies L's numerical action with that of L₀ and hence with the reflection, since coefficient Frobenius fixes the standard projectives. Embed all fields in an algebraic closure of Q₂ and extend the action on the unramified fields by q-Frobenius. It sends ζ to ζ^q, since μ₁₃ is of prime-to-two order. Thus its action on J is the cyclotomic automorphism q mod 13.

If q≡1 mod13 the norm equation forces ε to be a root of unity. If q≡−1 mod13 the cyclotomic action is complex conjugation. In the latter case either pairing consecutive factors gives a positive real power of ε times its complex conjugate equal to one (even d), or σᵈε=ε itself forces ε real (odd d), when the norm equation again makes it a root. With even d, each complex absolute value of ε equals one, since J/Q is abelian and every embedding commutes with complex conjugation. Kronecker's theorem for algebraic integer units gives the same conclusion. Thus ε=−1 in both congruence cases. An unramified dyadic K has no square root of −1: a root i would give 2v(i−1)=v(−2i)=1 for the integer-normalized valuation. This contradicts the middle-Serre Witt condition.

For q=2^a with a even, replace the generator F by its third power. Its numerical map is g³=g, its new coefficient action is σ³, and 2^{3a} is ±1 mod 13 because 2⁶=−1 mod13. Its finite-order relation gives the same norm calculation (one can take d steps for σ³ even if its exact order has dropped). Thus all even a are excluded.

## A scalar meeting the remaining tests

For odd a the Frobenius acts nontrivially on Q(√13)⊂J. Indeed its action on √13 is via the quadratic character modulo 13, and 2 is a nonsquare modulo 13. Let β=(3+√13)/2, an integral unit of norm −1, and set α=β², ε=α¹³. The Frobenius sends β to −β⁻¹ and hence ε to ε⁻¹. All even-length norms are therefore one, and the scalar is a square already over the unramified quadratic extension of Q₂. At (1−ζ), α≡−1. These meet the Witt and cyclotomic conditions. Even the two numerical secondary-trace equations admit nonnegative multiplicities: choose the sign of the usual quadratic Gauss sum so √13=1+2Σ_{quadratic residues j}ζʲ. Then α⁻¹=4−3Σ_Q ζʲ and α=7+3Σ_Q ζʲ. On adding multiples of 1+ζ+⋯+ζ¹² the coefficient totals can both be set to 922:

    L      : m₀=76, m_j=69 on residues, 72 on nonresidues.
    L⁻¹    : n₀=76, n_j=72 on residues, 69 on nonresidues.

This is a scalar candidate only. It does not construct a kernel, a descent, or a tilting.

## Growth required of every remaining linear candidate in characteristic two

There is also an order-free consequence for any linear enhanced L₀ over an algebraically closed field k of characteristic two inducing the reflection. Lift its kernel and inverse over W(k) as above, without a finite-order relation. For the generic L, the scalar must be a square in K=Frac W(k), hence cannot be −1. The cyclotomic argument then says that α is an algebraic unit which is not a root of unity. Some complex embedding has |α|<1, by Kronecker's theorem and the norm-one absolute value of an algebraic integer unit. Write λ=|α|⁻¹>1 for one such embedding. For every n≥1, apply secondary trace to Lⁿ with thirteenth root αⁿ. Taking absolute values after that embedding gives

    dim H*(Tr(Lⁿ)) ≥ Σ_j |m_{n,j}| ≥ |α|^(−n)=λⁿ.

Here the first comparison uses the signed eigenmultiplicities on graph homology, and the graph complexes over R are R-perfect by relative smoothness and properness of the finite free standard algebra. Relative smoothness can also be proved without a general smoothness theorem: normalize the relative bar resolution of the diagonal over its split vertex algebra. The radical strictly raises the acyclic standard vertex order, so the resolution has bounded length and finite projective bimodule terms over R, remaining a resolution on both fibers. Semicontinuity of total cohomology dimension of a bounded finite free complex gives

    dim_k H*(Tr(L₀ⁿ)) ≥ λⁿ     for every n≥1.

This in particular forces positive categorical entropy at parameter zero in the usual smooth/proper generator formula: expanding the finite projective-bimodule resolution of the diagonal bounds the total dimension of graph homology by a constant times the sum, over standard projective labels i,j, of all graded Hom dimensions Hom*(P_i,L₀ⁿP_j). Alternatively, exponential graph-homology growth itself is the stated conclusion and needs no entropy terminology. An autoequivalence fixing a bounded finite-length heart with finitely many simple classes has uniformly bounded total Hom complexity for fixed perfect generators: each fixed iterate of a generator has the same cohomology range, and the lengths and composition multiplicities of its cohomology objects are bounded because the simple classes are permuted. Finite filtrations then give the bound from the graded Hom dimensions involving these finitely many simples. Such a heart therefore cannot be invariant under L₀.

For a surviving semilinear form over F_{2^a} with a odd, removing the ordinary coefficient conjugation likewise produces this exponential-growth linear equivalence, even though the original semilinear descent can have finite order. In particular the semilinear and linear finite-order questions do not coincide.

## General characteristic-two fields and their constant quadratic extension

The field computation does not require the splitting field to be finite over F₂. Let E/k be an arbitrary finite Galois splitting extension in characteristic two and suppose a descent is identified with a semilinear action on the standard D_E. Choose a group element σ with negative numerical reflection and restrict to its cyclic subgroup. The action extends to perfections, since purely inseparable roots are unique, and projective K₀ of the standard model is unchanged. The kernel and cyclic relation therefore lift over W(E^perf) as before. Choose any extension of the coefficient action to the algebraic closure. On the roots μ₁₃ it acts through the cyclic group of F_{2^{12}}/F₂, using Teichmüller lifts. If that extension fixes F₄ its action has order dividing six, so its cube is the identity or complex conjugation on J. The cubed semilinear lift still reflects, and the cyclic relation for its finite power still holds. The norm proof applies over Frac W(E^perf), where −1 remains a nonsquare.

In particular no such element exists when k contains F₄. Even if k does not contain F₄, the assumption forces F₄⊆E and σ to act nontrivially on F₄. Indeed if F₄ is missing from E, the quadratic kF₄/k is linearly disjoint from E, so σ extends trivially on kF₄ and then to the algebraic closure fixing F₄. Passing to perfections has no effect on separable algebraic constants. Therefore if the whole numerical Galois image is {1,g} with g a negative rank-one reflection, its quotient map onto C₂ must coincide exactly with restriction to F₄. The inclusion of the latter kernel in the former follows from the preceding argument; both have index two. Its quadratic subextension is necessarily kF₄. This excludes also genuinely nonconstant quadratic label characters over arbitrary characteristic-two bases.
