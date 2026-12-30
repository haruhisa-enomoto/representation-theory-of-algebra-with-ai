# Defining-characteristic traces for adjoint functors at finite multiplicity

Date: 2026-12-26T16:40:12+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Work over a finite field k of order q with split basic nonzero
finite-dimensional k-algebras. Let v be the defining-characteristic
valuation normalized by v(q)=1. Use finite left modules and write
|X| for k-dimension. For an algebra A let p=s(A), and let S₁,…,Sₚ
represent its simple modules. Use variables z_N indexed by **all**
indecomposable A-modules and write z^X for the monomial recording the
Krull–Schmidt multiplicities of X. Put φ(z)=∏_{j≥0}(1−q^j z).

## An incidence matrix preserving composition

For a k-linear functor P:mod A→mod B with left adjoint Q, define
G_P(X,Y) as the number of submodules of P Y isomorphic to X whose
inclusions have surjective adjoints. Rows and columns are indexed by
isomorphism classes of all modules, including zero. Both are finite,
since a contributing pair satisfies |X|≤|P Y| and |Y|≤|Q X|, and the
functors have linear dimension bounds by embedding into injectives or
covering by projectives. The matrix of the identity is the identity.

If R_B(X,Y) counts all submodules of Y isomorphic to X and D_P has a
single 1 in column Y at P Y and zeros elsewhere, then

    R_B D_P = G_P R_A,      G_{P' P}=G_{P'} G_P.

Indeed each submodule of P Y has a unique smallest submodule L⊆Y
through which it factors after applying P, namely the image of its
adjoint. Apply left exactness and use the invertibility of the
triangular matrices R on finitely supported columns.

## Finite multiplicity theorem

For every real t≥0 there is m₀(A,t) with the following property.
Suppose P is an endofunctor of mod A as above satisfying

    h(U,P V) ≥ m |U| |V|     for all U,V,   m ≥ m₀(A,t),

where h denotes k-dimension of Hom. Its weighted diagonal sum satisfies

    Σ_X z^X G_P(X,X) = 2 + ∏_{a=1}^p φ(z_{S_a}) · (−1 + C_P(z)).    (1)

All series converge in the power series norm with every variable of
radius q^t, using absolute value q^(−v). The series C_P has norm <1,
and tends to zero uniformly as m tends to infinity. In particular the
left side minus 2 has order exactly p at all variables equal to 1.
If an arbitrary one of the simple variables is set equal to 1, the
left side becomes identically 2. Every polynomial W in the finitely
many selected multiplicities of degree <p therefore satisfies

    Σ_X W(X) G_P(X,X) = 2 W(0).

The moment for the product of the p simple summand multiplicities is
a unit. These conclusions about the moments also hold with simple
composition multiplicities, by substituting monomials for variables,
taking radius 1. Arbitrary additive integer weights can be used in the
vanishing statements by differentiating at 1, since coefficientwise
multiplication by ordinary integers is bounded.

Here is the proof, with estimates for a second application below.
Use the [submodule Möbius function](2026-12-23-025819-defining-characteristic-limits-of-two-image-ranks.md)
μ(M), zero unless M is semisimple, and then equal to
∏_i (−1)^{a_i} q^{a_i(a_i−1)/2} for simple multiplicities a_i.
By inversion on submodules of X and Y,

    |Aut X| G_P(X,Y)
      = Σ_{K⊆X,L⊆Y} μ(K) μ(Y/L) q^{h(X/K,P L)}.                  (2)

Indeed one imposes injectivity of X→P Y by its kernel and surjectivity
of the adjoint Q X→Y by its image. When X,Y are both nonzero, the
terms K=X or L=0 contribute in total −μ(X)μ(Y), by inclusion-exclusion.
The diagonal of this contribution, together with the zero module, thus
gives 2−∏_a φ(z_{S_a}) by the one-vertex series

    Σ_{n≥0} q^{n(n−1)} x^n / |GL_n(k)| = φ(x).

For the remaining terms of (2), we give an estimate also when P goes
between different algebras and X,Y are comparable in dimension. Fix
D≥1 and suppose s=max(|X|,|Y|)≤D min(|X|,|Y|). Set u=|X/K|>0 and
w=|L|>0. If h(U,P V)≥m |U| |V|, then, for any prescribed b>0 and all
sufficiently large m depending only on b,D and the two algebras,

    v(μ(K) μ(Y/L)) + m u w − min(v(|Aut X|),v(|Aut Y|)) ≥ b s.     (3)

To see this, assume the Möbius factors nonzero. Write X as a semisimple
summand of multiplicities a_j and a complement X₀ with no simple summand.
Since soc X₀⊆rad X₀, the dimension c of X₀ is ≤C u by a projective cover
of X₀. Indeed K⊆soc X and the dimension of the top of X₀ is bounded by
that of X/soc X. Likewise the nonsimple complement for Y has dimension
≤C w by duality, enlarging C if needed. The radical formula for the
unit group of End X gives

    v(|Aut X|) ≤ Σ_j a_j(a_j−1)/2 + 2s c.

The extra term bounds even the dimensions of all matrix blocks outside
the semisimple summand. The intersection of K with this summand has
codimension at most u there, so

    v(μ(K)) ≥ Σ_j a_j(a_j−1)/2 − s u.

The analogous bound holds on the other side. If u≤w the left side of
(3) is at least m u w − (2C+1)s u + v(μ(Y/L)). For w≥εs a sufficiently
large m suffices. For w<εs with ε≤1/(2D), the semisimple Y/L has
dimension ≥s/(2D), giving v(μ(Y/L))≥s²/(8D² s(A))−s/2. Here A denotes
the algebra of Y. Choose ε small enough to dominate (2C+1)s u with
strictly positive quadratic remainder. For bounded s enlarge m using
u w≥1. If w<u use the dual argument. This proves (3). Increasing m by
any further d≥0 adds at least d to the bound.

Return to the diagonal. In the proper terms K<X and L≠0, group triples
(X,K,L) by isomorphism, changing the denominator to |Aut(X,K,L)|, the
order of the group preserving both submodules. The bound (3) persists
because this is a subgroup. We have K⊆soc X and rad X⊆L. Split off
a complement N to K∩L in K. Its image in X/L lifts back to N and
admits a retraction since X/L is semisimple. Thus the triple splits as

    (M,K₀,L) ⊕ (N,N,0),          K₀=K∩L ⊆ L.

The isoclass of the first triple is determined by (X,K,L), for instance
by Krull–Schmidt for finite diagrams of modules. Conversely each such
first triple with K₀<M and L≠0 allows arbitrary semisimple N. The
modules X/K and L in the exponent are unchanged. For N of multiplicity
vector n, the group order is

    |Aut(M,K₀,L)| · |Aut N| · q^{h(M/L,N)+h(N,K₀)}.

Indeed the off-diagonal blocks are arbitrary maps M/L→N and N→K₀,
and the diagonal blocks must be invertible. Necessity follows from
the action on K/(K∩L) and the induced filtration with factors L,N,M/L,
and sufficiency from the same filtration. The extra q-power cancels
exactly with the cross terms in the two Möbius numbers. Summation over
N therefore produces ∏_a φ(z_{S_a}) leaving

    C_P(z) = Σ_{(M,K⊆L)} z^M μ(K) μ(M/L) q^{h(M/K,P L)}
                            / |Aut(M,K,L)|,                     (4)

where K<M and L≠0. By (3) with b>t, all stated convergences, the norm
bound and the limit follow. The zero of φ at 1 is simple with derivative
a unit, proving the order and moment assertions.

## Joint trace across the core

Let (C,V) be a complete hereditary pair with basic core T, and assume
B=End_A(T)ᵒᵖ split. Assume T has full left and right tops, as arranged by
the [two nilpotent lifts](2026-12-23-025819-defining-characteristic-limits-of-two-image-ranks.md).
Take the [exact preenvelope](2026-12-12-065537-trace-pairing-of-bimodules.md)
E=T U, where U=Hom_A(T,E(A)), and abbreviate tensor products by
juxtaposition. Enlarge E by n copies of T⊗ₖ A with zero component of
the point in these copies, so U gains n copies of B⊗ₖ A. Write
F=Hom_A(T,−) and R=Hom_B(U,−). For all sufficiently large finite n,
the single joint series

    Z(z,w) = Σ_{X,Y} z^X w^Y G_R(X,Y) G_F(Y,X)                     (5)

converges on any prescribed bounded polydisk. Its marginal Z(z,1)
minus 2 has exact order p at 1 and Z(1,w) minus 2 has exact order
s(B), with all the independent-variable identities in (1).

Indeed h(X,R Y)≥n |X| |Y|. For a nonzero term G_F(Y,X) the dimensions
are comparable with a constant depending only on T. Its numerator
|Aut Y| G_F(Y,X) counts monomorphisms Y→F X with surjective adjoint,
so is divisible by **both** |Aut Y| and |Aut X|, by their separate
free actions. Thus in (2) for R, after multiplication by G_F(Y,X),
the worst loss in valuation is at most the minimum in (3). The term
−μ(X)μ(Y) also converges with arbitrary radii since, for semisimple
X,Y, its valuation after this loss is at least the larger of the
two Möbius valuations. This gives joint convergence. The two marginals
are the traces for R F and F R by composition. Now

    h(X,R F X') = h(T U X,X') ≥ n |X| h(T,X'),
    h(Y,F R Y') = h(U T Y,Y') ≥ n |T Y| |Y'|.

Full left top bounds h(T,X') below by a positive multiple of |X'|
using the socle, and full right top gives the corresponding lower
bound on |T Y| by the top of Y. Thus (1) applies in both orientations.

In the limit n→∞, (5) equals 2 minus the joint incidence series in
the [two-image limit](2026-12-23-025819-defining-characteristic-limits-of-two-image-ranks.md),
with z,w restricted to the simple variables. This follows from (2),
(3) and the same common-kernel and spanning tests there. Hence the
common series alone does not force the two orders equal. Formula (4)
gives the full correction at finite multiplicity and the cancellation
of every simple variable separately even in the presence of arbitrary
other indecomposable variables. Equality of the two orders remains open.
