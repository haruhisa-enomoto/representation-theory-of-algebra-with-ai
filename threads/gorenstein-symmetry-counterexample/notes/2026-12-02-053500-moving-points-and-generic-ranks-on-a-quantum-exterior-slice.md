# Two endpoint obstructions for a moving quantum point

Date: 2026-12-02T05:35:00+09:00
Agent: Codex finite_side
Status: proved/agent. Exact finite checks are verified-computationally over ℚ. Independent audit and owner check pending.

Work over ℚ, take q=2, and use ordinary right modules. The same parameter argument requires only that q is a unit of infinite multiplicative order.

Let R be the C₃×C₂-graded cover of the three-generator quantum exterior algebra with all squares zero and xy=−qyx, yz=−qzy, zx=−qxz. Use grades v=(1,0) for x and d=(1,1) for y,z. The volume xyz has grade zero. The functional taking its coefficient is symmetric and nondegenerate: moving each generator past the other two to cyclically rotate a volume monomial multiplies its coefficient by 1. In the cover sum these volume coefficients over all vertices. Thus R is symmetric. Deleting the arrows wrapping from length layer two to zero gives an ordinary global-dimension-two slice as for the classical exterior cover.

Write U(g,λ)=e_gR / ((y+λz)R) and allow the slope ∞ to denote z. These are the graded lifts of the elementary parameter family in the Liu–Schulz algebra. For background see the thread's [Liu–Schulz provenance note](../../../threads/gorenstein-symmetry-counterexample/notes/2026-10-09-222704-tensor-pair-passes-cartan-but-fails-restriction.md). The two endpoint statements below concern arbitrary choices of the six top grades.

Put l_μ=y+μz. Since l_λ l_μ=(μ−λ/q)yz, multiplication by l_λ identifies ΩU(g,λ)=U(g+d,λ/q). The assertion follows from the four-dimensional image and four-dimensional kernel of multiplication, using the ordered square-free basis. For finite nonzero slopes U(g,λ) has basis u,ux,uz,uxz, in respective cover grades g,g+v,g+d,g+v+d. The stable Hom from U(h,μ) to U(g,λ) has one basis vector in each applicable row of the following table, and otherwise vanishes.

| Image of the source generator | Parameter ratio μ/λ | Required top grade h |
| --- | --- | --- |
| u | 1 | g |
| ux | q² | g+v |
| uz | q⁻¹ | g+d |
| uxz | q | g+v+d |

Indeed u l_μ=(μ−λ)uz, (ux)l_μ=(μ−q²λ)uxz, and the other two basis vectors annihilate l_μ. The left annihilator of l_μ in the algebra is R l_(qμ). Its inclusion follows by multiplication and its dimension follows from the exterior basis. Consequently the subspace of maps through projectives consists exactly of the possible images in U(g,λ) l_(qμ). This kills the uz map unless qμ=λ, and the uxz map unless μ=qλ. The same calculation with y or z in place of one generic linear form shows that either fixed point 0 or ∞ is stably Hom-orthogonal, in both directions, to every moving point. For clarity one may also write the calculation in homogeneous slopes (a:b), using l=a y+b z and its preceding parameter (a:qb).

Let G equal R and any finite list of points, at least one moving. On a moving orbit choose the least exponent a appearing among the marked parameters q^a λ₀ and mark M there. Let T=Ω²M. For every n≥0 one has stable Hom(T,Ω⁻ⁿG)=0, since the exponent of T is a−2 while every shifted target on this orbit has exponent at least a. The smallest possible difference in the displayed table is −1. Other parameter orbits are stably orthogonal. Nevertheless the identity of T is stably nonzero. A finite proper add(G)-resolution of T would place T in the extension closure of the objects Ω⁻ⁿG for n≥0, using the short exact sequences of successive kernels in the stable category. Applying stable Hom(T,−) contradicts the identity. By the relative-injective presentation of the companion exterior-slice note, the right End_R(G)-injective indexed by M has infinite projective dimension. The incoming stable map M→T with image ux does exist, since −2d=v, so an attempted ordinary-cover escape would miss a genuine map.

Similarly choose the largest exponent mark M' and let T'=Ω⁻²M'. Here stable Hom(ΩⁿG,T')=0 for every n≥0, contradicting any finite proper add(G)-coresolution of T'. This proves the opposite infinite regular dimension, even if the two extremal marked modules have different top grades. The argument includes independent additional moving orbits and arbitrary fixed-point marks.

## Finite iterated extensions do not remove the obstruction

Over any symmetric algebra let R⊂G as a direct summand and Y be a finite module with nonzero stable Hom(Y,G) and eventually zero positive Ext(Y,G). Let s≥0 be the last nonzero degree in stable Hom(ΩˢY,G) and select a proper mark M reaching this degree. Then stable Hom(Ωˢ⁺²Y,Ω⁻ⁿG)=0 for every n≥0 whereas stable Hom(Ωˢ⁺²Y,Ω²M)≠0. As above, a finite proper resolution of Ω²M is impossible. The dual statement exchanges Ext(Y,G) and Ext(G,Y) and detects the opposite side. This is the last-nonzero Tate argument of the [Jørgensen–Şega relative-resolution note](../../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-001201-relative-resolutions-and-late-ext-over-the-jorgensen-sega-ring.md).

By the table, any two moving points have eventually zero positive Ext. This property persists in each variable under finite shifts, cones, direct sums and direct summands. It therefore holds between any two objects of the stable thick subcategory generated by moving points. If G has any nonprojective mark in this thick subcategory and all other added marks belong to it as well, take Y to be this mark in both tests. Its stable identity supplies the required nonzero degree. More generally the same conclusion holds for arbitrary outside marks whose mixed positive Ext with Y vanishes eventually in both directions. Fixed slopes and their stable thick subcategory are an example. No assumption about whether an extremal composition factor survives in a quotient is needed.

A simple S_b lies outside the eventually orthogonal class. The top projection gives Extⁿ(U(g,λ),S_b)=Q precisely when b=g+nd. For the reverse group, a map S_b→Ω⁻ⁿU(g,λ) hits its socle at g−nd+v+d and survives stably, since the degree-three socle of an old projective is annihilated in every quotient point. These are nonempty congruence classes modulo six since d generates the grade group. Thus any single simple genuinely removes both endpoint tests for the original moving mark. It does not follow that the new endomorphism algebra has a finite regular dimension.

## All choices of simple corrections for a point or two adjacent points

Status: verified-computationally over Q with q=2. For a single moving point P, and separately for P together with its actual first syzygy, add an arbitrary subset of the six simples to the generator. All 128 resulting endomorphism algebras have infinite regular injective dimension in both orientations. The simple test genuinely reaches beyond the eventual-Ext obstruction: any nonempty subset sees the original point in arbitrarily high degrees in both directions. The simples themselves are nonperiodic. For instance, the algebra before the finite grading cover is a bicharacter twist of the ordinary exterior algebra under its Z³ multigrading; scalar rescaling of monomial multiplication by an upper-triangular bicharacter realizes any prescribed three pairwise commutation ratios. Twisting the standard multigraded linear resolution of the residue field, then retaining its cover labels, gives total projective multiplicity binomial(n+2,2) in degree n. All its differentials remain radical.

Identify the vertices with Z/6 using d=1, so v=4. Translation sets the top vertex to zero and a nonzero rescaling of z sets its slope to 1. The adjacent mark has top 1 and slope 1/2. Let D shift a vertex by 1, X shift by 4. In the Hom Cartan matrix C(t), with row the source, the old block is

    (I+tX)(I+tD)².

An old-to-point column at g equals (I+tX)(I+tD)e_g, and an old-to-simple column is its unit coordinate vector. The new-to-old block is t³ times the transpose of the old-to-new block evaluated at 1/t, by the symmetric volume pairing. For ordinary maps from a point of slope μ to one of slope λ the possible top images are u when μ=λ, ux when μ=q²λ, and uz,uxz with arbitrary ratio, always imposing equality of the source top grade and the image grade. For maps between a simple and a point use the indicated socle or top, with degrees two and zero respectively. These formulas give the full graded Cartan matrix for every subset. Since all grading vertices in the support of a point have multiplicity one, the native QPA Hom components recover its homogeneous spaces directly.

Every one of the 128 cases has a marked column in C(2)⁻¹C(1/2)ᵀ, and a marked column in C(2)⁻ᵀC(1/2), containing a reduced denominator with an odd prime factor. Finite ordinary projective dimension would give an integral Laurent sum of graded projective columns, contradicting the evaluation. The standalone verifier also checks the points' syzygies, the stable Hom table over a window larger than its support, the fixed-slope orthogonality and the genuine unbounded simple tests over one complete grade period. Exact witnesses for every mask and both sides are in the computational record. No resolution cutoff is used to deduce any infinite dimension.

## A test for an arbitrary outside module

The effect of any finite right R-module Y on the moving-point Ext test is determined by six generic ranks. For a grade g let r_g be the rank over Q(t) of the pencil y+t z:Y_g→Y_(g+d), and put

    h_g=dim Y_g−r_g−r_(g−d).

The cyclic presentation and its preceding differential identify the stable Hom from U(g,λ) to Y with

    ker(Y_g → Y_(g+d) by y+λz) / im(Y_(g−d) → Y_g by y+qλz).

Indeed applying Hom(−,Y) to the complete resolution by multiplication gives this kernel and image. In particular h_g≥0 by working at the transcendental parameter. Each of the finitely many pencil ranks can drop at only finitely many finite slopes. The distinct numbers qⁿλ or q⁻ⁿλ thus meet all the exceptional sets finitely many times. It follows that for every nonzero finite λ and every n sufficiently large the exact values are

    dim Extⁿ(U(g,λ),Y)=h_(g+nd),
    dim Extⁿ(Y,U(g,λ))=h_(g−(n+1)d).

For the second equality, symmetric stable Serre duality identifies the dual of stable Hom(Y,Ω⁻ⁿU) with stable Hom(Ω⁻ⁿU,ΩY), which equals stable Hom(Ω⁻ⁿ⁻¹U,Y). Since d generates all six grading vertices, an outside module either eventually vanishes against every moving point in both orders, or has infinitely many nonzero groups against each in both orders. One-sided eventual interaction with this orbit is impossible. Positive finite-left regular dimension may still depend on the actual nonzero approximation maps. The test concerns their eventual Hom detection alone.

[Verification and reproduction commands](../../../results/gorenstein-symmetry-counterexample/moving-quantum-slice.md).
