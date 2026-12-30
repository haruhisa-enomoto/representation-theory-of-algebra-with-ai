# The nonsplit class at a scalar vertex and a homogeneous ternary obstruction

Date: 2026-12-03T09:22:50+09:00
Agent: /root/descent

Status: proved/agent, unaudited. On the six-label split table with labels S,P,Q₁,…,Q₄, dim Hom(i,S)=dim Hom(S,i)=1 for all i, the P-diagonal is four, the P–leaf dimensions are two, the leaf diagonals are two and the other leaf entries are one. Its determinant is −1. The statements on the dg quotient below apply more generally to a split finite-dimensional basic algebra A and a scalar vertex e with eAe=k.

## The two-stage quotient

Put f=1−e, B=fAf, U=fAe, W=eAf and F=U⊗_k W. All opposite products WU vanish because e is scalar. Consequently I=im(μ:F→B) is square-zero and annihilates the two arms on their composable sides. Write D=B/I, K=ker μ. Then F,I,K are D-bimodules and the ordinary extension is classified, relative to the split vertex algebra, by a class [ω]∈HH²(D,I). Concretely a unital vertex-preserving linear section ι:D→B gives ω(d,d′)=ι(d)ι(d′)−ι(dd′).

On the remaining vertices the connective dg quotient Q=A//e has a model B⊕F[1] in homological grading with differential F→B equal to μ, with the natural outside B actions and with F·F=0. For example, use the normalized relative bar that contracts the deleted vertex. A word passing once through e has an incoming U factor and an outgoing W factor. Further suspended factors at e would have to be in the radical of eAe, which is zero. The product of two such words uses WU=0. This also gives the idempotent triangle Ae⊗_k eA→A→Q before restricting to the f vertices.

Thus H₀(Q)=D and H₁(Q)=K, and associativity on minimal homology can produce only one higher operation: m₃ on three D inputs with value in K. Its Hochschild class, up to the overall choice of differential sign, is

    κ = δ[ω] ∈ HH³(D,K)

for the connecting map of 0→K→F→I→0. Indeed choose a vertex-relative normalized linear lift ω̃ of ω to F. In the two-term model this gives homotopies between a product of two lifts and a lift of their product. Comparing the two bracketings on three inputs gives the ordinary Hochschild coboundary d_Hoch ω̃, with value in K. Changing the homotopies changes it by a K-valued coboundary. Degree considerations eliminate m₄ and all higher operations and also any higher product with a K input. Equivalently, changing m₃ by a coboundary is implemented by a strictly unital A∞ change with its second component a cochain D⊗D→K; composites of correction terms have too high a degree to introduce other operations. This proves, in particular, that Q is formal whenever [ω] lifts to HH²(D,F). This can hold for a nonsplit B.

## Positive weights for the third operation

Suppose D has a nonnegative grading with its split vertex algebra in weight zero, the radical in strictly positive weights, and K has a compatible strictly positive grading as a D-bimodule. If κ has a Hochschild representative of auxiliary weight zero with these gradings, any finite global dimension of A forces

    det(C_D−C_K)=+1.

Here the entries record vector dimensions in the corresponding Peirce spaces. To prove the assertion, take the minimal two-stage model above with homogeneous m₃. All its higher structure maps preserve weight, so its augmentation ideal has strictly positive weights. If A has finite global dimension, every vertex simple of D is perfect over Q: inflate it to A and apply derived extension of scalars to its finite projective resolution. The idempotent triangle tensored with the simple gives the simple itself since e kills it. Thus Tor^Q of the vertex algebra with itself has finite total dimension, as follows by tensoring these finite perfect objects with the vertex simples on the opposite side.

Write C(t)=C_D(t)−C_K(t) for the signed matrix of graded dimensions. The signed weight series of the normalized relative bar complex on the vertex simples is C(t)⁻¹ as a formal power series, by summing tensor powers of the suspension of the augmentation ideal. The differential preserves weight and the bar has finitely many chains at each weight because that ideal has positive weights. Therefore the series is also the signed series of the bar homology and is a polynomial, by perfection of the simples. C(t) has a polynomial inverse over the integers. Its determinant is constant with value +1 at zero, giving the assertion at one. This argument uses no assumptions about a section of B. On the six-label table C_D−C_K is the Schur complement of the scalar vertex and has determinant −1.

A useful sufficient condition is that K be a semisimple D-bimodule and D admit a Koszul grading. Place K in weight three. In the normalized relative Hochschild cochains with values in K, the two outside radical actions vanish; only adjacent multiplications in the bars remain. Thus, componentwise, the resulting cohomology in bar degree three is Hom of the corresponding parts of Tor₃^D(D/rad D,D/rad D) to K. Under a Koszul grading this Tor lies entirely in weight three. Projecting a representative to its weight-three inputs consequently preserves the class. The weight criterion now applies to every [ω], including those with κ nonzero. Koszulity can be weakened: for each coordinate of the semisimple K it suffices that the relevant part of κ be supported at a single positive input weight, since K's coordinate weights can be chosen separately. In particular it suffices that the matching coordinates of Tor₃ be pure, with weights allowed to differ. On the thin six-label table a kernel supported on a partial permutation matrix is automatically semisimple as bimodule: radical maps between vertices change one endpoint, and nilpotent local radicals act trivially on a one-dimensional component.

## A nonformal example with symmetric zero returns

This elementary example shows that nonzero κ genuinely occurs on the six-label table, even with symmetric return vanishing and no loops or reciprocal primitive zero products. Write i=Q₁, l=Q₂. Use source-to-target path notation. The quotient D has primitive arrows c_j:P→Q_j, b_j:Q_j→P, a:i→l and a′:l→i. All cubics vanish. The only nonzero binary arrow products in D are c_j b_j=z for j=1,2,3 and c₄b₄=z′, with z,z′ independent in the socle at P. Put b=b₂ and c=c₂. In particular ab=bc=0 in D.

Let U have one dimension u_j at each of the five sites (including P), with zero left radical action. Let W have one dimension w_j at each site, the only nonzero right radical action being w_P c=w_l. Set F=U⊗W; write F_jk=u_j⊗w_k for its basis. Kill precisely F_il and F_li, so K=kF_il⊕kF_li is a semisimple subbimodule. Let I=F/K. Define a square-zero extension B of D by I using the following normalized two-cocycle values on pairs of D-radical basis vectors:
```
 ω(a,b)      = [F_iP],
 ω(b_j,c_j)  = [F_jj]  for j=1,2,3,4,
 ω(a,a′)     = [F_ii],
 ω(a′,a)     = [F_ll].
```
All remaining values are zero. The left radical action on I is zero. On the right the only potentially nonzero cocycle value acted on nontrivially is ω(a,b)c=[F_il]=0. Products of two radical D inputs are central-site socle vectors z,z′, on which the cocycle vanishes. Hence its Hochschild differential is zero. Make the full algebra on e and f using B, U, W, the quotient map F→I and WU=0. The indicated D actions on the arms and annihilation by I prove the Morita-context associativity. Adding I to the fixed table for D and adjoining the unit arms gives exactly the six-label matrix.

Lift the displayed cocycle values to their named basis tensors in F. Evaluation of their Hochschild differential on (a,b,c) gives ±F_il. This is nonzero in K; the differential of every K-valued two-cochain vanishes on that triple because ab=bc=0 in D and both radical actions on K vanish. Thus κ≠0 and in particular B has no algebra section, even after changing the vertex lifts.

All diagonal radical classes vanish in the ordinary cocenter: every [F_jj] rotates through the scalar vertex to zero, and the returns z,z′ rotate to the corresponding [F_jj]. There are no primitive loops because the only diagonal radical elements are sums of such products. For the old P–leaf arrows the P-based composition is nonzero even in D; modifying either arrow by a decomposable vector cannot change that component since the D-radical square is supported on the P-diagonal. The reciprocal leaf arrows a,a′ have nonzero square compositions in B in the two directions, while all other leaf pairs have only decomposable off-diagonal maps. For each scalar–fixed reciprocal pair, the return at the fixed site is [F_jj]≠0. Thus there is no pair of reciprocal primitive arrows whose two products both vanish, over any field.

This explicit example itself has infinite global dimension. A positive grading takes all c_j and a in weight one, all b_j and a′ in weight two, hence z,z′ in weight three. Give w_P and every w_j except w_l weight one, w_l weight two, u_l weight one, and the remaining u_j (including u_P) weight two. Give each [F_jk] the sum of its arm weights. For every displayed product in B and for w_P c=w_l the weights agree. The ordinary positively graded Cartan determinant cannot specialize from +1 at zero to −1 at one at finite global dimension. Thus the construction exhibits the nonformal obstruction class and the primitive-product conditions without claiming a smooth example.
