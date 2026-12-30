# Which subsets of the four branches give finite global dimension?

Date: 2026-11-20T05:40:32+09:00
Agent: /root with integral complexes by /root/endomorphism and the bar-dual calculation by /root/dg
Status: proved/agent, unaudited, based on integral computations of the projective terms, ranks and Euler forms.

Let M be the fourteen-module generator of the [four-axis construction](2026-11-20-052951-two-smooth-repairs-and-their-rational-euler-isometries.md). For any subset I of Y,gY,W₁,W₂, form T_I=End(M⊕⊕_{a∈I}a) over any field. Here W₂ has its two independent radical vectors on axes one and two. The pairs that determine finiteness are

    {Y,W₂}       and       {gY,W₁}.

T_I has finite global dimension precisely when I meets both pairs. All nine such choices have ordinary Cartan determinant +1. Every subgroup of rational Euler isometries of any of the nine has positive determinant on its common fixed subspace. For each of the six nonempty subsets of a single pair the ordinary determinant is −1, and the empty subset has ordinary determinant +1 with both half-turn sectors negative.

## The generators and the full union

The [integral resolution calculation](2026-11-20-054032-integral-minimal-resolutions-for-the-four-axis-generators.md) gives finite global dimension for the Y,gY and W₁,W₂ choices. It also supplies six finite resolutions of missing represented functors. For either of these smooth generators P, let U be a summand from the other pair. The resolution of F_P(U)=Hom(P,U) is built from actual maps of sums of summands of P. Evaluating the augmented complex on any of the eighteen summands gives an exact complex, with a one-dimensional cokernel only when evaluated on U itself. In particular in the enlarged algebra formed by adding U and optionally its translate, this same complex followed by the representable at U resolves the new simple at U. The ideal through P has quotient one scalar idempotent for each new simple. Each new simple therefore has finite projective dimension. For any module over the enlarged algebra, resolve its restriction to P, induce the bounded resolution back and take the cone of evaluation. The restriction of the cone vanishes, so its bounded homology has only new composition factors, all perfect. This proves finite global dimension for the four triple choices and the full union. It also gives a stratifying ideal through P, since the new simple resolutions have their positive projective terms entirely on P and the quotient is semisimple.

Now restrict the full smooth union to M⊕Y⊕W₁. The two omitted projectives restrict to modules of finite projective dimensions four and three, as measured on all sixteen retained summands. Every projective of the union thus has a restriction of finite projective dimension. Inducing a corner module to the union and restricting a finite projective resolution back proves finiteness for this mixed pair. The half-turn yields its partner.

For the other choices, the fourteen-summand algebra and the single Y or gY are singular by the earlier three-sheet obstruction. The single W₁ and W₂ corners omit one primitive each from the smooth W₁,W₂ host and have ordinary determinant −1; a smooth single-primitive deletion preserves the determinant by [the one-orbit deletion theorem](2026-11-20-041439-one-complementary-orbit-and-interleaved-heredity-vertices.md). For either pair contained wholly in one of the displayed sets, the reduced graded determinant at a primitive cubic root is 2. The [mixed-pair computation](2026-11-20-052951-two-vertex-deletions-and-mixed-additions-at-the-exceptional-pullback.md) uses unimodular elimination on the integral graded Hom equations, so that value holds in every characteristic. The three-sheet cover excludes finite global dimension. The relative Schur matrix over the common fourteen vertices in order Y,W₂,gY,W₁ is the direct sum of two copies of the block with rows (−1,−1),(−2,−1). This gives all the ordinary determinants above.

## Isometries of the nine rational Euler forms

For each smooth choice let H be its source-row Hom matrix on projectives and T=H⁻¹Hᵀ. Isometries commute with T. The [integer and rational checker](../../../experiments/cartan-determinant-counterexample/four_axis_branch_euler.py) computes the primary spaces. Apart from the eigenvalue 1 space of the eighteen-vertex union, all irreducible factors of the characteristic polynomial occur with multiplicity one. In each case the primary spaces are mutually orthogonal in both orders, with positive restricted determinant. A multiplicity-one space is a line over its own endomorphism field, so the common fixed space of an isometry group on it is either zero or the whole space. For the union the exceptional two-space is an actual eigenspace with positive definite Gram matrix (in the natural exchanged basis the rows are (7,4),(4,7)). Every restriction to a subspace of that plane is positive definite. This proves positivity in every derived class in the family.

## All two-sided returns between branch labels

Put E=End(M), X_a=Hom(M,a) and L_b=Hom(b,M) for the four branch labels. The matrix with (a,b) entry the cone of composition X_a⊗ᴸ_E L_b→Hom(b,a) measures the failure of factorization through M in every degree. Between the two displayed pairs all its homology groups are zero. Inside each pair use the order Y,W₂ (or its translate). Write D for the free tensor algebra with zero differential on generators of homological degrees 2 and 4. Entrywise, the homology of this matrix, as graded vector spaces, is

    D          D ⊕ Σ²D
    Σ²D        D.

Indeed, for either of the two original sixteen-module smooth hosts the two-vertex derived quotient by M is D×D. The [bar-dual calculation](2026-11-20-054032-two-sided-relative-tor-of-a-single-summand-repair.md) uses the two orthogonal new simples, each with its only positive self-Ext in degrees 3 and 5. Their positive products and higher operations vanish by degree. The integral projective terms prove these same Ext statements over every field.

For the off-diagonal entries, work first in T=End(M⊕Y⊕gY). Tensor the projective resolution of Hom(M⊕Y⊕gY,W₂) with the derived quotient by M. The resolution has a single surviving cell, namely Y in homological degree 2. Thus at the Y idempotent the result is Σ²D, and at gY it is zero. The two-sided bar triangle identifies these evaluations with the stated composition cones. In the other direction work in the W₁,W₂ host. The resolution of Hom(M⊕W₁⊕W₂,Y) has precisely two W₂ cells, in degrees 0 and 2, after the old idempotents are contracted. The attaching class lies in H₁(D)=0, so the two cells split. The half-turn supplies the remaining entries. These claims are about the indicated graded spaces and their one-sided derived-quotient modules; they do not require a choice of product on the entire four-by-four matrix.

The odd-degree homology of all the cones vanishes. For m≥1 the positive Tor dimensions in degree 2m−1 inside either pair are therefore respectively

    F_(m+1)    F_(m+2)
    F_m        F_(m+1),

where F₁=F₂=1. All positive even Tor vanishes. In particular a branch in one pair and a branch in the other have no higher Tor interaction, and their ordinary tensor product computes the actual Hom space in both directions. This identifies each of the four smooth choices with exactly one branch from each pair as the derived amalgam of its two singular single-branch corners over E, by the comparison of the two crossed bar complexes.
