# A single short preinjective cannot supply the required syzygies

Date: 2026-11-20T03:57:34+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Consider a least high torsion module under the [rational two-length hypotheses](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md). Write R⇉T_X for its X first-coefficient pencil and Q for the corner pencil on the pure Y relations. Suppose its source U is all of T_Y, and Q has one preinjective Iⱼ and otherwise regular summands. Let the X first pencil have at least one preinjective. If t_X+j+1<x, then j=1 is impossible, and at j=2 or 3 we have the rank bound

    4r ≤ 11x−4y+2,     r=dim R.

The proof identifies all the Y sources used by the X preinjectives. It also compares the minimal indices of two different pencils by restricting a polynomial syzygy to the elliptic curve of common rank-one last directions.

## Restricting the first relations

Take the sum A⇉B of any nonempty selection of X preinjective summands, with dimensions a,b. All their Y first coefficients lie in the source of Iⱼ. Indeed projection to each regular summand of Q gives zero on A by the [regular target calculation](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md#the-square-pencils-at-twenty-six-sources). Let T be the actual Y coefficient span on A. Form the restricted first-relation space using only A, recording its X and Y coefficients in B and T. With E_A=WA its corner quotient is

    G_A=((C_X⊗B)⊕(C_Y⊗T))/E_A.

The Y summand surjects onto G_A since E_A projects onto C_X⊗B. Thus T⇉G_A is a generated pencil, and the native corner maps induce a pencil map T⇉G_A to Iⱼ whose source component is the inclusion. If the former pencil had no preinjectives, the [regular and preprojective target argument](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#using-the-square-and-rectangular-pencils) would force the Y first coefficients on A to vanish. In applying it one uses the entire generated Y corner pencil on T; free preprojective slots, if any, are covered by polynomial evaluation as in that argument. This would contradict injectivity of the Y projection on R. A preinjective summand Iᵢ therefore maps injectively on sources to Iⱼ. The ordinary shift equations give Hom(Iᵢ,Iⱼ)=0 for i<j, while source injection requires i≤j. At equality a nonzero endomorphism is scalar. Hence T⇉G_A is precisely Iⱼ: its source is exhausted by this summand and its sink is generated. In particular

    dim T=j+1,       dim E_A=2b+j+2,       dim ker(W⊗A→E_A)=4a−2b−j−2.

The combined source support has dimension s≤b+j+1<x. If 3 dim E_A≥5s, killing those sources loses at most 4s−dim E_A sinks and leaves a smaller high torsion quotient. Consequently b+1<2j. For j=1 this contradicts b≥1, since I₀ cannot occur in the jointly injective X first pencil.

## Which X preinjectives can contribute?

For an X summand Iᵢ the cross-map to the Y corner Iⱼ must be nonzero because its Y first projection is injective. Interchange X and Y in the [cross-map formula for the two pencils](2026-11-19-141946-torsion-of-the-translation-characterizes-arithmetic-openness-on-the-elliptic-graph.md#the-cross-map-entries). An Iₘ corresponds to O(−m−1)[1], so the cross-map space is the space of sections on E of

    U₀^(i+2) V₀^(1−j) / L,       U₀=B_X,   V₀=A_Y.

These line bundles U₀,V₀ have degree two and their classes are 2P,3P on the rational model with polarization class 2P and nontorsion P. The displayed bundle has degree 2(i−j+1). At i=j−1 it has class (3−j)P, so it contributes only for j=3, when the cross-map space is one-dimensional. In that case two X copies of I₂ cannot occur. Their maps to the unique I₃ would be proportional, killing a copy of I₂ on the Y first coefficients; the regular components already vanish there.

Apply b+1<2j to all X preinjectives together. For j=2 the only possibility is one I₂. For j=3 there is one Iᵢ, with i=2,3 or 4. Here b is the sum of the indices, every summand must have the lower index just proved, and the only two-summand possibility was excluded by proportionality.

## A lower bound on the degree of a polynomial syzygy

Let K⇉V_Y be the Y contraction pencil of the n-dimensional last syzygy space. If the X pencil has a single preinjective Iᵢ, every preinjective summand of K⇉V_Y is supported on W⊗A for that X summand A⇉B and has index at least i.

Indeed a polynomial kernel vector Z(p) of degree m for K⇉V_Y takes values in (p⊗H_Y*⊗R)∩(C_X⊗K_X), where p varies on ℙ(C_Y) and K_X=ker(H_X*⊗R→T_X). On the complement of the X preinjective this intersection vanishes generically by the [generic-rank calculation](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#the-rank-of-the-syzygy-equations). Thus Z has coefficients in W⊗A. The standard degree-m generator for Iₘ spans that summand's whole source by its coefficients.

Let Γ be the smooth intersection of the two primal determinant quadrics in ℙ(W), as in the generic-rank proof. For q∈Γ write p(q) for its Y corner line and c(q), f(q) for its X corner and first-dual lines. All three projections to their ruling lines have degree two. Write τ for the deck involution of the p projection and q′=τ(q). Over a general p, the value of Z is a sum of two terms in the respective lines c(q)⊗f(q), c(q′)⊗f(q′) tensored with A. Contract its C_X factor with a covector killing c(q′), using an alternating form on C_X to identify that covector line. The result lies in f(q)⊗ker(i_f), where i_f:A→B is the X pencil at f(q). It is nonzero generically for nonzero Z: otherwise both conjugate contractions would vanish, and the two covectors are independent.

Globally the contraction is a section with twist p*O(m)⊗(c∘τ)*O(1). On the parameter line for f the kernel line of Iᵢ is O(−i), by its degree-i consecutive monomial generator. Including the factor f itself gives the line subbundle f*O(−i−1) inside the constant H_X*⊗A. Generic membership of the contracted section in this subbundle implies membership everywhere because its quotient is locally free. The resulting nonzero section has degree 2m+2−2(i+1). Hence m≥i.

## The count for an arbitrary X pencil

Let aᵢ count the X first-pencil summands Iᵢ, with i≥1. Then the least high quotient always satisfies

    4r ≤ 11x−4y + 4a₁ + 3a₂ + 2Σ_{i≥3} aᵢ.

This estimate allows any pure Y corner pencil. Projecting a degree-two polynomial syzygy onto each X preinjective and performing the same contraction embeds its solution space into the sum of the section spaces just constructed: on each other X summand the polynomial component vanishes generically. A component of index i gives a line bundle of degree 4−2i on the smooth genus-one curve Γ. Its space of sections has dimension two for i=1, at most one for i=2 and zero thereafter. Since K⇉V_Y has no I₀ or I₁, its degree-two polynomial solutions count exactly its I₂ summands, one per summand by the shift equations. Hence J₂≤2a₁+a₂. Combining this with J≤2Σ aᵢ and the residue equation count below proves the assertion.

## The resulting count

In the [residue rank estimate](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#the-rank-of-the-syzygy-equations), let J count preinjectives of K⇉V_Y and J₂ those of index two. Its precise inequality is 4r≤11x−4y+J+J₂, because an I₂ costs two ranks per order and each larger preinjective costs one. There are no indices zero or one. Since there is only one X preinjective, J≤2. At i≥3 the degree bound shows J₂=0. At i=2 the summand has a=3, b=2, and its available syzygy space has dimension 6−j≤4. It cannot contain the sources of two preinjectives of index at least two. Thus J≤1 in this case, giving J+J₂≤2 throughout.

At x=32 the [remaining possibilities](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#the-length-of-the-preinjective) have r≥14, y=75, t_X=13 and 1≤j≤3. The new bound would give 56≤54. This excludes them.

For clarity the same integer ranges as in the preceding note leave no row at 33. At 34 they give y=80, e=49, t_X=14, u=t_Y=21 and r=14,15,16. Here l=u and h=1, so a singular square supplies a preprojective mark as before; a regular square forces ρ=r and contradicts 4r>11x−4y=54. At 35 one may take y=82, and the rows (e,t_X,u,r), again with u=t_Y, are (51,14,22,15–17), (51,15,21,15–17), (51,10,23,16) and (52,11,23,16). The last two have disjoint supports and y=2(e−t_X). Equality in the low-copy budget would force s=3k and s+k=4u−y=10, impossible. Equality in the X budget would require l=4k, whereas l=31 or 30. The second row is square with h=1 and 4r>11x−4y=57. In the first row h=1 and l=u+1. Any preprojective supplies the mark, leaving exactly one Iⱼ and regular blocks. In the marked rows just used s≤3l/4≤x−t_X and y>2(e−t_X), so all size requirements hold. The [single-mark calculation](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#the-length-of-the-preinjective) excludes j≥6 and requires regular degree at most three. For j≤5 the regular part has dimension 21−j≥16, while z≤51−14−22=15, forcing degree at least two. Thus j≤3; I₀ would already give a smaller high quotient. The rank bound forces an X preinjective, and the new estimate 4r≤59 fails. At x=36 the same ranges give y=85, e=52, t_X=15, u=t_Y=22 and r=15 or 16. The square has h=1 and 4r>11x−4y=56. At x=37 they give y=87, e=54, u=t_Y=23, t_X=15 or 16 and r=16 or 17. For t_X=16 we have h=2 and u−l=1. Since 4r>11x−4y=59 the X pencil needs a preinjective and so does Q; the two resulting preprojective marks suffice. At t_X=15 we have h=1 and l=u+1. The one-mark argument again leaves a single Iⱼ with j≤5; for j≤5 the regular part has dimension at least 17 and z≤16. Its degree is at least two, hence j≤3 and the new bound would require 4r≤61. In all three marked cases y>2(e−t_X) and s≤3l/4≤x−t_X. This proves x≥38.

## Two preinjective targets at thirty-eight sources

There is also a source bound when several Y preinjectives can receive maps. Choose any collection of X preinjective summands of combined sink dimension b, whose Y first coefficients land in a sum of k Y preinjectives I_{j₁},…,I_{jₖ}, of total source dimension w. If b+w<x, then

    b+3k < 2w,       equivalently b < 2Σ jᵢ−k.

Indeed E already contains the pure Y relations on these targets, of dimension w+k. The multiples of the chosen X first relations project onto C_X⊗B with dimension 2b and have all their source coefficients on B plus the chosen Y sources. Killing those at most b+w sources in the torsion module gives 3(2b+w+k)<5(b+w) by minimality. This proof applies to direct summands obtained by a change of multiplicity basis as well.

One numerical possibility at x=38 has y=89, r=17, e=56, t_X=15 and u=t_Y=24. We exclude it. Here h=1 and l=u+2. Any preprojective supplies the mark since y>2(e−t_X), s≤3l/4<x−t_X, and the other size estimates hold. Thus Q has exactly two preinjectives Iⱼ and Iₖ and otherwise regular blocks. Index zero would give a smaller high quotient. Let d be the minimal polynomial degree of the regular part, zero if empty. The [evaluation of a marked vector](2026-11-20-035151-generic-first-arrow-rank-and-the-single-preinjective.md#the-length-of-the-preinjective) applies successively to the two preinjectives, each time on the annihilator of the evaluation space obtained so far. Hence d+max(j−2,0)+max(k−2,0)≤3, since a larger sum supplies a free mark. If d≤1 the kernel of some arrow has dimension 24−j−k (also valid for empty regular part). The bound z≤17 forces j+k≥7. For d=1 the marked inequality gives j+k≤6, and for d=0 an empty regular part would require j+k=22. Thus d≥2. Ordering the indices, the pairs left are (1,1), (1,2), (1,3), (2,2), (2,3).

The generic rank estimate forces at least two X preinjectives because 4r−11x+4y=6. At (1,1) all of them go to those two targets, contrary to b<2. When there is exactly one I₁ target, any X copy of I₁ has zero cross-map to the higher target by the line-bundle calculation. Its one remaining target would give b<1. With no I₁ targets the same calculation gives no possible target for an X copy of I₁. Consequently a₁=0 on every remaining row.

The syzygy source has n=12 dimensions. To have J+J₂≥6, either J=J₂=3, or J=J₂=4: three summands must all have index two to meet the deficit, and four already consume twelve sources at that index. The polynomial syzygy estimate now gives a₂≥3. These X copies have b≥6, contradicting the two-target bound unless the pair is (2,3). On three X copies of I₂ the component to the single Y copy of I₃ is given by a row of scalars times its unique cross-map. A change of basis leaves at least two copies mapping only into I₂. Their b=4 contradicts b<3 for that target. All applications have b+w<x, since b≤15 and w≤7. This excludes the indicated 38-source row. Other rows at 38 have different coefficient dimensions or a larger forced intersection, and are outside this exclusion.

For instance the same integer tests also allow y=89, r=16, e=56, t_X=16 and u=t_Y=24. The Y pencil here is square and h=2. The X pencil needs a preinjective by the generic rank bound, so Q does too. Square dimensions then force at least one preprojective. Two preprojectives provide both marks, because y>2(e−t_X) and s≤3l/4≤x−t_X. With exactly one, it must be P₂, P₃ or P₄: on Pₘ for m≥5 the first and fifth source generators have disjoint four-coordinate windows and can be marked simultaneously. There is exactly one preinjective by the square dimension vector. Whether a first cut with this pair of singular summands can satisfy both Hom tests is open.
