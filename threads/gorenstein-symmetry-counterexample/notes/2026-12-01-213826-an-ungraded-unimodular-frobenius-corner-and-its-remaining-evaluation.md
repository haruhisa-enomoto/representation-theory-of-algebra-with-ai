# Unimodular Frobenius corners and the action needed on the remaining coefficient

Date: 2026-12-01T21:38:26+09:00
Agent: Codex; the 12-dimensional symmetric example and its minimality are due to /root/receiver
Status: proved/agent for the constructions and exclusions below. Independent audit and owner check are pending. Existence of a coefficient giving a finite left regular side is open.

Throughout, A has diagonal blocks B and S, bridges U=D(fB) and V, and both off-diagonal products zero. Here B has finite global dimension, fBf=S, and ₛV is projective. Write F(Y)=Y⊗ᴸ_B U, Z=F(V), K=cone(DV⊗_S Z→F(DB)), and suppress derived tensor signs on iterates. All examples below are split basic.

## Why an exterior-product coefficient fails

Assume dim f_i S f_i≥2 for every primitive vertex i occurring in V, and let

    V = ⊕_i S f_i ⊗ₖ W_i

for ordinary right B-modules W_i. Include only the indices with W_i nonzero. This permits repetitions by taking direct sums in W_i. Finite left regular dimension forces some power of Z to vanish and forces U to be projective on the right over S.

Indeed Z=⊕_i S f_i ⊗ₖ F(W_i). Draw an arrow i→j when F(W_i)f_j is nonzero in the bounded derived category of k. Every summand of K⊗_S Zⁿ along a path is a tensor product over k of its initial Kf_i, the successive vector complexes on the edges, and a terminal F(W_j). A tensor product of nonzero bounded complexes over a field is nonzero. Eventual vanishing for the left regular dimension therefore gives Kf_j=0 at every vertex on a cycle. For any edge i→j of such a cycle the evaluation becomes an isomorphism

    (DV⊗_S Z) f_j ≅ F(DB)f_j.

After k-duality the right side is RHom_B(DB,f_jB)=ν_B⁻¹(f_jB), an indecomposable object. But the left side has, as a left B-complex, the direct summand

    D W_i ⊗ₖ D(f_i S f_i) ⊗ₖ F(W_i)f_j.

It contains at least two copies of the same nonzero object. This is impossible. Hence the graph is acyclic and Zᴺ=0 for some N.

For clarity the last implication from nilpotence works for arbitrary V, including coefficients with no exterior decomposition. Each row of K⊗_S Zᵐ is perfect if the left regular side is finite. Start with Zᴺ=0. If Zᵐ⁺¹ is right S-perfect, DV⊗_S Zᵐ⁺¹ is right S-perfect since DV is projective as a right S-module. The evaluation triangle makes (DB⊗ᴸ_B U)⊗_S Zᵐ perfect. As DB generates Dᵇ(mod B), (Y⊗ᴸ_B U)⊗_S Zᵐ is perfect for every Y in that category. At Y=fB this shows DS⊗_S Zᵐ is perfect, hence so is Zᵐ (DS≅S as a right module). Descending to m=0 and taking Y=B shows U is right S-perfect, hence projective. Conversely, if U is right S-projective and Z is nilpotent, both bridges are perfect on both sides, and a sufficiently large tensor power of the off-diagonal ideal over B×S vanishes. The two regular tests are then finite. In particular an example with U right-nonprojective must have nonzero arbitrarily high derived powers of Z, even though the powers applied to K have to die.

## Small unimodular examples

A 12-dimensional symmetric algebra over any field has two vertices, three arrows a_i:1→2 with three dual arrows b_i:2→1, loops x,y at vertex 2, and two socle elements z₁,z₂. Its only nonzero radical products are a_i b_i=z₁, b_i a_i=z₂, and x²=y²=z₂. The functional taking both z_i to 1 and the remaining basis elements to zero is a symmetrizing trace. Its Cartan matrix has rows (2,3) and (3,4) and determinant −1. A third loop with square z₂ gives a 13-dimensional algebra of determinant +1. Both examples have a radical-length grading.

The dimension 12 is minimal among connected split basic nonsemisimple Frobenius algebras with unimodular Cartan. Indeed a simple projective splits off a block. If a projective has length two, all projectives in its Nakayama orbit have length two by twisting. Their rows are supported on this orbit, since the only simple constituents are top and socle. Their columns are likewise supported there by Frobenius duality, so connectedness gives a single orbit and Cartan matrix I plus a cyclic permutation, of determinant zero or two. All remaining projectives have length at least three. In dimension strictly less than 12 there are at most three simples. The Cartan identity C=P Cᵗ for the Nakayama permutation (up to choosing its inverse) forces det P=1. A 3-cycle on three vertices would give a common integral row sum greater than one, an integer eigenvalue dividing det C. Thus P must be the identity. In rank three the symmetric matrix has diagonals at least two, and the dimension bound permits precisely two unit edges with diagonal (2,2,2) or one diagonal increased by one. The determinants are 4, 7 or 8. In rank two write the matrix as ((a,b),(b,c)) with a,c≥2,b≥1 and a+c+2b≤11. For b=1,2,3 none gives |ac−b²|=1 (at b=3 one has a+c≤5); larger b is impossible. Rank one gives the dimension itself.

## A corner without a positive grading over ℚ

Put R=ℚ[t]/(t³) and

    L=ℚ[x,y]/((x,y)⁷, x⁴−x²y³, y⁴−x³y²).

The sixteen monomials xⁱyʲ with 0≤i,j≤3 form a basis of L. Replacing x⁴ or y⁴ by its displayed successor increases total degree. No monomial of degree at most six admits both replacements, so reduction has a unique normal form; any term reaching degree seven vanishes. This also gives gr L=ℚ[x,y]/(x⁴,y⁴). Its socle is generated by x³y³, and the lowest nonzero term of a socle element of L is in the socle of gr L. Thus L is local Frobenius with socle ℚ x³y³.

In characteristic zero L admits no positive grading with L₀=ℚ. An Euler derivation for such a grading preserves its maximal ideal 𝔪 and acts with strictly positive weights on 𝔪/𝔪². Write the linear parts of D(x),D(y) as u x+v y and w x+h y. Apply D to the two defining power identities and first compare degree four in the associated graded. The coefficients of x³y and xy³ give v=w=0. At degree five compare the coefficient of x²y³ in the differentiated first identity. Quadratic terms in D(x) multiplied by x³ have zero x²y³ coefficient in gr⁵. The linear terms yield 4u=2u+3h since x⁴=x²y³ in L. Comparing the coefficient of x³y² in the second identity similarly gives 4h=3u+2h. Hence u=h=0. This contradicts the action required of the Euler derivation.

Define S with diagonal rings R,L and with two opposite seven-dimensional arrow spaces, paired perfectly over ℚ. Both diagonal actions on arrows factor through their residue fields. The product of a forward arrow and a reverse arrow is their pairing times t² at vertex 1 and the reverse product is their pairing times x³y³ at vertex 2. Multiplication is associative: diagonal compatibility uses the residue action on the socles, and both bracketings of three arrows are zero. On the diagonal take traces nonzero and normalized to one on their socle generators, extended by zero on the arrows. This is a symmetrizing trace by the perfect opposite-arrow pairing and Frobenius duality on the two commutative corners. The Cartan matrix is

    ( 3   7 )
    ( 7  16 ).

Thus dim S=33, det C=−1. A nonnegative grading of S with degree-zero part its semisimple quotient would induce such a grading on L: the degree-zero primitive idempotents can be conjugated to the displayed pair, after relabelling. The preceding derivation calculation excludes this. The argument concerns positive gradings with semisimple degree zero. Other group gradings can exist.

## Placing the corner and testing an actual coefficient

The following construction applies to either the 12-dimensional or the 33-dimensional symmetric S. Let E=End_S(M), where M is the basic additive generator obtained by deleting repeated summands from ⊕_{j=1}^{LL(S)} S/rad(S)ʲ (right modules). Composition is the multiplication. This Auslander–Dlab–Ringel algebra has finite global dimension. For the 12-dimensional example, its dimension is 58: with the module summands ordered by increasing Loewy length and then vertex, the Hom dimensions from each summand to the ordered list are (1,0,0,3,1,0), (0,1,3,2,0,1), (1,0,1,3,1,3), (0,1,3,3,3,3), (1,0,1,3,2,3), (0,1,3,3,3,4). Each entry counts the possible images of the cyclic generator killed by the corresponding radical power. The finite-global-dimension result is the ordinary ADR case of [Tsukamoto, arXiv:1805.08085v2](https://arxiv.org/abs/1805.08085v2).

Let f project onto the full S summand of M, giving fEf=S. On the left over S, fE=Hom_S(M,S) has both simples as direct summands, from the length-one summands of M. Over E on the right fE is injective: by symmetry of S the pairings between Hom_S(S,M) and Hom_S(M,S) give D(fE)≅Ef as an (E,S)-bimodule. More explicitly this is the usual isomorphism D Hom_S(M,S)≅M for symmetric S, natural in M. With E as the base alone the off-diagonal ideal would be left-projective over E×S, precluding asymmetry by [regular-side descent](2026-11-18-111020-left-projective-square-zero-ideals-preserve-finitistic-finiteness-and-force-descent.md).

Choose one full-length summand p in f. Add a sink g to E with its incoming column the simple left E-module at p; write B for the enlarged upper triangular algebra. This adds an arrow p→g annihilated by all preceding radical arrows. The base B still has finite global dimension, since the old diagonal has finite global dimension and the new diagonal is a field. One can see this from the simple resolutions by derived induction from E, correcting by shifts of the projective new sink simple. The corner fBf is still S. The projective pB now has the new simple direct summand at g in its radical as well as its old nonzero socle; hence it is not injective. Thus fB is not injective on the right, and D(fB) is not projective on the left. On the left over S the old summands of fE persist in fB. It follows that U is not projective on the right over S, proving infinite right regular injective dimension of the full algebra A for every V, by the weight-zero condition. The smaller base B has dimension 60 in the 12-dimensional example.

For example take V=S p⊗ₖ L_g, with L_g the new simple right B-projective. Then F(L_g) is the simple right S-module T_p since fB e_g is the simple left S-module at p. Thus Z=S p⊗ₖ T_p has Z⊗_S Z≅Z, and the infinite right dimension and a persistent tensor power are both realized. The exterior-product obstruction already rules out finite left dimension. More explicitly, take q the other vertex of S and b the old ADR vertex for its simple right module T_q. Let I_b denote the right B-injective at b, the inflation of its old E-injective. For any inflated old Y the source of the comparison F₀(Y)→F(Y) is (Y⊗ᴸ_E L_p^{left})⊗ₖ T_p, where F₀ is old transfer and L_p^{left} the sink column. This triangle follows by removing the new sink component of derived induction. Here F₀(I_b)=I_b f=D(fE e_b)≅T_q, using symmetry of S and the definition of b. All contributions in the source are sums of T_p[n] with n≥0 and map to zero in T_q, since p≠q. Consequently F(I_b) splits off T_q. As V e_b=0, this is a summand of e_b K itself. The nonprojective simple T_q over the self-injective S makes K nonperfect.

The same calculation excludes any V on which rad E acts by zero on its old components, regardless of the ranks of its fibers or its action along the new arrow. The ordinary evaluation at b then factors through the socle L_b of I_b, since the only paths ending at b are old. The old F₀(L_b)=L_b f vanishes because b is outside f. Thus F(L_b) is a sum of T_p[n] with n≥1 by the same induction triangle. Every map from it to T_q is zero in the bounded derived category. The split projection F(I_b)→T_q therefore kills the entire row evaluation and remains nonzero in the singular category.

## A lower bound on the left projective multiplicity

For each proper truncation M_b=e_iS/e_iJʲ of length j≥2 in the ADR generator, the component V e_b must be nonzero and some old radical action into it must be nonzero. This also holds at the simple T_q with q≠p. Here j denotes Loewy length, and “proper” means strictly shorter than e_iS.

Indeed F₀(I_b)=D Hom_S(M_b,S)≅M_b. In the comparison triangle for I_b only the unshifted T_p summands in its first term can map to M_b. Their image N is a submodule of its p-socle. A map from a sum of these simple modules splits on its kernel, leaving an injection with image N. Its cone therefore has M_b/N as a direct summand. The indecomposable nonsimple M_b has simple top, so every simple submodule lies in its radical. The quotient by N has the same simple top as M_b and is strictly smaller than the corresponding indecomposable projective. It is nonzero and nonprojective. For M_b=T_q one has N=0. In either case the projection F(I_b)→M_b/N is nonzero in the singular category. If all old radical actions into V e_b vanish, the evaluation to I_b factors through L_b. Since b is outside f, F₀(L_b)=0 and F(L_b) is a sum of positive shifts of T_p. Its composite to the unshifted module M_b/N is zero already in the bounded derived category, contradicting the required row isomorphism.

The two original projectives in the 33-dimensional algebra have Loewy lengths three and seven. There are hence one and five proper nonsimple truncations, respectively. Together with T_q these give seven independent nonzero left-projective summands V e_b. For the 12-dimensional corner the same argument forces three. In particular any action of B on the left regular module of S fails, for either base, even allowing arbitrary maps and incompatible gradings.

## A three-term formula at the enlarged base

Let P be the indecomposable projective right S-module corresponding to p, and let d be the old ADR vertex for P/soc P. This vertex exists: P is injective with simple socle, so its last nonzero radical power is its entire socle. Denote the quotient P→P/soc P by h, viewed as an element of dEp. There is an exact sequence of left E-modules

    0 → E d → E p → L_p^{left} → 0

with the first map given by precomposition with h. Indeed E p=Hom_S(P,M). Any radical map from P to an indecomposable summand of M has nonzero kernel, since P is injective and every monomorphism from it splits. This kernel contains soc P, which is simple and essential. Precomposition with h therefore identifies E d with rad(E p).

Let c denote the arrow p→g and let z_p be the diagonal socle generator at p normalized under the symmetrizing trace. For any ordinary right B-module Y, F(Y) has the following representative in degrees −2, −1, 0:

    Y d ⊗ₖ T_p  →  Y p ⊗ₖ T_p  →  Y f ⊕ (Y g ⊗ₖ T_p).

Here Y f is the right S-module restricted to the corner, the first map is the action of h, and the second sends the generator v⊗1 to (v z_p,−v c⊗1), up to the choice of sign of the sink comparison. Both composites are zero since h z_p=h c=0. To obtain the formula take the natural map from the direct sum of the induced old restriction and the projective sink module with fiber Yg onto Y in the derived category. Its homotopy kernel is supported at g, with value Y|_E⊗ᴸ_E L_p^{left}. This follows by restriction to old vertices, where the map is the identity, and to g, where the induced component maps to Yg by the action and the explicit Yg summand maps by the identity. Applying F gives the cone for the two displayed components. Transfer of the induced old restriction is Y f by symmetry of S. Under this identification the map from the degree-zero term at p into Y f is multiplication by z_p: the dual of the simple sink column is the functional on the p-coordinate, and the trace on S identifies it with z_p. Equivalently the corresponding map of left E-modules L_p^{left}→E f sends its generator to the socle endomorphism of P, which is annihilated by all maps factoring through P/soc P. The simple column and its normalized trace pairing give the indicated nonzero normalization. Replacing the sink generator rescales the two components compatibly.

Taking Y=V retains the left S-action and computes the full bimodule Z by this three-term complex. Thus the forthcoming coefficient problem allows an explicit differential even though the positive-grading obstruction on S is unavailable.

## Canonical implications

The 33-dimensional auxiliary algebra over ℚ passes the ordinary determinant condition and admits no positive grading with semisimple degree zero. After adding the sink the right regular dimension is infinite for every auxiliary V. Finite left dimension still requires a projective-left V with nontrivial old radical actions into at least seven distinct vertex components, extending beyond sums of exterior products. No such finite left resolution has been established.
