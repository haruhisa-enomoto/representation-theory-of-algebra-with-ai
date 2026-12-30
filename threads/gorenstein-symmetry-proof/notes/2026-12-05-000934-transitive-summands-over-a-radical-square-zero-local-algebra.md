# Grade-two endomorphism algebras with a transitive set of labels

Date: 2026-12-05T00:09:34+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B=k⊕V, V²=0, r=dim V≥2. Let G=B⊕N₁⊕⋯⊕N_s, with the N_i pairwise nonisomorphic nonprojective indecomposable finite B-modules. Put A=End_B(G)ᵒᵖ. Suppose symmetries of the B-module category preserving G fix the B summand and permute the N_i transitively. It suffices, for example, that k-algebra automorphisms of B induce such a permutation group by twisting. If id(_A A)=2, then id(A_A)=2. The proof uses the ordinary classes of primitive injectives and also applies when the two-layer grading on G has identically zero Cartan determinant.

If the N_i are simple then they all coincide with the unique simple B-module. The single-summand case follows from the [graded complementary corner theorem](2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md). Otherwise all N_i have socle equal to radical. Indeed a socle vector outside the radical splits off a copy of the unique simple. Write u and v for their common top and socle dimensions. There is a projective cover B^u→N_i, hence v≤ru, with equality forcing N_i≅B^u. Thus v<ru.

## The primitive rows

Give every nonsimple indecomposable its grading with top in degree zero and radical in degree one. For an indecomposable summand Y of G write a_Y,b_Y for its top and socle dimensions. These are 1,r for B. For Z∈add G use P_L(Z)=Hom_B(L,Z) and I_Y(Z)=D_k Hom_B(Z,Y). There is a projective presentation of the right A-injective I_Y by two sums of P_B, obtained from the B-injective copresentation of Y. Here are the needed details, valid also with several N_i.

Put W=soc Y, U=Y/W and choose a complement to W in Y. Define λ:U→V*⊗W by λ(u)(v)=vu; it is monic since W is the entire socle. Put H=(V*⊗W)/λU and, for a fixed basis of V, write h_i(w)=[v_i*⊗w]. The module D_k B has top V*, socle k, with action by evaluation. An injective copresentation of Y sends U,W into the top and socle of D_k B⊗W by λ and the identity, and then projects V*⊗W to the socle H of D_k B⊗H. Applying Hom_B(Z,−) and D_k gives

    P_(B⊗H)→P_(B⊗W)→I_Y→0.

The left map precomposes with g:B⊗W→B⊗H defined by g(1⊗w)=∑_i v_i⊗h_i(w). Put C=coker g. The second syzygy for this presentation is the covariant functor Hom_B(C,−) on add G. The identification with Hom from the inverse Auslander–Reiten translate is the ordinary injective-copresentation calculation, also used for generator-cogenerators in the [earlier parameter construction](2026-09-09-024235-two-distinct-parameters-give-gorenstein-dimension-six.md). We need the following quotient information when G is only a generator.

If id(_A A)≤2, this syzygy is projective, hence isomorphic to P_L for L∈add G. By Yoneda the isomorphism is induced by a B-map q:C→L, and all maps C→G factor through q. It is epic. Otherwise the nonzero finite B-module coker q admits a map to its unique simple and from there into soc B. This gives a nonzero map L→B vanishing on q, contrary to injectivity of P_L(B)→Hom_B(C,B). Since C is generated in degree zero with top H and rad C of degree one, maps C→soc B separate the points of H. Hence ker q⊆rad C and q is an isomorphism on tops. Finally C has no map onto B. A degree-zero map C→B gives l:H→k with ∑_i v_i·l h_i(w)=0 for all w. Independence of the v_i forces l to kill all h_i(W), which together span H. A degree-one map lands in rad B. It follows that L has no B summand. For some nonnegative multiplicities m_Yi this yields the ordinary class and top equality

    [I_Y]=(a_Y−(r−1)b_Y)[P_B]+∑_i m_Yi[P_(N_i)],
    ∑_i m_Yi u = r b_Y−a_Y.                                      (1)

The identification of the kernel of the presentation is exact without minimality. Thus (1) uses actual projectivity of the second syzygy, regardless of possible cancellations.

## Ordinary projective classes

Let P̄=(1/s)∑_i[P_(N_i)]. The finite permutation group on the labels acts on rational projective classes and sends the class of each primitive injective to the correspondingly permuted class. Thus [I_B] and the average of the [I_(N_i)] lie in the two-dimensional plane with ordered basis [P_B],P̄. By (1) their coordinate rows in that basis are

    (1−(r−1)r, (r²−1)/u),       (u−(r−1)v, (rv−u)/u).

Their determinant is (v−ru)/u, which is strictly negative. Hence the rational span of the primitive injectives contains [P_B]+sP̄, the class of the regular projective generator. The [dimension-two projective-class theorem](2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md) gives id(A_A)=2.

## A symmetric pair with singular two-layer Cartan

Take r=3 with basis x,y,z and put U=k². The two modules N₊,N₋ have top U, socle U⊕U, and actions x u=(u,0), y u=(0,u), z u=(P u,Q_± u), with P=diag(0,1) and Q₊=E₁₂, Q₋=E₂₁. A degree-zero endomorphism is scalar, since it must commute with both P and Q_±. A degree-zero morphism between the two modules is diagonal on U and must intertwine Q₊ and Q₋, leaving exactly one diagonal parameter in either direction. The modules are distinct and indecomposable, since neither intertwining top map is invertible. Every degree-one map between them is an arbitrary U→U⊕U. The canonical two-layer graded Hom dimension matrix has its second and third rows equal, and likewise its second and third columns. These equal rows are (6t,1+8t,1+8t), so its determinant is identically zero; the 64-dimensional algebra has rational ordinary Cartan rank one.

The involution of B sending (x,y,z) to (x,−y,x−z) exchanges the two isomorphism classes. Indeed, in the twisted coordinates supplied by the x,y actions the pair becomes (I−P,Q_±). Swapping the two basis vectors of U then gives (P,Q_∓). Thus the transitive-label theorem applies to this pair over any field. The following calculation verifies finite left dimension two for this very pair.

## The actual primitive resolutions of the 64-dimensional pair

In fact each right primitive injective has projective dimension two. We compute the missing second syzygies uniformly over k. Keep C,H,W and the three maps h_x,h_y,h_z from the primitive presentation. For j=+,− a degree-zero map C→N_j is determined by a pair of top coordinates t:H→U. The relation space of N_j is ψ_j(U) for

    ψ_j(u)=z⊗u−x⊗Pu−y⊗Q_j u.

As in the [single-label calculation](2026-12-04-235746-a-regular-dimension-two-algebra-with-a-rank-one-cartan-matrix.md), the values of t are t h_x=−Pφ, t h_y=−Q_j φ, t h_z=φ, where φ:W→U satisfies

    φ μ_(Y,z) = Pφ μ_(Y,x)+Q_j φ μ_(Y,y).                        (2)

Denote the space of such φ by Φ_j. On the degree-zero full subcategory of N₊ and N₋, these spaces form a representation of the algebra with one arrow in each direction and square-zero radical. Indeed the forward top intertwiner N₊→N₋ is E₂₂, and the reverse intertwiner is E₁₁. Their actions on Φ₊,Φ₋ are left postcomposition. A representation with both dimensions d and arrow ranks α (forward), β (backwards), α+β=d, is the sum of α forward projectives and β backward projectives. This follows by taking bases of the two arrow images, which equal the respective opposite kernels, and lifting them to domain complements.

For Y=B, equation (2) allows arbitrary φ(x),φ(y) in U and determines φ(z). Thus both dimensions are four, and each arrow has rank two. For Y=N₊ write φ=(L,R) on W=U⊕U. Equation (2) says

    [L,P]+R E₁₂−Q_j R=0.

For j=+ the general solution is L=[[a,h−e],[0,d]], R=[[e,f],[0,h]]. For j=− it is L=[[a,−e],[−e,d]], R=[[e,f],[f,h]]. These formulas use five independent parameters a,d,e,f,h in each case. Extracting the second row for j=+ gives forward rank two. Extracting the first row for j=− gives backward rank three. The involution interchanges the corresponding multiplicities for Y=N₋.

Choose α maps C→N₊ and β maps C→N₋ representing generators of these degree-zero projectives, and combine them to form q:C→N₊^α⊕N₋^β. The chosen maps generate all degree-zero maps to N₊,N₋ by composition with their degree-zero morphisms. In the following two cases we check that their common kernel on the top H is zero. Since dim H=8 for Y=B and 10 for Y=N₊,N₋, it equals 2(α+β), the top dimension of the target.

For Y=B identify H with End_k(V)/kI using the three columns w_x,w_y,w_z, and pair Hom(V,U) with V⊗U by (φ,v⊗u)↦uᵗφ(v). Under this pairing Φ_j annihilates the relation space ψ_∓(U), since Pᵗ=P and Q_jᵗ=Q_∓. Common top annihilation of a column triple F says φF∈Φ_j for all φ∈Φ_j and both signs. It is therefore equivalent to (F⊗1)ψ_j(U)⊆ψ_j(U) for both j. Write (F⊗1)ψ_j=ψ_j S_j. Comparing coefficients of z shows S_j=aI+bP+cQ_j with the same coefficients a,b,c for both signs. Comparing coefficients of x and y shows that PS_j and Q_jS_j must also have coordinates in the basis I,P,Q_j independent of the sign. Since PQ₊=0 and PQ₋=Q₋, the first condition gives c=0. Since Q₊P=Q₊ and Q₋P=0, the second gives b=0. Thus S_j=aI. Independence of I,P,Q_j forces F=aI, which is zero in H.

For Y=N₊ write w_i=(p_i,q_i)∈U⊕U for i=x,y,z. Common top annihilation says

    Lp_z+Rq_z = P(Lp_x+Rq_x)+Q_j(Lp_y+Rq_y)                    (3)

for all allowed pairs (L,R) and both signs. The pair (I,0) works for both signs, so (Q₊−Q₋)p_y=0. Its coefficient is invertible over every field. Hence p_y=0 and p_z=Pp_x. The pairs (0,I) for j=+ and (0,J) for j=−, with J=E₁₂+E₂₁, give q_z=Pq_x+Q₊q_y and J q_z=PJq_x+Q₋J q_y. Since Q₋J=JQ₊ and [J,P] is invertible, q_x=0 and q_z=Q₊q_y. Substitution in (3) and use of (2) yield [L,P](p_x−q_y)=0. For j=− the allowed choice (L,R)=(J,−E₁₁) gives p_x=q_y. Thus the triple is exactly λ(p_x), as required. Twisting by the involution proves the assertion for Y=N₋.

Consequently q is a surjection, an isomorphism on tops. Every degree-one map to G kills rad C and so factors through q. The preceding primitive-presentation calculation shows that degree-zero maps to B vanish, while q generates all degree-zero maps to N₊ and N₋. All maps have degree zero or one. Hence Hom_B(C,−)=P_(N₊)^α⊕P_(N₋)^β. The actual right minimal resolutions are

    0→P₊²⊕P₋²→P_B^8 →P_B³→I_B→0,
    0→P₊²⊕P₋³→P_B^10→P_B⁴→I₊ →0,
    0→P₊³⊕P₋²→P_B^10→P_B⁴→I₋ →0.

The middle maps have radical entries by the formula for g. The other projective differentials have disjoint source and target labels, so the rows are minimal. Thus id(_A A)=2, and the transitive-label theorem gives id(A_A)=2. Both omitted-label left simples have grade two. Their top regular Exts have respective right dimension vectors (2,2,3) and (2,3,2). Neither vector lies on the line of the primitive projective and injective vectors (2,3,3), so both projective and injective dimension of both modules are infinite. Finally biduality over the two-sided Gorenstein algebra gives RHom_(Aᵒᵖ)(Ext²_A(S,A),A)≅S[−2] for either simple S. In particular both ordinary regular duals vanish.
