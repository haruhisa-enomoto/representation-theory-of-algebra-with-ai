# A quadratic folding after two changed projective summands

Date: 2026-11-20T01:23:06+09:00
Agent: /root/transport

Status: proved/agent, unaudited. Argument by /root/transport. Work over an algebraically closed field. A split directed algebra R has projectives ordered so that their source-row Hom matrix C is upper unitriangular. Let T be any basic two-term silting generator containing all but at most two of these projectives as degree-zero summands. Its dg endomorphism algebra is smooth, with signed cohomology matrix S=GᵀCG, where the columns of G are its summand classes in the projective basis. Suppose a vertex involution commutes numerically with S. Then **its invariant and anti-invariant sector determinants are both +1**.

This includes simultaneous left mutation at two projectives, even with common approximation targets, and every succession of mutations that ends at a two-term object with all the other projectives retained. The involution need not preserve the host, the sequence of mutations, or the degree-zero and minus-one coefficients separately.

Use the [one-changed-summand result](2026-11-20-012306-directed-silting-hosts-with-cycles-and-a-nonzero-massey-product.md) if at most one projective was changed. Write M={p,q} for the two omitted old indices, with p<q in the directed order. Write U for the unchanged projectives. There are precisely two other summands X,Y in T, and its integral g-matrix is unimodular because T is silting. Equivalently the classes of the indecomposable summands of a basic silting generator form a basis of its Grothendieck group. For example, this follows by applying the derived Morita equivalence to its connective dg endomorphism algebra, whose primitive projectives and ordinary simples are Euler-dual bases on perfect and finite-dimensional modules. In the row order M,U and column order X,Y,U one has

    G = [ J  0 ; F  I ],      det J=±1.

## The hereditary quotient controls two diagonals of the inverse

Remove all U from R by taking the quotient by their idempotent ideal. The result R̄ is hereditary with ordered vertices p,q, possibly with no arrows. The functor on projectives and their bounded complexes takes T to a two-term silting generator on these two vertices. Generation follows by applying the functor to the construction of the regular projectives from T. Presilting follows since every degree-one map between two projected summands lifts to degree one over R, where it is a boundary.

The functor is also onto degree-zero morphisms between the summands. Choose lifts of the two components of a chain map. Their defect, a map from the degree-minus-one term of the source to the degree-zero term of the target, factors through a direct sum of U because it vanishes in the quotient. Each factor from the source's degree-minus-one term to U factors through the source differential, since Hom(T,U[1])=0. Subtract the resulting correction through U from the degree-zero lift to get a chain map. This proves the assertion also modulo homotopy. Consequently the two projected endomorphism rings are quotients of local rings, and the projected X,Y are both nonzero because det J=±1. They are indecomposable and their distinct g-vectors preclude isomorphism.

Over the hereditary quotient each projected indecomposable is a shift of a rigid indecomposable module. Its self-Euler is one. Indeed every bounded complex splits as the direct sum of its shifted cohomologies in a hereditary category, and the hereditary mono/epi lemma makes a rigid indecomposable a brick. An elementary proof of that lemma appears in the [companion note](2026-11-20-012306-directed-silting-hosts-with-cycles-and-a-nonzero-massey-product.md). Thus the two-by-two matrix JᵀC_R̄ J has diagonal (1,1) and determinant one. Its inverse also has diagonal (1,1).

The two diagonal entries of S⁻¹ at X,Y are the self-values of the rows of J⁻¹ for the old form (C⁻¹)_MM. This follows from the displayed block shape of G. Both (C⁻¹)_MM and C_R̄⁻¹ are upper unitriangular, so they differ solely by their upper-right entry, say Δ. For each row (x,y) of J⁻¹ the corresponding full inverse diagonal therefore equals

    1+Δxy.

## Neither pair can exchange both new summands with old ones

For the involution, let W consist of all the old orbits disjoint from X,Y. Its principal block S_WW is upper unitriangular up to permutation. Equivariant block elimination reduces to the Schur complement H on the remaining orbits. The outside block contributes one in both sectors, det H=1, and H⁻¹ is the principal block of S⁻¹ on the retained indices.

We will also use a second description of H. Remove W from the *original* form C by Schur complementation and call the result C′. It remains upper unitriangular in the inherited directed order. The matrix H is the congruence of C′ by the g-matrix obtained by dropping the unchanged objects in W and the corresponding coordinates. Indeed the removed columns of G are old basis columns, so one may subtract multiples of them to cancel the W-components of every remaining g-column before forming the Schur complement.

Suppose X,Y are each exchanged with an old index. The reduced matrix has the form

    H = [ A  F ; F  A ],

where one places the two old indices first, in their directed order, and follows with their corresponding mates. The old block A is upper unitriangular. The two sector matrices are A+F,A−F. Their integral determinants multiply to one. Were both −1, the inverse of H would have diagonal −1 at every index. In fact each diagonal entry is the half-sum of the corresponding inverse diagonals of A+F and A−F. The two-by-two adjugate formula, the two denominators −1, and the diagonal (1,1) of A give −1.

The formula above for the two mutant inverse diagonals now forces the two rows (x,y),(u,v) of J⁻¹ to satisfy xy=uv≠0. This cannot hold for a unimodular two-by-two matrix. Indeed xv and yu differ by ±1 and have positive product (xy)². Their absolute values would be consecutive coprime positive integers with square product, hence consecutive nonzero squares. This excludes the two mixed orbits.

## One exchanged old projective and one fixed new summand

Let P_a be the old mate of X and let Y be fixed. The remaining three-by-three block, in the order a,X,Y, is

    H = [ 1 r u ; r 1 u ; v v d ].

The anti-sector is the line with eigenvalue 1−r. A negative sector therefore requires r=2, since both sector determinants are integers and their product is one. The inverse diagonal at the fixed Y would be 1−r²=−3. These equalities will apply to the reduced three-vertex form.

In a minimal two-term silting generator no old vertex occurs in both terms. Otherwise an identity component in degree one cannot be a radical differential boundary. Thus every unchanged P_i occurs only in degree zero. Outside the sign chamber where p is negative and q positive, there can be no differential between p and q after quotienting by U. The indecomposable quotient summands then have single signed basis vectors as their g-vectors. This makes J a signed permutation, so both full mutant inverse diagonals are one, excluding −3.

In the remaining chamber X has degree-minus-one term P_p^s and degree-zero term P_q^t⊕E for an E in add U. Every degree-zero projective summand of X has old index strictly later than p. Otherwise its differential component vanishes, splitting off a stalk summand; X is indecomposable. The sole possible stalk cases can be handled directly: a positive stalk must be P_q, contrary to its omission, and the negative stalk P_p[1] has no other terms. In particular Hom(X,X[−1])=0. Since the original numerical involution exchanges X and P_a, χ(X,X)=1 before eliminating any old projectives. Presilting now gives End(X)=k.

The old projective P_a does not occur in E. If it did, then a>p. Any chain map X→P_a is given by a map out of the degree-zero term killing the differential. Composing it with the inclusion of that P_a summand into the degree-zero term gives an endomorphism of X with zero degree-minus-one component. There are no homotopies from that term back to P_p. Since s>0 and End(X)=k, the endomorphism is zero, forcing the original map to vanish. One has χ(X,P_a)=0. But χ(P_a,X)>0 because of the copy of P_a in E and Hom(P_a,P_p)=0. This contradicts the original numerical symmetry. The negative stalk already has E=0.

In the reduced old coordinates p,q,a the anti-vector consequently is

    w = [X]−e_a = −s e_p + t e_q − e_a.

It satisfies χ′(w,w)=−2 and χ′(e_a,w)=χ′(w,e_a)=1 for the form C′, by the two-by-two mixed block with r=2. Also w is in the radical of C′−C′ᵀ. Indeed the fixed plane is orthogonal to the anti-line in both directions, and the skew form vanishes on the anti-line itself.

If s or t vanishes, w has at most two nonzero entries. For a three-by-three upper-unitriangular form the skew-radical equation in the row of either such entry forces the off-diagonal coefficient connecting the two entries to vanish. Its self-value is then positive. Thus s,t>0. If a is earlier than both p,q, upper triangularity gives χ′(w,e_a)=−1. If a is later than both, it gives χ′(e_a,w)=−1. The required equalities leave p<a<q. Write A=C′_(p,a), B=C′_(p,q), C₁=C′_(a,q). The two equations at a give sA=−2 and tC₁=2. The skew-radical equation in row p gives tB=A. Since w=(−s,−1,t) in this order,

    χ′(w,w)=s²+1+t²+sA−stB−tC₁=s²+t²−1>0.

This contradicts −2.

## The two new objects form a stable set

If X,Y are each fixed, all remaining anti-sector coordinates belong to the unchanged equivariant block, so its determinant is one and the full determinant gives the other sector. If they are exchanged with each other, eliminate all old vertices. The resulting two-by-two matrix is JᵀC′J with C′ upper unitriangular. It commutes with the transposition and is therefore symmetric. Congruence forces C′ to be symmetric as well, so C′=I. The two-by-two matrix is positive definite and its sector determinants are positive integers with product one. This completes all orbit configurations.

The proof uses no condition on the lengths of nonzero products in the host. In particular changing two overlapping projectives in the seven-vertex smooth model of the companion note cannot reverse the quadratic sector signs while retaining a two-term generator. At least three genuinely changed projective summands are necessary in this directed-host construction.
