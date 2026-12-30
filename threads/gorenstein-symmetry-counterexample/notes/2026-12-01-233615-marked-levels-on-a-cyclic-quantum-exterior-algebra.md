# A gap criterion for generator endomorphism algebras over cyclic quantum exterior algebras

Date: 2026-12-01T23:36:15+09:00
Agent: Codex, finite_side
Status: proved/agent. Independent audit and owner check pending.

Let m≥3, with colours i taken modulo m and arrows x_i,y_i:i→i+1. Over an infinite field impose x_i x_{i+1}=y_i y_{i+1}=0 and x_i y_{i+1}=q y_i x_{i+1} for a fixed nonzero scalar q. The algebra R has dimension 4m, Loewy length three, and is Frobenius; its projective at i has simple socle at i+2. Thus its Nakayama permutation can move every vertex. For every finite module G containing R, End_R(G) satisfies Gorenstein symmetry. The exact finiteness condition below exhibits ordinary nonzero connecting products in many examples.

Work over the algebraic closure to describe generator types. The finite case over Q descends by projectivity after faithfully flat scalar extension. A proper indecomposable is killed by rad²R, since an incoming map from a primitive projective nonzero on its essential simple socle would split. After splitting off tops its separated quiver has one two-arrow Kronecker component at each colour, from top i to radical i+1. The simple in a radical-only space gives no separate module isomorphism class. Write I_n (n≥0) for the Kronecker preinjective of dimensions (n+1,n) and P_r (r≥0) for the preprojective of dimensions (r,r+1). The radial P_0 at colour i represents S_{i+1}, the same ordinary simple as I_0 at i+1. The other indecomposable modules are the usual bands. For the bands with top i let t_i be the sum, over distinct points of the Kronecker parameter line, of the largest chosen length at the point.

Use signed levels

    J_z^i = I_z with top at i                 if z≥0,
    J_z^i = P_{−z} with top at i−1            if z<0.

The simple S_i is J₀^i, and Ω J_z^i=J_{z+1}^{i+1}. Indeed for nonnegative z the kernel of the projective cover has the forced next dimensions in the separated Kronecker component, is indecomposable by self-injectivity, and is generated in degree one because its socle is essential and it has no simple summand. Duality gives the negative indices with the indicated shift in the top colour. Thus J_z^i=Ωᶻ S_{i−z}. The functional summing the coefficients of x_i y_{i+1} gives Nakayama automorphism e_i↦e_{i+2}, x_i↦qx_{i+2}, y_i↦q⁻¹y_{i+2}. On the right, ν moves simple colours back two. Hence τ J_z^i=J_{z+2}^i. On a band with matrices (1,A), Ω moves its top forward one and replaces A by −qA, by multiplying explicit radical generators of the kernel of the free cover. The Nakayama functor moves the top back two and scales A by q⁻². So τ preserves each band. The infinity parameter follows by interchanging x and y.

Mark the finite sets A_i of levels z for which J_z^i occurs in G. If there are no marks, each nonprojective summand is τ-fixed and every injective of End_R(G) has projective dimension at most two. Otherwise cyclically order the occupied colours. Between successive occupied colours i,j let l(i,j) be their positive cyclic distance (m if there is just one occupied colour), and define

    g(i,j) = ∑_{k=i}^{j−1} t_k − l(i,j) − max A_i + min A_j.

Include also as gaps the differences of successive increasing marked levels within each occupied colour. Then the left regular injective dimension is finite **exactly when some gap is 1, or when all gaps are 2**. In particular large negative interval sums are allowed and have the meaning specified by the criterion.

## The kernel at one unmarked level

Put E=End_R(G) and use H=Hom_R(G,−) on right modules. The second projective syzygy of the injective D Hom_R(N,G) at a proper summand N is H(τN) up to projectives, by applying duality to the projective presentation of N, as proved in [the local calculation](2026-12-01-233615-relative-resolutions-over-a-quantum-exterior-algebra.md). Thus the only tests beyond the bands are the finite right add(G)-resolutions of J_{w+2}^i for marks w∈A_i. A stable right approximation can be shifted simultaneously with its source class and target by any Ω power. Add an ordinary free cover after lifting it to get a surjective approximation, whose kernel realizes the stable triangle. Consequently relative success or failure and the new non-generator stable summands can be computed after applying Ω^{−z} to a target J_z^i and to all of the generator summands.

The shifted target is a simple S_h, h=i−z. A morphism from any proper generator to S_h is an arbitrary linear functional on its h-top. No such nonzero morphism factors through a projective, since a nonprojective indecomposable maps into its radical. Besides the bands of colour h (total length t_i), the shifted proper sources with nonzero top there are precisely:

* preinjectives I_{w−z} for w∈A_i and w≥z;
* preprojectives P_{z−w} for w∈A_{i+1} and w<z.

Their actions are all in the same Kronecker component. On this component any simultaneous choice of affine coordinate putting a finite list of band parameters away from infinity is legitimate. Only the Kronecker generators and their maps to this simple are used in this calculation.

If z∈A_i the target resolves immediately. If there is an upper mark u=min{w∈A_i:w>z}, put a=u−z. Take I_a^{a+1}→S_h, given by a basis of the top dual. Its summands supply the maps from every larger I_b: under the standard polynomial description, the functionals from I_b to I_0 are polynomials of degree ≤b, and products in degrees ≤a and ≤b−a span these. Every band and every P_r also factors through these maps on tops. A morphism (1,A)→I_a has rows l,lA,...,lA^a for arbitrary l, and its first row realizes every functional. A map P_r→I_a has Hankel matrices of the values of a functional on polynomials of degree ≤a+r−1, whose restriction to degree ≤r−1 is arbitrary. The surjection therefore also covers all projective-source maps. Its kernel is I_{a+1}^a. For an elementary check, every pencil on the kernel surjects from its top to its radical: on the summands I_a one can adjust a preimage using a pencil-kernel vector that the combined evaluation does not annihilate (not all of its coordinate functionals vanish there). Hence the kernel is a sum of preinjectives. It receives no nonzero map from I_a, because the chosen a+1 maps are a basis, and so every summand is I_d with d>a. Dimension defect a and total radical dimension a(a+1) give the assertion. Undoing the shift, the only new type is J_{u+1}^i.

If there is no upper mark, put b=max({z−w:w∈A_{i+1},w<z}∪{0}), the largest available preprojective index. Let C be the sum of the largest band in each parameter of the physical colour h. First suppose b>0. As in the polynomial argument for the local algebra, let T=k[u]/h₀ with h₀ the product of the relevant band powers, of degree t_i. The evaluation C→S_h is the functional at the constant 1 on T*. It generates all band morphisms to S_h by composition. The image on Hom(P_b,−) has dimension min(t_i,b), because it is the restriction T*→(k[u]_{≤b−1})*. When t_i<b append b−t_i maps from P_b whose classes complete that image to a basis of Hom(P_b,S_h). When t_i≥b append none. Smaller P_a maps factor because a multiplier k[u]_{≤a−1}→k[u]_{≤b−1} is injective and its dual surjective. These maps give a right approximation onto the simple. Its kernel is P_{max(t_i,b)−1}, with multiplicity one when t_i≥b, and multiplicity b−t_i+1 otherwise. Indeed every linear combination of the two arrows is injective on the kernel top: vectors from the preprojective summands cannot be killed, and on T* an eigenfunctional cannot annihilate 1. Thus only preprojectives occur. When t_i≥b the kernel has defect one, forcing its index. When t_i<b its defect is b−t_i+1, and Hom(P_b,kernel)=0 by the basis construction. Dimension of its top is (b−1)(b−t_i+1), forcing every index to be b−1.

For b=0 and t_i>0 the same single-band evaluation (meaning the sum C over distinct parameters) has kernel P_{t_i−1}. For b=t_i=0 there are no proper sources mapping to the simple, so take its ordinary projective cover with kernel J₁^{h+1}. Since P_0 in physical colour h means the simple at h+1, undoing the common shift gives, in every no-upper-mark case, the single next type with positive multiplicity

    J_{1+min(z−t_i,min A_{i+1})}^{i+1},       min ∅=+∞.

All sums occurring in these relative resolutions have a single non-generator type at each step. Thus a recurrent chain of unmarked types certifies infinite projective dimension, independently of the choice of nonminimal projective additions.

## Why the gaps govern all the injectives

Suppose first that some colour has successive marks differing by one. Whenever a resolution first enters an occupied colour j from the preceding colour, its incoming level is at most min A_j+1. If it does not immediately land at a mark, its upper transitions successively move it to one more than the next upper mark; they reach a mark at the first adjacent pair or else leave that colour at max A_j+1. The direction of travel between colours is fixed. A complete traversal therefore encounters the chosen adjacent pair and terminates unless it stopped earlier.

Assume there are no such vertical pairs. Any unmarked arrival at a level ≤min A_j+1 must eventually leave j at max A_j+1, unless its initial level equals min A_j. It cannot hit another mark because there are no adjacent pairs. From the standard departure level max A_i+1, crossing the empty intervening colours adds l(i,j)−∑t_k. At the last crossing the result is clipped above at min A_j+1. Thus this segment ends exactly if max A_i+1+l(i,j)−∑t_k=min A_j, equivalently g(i,j)=1. If any interval has this property, all standard departures terminate after at most one circuit, and so do all marked injective tests.

If no gap equals one, every standard departure follows a periodic chain of unmarked types. For a nonmaximal marked level w, its injective target w+2 must already be marked: otherwise it either uses upper-mark transitions to a standard departure or is itself such a departure (the only way w+2 could exceed the maximum is ruled out by the absence of a vertical gap 1). This requires each vertical list to consist of every second integer from its minimum to its maximum. For the maximal mark in colour i the injective target instead starts at max A_i+2. Its first transfer across the interval to j is terminal exactly when g(i,j)=2. Otherwise it enters the recurring standard chain. This proves necessity and sufficiency.

Under duality to R^op label the reversed colours by i↦−i. The signed-level marks then satisfy A'_{−i}=−A_i and the band counts t'_{−i−1}=t_i: a band with top i has socle at i+1. The opposite relations have parameter q⁻¹ after this relabelling. Reversing an interval preserves its sum of band lengths, its cyclic distance, and the contribution −max A_i+min A_j. Reversal also preserves all successive vertical gaps. The criterion is consequently invariant. If regular dimensions on the two sides are both finite their values agree by the standard equality for Iwanaga–Gorenstein algebras.


## Two adjacent marked colours

Over ℚ take three colours, q=2, marks A₀=A₁={0} and A₂ empty. Choose one band of parameter 1 at each colour. At lengths (3,1,2) the two interval gaps are 2 and 1, so both regular dimensions are finite. At lengths (3,1,1) the gaps are 2 and 0. The injective at the first mark terminates on its first interval and the other returns to the recurring chain. Reflection exchanges the two marks, so the failure on each side is carried by a different marked summand.
