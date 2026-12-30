# Pure corner kernels and source embeddings of pencils

Date: 2026-11-20T03:44:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Consider the rational elliptic graph and compatible tests M,N passing the general two-length residues at arbitrarily good primes of unbounded order. Suppose there is no nonzero finite rational common orthogonal. Work over the algebraic closure. Take a source-generated torsion module D of least source dimension x among those with y sinks and 3y>7x. Write R for its first relations, r=dim R, E=WR for their last multiples, e=dim E and Tᵢ for the source coefficient span of the first relations of colour i, of dimension tᵢ. Then

    e−t_X > x,       and either t_X+u > x or 2(e−t_X) ≥ y,

where u counts the independent source coefficients in the pure Y part of E. In particular x≥26. The proof uses the greatest nullity of a single arrow of a Kronecker pencil to determine exactly how efficiently its sources can be embedded in sums of the residue's short pencil.

## Embedding the sources of a Kronecker pencil

Let Q=(A⇉B) be a finite pencil over an algebraically closed field, with a=dim A. Write z for the greatest nullity on A of a nonzero linear combination of its two arrows (the combination is indexed by a point of the parameter line). Use Iⱼ=(j+1,j) for the preinjectives. If Q has no I₀,I₁,I₂ summand, the least rational ratio b/m for which some map Qᵐ→I₃ᵇ is injective on sources is

    max(a/4,z).

The zero pencil needs no copies. If a forbidden summand occurs no such embedding exists, since every map from it to I₃ vanishes on its source by the two shift equations.

Here are details including the possible regular parameters. Write Dⱼ for binary forms of degree j. The source of I₃ is D₃*, with arrows dual to multiplication by the two variables. Let H be the space of source maps of pencil morphisms Q→I₃. For F⊂D₃ let A(F) consist of the source vectors sent into the annihilator of F by every map in H. For 0<dim F≤4 put d=4−dim F. We claim dim A(F)≤d z.

Source maps can be chosen independently on the summands. On Pⱼ=(j,j+1) for j≥1 they are the pairings of Dⱼ₋₁ with D₃ given by arbitrary linear functionals on their products in Dⱼ₊₂. This follows by writing the two shift equations along consecutive coordinates. Multiplication by a single nonzero cubic has zero kernel, so this summand contributes zero to A(F). On Iⱼ for j≥3, the maps are dual to multiplication D₃→Dⱼ by all forms of degree j−3, again by the shift equations. Thus the contribution is the codimension of F Dⱼ₋₃ in Dⱼ, which is at most d. Indeed the dimension of a binary product space is at least the sum of the factor dimensions minus one, as is seen by taking bases with distinct leading exponents. A summand with zero source adds nothing.

On a regular block of length j at p, choose a chart with one invertible arrow. The source maps have coordinates a functional and its first three iterates under the Jordan operator. Thus A(F) is the common kernel of the polynomials in F evaluated on that operator. Its dimension is the lesser of j and the vanishing order at p of the homogeneous greatest common divisor of F. The other chart covers infinity. This divisor has degree at most d because all cubics divisible by a fixed form of degree c constitute a space of dimension 4−c. If J counts the preinjectives and cₚ the regular blocks at p, then z=J+maxₚ cₚ, as one sees by taking the kernel of a single pencil arrow. Summing the bounds proves the claim.

For any U⊂A let H(U) denote the span of all its images. If H(U) is a proper subspace of D₃*, take F its annihilator to get dim U≤z dim H(U). Otherwise dim U≤a. The [rectangular matrix blow-up criterion](2026-11-18-124522-two-expansion-inequalities-for-finite-common-orthogonals.md#why-equality-of-the-bounds-suffices) now gives an injective array after common amplification at the displayed ratio, including equality. Indeed a b-by-m array over H has no shrunk subspace precisely when b dim H(U)≥m dim U for every U. For necessity, dimensional comparison gives b/m≥a/4, and a source injection must carry the kernel of each pencil arrow into its kernel in I₃ᵇ, of dimension b.

## Bounding each pure corner kernel

Write Kᵢ=ker(Hᵢ*⊗R→Tᵢ), using Hᵢ for the two first directions. A last direction belongs to W=Cᵢ⊗Hᵢ* in either matrix presentation. The pure Y part L=E∩(C_Y⊗S) is the image of C_X⊗K_X in C_Y⊗T_Y, with kernel of dimension n=4r−e. Put l=dim L=e−2t_X, let U be its coefficient span, and form the pencil Q=(U⇉(C_Y⊗U)/L). For any nonzero p∈C_Y a source vector v belongs to the kernel of the arrow p exactly when p⊗v∈L.

Project the Y presentation to C_Y/kp before taking the source coefficients in T_Y. Some c∈C_X gives an isomorphism from c⊗H_X* onto (C_Y/kp)⊗H_Y*. Indeed singularity on such a plane means that its projective ruling line meets the Y line ℙ(p⊗H_Y*). The X ruling lines are disjoint and the Y line meets the X determinant quadric in at most two points, since the two determinant quadrics share no line. On c⊗K_X the projected map therefore has rank dim K_X before taking coefficients. Passing to T_Y costs at most dim K_Y more ranks. Subtracting from l gives the uniform bound

    z ≤ l−dim K_X+dim K_Y = e−t_X−t_Y.

## Applying the embedding to a torsion quotient

We use the [one-colour degeneration](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#removing-preinjective-summands-before-the-deformation). Suppose t_X+min(u,l)≤x and y>2(e−t_X). Split off the I₀,I₁,I₂ from Q, with k summands and s sources in all. Thus s≤3k, s≤u and s+k≤l. Their sources can be moved off T_X before quotienting the torsion module. Killing them leaves x'=x−s sources, y'≥y−3s+k sinks and the complementary pencil Q' on u'=u−s sources. Its greatest arrow nullity is z'=z−k. Its relation space has dimension l'=l−s−k.

We claim y'>4z'. The difference 4z'+3s−k is at most both 4u−s−k and 4(e−t_X−t_Y)+3s−5k. The first bound uses z'≤u−s. Their average is at most 2(e−t_X), since u≤t_Y and s≤3k. The source embedding just proved therefore costs strictly fewer than y'/4 copies of I₃ per copy of Q' as soon as u'<y'. In fact y'>2u' since 2u'+3s−k≤8u/3 and u≤t_Y≤e/2<5x/6. Also y'>2t_X because 3s−k≤2l. Finally 5y'>4x': the pure Y projective test gives g=4x−y−e≥(x−t_Y)/2 and hence t_Y≤(7x−2y)/3<7x/9. Consequently 11s−5k≤28u/3<196x/27<5y−4x.

If the surviving source supports meet, prescribe their intersection of dimension h=max(0,t_X+u−x) on one generator in each of h distinct preprojective summands of Q'. Indeed positive h requires t_X+l≤x by hypothesis, so h≤u−l≤u'−l'. The difference u'−l' is the number of preprojectives minus the number of preinjectives since the sink is generated. Each preprojective here has at least two sources, since U was the coefficient span of L. Thus 4h≤2u'<y'. If h=0 no generators need be prescribed.

For clarity, take a fixed amplification realizing the exact embedding ratio. At order D₀ choose the total number m of copies of Q' to be the least multiple of that amplification with my'≥4D₀. The strict bounds give an embedding into the D₀−1 low copies, with mu'<3D₀, mh<D₀−4, mt_X<2D₀ and mx'<5D₀ at large orders. All fixed maps and ranks spread over a number field. For this embedding choose a gluing onto the 3D₀ X slots killing precisely the marked span on the embedded sources and surjective on the low source. These choices are possible by the first two bounds. As the pencil maps vary, evaluation at the marked generators onto the low slots is surjective: the first four window coefficients on each marked preprojective are free, independently in every output copy. Over gluings surjective on the low source the marked vanishing equations thus give a vector bundle; source injection and the required intersection ranks give a nonempty open with open image. Hence the construction works on a general gluing. Extend T_X inside the gluing kernel and fill the remaining sources. The earlier deformation now gives incoming vanishing at the special fibre and outgoing vanishing on a nonempty open, yielding a finite common orthogonal. This contradicts the hypothesis.

If e−t_X≤x then t_X+l≤x and y>2x≥2(e−t_X). If t_X+u≤x and 2(e−t_X)<y the same argument applies directly. This proves both necessary inequalities.

## How many first relations support the last syzygies?

Let K⊂W⊗R be the kernel of the last multiples and R₁ its coefficient support in R, of dimension q. Write Vᵢ for the span of the two contractions of K in Hᵢ*⊗R using the i presentation, of dimension vᵢ. For either ordering i,o we have

    2n−vₒ ≤ 2(2vᵢ−q).

Indeed the source evaluation Hᵢ⊗Vᵢ→R₁ is surjective. To contract K⊂Cᵢ⊗Vᵢ with Cₒ*, first use the inclusion Cₒ*⊗K⊂Cₒ*⊗Cᵢ⊗Vᵢ. Reshaping the change of last-arrow coordinates gives an isomorphism Cₒ*⊗Cᵢ→Hₒ*⊗Hᵢ. It is the transpose of the [invertible matrix presentation](2026-11-20-025907-a-degree-two-bound-on-the-first-relation-pencil.md#the-two-matrix-presentations-of-the-rational-graph) for the ordering i,o. Now evaluate into Hₒ*⊗R₁. The final map on the whole space has kernel of dimension 2(2vᵢ−q), and the restricted composite has rank vₒ. This proves the inequality.

In the [family with fixed K](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#keeping-the-last-syzygies-fixed), take maximal coefficient ranks. Both tᵢ≤e/2<x, so no rank is truncated by the source dimension, Kᵢ=Vᵢ, and vᵢ=2r−tᵢ. The coefficient-span formula there gives u=2q−v_Y: the coefficients of K_X span R₁, and the kernel V_Y of the Y evaluation lies entirely on R₁. In this family the source coefficients of R₁ span s₁=min(x,4q−v_X−v_Y), since the two source maps vary independently. Each projection of R₁ to its colour is injective as a map on relations, giving q≤2(2q−vᵢ). Its multiples have dimension 4q−n. Thus 3(4q−n)<5s₁: if s₁<x the opposite weak inequality yields a smaller high quotient on killing those sources; at s₁=x it follows from e<5x/3. Finally when x−s₁≥2(r−q) the remaining X coefficients can be chosen independent. The [independent-multiples quotient bound](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#a-uniform-bound-from-the-relations-occurring-in-last-syzygies) then gives

    y−4s₁+4q−n ≤ max(4(r−q),4(x−s₁)/5).

## The least source dimension

To reproduce the small integer check one may use y=⌊7x/3⌋+1. Killing a sink subspace of a larger module gives a torsion quotient of this sink size with the same source and first relations. In particular a lower bound on the least x at this sink size applies to every high module.

Use the integer ranges and inequalities in the [previous table](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#the-first-dimension-vectors). More explicitly, take 0≤e<4x−y, 2≤r≤e, n=4r−e, g=4x−y−e. Require 13n>2x, 15x≤36r+12g−10n, 5x≤12r+4g−4⌈n/4⌉. Range both tᵢ from max(⌈r/2⌉,min(x,2r−2n)) to min(2r,⌊e/2⌋,⌊(2e−2r)/3⌋). Impose x−t_Y≤2g, 129(t_Y−t_X)>11x and 5g>16(x−t_X−t_Y) if the right side is positive. Use vᵢ=2r−tᵢ and 3v_Y≥2n from the Y syzygy pencil. Range q from 1 to min(r,4n,2v_X,2v_Y), retaining 3q≥2max(v_X,v_Y). Set u=2q−v_Y and use the new inequalities e−t_X>x and (t_X+u>x or 2(e−t_X)≥y). Retain 3(4q−n)<5s₁ as above. For 17≤x≤26 the following are the only rows before imposing the two contraction bounds and the independent-multiples quotient bound. Entries give (r,e,t_X,t_Y,q); the other coordinates are determined.

| x | Entries |
| --- | --- |
| 20 | (9,29,8,13,9), (9,30,6,14,8), (9,30,9,14,8) |
| 23 | (10,33,9,15,10), (10,34,9,15,10), (10,34,10,15,10) |
| 25 | (11,36,10,16,11) |
| 26 | Thirteen rows before the final inequalities. |

At x=20 only (9,30,6,14,8) survives contraction. Here s₁=16 and the independent-multiples bound would require 9≤4. At x=23 and 25 every row fails contraction. At x=26 the remaining rows have y=61, e=38, g=5, t_X=11, t_Y=u=16 and q=r∈{11,12}. The required intersection of the two source supports is then a line, and the pure Y pencil has sixteen sources and sixteen sinks. Existence of such first relations in a failing pair remains open.

## The square pencils at twenty-six sources

In fact only r=11 remains. The X coefficient pencil R⇉T_X and the pure Y corner pencil Q must both be regular. In a chart with an invertible Y arrow, the operator of Q must have minimal polynomial of degree two or three.

Here the two source supports must meet in one dimension. The preceding budget proof still gives y'>4z', y'>2u', y'>2t_X and 5y'>4x', since 61>2(e−t_X)=54. Removing the small preinjectives is allowed even before arranging the intersection, since s≤3l/4=12 and t_X=11. If Q has a singular summand, its square dimension vector forces a preprojective summand. Its first source generator evaluates freely in I₃ and supplies the single mark. All other injection and gluing arguments apply verbatim. Thus Q is regular with no removal required.

Choose a chart avoiding its finite support. If the minimal polynomial of the regular operator T has degree at least four, choose a vector v with v,Tv,T²v,T³v independent. Such a vector is obtained by summing cyclic generators of one largest block at each eigenvalue. A pencil map Q→I₃ evaluates on v by an arbitrary functional on those four vectors. This is another free mark, giving the same contradiction. A scalar operator would have an arrow kernel of dimension sixteen, whereas z≤38−11−16=11. This gives the stated two possible degrees.

To compare the X and Y pencils, form G=((C_X⊗T_X)⊕(C_Y⊗T_Y))/E. The Y summand surjects onto G because E projects onto the whole X summand; the induced Y corner pencil is Q since U=T_Y. The X summand gives two linear maps from T_X to G. For every z∈R, its two X coefficients and its two Y coefficients yield cancelling values in G after multiplication by any w∈W.

Suppose R⇉T_X has a preinjective summand A⇉B. Every nonzero arrow combination on this summand is onto B. Project the cancelling equations to one regular Jordan block of the pencil T_Y⇉G, identifying its source and sink by an invertible arrow. On its one-dimensional top choose p in the Y corner line killing this simple quotient. All w∈p⊗H_Y* then give zero on the Y side. This two-plane contains an X-invertible matrix, since its projective line is not contained in the X determinant quadric. On changing bases it is spanned by the identity and a nonscalar Jordan or diagonal matrix. If a,b∈B* are the two components of the X corner map to that top, the equations in the diagonal case are a i₀=0 and b i₁=0, where i₀,i₁:A→B are the coordinate arrows in the changed bases. In the Jordan case they are a i₀+b i₁=0 and either a i₁=0 or b i₀=0. Surjectivity gives a=b=0 in both cases, including B=0. Returning to all w shows that both Y coefficients on A vanish on the top, since one Y corner is invertible. The projected X corner maps on B and Y coefficient maps on A now take values in the shorter regular block. Induction on length gives zero on every block. This contradicts injectivity of the Y projection of R. Thus there is no X preinjective; in particular r≤t_X=11. At r=11 the X pencil is square and hence regular. The two pencils and their incidence, together with five further corner relations, remain to be realized by a torsion module passing the tests.
