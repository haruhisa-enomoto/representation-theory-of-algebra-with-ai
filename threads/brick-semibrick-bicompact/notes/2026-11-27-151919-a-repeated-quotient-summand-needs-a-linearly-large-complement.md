# A repeated quotient summand needs a linearly large complement at a socle cut

Date: 2026-11-27T15:19:19+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be finite dimensional and E-finite over an algebraically closed field. Let I=kx be an off-diagonal two-sided socle line in the radical with target simple S, as in the [extension orbit calculation](2026-11-27-072754-extension-orbits-of-bricks-at-radical-powers-and-ideal-submodules.md). Suppose X is a brick with IX=Sᵗ nonzero and

    W=X/IX=Uᵐ⊕N,       m≥1, N≠0,

for fixed indecomposable U over A/I. Write R=End_A(U), J=rad R, E=Ext¹_A(U,S), e=dim E, r=dim R. Write u for the rank of the natural socle-line evaluation λ_U:E→(top_i U)* and p₀=dim(E/EJ). Then

    m ≤ C(U) dim Ext¹_A(N,S)

whenever at least one of the following holds:

1. u<p₀;
2. R is a split local right-duo ring (each right ideal is two-sided), in particular when R is commutative;
3. R is Frobenius, in particular when R is uniserial;
4. J²=0.

One possible constant in all four cases is e+1. In particular the complement N has dimension at least a positive constant times m, because the first injective coresolution term after the injective hull of the fixed simple S bounds dim Ext¹_A(N,S) linearly in dim N. No condition on maps between U and N is used. If N=0 the pure-summand result [Claim 181](2026-11-27-085728-repetitions-at-an-indecomposable-socle-quotient.md) treats the right-duo and square-zero cases directly.

## A nested pair of subspaces

Put F=Ext¹_A(N,S), f=dim F. The component extension classes span an admissible t-plane H⊂Eᵐ⊕F: the coordinate-wise evaluation λ is injective on H. Its stabilizer in End(W) is scalar and Hom(W,S)=0 by the socle-cut orbit calculation. Set P=pr_{Eᵐ} H, K=H∩Eᵐ and p=dim P. Then K⊂P, p−dim K≤f and p≤t≤um+f. The matrix algebra Mat_m(R) acts on Eᵐ. The map

    Mat_m(R) → Hom_k(P,Eᵐ/K),    g ↦ (v↦g(v) mod K)

is injective: if gP⊂K, extend g by zero on N to obtain a stabilizer of H. A scalar endomorphism zero on the nonzero N is zero. This also proves that E is faithful as a right R-module. In particular

    r m² ≤ p(em−p+f).                                                (1)

If u=0 then p≤f and the map even injects into Hom_k(P,Eᵐ). This gives m≤(e/r)f.

## Evaluation at an integer below the top

Suppose 0<u<p₀. Consider the space of linear operators R→Eᵘ of the form a↦(v₁a,…,vᵤa), with v_i∈E arbitrary. Its size-b square tensor blowups are evaluation maps Rᵇ→E^{ub} defined by an arbitrary ub-by-b array of vectors of E. We first show none can be injective.

If one were injective, a general ub-plane P₁⊂Eᵇ would evaluate faithfully on Mat_b(R). Indeed take its row basis as the array above; matrices act columnwise, and the simultaneous full-column and row-independence conditions are nonempty open (u<p₀≤e). A general second ub-plane P₂ projects injectively to (E/EJ)ᵇ, and the residue transporter from the image of P₁ to the image of P₂ in Mat_b(k) vanishes generically. For the latter claim, the two images are independently general subspaces there; the vanishing is attained for D₁⊗kᵇ,D₂⊗kᵇ for different u-planes D₁,D₂ in the p₀-dimensional top. Every full transporter thus has residue zero, since R is split local. Its image lies in (EJ)ᵇ, which P₂ misses. It therefore kills P₁, hence vanishes by faithful evaluation. Finally λ_Uᵇ is injective on the two general ub-planes since its rank is ub. They define actual extensions of the same class and with zero Hom in one direction. Indeed their quotient is Uᵇ, their prescribed S^{ub} is their intrinsic I-image, and Hom(U,S)=0 makes the transporter test exact. This contradicts E-finiteness.

By the rectangular noncommutative rank theorem there now exists a subspace L⊂R with dim L−dim(operator space·L)≥1. Equivalently every size-m blowup has ordinary rank at most rm−m by restricting it to L⊗kᵐ. See the [rectangular tensor substitution lemma](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md#matrix-substitutions-and-the-finite-conclusion), via Ivanyos–Qiao–Subrahmanyam.

Take a basis of the actual P. Its p-by-m evaluation Rᵐ→Eᵖ is injective, since its columns detect nonzero matrices by the nested-pair test. If p≤um, zero-padding gives an impossible full-column size-m blowup. Otherwise deletion of p−um≤f rows gives a size-m blowup, losing at most ef in rank. Consequently m≤ef.

## A full radical rectangle

Suppose u≥p₀ and E admits a complement G to EJ for which the set of evaluations on G separates R. Separation itself is open on complements, so one may choose a separating λ-injective complement. If a radical element stabilizes G it kills G, hence vanishes. Thus this p₀-plane gives a pure active brick over a single U. Its open orbit in Gr(p₀,E), by E-finiteness, implies

    dim J = p₀ dim EJ.

Evaluation J→Hom_k(G,EJ) is injective, hence is the full indicated rectangle. A separating complement exists in the right-duo case: an element annihilating G lies in its two-sided right annihilator, so annihilates GR=E, and E is faithful. It exists also for J²=0, since a radical element killing G then kills both G and EJ.

If R is right-duo and p₀≥2 the full rectangle implies J²=0, as in the pure-summand proof. Indeed choose two distinct members g₁,g₂ of a basis of G. Each g_iJ=EJ. The space J is the sum of its subspaces killing g₁ and g₂ respectively by the full-rectangle description on G. The right annihilator of each g_i is two-sided, hence kills g_iR and in particular EJ. It follows (EJ)J=0, giving J²=0 by faithfulness. If J=0 and λ_U≠0, the ring is k and any line in E has scalar stabilizer. A general line is admissible; the open-orbit equality forces e=1, and (1) gives m≤f.

For J²=0 and J≠0 write d=dim EJ>0. Then Mat_m(J) comprises all maps Gᵐ→(EJ)ᵐ, zero on the latter space. The actual P must project onto Gᵐ or a nonzero map in the rectangle kills it. Also K must miss (EJ)ᵐ or a nonzero rectangle map would land in K. Thus p=p₀m+a for 0≤a≤f. Here e=p₀+d, r=1+p₀d. Inserting in (1) gives

    m²≤p₀m(f−a)+dma+a(f−a)≤e m f+f².

In particular m≤(e+1)f. This also applies whenever these square-zero rectangle hypotheses were obtained by another route.

## A regular one-label module

Suppose u>0 and E has a separating vector. The open separating locus meets λ_U(v)≠0. The line kv produces a brick over one U, and the Grassmannian open-orbit equality gives e=r. Hence evaluation identifies E with R_R. Frobenius R always has a separating vector here: its regular right socle is simple and essential, and faithfulness gives an evaluation nonzero on that socle, hence injective on R. For right-duo R and p₀=1 the same follows from a generator h of E; its two-sided right annihilator kills hR=E. In each case regardless of p₀ the separating argument gives E=R as a right module and hence p₀=1.

For r≤3 the maximum of p(rm−p+f) over real p is (rm+f)²/4, so (1) gives (2√r−r)m≤f. For r≥4 and J²≠0 we have u≤1. Indeed there exist x,y∈J with 1,x,y,xy linearly independent: if dim J/J²≥2 use the common open locus of independent residues and nonzero product; if J/J² has dimension one then R=k[z]/(zʳ) and take x=z, y=z². The two planes span(1,x) and span(1,y) in the regular module have zero transporter. If u≥2 general such planes would both be admissible, again contradicting E-finiteness. With u≤1, p≤m+f. If f/m≥r−2 then m≤(r−1)f already. Otherwise p(rm−p+f) is increasing up to p=m+f, so (1) gives r m²≤(r−1)m(m+f), or m≤(r−1)f. If J²=0 use the rectangle bound above. This completes the stated cases.

The result precludes a dominant repeated summand with sublinear complement under the stated hypotheses. A sequence with several summand types all of comparable mass can still satisfy the estimate, as can a general non-Frobenius, non-duo coefficient ring with u≥p₀. The bound by itself does not settle such configurations.
