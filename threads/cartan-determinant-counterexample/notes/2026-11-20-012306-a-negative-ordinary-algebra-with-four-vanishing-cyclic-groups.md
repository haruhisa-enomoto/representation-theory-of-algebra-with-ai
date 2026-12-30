# A six-simple ordinary algebra first detected by fourth cyclic homology

Date: 2026-11-20T01:23:06+09:00
Agent: /root, with the core and its one-coefficient comparison by /root/dg and the integer adjustment by /root/endomorphism
Status: proved/agent over ℚ, unaudited. The stated finite matrix ranks, determinant and ordinary dimensions are verified-computationally.

There is a 1,517,381-dimensional split basic rational algebra with six simples and Cartan determinant −1 for which all four reduced cyclic groups in degrees zero through three vanish. At a generic point precisely forty dimensions of the old fourth cyclic homology lift. The full fourth group therefore has dimension at least forty. The same lower bound on its total dimension holds at every ternary class on this fixed bimodule.

## The coefficient module

Use the five-site ordinary algebra B and the [scalar realization](2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md). Start with the [eight far partners and fourteen image lines](2026-11-20-012306-eight-far-partners-and-splitting-their-action-images.md), including the four earlier seven-arrow changes. At each root x the four one-run necklaces ABCDEF have signs +++−−− and colors p,1−p,p,d,1−d,d. The four columns below use (p,d)=00,01,10,11. A denotes the presentation ABCDEF, D its rotation DEFABC, and R or L the [right or left opening](2026-11-20-002624-two-missing-one-sided-socles-and-full-low-cyclic-detection-on-a-negative-unit.md). All remaining components and operations are the ones in the linked construction.

| Root | Openings |
|---:|---|
| 0 | AL AL AL AL |
| 1 | AR AR AR AR |
| 2 | DL AL AL DL |
| 3 | AL AL AL AR |
| 4 | AR DL DL AR |

These rotations preserve the original tests of ranks 60 and 120, as each designated six-arrow necklace retains its marked legal triple and its unique reciprocal trace. No action image starts at 0 or ends at 1. Write K₀ for this core, I for the image of all left and right radical actions, T=K₀/I. Its 138 tops and 206 radical image lines have the following combined dimension matrix in source-row order:

    14   0   2   3   0
    38  10  36  12   0
    16   0   8  33   8
    11   0  11  12  38
    47  14   2  13  16.

Let D₀ denote the two-degree algebra on B and K₀[1]. In its normalized cyclic chains over the vertex algebra, let L be the kernel of projection to the ordinary chains of B. Filter L by the number of coefficient entries. All cohomology computations with words below take the linear dual in each finite degree. An ordinary letter or a legal dimer y_ab has cobar degree one, with d y_ab=ab. A coefficient letter has degree two. Cyclic chain degree is the total suspended degree minus one.

## The single-coefficient and double-coefficient layers in degree three

The [single-coefficient calculation](2026-11-20-012306-the-two-hundred-and-forty-single-coefficient-classes.md) gives dim HH₂(B,K₀)=240. There are 64 primitive-pair directions in the kernel of the two exterior actions, and 176 legal-triple directions. The bimodule connecting map HH₃(B,T)→HH₂(B,I) has rank 824. The 344 old fourth classes are distributed over expanded word lengths five, six and seven in dimensions 4, 100 and 240. For completeness, a nonempty run of legal bonds with nonzero matching homology of dimension k−1 has length 3k−1 or 3k, by the path matching recurrence. Separating those runs by forbidden bonds in a cyclic word of length n gives n≥3(n−5) for a fourth class with n−5 dimers; a word with no legal bonds contributes only at n=5. At lengths 8 through 10 an entirely legal cyclic word must have one sign and close, hence have length ten. Each perfect matching of the ten-cycle has a private boundary face, so its top homology vanishes. Longer words cannot be cut into five blocks of length at most two.

The two-coefficient part in degree three is the cyclic quotient of K₀⊗_B K₀, balanced also at the cyclic seam, with sign + when exchanging the two suspended coefficients. Its first differential into this group comes from HH₃(B,K₀), by replacing three ordinary entries with the ternary operation. In the cyclic quotient any pair of radical images is zero. For two images move an acting arrow across one of the seams to obtain two radical actions on a single core element, either successive or on opposite sides. All these products vanish on K₀.

At the rank point the 138 projected top cochains are independent among the ordinary open third classes, with endpoints retained. For each i∈I, the rooted chains with distinguished coefficient i and a dual open third cycle are closed for the ordinary coefficient boundary. Their ternary images span all reciprocal pairs of i with a top, modulo the already zero pairs of radical images. Hence it remains to compute the top-top quotient. In this layout it has 494 unordered closed pairs, allowing repeated diagonal tops.

Explicitly, for each top U let f_U be its ordinary third cochain. The differential of the cyclic dual pair UV has components f_V at U and f_U at V. For U=V the two terms add. The relations on these components come from a radical image S paired with a legal reciprocal triple h=h_abc=y_ab c+a y_bc. Each action Ub=S gives b h at U. Each action aU=S gives h a at U. The signs of these terms agree: bringing the initial odd a to the end passes two even-degree factors. These are the 824 independent rows of the dual coefficient connecting map. They give precisely the relations since the image of HH₃(B,K₀) in HH₃(B,T) is its kernel. At the specified integer point, reducing modulo 65521, appending the 494 rows raises the rank by 430. Thus at most 64 independent two-coefficient directions remain after this first differential.

## Lifting the 64 pairs

At each root x=2,3 there are eight diagonal tops U at x+1 with two positive left actions, and four diagonal tops V at x+1 with two negative right actions. All these images are private. For any compatible class their normalized readings have the forms

    f_U = Σ_b b h_(U,b),       f_V = Σ_a h_(V,a) a,

where b is negative, a is positive, and the h are combinations of legal triple readings. Indeed on these diagonal tops the only third classes are quartets. An initial positive arrow admits a same-color positive prefix with forbidden bond, which preserves its class and contradicts the two private annihilations. Among quartets returning to the same site and beginning negative, only −++− can have two adjacent legal bonds. The other form follows by using a same-color negative suffix and the sign pattern +−−+. The forced shapes are also checked on every allowed coefficient in the replay.

Write S_(U,a) and S_(V,b) for the two kinds of images. Each ab is legal. Up to a choice of primitives their differentials are

    dS_(U,a) = a U + Σ_b y_ab h_(U,b) + ζ_(U,a),
    dS_(V,b) = V b − Σ_a h_(V,a) y_ab + ζ_(V,b),

where each ζ is an independent closed ordinary degree-three cochain. The cyclic degree-four dual expression

    UV − Σ_b h_(U,b) S_(V,b) − Σ_a S_(U,a) h_(V,a)

has purely ordinary differential. The y_ab terms cancel by rotation, leaving

    −Σ_b h_(U,b) ζ_(V,b) − Σ_a ζ_(U,a) h_(V,a).

Thus the 2·8·4=64 independent leading pairs survive the first differential and exhaust its remaining quotient at the rank point. This identifies the secondary map with evaluation of the displayed ordinary differential on the old cycles, modulo the 240 single-coefficient rows. Three coefficients first occur in cyclic degree five, so they contribute neither chains nor incoming boundaries to H₃(L). It follows that dim H₃(L)=304 at this point and on a nonempty open set.

The replay evaluates the normalized f_U simultaneously at integer values of the free signed variables in the Hochschild equations. It uses independent integer values for the ζ on the private images. The other radical images admit rational ordinary primitives by those same compatibility equations. The expanded 240 primary and 64 secondary directions have joint rank 304 on the 344 old donors modulo 65521. This proves rational surjectivity of the full connecting map HC₄(B)→H₃(L). The rank refers to the same specialization for both groups of rows. Vanishing of the first two low comparisons' defects is a nonempty open condition on the same affine space of compatible cochains. The exhibited primary and secondary minors, and the top-independence minors, give another nonempty open. Their intersection contains rational points. At any such point the low-degree long exact sequence gives

    HC̃_j(D₀)=0 for 0≤j≤3,
    dim im(HC̃₄(D₀)→HC̃₄(B))=344−304=40.

No choice of higher differential can kill these forty projected classes: the assertion uses exactness of the full chain-level projection.

## The determinant adjustment

For x≠y write R_xy=S_x⊗e_yB and L_xy=B e_x⊗S_y. Take in addition to K₀

    R₁₀ ⊕ 4R₄₀ ⊕ L₄₀ ⊕ 2L₁₀ ⊕ 6L₁₂ ⊕ 68L₁₃.

Write F for this sum and D for the enlarged model. The projection D→D₀ allows independent ordinary third cocycles on F. Filter its relative cyclic chains by occurrences of F. The single-F homology in degree n is HH_(n−1)(D₀,F). For R_xy this is Tor_(n−1) over D₀ of e_yB and S_x. The right-module triangle e_yK₀[1]→e_yD₀→e_yB shows this is zero in degrees n=1,2 since x≠y, and for n=3 it is e_yK₀⊗_B S_x. The reversed core fiber is zero for every indicated right slot. The left projective slots use the opposite triangle and have the same vanishing. In degree three the two-F layer is the balanced cyclic square over B. For two right slots or two left slots its trace requires a two-cycle in the corresponding incidence graph, absent here. A mixed trace requires a left simple target equal to a right simple source. The respective sets {0,2,3} and {1,4} are disjoint. Hence this relative cyclic kernel has zero homology through degree three. The enlargement induces isomorphisms through degree three and a surjection in degree four. In particular all forty independent old projections still lift. This argument holds for arbitrary cochains on F.

Let C=3I+2J with J the all-ones five-by-five matrix, and let X,Y be the multiplicities of R,L. The signed matrix C−[K₀]−XC−CY has leading minors −15,211,447,15183,−1. Its explicit rows and the full scalar Cartan matrix are in the replay. The total K has dimension 1410 and largest Peirce dimension 354. With M=DB and N=(DB)^{354}, the fiberwise embedding and scalar-vertex construction of Claim 193 give an ordinary split basic algebra of dimension 1,517,381. Its perfect category has the D and scalar blocks, so its reduced cyclic groups agree with those just computed. Fourth homology of the normalized cyclic complex is upper semicontinuous on the affine cochain space (constant chain dimensions and polynomial differentials). Consequently its dimension is at least forty throughout this fixed family, including points outside the common open. Keller's finite-global-dimension mixed-complex theorem gives infinite global dimension.

The [finite verifier](../../../experiments/cartan-determinant-counterexample/verify_five_site_rotated_units.py) takes the flag `--four-vanishings`. The [output and reproduction manifest](../../../results/cartan-determinant-counterexample/2026-11-20-five-site-four-cyclic-vanishings.md) give the displayed matrix, ranks, and local data filename.
