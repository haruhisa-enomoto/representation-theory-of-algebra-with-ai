# Finiteness of the projective orthant with five maps on one spoke and one on the other

Date: 2026-11-22T09:48:26+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

**Theorem.** Let A be a basic finite-dimensional algebra over an algebraically closed field of arbitrary characteristic. Assume every integral projective class lies in its two-term silting fan. On three distinct projective labels take one negative stalk E and two positive stalks L,B. If the coefficient spaces H=[E,L]¹ and [E,B]¹ have dimensions five and one, respectively, their closed orthant contains only finitely many indecomposable two-term presilting classes. Here [X,Y]¹ means Hom(X,Y[1]) in the homotopy category. The same conclusion holds in the opposite orientation. There is no condition on the Loewy length or the maps between the leaves.

In particular the rank-three implication from E-finiteness to brick-finiteness holds whenever every mixed orthant has a single nonzero spoke of arbitrary dimension, two spokes of total dimension at most five, or dimensions (5,1) in either order. There are only finitely many orthants, and finiteness of the indecomposable two-term presiltings is equivalent to brick-finiteness. [Previous five-map bound](2026-11-18-151809-stable-brick-brauer-thrall-with-five-projective-maps-at-three-simples.md)

**Field and brick-discreteness corollary.** Both the orthant theorem and the rank-three brick-finiteness implication hold for split algebras over any field k. Indeed for a split E-finite algebra, extension to an algebraic closure preserves E-finiteness and identifies the two-term presilting objects and their g-vectors. The indecomposable projective labels and the dimensions of their Hom spaces are unchanged by this extension. Apply the theorem over the algebraic closure and descend the finite list. In particular, for a split algebra with three simples satisfying the orthant bounds above, finiteness of the bricks of each endolength already implies finiteness of all bricks. The endolength of B is its length over its endomorphism division ring. Over an infinite field one may instead assume finiteness of bricks of each ordinary dimension vector. These implications use the fixed-algebra equivalences in Claims 158 and 173. [Fixed-algebra equivalences](2026-11-22-071911-unified-proof-of-the-brick-finiteness-equivalence-collapse.md) · [Split base change and its audit](2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)

## Reduction to a square-zero operator

Write x,y,z for the multiplicities of E,L,B and X,Y,Z for their multiplicity spaces. Let R and S be the effective target and source endomorphism algebras on H. They are split local and commute. The other spoke is a scalar row X→Z. Let W⊆H be the coefficient subspace obtained by composing that spoke with maps B→L. By the previous bisection theorem we need only treat the following case. Both ends act nonscalarly, a general w has dim wS=2, and all maps L→B induce zero on H. Indeed an effective map L→B is nonzero on general w and gives [P,B]¹=0 in the first bisection below. For dim wS=2 this leaves an abstract (3,1) star on E,P,B, already finite by Claim 177(2). The triangle L→P→E→L[1] for w divides the orthant at x=y. For x≤y its only possible arrows are from P to L and B, of dimensions at most one each: Rw+wS=H gives dim Rw≥4. This side is finite. Boundary faces with a missing label are finite by rank-two bisection. [First bisection and the scalar cases](2026-11-22-090116-unconditional-identified-two-double-spokes-and-five-one-orthant.md) · [Audit](2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)

The source radical operators have pointwise images spanning at most a line. Indeed w does not belong to w rad S for w≠0, and the upper rank condition extends from general w to every w. If one operator n has rank at least two, comparison at two independent images and their sum shows every other operator is a multiple of n. Nilpotence then gives n²=0 and rank n=2 in dimension five. Otherwise all nonzero operators have a common image line, by evaluating two rank-one operators at a general vector. [Pointwise-rank lemma](2026-11-18-150906-four-projective-maps-on-one-spoke-and-one-on-the-other.md)

We use the following observation about deleting coefficients. An R,S-stable subspace D⊆H generates a radical ideal of A whose intersection with H is exactly D and whose intersection with the low spoke is zero. Factor a product through the generating high map and use the two endpoint actions, or compose on the left with L→B for the low entry. The quotient is E-finite. If at fixed multiplicities allowed basis changes translate through every point of a general fibre over the quotient differential, an indecomposable rigid differential upstairs remains indecomposable downstairs. Indeed the open orbit projects onto the open orbit downstairs. Term units lift, so equivariance transports the assumed fibre transitivity to every point of that orbit. A direct-sum representative downstairs admits a blockwise lift, with each nonzero summand retaining its projective terms. We will use quotients with at most four high coefficients, where finiteness is already known. [Four maps and one](2026-11-18-150906-four-projective-maps-on-one-spoke-and-one-on-the-other.md)

If a source radical operator n has stable image D of dimension h, for x≥hy the h independent high rows evaluated by n stack to a surjection X→Yʰ at a general point. A source change with n and an arbitrary multiplicity matrix adds any element of D⊗Hom(X,Y) and fixes the low row. This proves the theorem in the common-image-line case for x≥y. For rank two it handles x≥2y with D=im n. Henceforth

    y < x < 2y,       S = k·1 + kn,       n²=0,       dim D=2.

The quotient V=H/D has dimension three. The R-action on V is uniserial. In the pure high quotient orthant the source acts scalarly, so the units of the image R₀ on V have open orbits on each Grassmannian of V by taking high multiplicity one. The uniseriality argument of the flag lemma applies. In a composition-series basis the radical contains a regular nilpotent J (choose both successive entries nonzero). Thus R₀ is either k[J] or the whole scalar-diagonal lower triangular algebra in dimension three. Indeed in the latter coordinates J and J² already span two of the three radical dimensions. The surjection n:V→D identifies D with the quotient by the last line of this flag. The subspace W is killed by n, since n kills the low spoke. [Scalar-source Grassmannian and flag lemma](2026-11-18-150826-two-step-projective-flags-with-maps-between-the-targets.md)

## Maps from V into D

Let I be the kernel of R→R₀. Its operators send H to D and kill D, since they commute with n. Thus I⊆Hom(V,D). If I contains a surjection to D, its action on the left and that of n on the right have the same image on the full differential matrix space, and both kill that image. Apply the common-image orbit lemma to the whole target term (extend the left operator by zero at B). It gives transitivity in the fibre over the quotient by D. [Common-image orbit lemma](2026-11-18-152605-equal-images-on-projective-homs-preserve-the-full-two-term-silting-fan.md)

If I contains two independent maps to one fixed line, that line can be taken R,S-stable: apply a common product from rad R of maximal length nonzero on the line, allowing the empty product. The resulting maps still have independent covectors, and n kills the line. For x≤2y their two rows X→Y stack to an injection. Independent left multiplicity changes therefore erase the whole line coefficient. This again reduces to a solved quotient.

In the remaining case every operator in I has rank at most one. A linear space of such operators either has a common image line or a common covector up to scalar: two independent images and two independent covectors in a pair give a rank-two sum, and comparison with such a pair having one common factor proves the assertion for the entire space. The preceding paragraph excludes a common image with two independent covectors. Right stability under J shows that any common covector is the head covector of V. Left stability under J on D shows that nonzero I contains the map from the head to the socle of D. Thus every element of I kills the last two flag positions of V. Write κ for this head-to-socle map when I≠0.

We give the two matrix calculations for R₀. All row changes below are induced by the original projective term units. A change with a radical operator and arbitrary multiplicity matrix is a unit after adding the identity. When we verify an isomorphism by the equation “target times old differential equals new differential times source”, arbitrary radical coefficients may be used together; invertibility is determined by the diagonal base matrices. Ineffective endomorphisms do not affect this equation.

### The full triangular image

Lift the matrix units (2,1) and (3,2) on V to a,b in R. Choose e₁ above the first coordinate and set e₂=a e₁, e₃=b e₂, d₁=n e₁, d₂=n e₂. These give a basis of H. On D the operator a sends d₁ to d₂ and b is zero. Write b e₁=ρd₁+σd₂. The operator b kills e₃ because b²∈I kills e₂. The operator c=ba sends e₁ to e₃ alone. The line ke₃ is stable: for each radical element r, rb∈I kills e₂. Also n kills e₃.

Suppose I≠0. Denote the first two coefficient matrices by A₀,A₁:X→Y. In the middle range A₀ is generically onto and their stack is injective. Left changes using b,c can add any t A₁+v A₀ to the e₃ row. Their unwanted d₁,d₂ contributions from b are ρt A₀, σt A₀. Fix a right inverse j of A₀. A right change using n with matrix −ρj t A₀ cancels the d₁ contribution and adds −ρ A₁j t A₀ to d₂. What remains at d₂ factors through A₀, so an independent left κ change removes it. There are no mixed terms since b,c,κ kill D. This deletes ke₃.

If I=0, the matrix-unit relations hold exactly. In particular ab=0 gives ρ=0, and a has only the entries e₁→e₂ and d₁→d₂. Thus b has entries e₂→e₃ and e₁→σd₂. We have σ≠0: otherwise rw for r∈R spans at most three dimensions for general w, since bw and cw are proportional. This contradicts dim Rw≥4.

Put u=x−y and q=2y−x. Identify Y=U⊕Q with dimensions u,q, write i:U→Y for inclusion, and put X=Y⊕U. In basis order e₁,e₂,e₃,d₁,d₂ write the five rows as A₀,A₁,C,D₀,F. At a general point we may set

    A₀=[1,0],       A₁=[0,i],       C=D₀=0.

Indeed after normalizing A₀, the a change removes A₁ on Y and A₁ on the kernel is a generic injection. The n change clears D₀. The b,c changes clear C by joint injectivity of A₀,A₁, with any side effects confined to F. Changes by n with matrix image in ker A₀ remove the U-output of F. Since σ≠0, b changes vanishing on iU, compensated at C by c, remove the Q→Q block of F on the first copy of Y. This leaves two rows f₀,f₁:U→Q, from the first and last U in X. Write the low row as l₀:U→Z, l_Q:Q→Z, l₁:U→Z in the same order.

For precision, a source base matrix preserving these first two normalized rows has the form

    s = [G  0] ,     G = [h  m] on U⊕Q,       v=(v₀,v_Q).
        [v  h]           [0  j]

Here h,j are invertible, v:Y→U and m:Q→U are arbitrary. The accompanying a coefficient is i v. On the residual rows, precomposition adds f₁v₀ and l₁v₀ to f₀ and l₀, respectively, up to the choice of direction of the change. The Q component of the low row can be changed by l₀m+l₁v_Q without affecting the two pairs. These formulas follow by multiplying the displayed blocks: the unwanted Q→Q component of the high F row can always be restored by b vanishing on iU. Independent bases on U,Q,Z are available.

If W=0 these are also the exact transformations on the two pairs: b must vanish on iU to preserve C=0 and cannot affect f₀ or f₁ there. At u=q=z=1, on f₁l₁≠0 the value f₀/f₁−l₀/l₁ is invariant and arbitrary. There is no open orbit at (x,y,z)=(3,2,1). This contradicts integral coverage. The normalizing charts used here have free residual rows, so an open orbit in the original matrix space would meet the normalized family in a dense open orbit.

For W≠0 choose a nonzero vector of W killed by rad R. It has the form αe₃+βd₂, since W⊆ker n and a sends d₁ to d₂. A target change along this vector adds, for arbitrary t:Z→Q,

    Δf₁ = β t l₁,       Δf₀ = β t l₀ − σα t l₁.

Indeed use b on iU to cancel the added e₃ coefficient on ker A₀, then c to restore C on Y. The displayed second term comes from b e₁=σd₂. The removable Q→Q block is restored as above.

If z≤2u, the joint images of l₀,l₁ generically span Z. Remove l_Q using m,v_Q. What remains is two pairs of maps from U to Q and Z, with the simultaneous addition (f₀,l₀)↦(f₀,l₀)+(f₁,l₁)v₀. If β=0 the additional change above realizes every addition t l₁ to f₀. If β≠0, replace f₀ by f₀+(σα/β)f₁. The extra change now adds βt times each low row to the corresponding high row, giving every block upper triangular change of basis on Q⊕Z that preserves Q. These are precisely the crossed-rectangle and parabolic cases of the two-double-spoke calculation. It reduces the data to Dynkin or affine quivers with finitely many linear reconstruction maps. If z>2u, the two maps l₀,l₁ are joint independent inclusions into Z=U⊕U⊕Z′ at a general point. Remove the first two components of l_Q. For β≠0 the extra change clears both f rows; for β=0 it clears f₀. The only possible remaining maps are U→Q→Z′, a Dynkin path. [Two-double-spoke calculation](2026-11-18-145656-two-double-edges-at-three-projective-labels.md)

### The image generated by one Jordan block

Now R₀=k[J]. The inequality dim Rw≥4 implies I≠0, so κ is available. Some vector of W projects nontrivially to V. Otherwise in the quotient by D the pure three-dimensional Jordan action with a scalar low spoke has no effective changes between the leaves. At source size two and one copy of each leaf, a general high map picks a plane in V and the kernel of the low row picks a line in that plane. The full flag variety has dimension three and the effective group k[J]ˣ modulo scalars has dimension two. An open orbit is impossible. This uses only the E-finiteness of the quotient. Since W is killed by n, its image in V is the last flag line.

Choose g above J, let e₂=g e₁, e₃=g²e₁ and use d₁=n e₁, d₂=n e₂. Write g³e₁=ρd₁+σd₂. If ρ≠0 then g³ has image D, and the common-image lemma again applies. Suppose ρ=0. In this basis g sends e₁,e₂,e₃,d₁,d₂ respectively to e₂,e₃,σd₂,d₂,0. We use a low-to-high vector w=e₃+ηd₁+ξd₂ from W.

Use the same spaces U,Q,X,Y as above. Normalize A₀=[1,0], A₁=[0,i] and D₀=0, using g and n. The g² and κ changes clear C,F on Y, in that order. A source n change with image in ker A₀ removes the U-output of F on the last U. The remaining C and F columns on that U have the form (j₀,p):U→U⊕Q and (0,q₁):U→U⊕Q. The low row is again (l₀,l_Q,l₁).

We record the residual equations to distinguish the two occurrences of U. Primed letters denote new rows. Let G have diagonal bases h on U and a on Q and upper block m:Q→U. Let s have blocks G,0,v,h as above, and let t=(t_U,t_Q):Z→Y be the coefficient of the low-to-high change w. Let b_Z be the base on Z. Equality of the high e₃ rows on Y forces the g² coefficient to be C′₁v−t(l₀,l_Q), where C′₁=(j′₀,p′). The high e₃ equality on the last U and the d₂ equality there modulo iU give

    h j₀ + m p + v₀ + t_U l₁ = j′₀ h,       a p + t_Q l₁ = p′h,
    a q₁ + σ p′ v₀ − σ t_Q l₀ + ξ t_Q l₁ = q′₁ h.

The accompanying low equations are

    b_Z l₁ = l′₁ h,       b_Z l₀ = l′₀ h + l′₁ v₀,
    b_Z l_Q = l′₀ m + l′_Q a + l′₁ v_Q.

These equations are sufficient using the indicated changes. The g coefficient i v restores A₁; the Y-component of the source n change restores D₀, including the term ηt from w. Its U-component restores the U-output of F, and κ restores the Q-output of F on Y. Substitution gives the displayed equations without any condition on η. First set j₀=0 using v₀.

Suppose σ≠0. For z≥u, take l₁ to be the standard injection U→Z. Use t_Q to set p=0. The freedom in t_U now permits arbitrary v₀ while keeping j₀ zero. Remove the components of l₀,l_Q in l₁U using v₀,v_Q. Write Z′ for a complement. The remaining data are q₁:U→Q, l₀:U→Z′ and l_Q:Q→Z′. They form an acyclic affine triangle. Independent bases preserve this form and reconstruct direct sums.

For z<u take l₁ to be a projection U=V₁⊕Z→Z. Use t_Q to set p|Z=0 and t_U to remove l₀|Z, with j₀=0 maintained through v₀. Remove l_Q using v_Q. Put p₁=p|V₁, d=l₀|V₁ and write q₁=(q_V,q_Z). At fixed bases and t_Q=0, the equations allow the following independent additions, with arbitrary maps of the indicated composite types:

    d    ↦ d + b p₁,        q_V ↦ q_V + p₁ c p₁,        q_Z ↦ q_Z + p₁ e.

Indeed the Z- and V₁-components of m give the first two changes; the V₁-component of t_U gives the third. Use v_Q to keep l_Q zero. Nonzero σ allows its factors to be absorbed in c and e. The rank of p₁ is generically maximal since C and the low row are independent before normalization. For injective p₁, remove d and the im p₁ components of both q rows. Only V₁→Q/im p₁ and Z→Q/im p₁ remain. For surjective p₁, remove q_Z and both d and q_V on a complement of ker p₁. The remaining arrows go from ker p₁ to Z and Q. Both are Dynkin configurations.

Finally σ=0 is impossible under coverage. At (x,y,z)=(5,3,1) one has dim U=2 and dim Q=dim ker l₁=1. On ker l₁ the maps p and q₁ to Q undergo precisely the same change of basis. For the assertion of necessity allow every operator, including unused ones. Each element of R is a linear combination of 1,g,g² and I. The extra elements of I act only on the head e₁, whose matrix vanishes on the last U. Any additional low-to-high maps take values in ker n=span(e₃,d₁,d₂) and contribute only through l₁ on that U. The source n contributes to F through A₁, whose image is iU. Thus the two residual equations restricted to ker l₁ are a p=p′h and a q₁=q′₁h there. Their scalar ratio, where p is nonzero, varies freely: already before setting j₀ zero these two Q-rows can be chosen independently. No open orbit exists. This finishes the last case.

## Finiteness and the remaining conjecture

Each normal form above uses a bounded list of rank alternatives. Splitting a reduced quiver representation splits the original differential by restoring the displayed identity blocks and zero rows on each summand. Reconstruction uses nonnegative integral sums of the auxiliary dimensions, with every nonzero auxiliary summand contributing a nonzero original term. The reductions are valid at general points of the independent matrix and rank charts, hence on representatives of every open presilting orbit of the specified sizes. Dynkin type gives bounded sizes. In affine type an unbounded sequence of indecomposable dimensions approaches the rational null-root ray on an affine component. Its image under the fixed reconstruction map is a nonzero rational ray. Such a ray cannot be approached by distinct presilting rays under integral coverage, by the torsion neighborhood of a covered ray (in rank three also by finite stars). For an orthant in higher ambient rank the same argument may be made in the three-projective corner: its signed differential spaces and term groups coincide with the original ones and it is E-finite by corner descent. Hence each case has only finitely many indecomposable presiltings. [Quiver-root and rational-ray argument](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md)

This establishes the missing (5,1) case of Claim 177. The first remaining two-spoke dimension pairs in rank three, ordered by total dimension, include (4,2) and (3,3). The proof uses the scalar row on the one-dimensional spoke to obtain the low equations. With two independent low rows the same change of basis acts on both and the single kernel used in the last reduction no longer suffices. The unrestricted implication from E-finiteness to brick-finiteness remains open.
