# From one family over the strict henselization to large endolengths

Date: 2026-12-16T00:57:19+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, no independent audit or owner check. No priority claim.

Let O be a commutative Artinian local ring, k its residue field, A a finite O-algebra with central O-action, C the strict henselization of O, K its separably closed residue field and B=C⊗_O A. As usual C is Artinian local. One can take the filtered union of the finite local étale extensions corresponding to finite separable subextensions of K/k. The maximal-ideal filtration base changes, with graded pieces finite-dimensional over K. In particular C is faithfully flat, finite presentations descend to a finite stage, and base change to C preserves base composition lengths. These facts also follow directly by taking the union of the successive free unramified extensions.

**Theorem.** Suppose B has infinitely many nonisomorphic indecomposables of one fixed C-length. Then infinitely many endolengths over A each occur for infinitely many isomorphism classes of indecomposables. If k is infinite, there are strictly increasing sequences of endolengths and ordinary A-lengths such that each corresponding pair occurs for |k| isomorphism classes. One can make O-lengths strictly increasing as well.

Here endolength means length under evaluation by the entire endomorphism ring. The assumption holds, in particular, if A itself has infinitely many indecomposables of some bounded ordinary length. Indeed bounded A-length gives bounded O-length. If there were only finitely many possible indecomposable summands after base change, there would be only finitely many sums in the bound. For infinite k isomorphism descends in this setting. Hom commutes with flat extension and the existence of an invertible map can be tested on the residue spaces modulo the central maximal ideal, by Nakayama and equality of lengths. Invertibility there is a polynomial open condition on coefficients of finitely many Hom generators. For finite k there are no such infinite bounded families over A.

This is a shorter amplification argument for [Tang's endolength assertion](../../fd-atlas-problem-resolution/notes/2026-12-04-085536-tang-endolength-brauer-thrall.md). It is separate from the first-family question. It uses the reduction of matrix problems by a simple bimodule quotient, as in the reduction method of Crawley–Boevey and the connection arguments of Tang. Compare Tang, [hexagon:2612.00327v1](https://hexagonmath.org/2612.00327v1), local TeX, lines 370–444 and 6124–6631. The elementary alternatives and the idea of finding a central power of the shift also occur in Tang, [hexagon:2612.00224v1](https://hexagonmath.org/2612.00224v1), local TeX, lines 604–649 and 1170–1220. Here we keep one fixed pair of projectives throughout the reduction. We use neither classification of infinite hereditary or skew tensor algebras nor reduction by endolength. The key observation is that one polynomial in two variables controls the endomorphisms of all Jordan substitutions.

**Update, 2026-12-16T04:24:40+09:00 by Codex.** Using the same fixed pair, [a transverse direction in the last equation](2026-12-16-042355-every-multiple-of-one-endolength.md) gives an indecomposable at every Jordan size over any infinite residue field. It also yields every multiple of one endolength for all Artin algebras of infinite type.

## 1. Reduce with one fixed pair of projectives

Take minimal projective presentations of the given indecomposables. The two projectives are bounded sums of a finite list, by taking projective covers twice. Fix a pair P,Q for which infinitely many orbits of radical maps P→Q occur. Write

    R₀ = End(P) × End(Q),       M₀ = rad(P,Q).

The bimodule actions on M₀ use the Q-component on the left and the P-component on the right. Keep a unital C-subalgebra R of R₀, an R-subbimodule M of M₀ and b∈M₀ such that d(r)=r b−b r lies in M for r∈R. This is a derivation. Initially R=R₀, M=M₀ and b=0. Maintain both assertions below.

* The presentations b+x for x∈M have infinitely many isomorphism classes as arrows.
* Between bI_n+X and bI_m+Y, for rectangular bookkeeping with square X,Y over M of sizes n,m, the commutative squares are precisely the matrices f over R of size m by n satisfying

      d(f)+fX−Yf=0.

Choose a simple R-bimodule quotient W=M/M′. The equation modulo M′ defines isomorphism of elements of W by units of R. If there are finitely many such classes, fix one with infinitely many lifts up to isomorphism and lift its representative to v∈M. We may take every lift in v+M′ since the action by a unit lifts. Replace

    b by b+v,    R by {r∈R : d(r)+r v−v r ∈ M′},    M by M′.

The new ring is a unital subalgebra by the derivation rule. For a square between new objects the old equation reduced modulo M′ forces every entry into this ring. This proves both assertions, and C-length of M decreases strictly.

Eventually W has infinitely many classes. With J=rad R we have JW=WJ=0 by nilpotence. The image of J under the projected derivation is a subbimodule, hence zero or W. The second case would make every element isomorphic to zero by 1+J. Thus the equation descends to S=R/J and all units there lift. Its action on W still has infinitely many orbits.

Fix a complete orthogonal system of primitive idempotents e_i in R lifting matrix diagonals in S. We can assume d(e_i)=0 already in M. Indeed replace b by b+z, where z=Σ d(e_i)e_i. The equalities d(e_i)=z e_i−e_i z follow by differentiating the idempotent equations. This translates coordinates and preserves both assertions.

## 2. The last equation

The division algebras of S are finite purely inseparable fields over K. Indeed their centers have this form and are still separably closed, and central simple algebras split over a separable closure. The simple bimodule W occupies one pair of matrix blocks. At selected primitive idempotents in them its corner is the compositum L=DE of the two fields, since the tensor product of two finite purely inseparable extensions has unique simple quotient DE. For instance the multiplication kernel is nilpotent by taking a sufficiently high common p-power. At matrix level this description follows by inserting matrix units on both sides.

If the blocks differ, the derivation on S is zero. It vanishes on diagonal block idempotents, and the image of each block is then in the corresponding diagonal corner, which is zero. The equation is left and right equivalence of rectangular matrices over L by row operations over D and column operations over E. If the blocks agree, choose one primitive. On its corner we have a K-derivation δ:D→D, possibly nonzero, and the equation for a pair of scalars s,t∈K is

    δ(f)+(s−t)f=0,        f∈D.

We are free to use any number of copies of these selected primitives. The precise passage back to presentations is given below.

We claim that on a fixed choice of copies there is a pencil X(s), affine linear in s∈K, for which the K-linear equation for maps X(s)→X(t) has zero kernel for generic independent s,t. In the single-block case this follows immediately from the displayed equation, since δ has only finitely many eigenvalues in K. In characteristic zero this is the only case, D=K and δ=0.

For distinct blocks put a=[L:D] and c=[L:E]. If a,c≥2, take a 1 by 1 entry varying on the line joining 1 to an element of L* outside D*E*. Such an element exists by dimension. The multiplication image has dimension at most dim_K D+dim_K E−1, strictly less than dim_K L, since simultaneous inverse scalings by K* fix the product. There is no nonzero map between these endpoint objects.

Otherwise transpose and interchange sides as necessary so D=L and E⊂L. Put r=[L:E]. We must have r≥4. Here is a short verification. An indecomposable matrix with u columns and v rows, outside the one-sided simples, must have row rank v over L and column rank u over E, by splitting unused rows or columns. If v>u/2 replace the row space in L^u by its L-orthogonal complement, obtaining size (u−v) by u. This is involutive on orbits, since the column operations change by inverse transpose. If u>rv/2 replace the E-column space in L^v by its orthogonal complement for the pairing given by the dot product followed by any nonzero E-linear form L→E. This is nondegenerate, and changes L-row operations by inverse transpose. It gives size v by (rv−u). For r≤3 at least one decrease applies. Each operation injects the relevant full-rank orbits into smaller orbits. By induction on u+v there are finitely many orbits in each size, also allowing decomposable matrices by sums. This contradicts the choice of W.

For r≥4 take rows [1,x], x∈L outside E. A nonzero map between two such rows identifies the E-spans of their entries up to a nonzero scalar of L. This is exactly equivalence of x under fractional linear transformations over E. There are two inequivalent choices, since each such orbit has dimension at most three over E. Take the affine line joining those rows. In either rectangular case injectivity at one pair proves generic injectivity by minors.

## 3. One polynomial for every Jordan size

Choose a nonzero maximal column minor F(s,t) of the matrix of this injective generic Hom equation in K-bases. Its adjugate gives a polynomial left inverse up to F. Write

    F(s,t)=(s−t)^h G(s,t),       G(s,s)≠0 as a polynomial.

For characteristic zero take F=s−t. For fixed n substitute the Jordan block λI+N of size n in the pencil, denoting the object by X_n(λ). In the Hom equation between two such objects, s acts on the scalar coefficient matrices by right multiplication by λI+N and t by left multiplication by μI+N. These commute, and this substitution is exact because the pencil is affine and the derivation is K-linear. The same adjugate therefore annihilates all solutions by F of these operators.

If F(λ,μ)≠0 there is no nonzero map, since a nonzero constant plus commuting nilpotent terms is invertible. If μ=λ and G(λ,λ)≠0, then (s−t)^h annihilates every endomorphism. Take q=1 in characteristic zero and otherwise a fixed p-power q≥h, p=char K. Thus **every endomorphism commutes with N^q** on all multiplicity spaces, by the p-power identity. In any infinite subset of K one can retain a subset of the same cardinality with G(λ,λ)≠0 and F(λ,μ)F(μ,λ)≠0 for distinct retained labels. After deleting the diagonal exceptions each point forbids only finitely many others, so transfinite selection works also at singular cardinals.

## 4. Lift and bound the number and sizes of summands

For a chosen primitive e write (P_e,Q_e) for its two projective summands. Because d(e)=0, b preserves these summands. Use the selected copies of e, or of e and f in the distinct-block case. Lift the constant and linear coefficients of the pencil once, in the corresponding corners of M, using surjectivity to W. Add these entries to the corresponding diagonal copies of b, using any lifts to C of the scalar labels. This produces a radical presentation T_n(λ) over B. It uses n copies of a fixed pair of projectives (U,V), with V≠0 since the active output corner of M is nonzero.

Every square between these presentations, extended by zero to free copies of the original pair, satisfies the equation of Section 1. In fact the selected pieces are summands of those free presentations using zero perturbations on the complementary pieces. Projection to S gives a map of the terminal objects. It preserves identities and compositions on the selected pieces, and its kernel consists of matrices over J, a nilpotent ideal. In particular a nonzero idempotent has nonzero image. Thus presentations at distinct retained labels cannot have isomorphic nonzero summands, by the Hom vanishing above.

On the direct sum H of the K-spaces underlying the terminal multiplicity spaces, the terminal maps act faithfully. Its dimension is dn for a fixed d (take the sum over the selected copies of the dimensions of their fields at n=1). The representation of End T_n(λ) on H/N^q H has nilpotent kernel. Indeed the images of these maps in the terminal equation send H into N^q H, so a sufficiently long product acts as zero there by commutation with N^q. The remaining kernel over J is nilpotent. Since dim_K(H/N^q H)≤dq, the semisimple quotient of End T_n(λ) has K-dimension at most (dq)². This uses that the image is a K-subalgebra by central scalar action. There are at most dq nonzero indecomposable summands counted with multiplicity, by their orthogonal nonzero idempotents. Their residue division algebras have K-dimension at most (dq)².

For clarity, the cokernel of a radical presentation has this target as its projective cover. Splitting the source over the projective cover of the image gives the minimal presentation plus a pure source. Cokernel on minimal presentations is full by projectivity, and the kernel of the endomorphism map is nilpotent. Indeed its target component has radical image and the commuting square then puts the source component into the radical by minimality of the source cover. Thus nonzero indecomposable cokernels have the same residue division algebra as their indecomposable presentations, and isomorphism of cokernels lifts. These facts follow also by uniqueness of projective covers.

The cokernel has C-length between n times the length of the top of V and n times the length of V. Consequently, at every retained label we can select an indecomposable cokernel summand X with

    c₁ n ≤ length_C X ≤ c₂ n,        dim_K(End X / rad) ≤ c₃

for positive constants independent of n and λ. The selected X are pairwise nonisomorphic for different labels at that n. Over a local endomorphism ring the only simple has base length the residue division dimension, so the endolength is already bounded above and below by positive constant multiples of n.

For algebraically closed k and O=k, this argument is especially short. The last simple quotient is a single loop, since a single rectangular matrix over k has finitely many ranks. Take one primitive on both sides and lift the scalar pencil to b_e+s v. For the Jordan substitutions the endomorphisms project into the local centralizer k[N], with nilpotent kernel, and the identity survives. Hence each presentation itself is indecomposable. Its target is nonzero, so its cokernel is indecomposable as well. This proves propagation in that case just by elimination and Jordan blocks.

## 5. Descend to A

For each chosen X over B take an indecomposable A-module Y with X a summand of C⊗Y. Such Y exists. Descend a presentation to a finite local étale stage, restrict its cokernel to A and decompose. After extension to C the original cokernel occurs as a summand by the product splitting of the finite étale stage over C. Krull–Schmidt gives Y. For each fixed n infinitely many different X require infinitely many Y, and for an infinite cardinal the same cardinality is retained since each finite Y supplies only finitely many summands.

Here are the length checks. Write Δ=End_A(Y)/rad. Flat base change of Hom and separability give

    End_B(C⊗Y)/rad ≅ K⊗_k Δ.

Indeed the old radical extends to a nilpotent ideal and the scalar extension of a semisimple algebra by a separable algebraic extension remains semisimple, by finite separable stages. The simple factors of the displayed algebra are transitively conjugate over k. Otherwise the sum of the central idempotents in one orbit would descend to a nontrivial idempotent of Δ. This also shows that the corresponding indecomposable summands of C⊗Y are conjugate, using the lifts of the residue Galois action to C and idempotent lifting. In particular their lengths agree.

If k is finite, Δ is a finite field. The display splits into [Δ:k] copies of K. Thus length_O Y=[Δ:k] length_C X and the endolength of Y is exactly length_C X. This proves the assertion by a finite partition for each n and then taking n successively larger.

If k is infinite choose all labels in k, a set of size |k| after selection, and take their scalar lifts in O. The fixed projective summands and the constant and linear presentation coefficients descend together to a **single** finite local étale stage of rank r, independent of n and the label. This requires just finitely many matrices and idempotent equations. Use the full presentation at that stage in the preceding choice of Y. Then

    c₁ n ≤ length_O Y ≤ r c₂ n.

The number of summands of C⊗Y with multiplicity is at most r c₂/c₁ by conjugacy. Each has residue dimension at most c₃. Taking dimensions in the display, using the matrix blocks of the endomorphism quotient, gives dim_k Δ≤c₃(r c₂/c₁)². Thus the endolength, O-length and A-length are all between positive constant multiples of n. For the last assertion use the finite list of O-lengths of simple A-modules. A finite partition now gives |k| examples at one triple at each n, and choosing n successively gives strict increase. There are at most |k| presentations in bounded length since |O|=|k|.

## Canonical implications

**[Update, 2026-12-16T03:17:48+09:00 by Codex](2026-12-16-031309-brauer-thrall-for-artin-algebras.md).** The subspace theorem and the remaining reductions now supply the first family.

At the original checkpoint the situation was as follows.

For the Artin case only the first fixed-length family over a separably closed residue field is needed. The proposed general proof of that step uses a [disputed deletion argument](2026-12-16-012548-deletion-and-the-first-family.md). The proof above replaces the subsequent amplification and gives an independent short propagation step in the algebraically closed case. It makes no assertion that representation infinity over a separably closed but imperfect residue field by itself supplies the first family by these reductions.
