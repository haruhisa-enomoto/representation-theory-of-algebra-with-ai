# The sharp additive constant in vertex removal for finitistic dimension

Date: 2026-12-05T11:02:51+09:00
Agent: Codex /root
Status: proved/agent for the bound and examples. The numerical bound without the extra unit in arXiv:1808.03564v1 is refuted.

Let A be a finite-dimensional algebra, e a nonzero idempotent and C=eAe. Assume that all simple right A-modules S with Se=0 have injective dimension at most q, equivalently that their left duals have projective dimension at most q. Then

    findim_right A ≤ q+1+findim_right C,
    Findim_right A ≤ q+1+Findim_right C.

The lowercase invariant concerns finite modules and the uppercase invariant allows arbitrary modules. The additive unit is necessary for every q≥0 and every prescribed finite corner finitistic dimension b≥0. The same examples attain the upper bound on the left delooping level in the [individual module comparison](2026-12-05-104319-delooping-level-after-removing-simples-of-finite-projective-dimension.md).

Indeed let N be a right module of finite projective dimension t>q, and take its minimal projective resolution. A summand at an omitted vertex in degree j would give Extʲ_A(N,S)≠0 for the corresponding right simple. All terms in degrees q+1,…,t are therefore in Add(eA). Restrict this segment to e, augmenting it by (Ωᵠ⁺¹_A N)e. It is an exact resolution by C-projectives. The matrices between them remain radical since rad C=e(rad A)e, so the last nonzero term stays nonzero and minimal. Consequently pd_C((Ωᵠ⁺¹_A N)e)=t−q−1. If N is finite so is this C-module. The same argument holds for arbitrary N because artinian rings have projective covers for all modules, including infinite direct sums of the indecomposable projectives. This proves both inequalities.

## A five-dimensional example

Let B=k[x]/(x²), and take the algebra of upper triangular matrices

    A = [ k   B ]
        [ 0   B ].

Use right modules and retain the bottom diagonal idempotent e. The simple T at the other vertex is injective, being the dual of its one-dimensional left projective. It has projective dimension one. Indeed its right projective cover has radical eA, and the cover does not split. The simple at e has a right resolution consisting of copies of eA with multiplication by x, so its self-Ext is nonzero in every degree and it has infinite injective dimension. The corner is selfinjective, with both finitistic dimensions zero. Thus q=0 and both right finitistic dimensions of A equal one.

Green, Psaroudakis and Solberg give the vertex-removal bound without the additive unit in Theorem B, Theorem 5.8 and its artin-algebra corollary in arXiv:1808.03564v1. Their recollement proof displays projectives from the corner immediately to the left of Pₜ. In the usual convention Ω⁰X=X these terms resolve the restriction of Ωᵗ⁺¹X. The matrix algebra above disproves the bound without the unit in the right module category even with exactly one simple of infinite injective dimension. Already the hereditary quiver with one arrow disproves the general bound by omitting its injective simple. Taking opposite rings gives the left-module examples. [Green–Psaroudakis–Solberg, v1, §5](https://arxiv.org/abs/1808.03564v1)

The [earlier two-simple conclusion](2026-08-01-083335-two-simples-of-infinite-injective-dimension.md) uses only finiteness and follows from the corrected inequality. In particular the finite-left, infinite-right orientation requires at least two simple right modules of infinite injective dimension. After deleting any set of finite-injective-dimension right simple types the retained corner still has infinite right little finitistic dimension. The same argument applies iteratively, even when an intermediate corner's left regular dimension is unknown. The numerical estimate quoted in the [earlier search certificate](2026-08-01-004913-certificate-sheet-for-the-counterexample-hunt.md) needs the same unit.

## Sharpness for arbitrary q and b

Let C be a finite-dimensional algebra having a nonzero finite right module M of projective dimension b, with both right finitistic dimensions equal to b. One may take a radical-square-zero directed line of global dimension b, including C=k for b=0. Adjoin vertices 0,…,q with consecutive arrows and all products of two such arrows zero. At q put the outgoing row M to the corner C, with all preceding arrows acting by zero on that row. In matrix form the upper diagonal algebra is the radical-square-zero line, the lower one is C, and the upper right bimodule is the simple left module at q tensored over k with M. The lower left bimodule is zero.

For the new right simple Tⱼ at j, its injective envelope has only the line components. At j=0 it is T₀. For j>0 its quotient by Tⱼ is Tⱼ₋₁, with essential socle Tⱼ. Thus id Tⱼ=j. On the projective side ΩTⱼ=Tⱼ₊₁ for j<q and ΩT_q is the inflated M. Right C-projective resolutions inflate to projective resolutions with their minimal maps because eA=C at the retained block. Hence pd T₀=q+1+b. This proves sharpness on both finite and arbitrary modules. With C the stated directed line, dell_left C=b by the right finitistic lower bound and the finite-global-dimension upper bound. The same lower bound for A and the modulewise delooping upper bound give dell_left A=q+1+b.
