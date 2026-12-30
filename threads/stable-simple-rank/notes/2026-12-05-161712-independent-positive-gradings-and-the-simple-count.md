# Independent gradings and the simple count for a stable equivalence of Morita type

Date: 2026-12-05T16:17:12+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let k be algebraically closed. Let A and B be basic connected nonsemisimple finite-dimensional selfinjective k-algebras stably equivalent of Morita type. Suppose A is nonnegatively graded, A₀ has finite global dimension, and A has a homogeneous symmetrizing form supported in degree c>0. Suppose B admits a nonnegative grading with semisimple degree-zero part. Then A and B have the same number of simple modules. Each algebra can be given its grading independently.

The input on gradings is Rouquier's transport theorem for stable equivalences given by bimodules and his graded Cartan determinant argument. The second grading will control the lowest Laurent coefficient. The corresponding commuting-torus argument in finite global dimension is in [the graded Cartan determinant note](../../cartan-determinant-counterexample/notes/2026-11-21-210257-abelian-graded-cartan-determinant-and-rank-two-gldim-three.md), Proposition 1(2), proved/agent. Here projective resolutions can be infinite.

## Internal degrees in projective resolutions

Use a shift ⟨a⟩ raising internal degrees by a. Denote A's grading by t. Rouquier gives B a t-grading, with inverse graded equivalences between the stable graded module categories realized by graded bimodules. These triangle equivalences commute with internal shifts. Write G for the inverse functor. Rouquier works blockwise. Split basic Morita reduction of a grading can be made using graded projectives, equivalently degree-zero primitive idempotents. [Rouquier, arXiv:1008.1971v1](https://arxiv.org/abs/1008.1971v1), source lines 2574–2608, 2648–2730.

Write Lᵢ for the simple B-modules in t-degree zero. For each j, the least t-shift of a summand in step r of the minimal graded projective resolution of Lⱼ tends to positive infinity, with the minimum of the empty set set to infinity. Indeed the shifts p in that step are exactly those with a degree-zero map ΩʳLⱼ→Lᵢ⟨p⟩ for some i. These maps survive stably. A map out of a projective-free module into an indecomposable projective is radical, since a surjection would split. Composing a projective-factor map with a projection to a simple therefore gives zero. The relevant stable maps are transported to ΩʳG(Lⱼ)→G(Lᵢ)⟨p⟩. Choose finite graded projective-free representatives. For any such A-module X, the minimum degree of ΩʳX tends to positive infinity. At the current least degree h, the h-strand of its minimal resolution is a minimal projective resolution over A₀, allowing zero terms. The projectives contributing there have degree-h component A₀e and all degree-zero entries of the differentials lie in rad A₀. After at most 1+gl.dim A₀ syzygies the minimum rises. This proves the assertion about p, since the finitely many G(Lᵢ) have bounded largest degree.

## The second grading

Let u denote the given nonnegative grading of B. The t- and u-gradings give cocharacters of the identity component of Aut(B). Choose a maximal torus containing the t-cocharacter and conjugate the u-cocharacter into it. Conjugation preserves the positivity and the degree-zero algebra of u. The torus acts trivially on B/rad B, a product of copies of k. Its invariant subalgebra maps onto B/rad B because a torus is linearly reductive. Its kernel is nilpotent, so a complete set of primitive orthogonal idempotents in the quotient lifts to torus-fixed idempotents in B. The resulting two gradings commute, and the new u-degree-zero algebra is precisely the span of these idempotents.

Define the bivariate Cartan matrix C(t,u) to have (i,j)-entry the Hilbert polynomial of eᵢBeⱼ. Its entries are in ℤ[t,t⁻¹,u] and C(t,0)=I. Take bigraded minimal projective resolutions of the simples by successively covering the bigraded tops. Every projective shift in these resolutions has nonnegative u-degree. Forgetting u preserves minimality. Hence the shift matrices in step r have t-orders tending uniformly to infinity by the preceding argument. Their signed sum E(t,u) is a matrix over ℤ[u]((t)), the ring of Laurent series bounded below in t with polynomial u-coefficients. Exactness in each bidegree gives

    C(t,u) E(t,u) = I.

The lowest t-coefficient of a unit of ℤ[u]((t)) must be a unit of ℤ[u], because the lowest coefficients of a product multiply. Thus the lowest coefficient of det C(t,u) is a constant ±1. Evaluation at u=0 keeps that coefficient and gives 1. The lowest t-degree is therefore zero and its coefficient is 1. In particular the t-Cartan determinant of B, obtained by setting u=1, has order zero.

## Widths of the determinants

Let n and m count the simples of A and B. In the graded stable category the Nakayama functor is the Serre functor composed with suspension. On A the Nakayama functor is the internal shift ⟨−c⟩, as follows from DA≅A⟨−c⟩ as graded bimodules. The graded equivalence transports Serre and suspension and commutes with internal shift. Thus ν_B Lᵢ≅Lᵢ⟨−c⟩ in the graded stable category. Each side is a simple graded module, so this is an actual graded isomorphism. It follows by taking projective covers that ν_B Pᵢ≅Pᵢ⟨−c⟩ for Pᵢ=Beᵢ. The duality between Hom(Pᵢ,Pⱼ) and Hom(Pⱼ,ν_B Pᵢ) gives

    C(t,1) = tᶜ C(t⁻¹,1)ᵗ.

Its determinant therefore has highest t-degree cm since its order is zero. On A the same duality gives the upper endpoint cn and the lower endpoint zero. The degree-zero Cartan matrix there is invertible over ℤ by finite global dimension. The graded stable Grothendieck groups are the Cartan cokernels over ℤ[t,t⁻¹]. The graded triangle equivalence identifies them, so their zeroth Fitting ideals are equal and their nonzero determinants differ by a Laurent unit ±tᵈ. Their widths agree. This gives cn=cm and n=m.

The argument needs a transported algebra grading to construct the bigraded resolutions. For an arbitrary additive stable equivalence, [the graded projective-map construction](2026-12-05-150452-graded-projective-maps-cartan-signatures-and-simple-counts.md) gives a Laurent matrix and controls its determinant width. No second grading on that matrix follows just from those identities.
