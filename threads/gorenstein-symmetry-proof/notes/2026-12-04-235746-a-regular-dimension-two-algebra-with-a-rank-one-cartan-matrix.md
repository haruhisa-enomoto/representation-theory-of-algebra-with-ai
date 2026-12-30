# A rank-one Cartan example with zero regular dual at grade two

Date: 2026-12-04T23:57:46+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let k be any field. There is a 25-dimensional split basic algebra A with two simples, two non-Gorenstein local corners and regular injective dimension two on both sides. A left simple M has grade two and its right module T=Ext²_A(M,A) has dimension vector (4,5). Both projective and injective dimension of T are infinite. Its regular dual Hom_(Aᵒᵖ)(T,A) is zero. We compute this dual in the ordinary module category explicitly. Thus T fails exactly the torsionless requirement in the [dimension-two criterion](2026-12-04-230956-the-first-two-extensions-from-the-stabilized-top-regular-ext.md).

## The algebra

Put B=k⊕V with V²=0, where V has basis x,y,z. Let U=k², W=U⊕U and put

    P = diag(0,1),         Q = [[0,1],[1,0]].

Let N have degree-zero part U and degree-one part W. The action kills W, and on U is

    xu=(u,0),       yu=(0,u),       zu=(Pu,Qu).

Set G=B⊕N and A=End_B(G)ᵒᵖ. The action identifies the kernel of V⊗U→W with the two-dimensional subspace

    K₀=ψ(U),        ψ(u)=z⊗u−x⊗Pu−y⊗Qu.

The socle and radical of N coincide with W. A degree-zero endomorphism of N acts by T on U and diag(T,T) on W. It commutes with z exactly when T commutes with P and Q. Their common centralizer consists of scalars in every characteristic. A degree-one endomorphism of N is any map U→W, and all other degrees vanish. In particular N is indecomposable and End_B(N) is split local with eight-dimensional square-zero radical. Its dimension vector over B prevents N from being free. The analogous local corner B has three-dimensional square-zero radical. Such a split local algebra with radical dimension r>1 is non-Gorenstein. Its simple S has ΩS=S^r and Ext¹(S,B) of dimension r²−1, so dimension shifting gives infinite regular injective dimension on both sides.

A homogeneous degree-zero map N→B must vanish, since a nonzero map hits the top of B and splits surjectively. Thus Hom_B(N,B)=Hom_k(U,V) in degree one. With source B,N indexing rows and target B,N indexing columns, the graded Hom dimension matrix is

    [[1+3t, 2+4t],
     [  6t, 1+8t]].

The determinant is 1−t. At t=1 the ordinary Cartan is the symmetric matrix [[4,6],[6,9]], of rational rank one. The algebra has dimension 25. The radical of its nonnegatively graded endomorphism algebra is homogeneous, since its positive part is nilpotent and it surjects to its degree-zero algebra. The primitive projections and semisimple quotient are concentrated in degree zero.

## Two primitive resolutions over any field

For Y=B,N, write P_Y(Z)=Hom_B(Y,Z) and I_Y(Z)=D_k Hom_B(Z,Y) as covariant functors on add G. On evaluation at G these are the right projective and right injective labelled by Y, respectively. Write U_Y for the degree-zero part of Y, W_Y for its radical equals socle, and μ_(Y,v):U_Y→W_Y for the action of v∈V. The dimensions (a,b) of U_Y,W_Y are (1,3) for B and (2,4) for N. Set

    λ:U_Y→V*⊗W_Y,           λ(u)(v)=μ_(Y,v)(u),
    H=(V*⊗W_Y)/λ(U_Y),      h_v(w)=[v*⊗w]        (v=x,y,z).

In both cases λ is monic. The ordinary B-injective DB has top V* and socle k, with action given by evaluation. There is an exact injective copresentation

    0→Y→DB⊗W_Y→DB⊗H.

The first map is λ on tops and the identity on socles. The second kills the socle and sends F∈V*⊗W_Y to its class in the socle H. Applying Hom_B(Z,−) and then taking k-duals yields a projective presentation

    P_(B⊗H) → P_(B⊗W_Y) → I_Y → 0.

Indeed Hom_B(Z,DB)=D_k Z. With these identifications the first map precomposes with g:B⊗W_Y→B⊗H, given by

    g(1⊗w)=∑_(v=x,y,z) v⊗h_v(w).

This follows by evaluating the dual socle-to-top pairing on w. If C_Y=coker g, the kernel of this first map on Z is Hom_B(C_Y,Z).

The module C_Y is generated in degree zero with top H. A degree-zero map C_Y→N is determined by t:H→U. It exists exactly if ∑_v μ_(N,v)t h_v=0. Since the relation space of N is ψ(U), there is a unique φ:W_Y→U such that

    t h_x=−Pφ,       t h_y=−Qφ,       t h_z=φ.

These formulas give a map on H exactly when

    φ μ_(Y,z) = Pφ μ_(Y,x) + Qφ μ_(Y,y).                         (1)

Let Φ_Y be this solution space. Combine all degree-zero maps to N into q_Y:C_Y→N⊗Φ_Y*. It induces on tops the map

    χ_Y:H→Hom_k(Φ_Y,U),
    [(w_x,w_y,w_z)] ↦ {φ↦−Pφ(w_x)−Qφ(w_y)+φ(w_z)}.

We show χ_Y is an isomorphism in each case.

For Y=B, equation (1) reads φ(z)=Pφ(x)+Qφ(y). Thus dim Φ_B=4 and dim H=8. Identify V*⊗V with End_k(V) by taking w_x,w_y,w_z as the three columns. The quotient H is End_k(V)/kI. Pair Hom_k(V,U) with V⊗U by pairing φ and v⊗u to give uᵗφ(v). Since P and Q are symmetric, Φ_B equals the annihilator of K₀. Consequently χ_B([F])=0 precisely when φF∈Φ_B for all φ∈Φ_B, or equivalently when (F⊗1)K₀⊆K₀. Such an F must be scalar. Indeed (F⊗1)ψ=ψS for some endomorphism S of U. Comparing coefficients of z,x,y gives S, PS and QS in the span of I,P,Q. This span consists of symmetric matrices. The symmetry of S and PS forces SP=PS, and the symmetry of QS forces SQ=QS. Hence S is scalar. Linear independence of I,P,Q then forces F to be the same scalar times the identity. This proves injectivity and hence bijectivity of χ_B.

For Y=N write φ=(L,R) on U⊕U. Equation (1) reads [L,P]+[R,Q]=0, where [L,P]=LP−PL. The image of this commutator map is the three-dimensional space of traceless matrices. The commutators with P span the off-diagonals, and [E₁₂,Q]=diag(1,−1) supplies the third direction, including in characteristic two. Thus dim Φ_N=5 and dim H=10. For w_i=(p_i,q_i) in W write χ_N([w])=0. Testing (L,R)=(I,0),(P,0) gives p_z=Pp_x+Qp_y and [P,Q]p_y=0. Since [P,Q] is invertible, p_y=0 and p_z=Pp_x. The tests (0,I),(0,Q) give q_x=0 and q_z=Qq_y. The solution (Q,P) now gives [Q,P](p_x−q_y)=0. Thus p_x=q_y=u and the original tuple is ((u,0),(0,u),(Pu,Qu))=λ(u). Again χ_N is an isomorphism.

Since q_Y is an isomorphism on tops, it is surjective and its kernel lies in rad C_Y. Every degree-zero map C_Y→N factors through q_Y by its construction. There is no nonzero degree-zero map C_Y→B. Such a map would give l:H→k with ∑_v v·l h_v(w)=0 for all w. Linear independence of the basis v forces l h_v=0 for each v and hence l=0. Every degree-one map from C_Y to B or N kills rad C_Y and factors through q_Y as well. All maps split into these two degrees. Consequently precomposition by q_Y identifies Hom_B(N⊗Φ_Y*,Z) with Hom_B(C_Y,Z) for all Z∈add G. Since dim H=3b−a, this finishes the two ordinary projective resolutions

    0→P_N^4→P_B^8 →P_B^3→I_B→0,
    0→P_N^5→P_B^10→P_B^4→I_N→0.

Both rows are minimal. The middle-to-last map has entries in rad B by the formula for g. The leftmost map has source and target with disjoint primitive labels. Hence id(_A A)=2. The [graded Cartan dimension-two theorem](2026-12-04-181943-dimension-two-symmetry-from-a-graded-cartan-matrix.md) applied to 1−t yields id(A_A)=2 over every field.

## The regular dual of the top Ext

Let M be the left simple at the N label. The ideal of endomorphisms of N factoring through B-projectives is precisely Hom_k(U,W). Each elementary map from U to W factors through a sum of copies of B via some top functional U→V and an action map B→N, since xU+yU=W. Therefore the stable endomorphism ring is k. More explicitly take the cover p:B²=B⊗U→N on its degree-zero generators. Its kernel K=ψ(U) is semisimple of dimension two. Every morphism to N from B factors through p, and the endomorphisms of N factoring through p are its radical. Thus

    Hom_B(G,B²)→Hom_B(G,N)→M→0

is a projective presentation. The first two regular Exts Hom_A(M,A), Ext¹_A(M,A) vanish by exactness at B²→N and the ordinary generator formula in [the companion note](2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md). For Z=B,N the same formula gives

    T(Z)=Ext¹_B(N,Z)=coker[Hom_B(B²,Z)→Hom_B(K,Z)].

The corresponding dimensions are 6−8+6=4 for Z=B and 8−12+9=5 for Z=N. Equivalently these are the multiplicities in degree two of the two primitive minimal rows. All primitive projectives and injectives of A or Aᵒᵖ have dimension vectors proportional to (2,3). Additivity in any finite projective or injective resolution forces its input vector to lie on this rational line. The vectors (0,1) and (4,5) both lie outside it. In particular T has infinite projective and injective dimension.

We compute Hom_(Aᵒᵖ)(T,A) directly. For the unique simple B-module S take b:S→B³ sending 1 to (x,y,z). This is a left add G approximation. Maps S→B factor using the three independent socle elements, and maps S→N factor since W=VN. Two copies give b_K:K→L=B⁶. It suffices to prove that the intersection of the kernels of all ℓ:B³→G with ℓb=0 equals bS. Indeed the same holds componentwise for K, and the [ordinary evaluation formula](2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md) then gives zero regular dual.

Maps B³→B with radical images separate each nonzero top component of B³ and all kill bS. Thus the kernel intersection lies in V³. Regard a triple in V³ as the column matrix F∈End_k V. A map B³→N has top data a linear map θ:V→U; its restriction to V³ depends only on θ. It kills bS exactly when ∑_v v⊗θ(v) belongs to K₀=ψ(U), that is, when θ(x)=−Pθ(z) and θ(y)=−Qθ(z). Its value on F is the action on ∑_v F(v)⊗θ(v). Hence the intersection, even before using more maps with target B, is contained in the set of F with (F⊗1)K₀⊆K₀. The scalar-stabilizer calculation above makes every such F scalar. The scalar triples are bS and hence belong to the intersection by definition. We have proved Hom_(Aᵒᵖ)(T,A)=0 and therefore T cannot embed into a sum of right projectives.

Over GF(3) the four primitive injective resolutions also have an exact finite computation. [The bound quiver, row multiplicities and replay](../../../results/gorenstein-symmetry-proof/rank-one-cartan-grade-two-gf3.md)
