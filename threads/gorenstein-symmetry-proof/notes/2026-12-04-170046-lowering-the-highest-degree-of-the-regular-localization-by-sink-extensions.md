# Lowering the highest degree of the regular localization by sink extensions

Date: 2026-12-04T17:00:46+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be finite dimensional over any field, with n=pd(DA_A)<∞ and nonzero canonical quotient C=per(R); write L for its localization functor. Choose the indecomposable right projectives P_i=e_iA of a basic algebra and G_i=L(P_i). Let c be the largest p with Hom(G_i,G_j[p]) nonzero for some pair. It belongs to [1,n−1]. We construct ordinary algebras over the same field with an equivalent nonzero full regular perpendicular. Some have strictly smaller canonical excess, including situations in which the shifted sum of original projectives is not tilting.

## One simultaneous shift with exact excess

Choose a subset I. Put H_i=G_i[−1] for i∈I and H_i=G_i otherwise. The [sink construction and adjunction](2026-12-04-152949-transport-to-a-projective-generator-class-in-the-injective-span.md) gives a finite-dimensional ordinary B with the same full residual, n_B≤n+1, and exact canonical excess

    c_B=max {p−1_I(i)+1_I(j) : Hom_C(G_i,G_j[p])≠0}.

Use one additional sink for each old vertex, with upper-right column DN_i. Choose N_i=P_i for i∈I and N_i=I(P_i)/P_i otherwise, with I(P_i) the injective envelope. A zero column is permitted. All these modules have pd≤n. For clarity, with inflation i_* from the old algebra the old B-injectives are i_*J and each new one satisfies 0→P_u→I_u→i_*N_u→0. Every inflated old projective has a one-step new-projective resolution. Hence the B-injectives are perfect of pd≤n+1. Mutation from i_*D(A) past the mutually orthogonal exceptional I_u gives an equivalence j onto their right perpendicular. For X∈D(A) it is explicitly the cone from ⊕_u RHom_A(N_u,X)⊗I_u into i_*X. Coinduction at the sinks gives RHom_B(i_*J,jX)=RHom_A(J,X), identifying the full regular perpendiculars.

Under j, the localized new sink projective is L(N_i)[−1]=H_i. The localized old projective at a is the fibre of the evaluation out of G_a into the sum of L(N_i) with components indexed by bases of Hom_A(P_a,N_i). The component maps to N_i=I(P_i)/P_i lift to I(P_i) by projectivity and vanish after L. For a∈I the evaluation at the old P_a column has a split identity component (choose the identity in the k-basis), so the fibre is a sum of shifts L(N_i)[−1] of the remaining summands, including those in the same column. For a∉I the fibre is an extension of G_a by a sum of the H_i, and G_a=H_a. Thus the regular image contains all the H_i as actual summands and lies in their extension-and-summand closure. The top self-Hom is exactly that of ⊕H_i: the upper bound follows from the long exact Hom sequences in both variables, and the lower bound from the summands. This proves the formula.

In particular c_B≤c−1 exactly when every arrow of degree c starts in I and ends outside I, and no degree-(c−1) arrow goes from its complement into I. If possible then equality holds, because a degree-c arrow loses precisely one. Equivalently, let T be the set of tails and H the set of heads of degree-c arrows. A suitable I exists precisely when no path of degree-(c−1) arrows, including a path of length zero, goes from H to T. Take the predecessor closure of T in that graph. A counterexample of least excess admits no such cut.

## Integral coordinate shifts in a finite tower

Choose integers t_i with Hom_A(P_a,P_b)≠0 implying t_b−t_a≤1. Add a common integer to arrange min t_i=0. Set m=max t_i and

    D(t)=max {p−t_i+t_j : Hom_C(G_i,G_j[p])≠0}.

There is a finite-dimensional ordinary algebra B over the same field with an equivalent full canonical perpendicular, n_B≤n+m, and c_B≤D(t). Thus whenever D(t)<c this is a strict descent in the genuine canonical excess. The assertion bounds the excess even if there is no ordinary tilting realization of these shifted original projectives.

Induct on m. If m>0, attach one sink column D(P_i) at each label i with t_i=m, and use no other columns. The adjunction above still applies. Give each new sink remaining height m−1 and each old vertex a height t′_a=min(t_a,m−1). The sink's localized summand with its remaining shift is G_i[−m]. For a marked old vertex the identity component splits, so all of its fibre summands are shifted G_j from other marked columns (possibly with further copies from its own column). Each has height m after including the new remaining shift. For an unmarked old a the fibre is an extension of G_a by copies of G_i[−1] from the maps P_a→P_i, i marked. If there are any such maps then t_a≥m−1 by hypothesis, hence t_a=m−1. Thus after the shift by −t′_a every old and new projective image belongs to the extension-and-summand closure of the original G_j[−t_j].

The height restriction persists for the new projectives. Maps between old projectives are unchanged, and applying the truncation t↦min(t,m−1) preserves the inequality. A map from an old projective to a new simple sink projective is zero. Maps in the reverse direction have height difference at most zero, and distinct sink projectives are orthogonal. All hypotheses therefore hold anew with maximum height at most m−1. Composing the equivalences and using transitivity of the extension-and-summand closure proves the asserted upper bound on the final canonical excess. Each step increases the known finite regular dimension by at most one. If all but one or no heights are used the construction still applies.

There is a finite graph test for this sufficient descent. Fix an integer d<c. For each nonzero residual Hom block let p_ij be its highest degree and impose t_j−t_i≤d−p_ij. Also impose t_b−t_a≤1 for every nonzero ordinary projective map P_a→P_b. Put these respective integer bounds on the directed edges. A solution in integers exists if and only if every directed circuit has nonnegative total cost. Necessity follows by summing. For sufficiency add a fresh source with zero-cost edges to every old vertex and take minimum path costs from this source, which are finite and attained among simple paths if there is no negative circuit. Then normalize by a common shift. In particular an algebra of least positive canonical excess c among putative counterexamples over the chosen field must have a negative-cost circuit for d=c−1. The extra ordinary edges are imposed on all nonzero maps, including maps killed by localization.

## The finite regular dimension in these windows

For any ordinary finite-dimensional B with eBe=A, the restriction of DB to e is D(eB), which contains DA as an A-summand. Restriction is exact and sends each B-projective to an object of add(Be). Consequently

    pd_A DA ≤ pd_B DB + pd_A(Be)

whenever the right side is finite. Thus a finite Beilinson window with projective restriction to the A-corner cannot strictly lower n, irrespective of its other diagonal pieces or relations. In particular the sink extension above has n_B≥n because the restricted new projectives vanish and the restricted old ones are the original projectives. Its target for genuine descent is c. The new right regular dimension remains infinite whenever that of A is infinite, by the equivalence of full regular perpendiculars and perfection of all the indicated dual regular modules.
