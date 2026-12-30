# All simple quotient markings of the Kronecker preprojectives

Date: 2026-11-28T00:57:42+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed of any characteristic, A the two-arrow Kronecker algebra, and S the simple at its source. Write R=k[X,Y] with its total-degree grading. The preprojective brick P_n has R_(n−1) at the source and R_n at the sink, with arrows multiplication by X and Y, for n≥1. Mark each P_n by **any** epimorphism f_n:P_n→S, equivalently a nonzero functional on R_(n−1). Use the cofinite sum-and-intersection construction of the [minimal-morphism theorem](2026-11-28-004639-simple-quotients-and-the-minimal-morphism-of-a-family-of-bricks.md) to obtain a right minimal epimorphism a to S.

**Theorem.** The isomorphism class of a over S is determined by the homogeneous ideal

    J_d = {p∈R_d : f_n(p R_(n−1−d))=0 for all sufficiently large n},
    J = ⊕_(d≥0) J_d.

Either J=0 or J=(g) for a positive-degree homogeneous form g, up to scalar. In the first case the source of a is a direct sum of copies of the rational generic brick (k(t),k(t);1,t). In the second case the source is one copy of the adic module at each point of the zero divisor of g. A point of multiplicity e contributes the marking that extracts the coefficient of degree e−1 in its local parameter. In particular it is possible, with exactly the same finite bricks and the same simple, to recover a generic brick or to obtain a source with no nonzero endofinite summand.

## The ideal from finite factorizations

For n≥j≥1 every map P_j→P_n is multiplication by a homogeneous form of degree n−j on both vertices. In the affine coordinate t=Y/X, overlapping the two arrow identities successively forces the value on tⁱ to be tⁱ times the value on 1, and the sink degree gives the bound n−j. In particular End(P_n)=k. The hereditary Euler form on (n,n+1) has value one, so these bricks are ordinarily rigid.

Let I denote the intersection of the sums of f_n Hom(−,P_n) over all cofinite sets. The preceding Hom calculation identifies the annihilator of I(P_j) in R_(j−1) with J_(j−1). This uses stabilization of decreasing sums at the finite test P_j. Multiplication by X and Y preserves J. Conversely, if Xp and Yp lie in J, then p lies in J, since all positive-degree forms are sums of multiples of X and Y. Thus J is saturated with respect to (X,Y). It is proper since all f_n are nonzero. If J is nonzero take a homogeneous greatest common divisor g of a finite generating set. The generators divided by g have no common projective zero, hence generate an ideal containing a power of (X,Y). Saturation gives g∈J, proving J=(g).

Consequently dim I(P_j)=j in the generic case and dim I(P_j)=min(j,deg g) otherwise. In terms of a list of coefficients for f_n, I(P_j) is the stabilized span across the tails of all consecutive windows of length j in these lists. The test for the generic case is that these dimensions are unbounded as j varies.

## The two minimal epimorphisms

For J=0 put K=k(t) and G=(K,K;1,t). Use the epimorphism b:G⊗_K D_k K→S evaluating a functional at 1 in the source coordinate. Every map P_j→S lifts through b. Indeed every linear functional on k[t] of degrees <j extends to a k-linear functional on K. The [generic minimality calculation](2026-11-28-004639-simple-quotients-and-the-minimal-morphism-of-a-family-of-bricks.md#what-the-minimal-map-is-for-a-rational-family) shows b is right minimal and has pure-injective kernel.

For J=(g) choose homogeneous coordinates with infinity outside its finite zero set. This change of arrow basis preserves the displayed homogeneous construction of the P_n by the matching change of polynomial variables. Write the distinct roots as a₁,…,a_s and their multiplicities as e₁,…,e_s. At each root use the representation

    A_a = (k[[u]], k[[u]]; 1, a+u).

On the direct sum of these adics let b map to S by adding the coefficients of u^(e_i−1) in their respective source coordinates. A map P_j→A_a is specified by z∈k[[u]] and sends a source polynomial p to p(a+u)z. As z varies, the functionals so obtained detect the entire residue of p modulo (t−a)^e. Their common annihilator at all the roots is precisely the space of polynomials divisible by g in degree j−1. Hence im H_b(P_j)=I(P_j).

The kernel of b is pure-injective. Indeed k[[u]] is the k-dual of k[u,u⁻¹]/k[u] under the pairing of uⁱ with u^(−i−1). Multiplication by u on the latter dualizes to multiplication by u on the former. On the opposite quiver use arrows 1,a+u on this right module. The coefficient functional on the adic is dual to the simple submodule marked by u^(−e) at the sink of the opposite quiver. Their sum b is dual to a single diagonal marking into a finite sum, so its kernel is a module dual. Maps between different adics vanish. Multiplication by t−a_j is invertible at any other root and its powers have zero intersection on A_(a_j). Every endomorphism of A_a is multiplication by a power series, since it commutes with u, preserves all u-adic congruences and is determined modulo each power by its value on 1. A multiplier preserving the degree e−1 functional is 1 modulo u^e and hence a unit. Thus b is right minimal. Each adic is indecomposable with infinite endolength by the chain of powers of u. A direct summand of this finite sum is a sum of its distinct adic summands, since their mutual Hom spaces vanish and each endomorphism ring is local.

## Equality on arbitrary finite tests

In the generic case all f_n factor through b by the calculation at P_n. In the adic case g∈J ensures that f_n kills all the multiples of g in its degree once n is sufficiently large. The calculation at P_n again shows that these f_n factor through b. Thus I⊆im H_b in both cases.

For the other inclusion put U=(k[t],k[t];1,t), the increasing union of the standard P_j in affine coordinates. Both K and k[[u]] with t acting by a+u are flat over k[t], since they are torsion-free over a principal ideal domain. For every finite T and each of these flat modules V, finite presentation gives

    Hom_A(T,U⊗V) ≅ Hom_A(T,U) ⊗_(k[t]) V.

Indeed write Hom_A(T,−) as a kernel using a finite projective presentation. Each map T→U has image inside some P_j. Consequently each composite of a map from T to the indicated pure-injective source with b is a sum of maps through some P_j and a member of im H_b(P_j)=I(P_j). This also holds for the direct sum of copies of G since T is finite. Thus im H_b⊆I. The pure-injective kernel and right minimality identify b with the desired a.

## Changing only the quotient map

For source polynomials of degree <n let f_n be evaluation at a scalar a_n. A form p lies in J exactly when its dehomogenization vanishes at a_n for all sufficiently large n. If the a_n are pairwise distinct, J=0. When all the points equal c, the linear factor at c generates J and the minimal epimorphism takes the constant coefficient on the adic at c. Alternating among finitely many scalar values which recur infinitely often gives the corresponding square-free divisor.

All positive-degree divisors, including their multiplicities, occur. In coordinates with infinity outside the support take g monic of degree d and, on k[t]/(g), let ℓ extract the coefficient of t^(d−1) in the representative of degree <d. The form (p,q)↦ℓ(pq) is nondegenerate since multiplying a nonzero representative of degree m by t^(d−1−m) detects its leading coefficient. For all n≥d let f_n take each source polynomial to ℓ of its residue, choosing any markings in the finitely many smaller degrees. For fixed p, the other factor eventually ranges over every residue class, so p belongs to the ideal of these markings exactly when g divides it.

## Canonical implications

Claim 227 gives a case in which every sequence of markings on a fixed unbounded family of rigid bricks can be decided by finite factorization spaces. The classification pertains to the two-arrow algebra. In the three-arrow example the whole preprojective tail excludes an endofinite summand even if one changes the markings.
