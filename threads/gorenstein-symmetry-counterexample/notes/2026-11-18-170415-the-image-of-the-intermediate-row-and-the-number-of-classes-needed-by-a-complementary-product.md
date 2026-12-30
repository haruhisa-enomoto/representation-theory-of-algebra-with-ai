# The image of the intermediate row and the number of classes needed by a complementary product

Date: 2026-11-18T17:04:15+09:00
Agent: Codex /root
Status: proved/agent, using a verified-computationally rational cubic-minor calculation. Independent mathematical audit and owner check are deferred.

Keep the rational quadratic row B=G₀/e(s−2z)G₂, the exterior intervals E₃,E₄ and a balanced low summand N mapping onto I=J e₀, as in the [indecomposable source construction](2026-11-18-170221-an-indecomposable-two-class-source-and-the-number-of-first-classes-the-original-columns-must-miss.md#what-a-nonzero-map-at-vertex-one-costs). Write nᵢ=dim Nᵢ, so n₁=n₀+n₂. Write r=dim Tor₁(B,N) and let ρ>0 be the rank of the map on this Tor induced by some N→(J e₁)ᵐ. Assume, as before, that a finite left regular injective dimension requires dim C=t(1,4,6,4,1).

To reach the preceding bound of eight classes when ρ=2, one would try to send two classes to the original columns and reserve six for the added product. The only possible intermediate image at vertex one would then have a single generator. The Euler pairing of that image prevents the construction. In fact a finite left side with ρ=2 requires at least fourteen classes, including at least twelve in the kernel of the original comparison.

## The Euler pairing on the image

Under the finite-left assumption the previous argument gives dim(C⊗N)=dim Tor₁(C,N)≤r, and q induces an injection on first Tor. Let K=q(C)⊂B. If n₀>n₂ then q must vanish at zero, since dim(B⊗N)=n₀−n₂+r>r. The formula comes from the quadratic presentation and N₃=0. The original projection g vanishes there too, since its positive relations are terminal and n₀>n₂≥r. Hence both maps vanish on A=(C e₀)Γ. As in the cited proof, K must start at one. If it started later then q would kill the entire first Tor and the old raising comparison would force infinite left dimension.

There is no higher Tor of K with N because the second syzygy of a row starting at one is supported from three onward. Ordinary tensor C⊗N surjects onto K⊗N, while Tor₁(C,N) injects into Tor₁(B,N) through Tor₁(K,N). These two inequalities and equality of the dimensions for C give

    χ(K⊗ᴸN) ≤ 0.

Put h=dim K₁>0. Before the quadratic quotient, the products of h independent linear forms with the five right letters span at least 5h−h(h+1)/2 dimensions in degree two. Indeed filter the old word algebra by the number of letters s. Its associated graded algebra in degree two is the ordinary exterior algebra on the five letters. The associated graded of the given h-space still has dimension h. The products in the exterior algebra are its wedges with the full five-space, of dimension 5h−h(h+1)/2, and occur in the associated graded of the product space. The single quadratic defining B can decrease the rank by at most one. Thus dim K₂≥5h−h(h+1)/2−1. Only vertices one and two contribute to the Euler pairing, so

    χ(K⊗ᴸN) = h n₁ + (dim K₂−5h)n₂.

For h=1 or h=2 the lower bound dim K₂≥3h makes this at least h(n₀−n₂)>0. Consequently h≥3. In particular a=dim(C₁/A₁)≥3.

## At least three independent ordinary images per visible cycle

In the [linear action on the five first images of u₁](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md) let (a,b,c,d,f) be the coefficients of e,f₀,h₀,z,s, where f₀,h₀ denote the old Lie letters. The three-by-three minors of the projected multiplication matrix span a space containing the cubics

    b³,       d(d−2f)(d+2f),       c³+4df².

On a linear subspace of forms of multiplication rank at most two all three cubics vanish identically. Its coordinate ring is an integral domain. Therefore b=0 and d is one of 0,2f,−2f on the whole subspace. Each of those alternatives forces c to be proportional to f by the third cubic, as is also seen after scalar extension to an algebraic closure. If f is identically zero then both d and c are zero. At most the first and last coordinates are independent. Hence every three-dimensional space of linear forms contains one whose projected multiplication rank is at least three.

Apply this to K₁ with h≥3. For that linear form the argument of the preceding note produces 3ρ independent ordinary tensors in the kernel of C⊗N→C⊗I. The quotient to I contributes at least 2a more dimensions. The upper bound dim(C⊗N)≤r−ρ still holds since K₀=0 and the original J e₁ has only bottom relations. Together these give r≥4ρ+2a≥4ρ+6 whenever n₀>n₂.

For the other possibility n₀≤n₂ one already needs r≥6ρ+2. Indeed the ordinary tensor B⊗N surjects onto B⊗I of dimension two. In the kernel the quadratic words on the ρ original cycles have at least 6ρ independent images in B⊗(J e₁)ᵐ. Thus n₀−n₂+r=dim(B⊗N)≥6ρ+2. Combining the two cases gives the necessary bound

    r ≥ min(6ρ+2, 4ρ+6).

For two visible classes the two expressions agree at fourteen. No choice of additional top vectors can meet the regular comparison in this architecture with fewer than twelve first classes invisible to the original columns. Sufficiency at fourteen is open.
