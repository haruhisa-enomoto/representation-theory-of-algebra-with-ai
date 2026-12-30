# A rational directed coefficient with explicit raising and lowering strings

Date: 2026-12-02T19:03:55+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Fix d≥2 over Q, and put D=d²+1. There is a connected ordinary directed algebra B on D+1 vertices and an ordinary B-bimodule U with the following derived tensor F and right adjoint R. For each m≥0 take two actual B-modules M_m and Z_m, each of dimension binomial(m+d−1,d−1) at every vertex. With M_(-1)=Z_(-1)=0 one has
```
F M_m ≅ M_(m−1) ⊕ M_(m−1)[1],       R M_m ≅ M_(m+1) ⊕ M_(m+1)[−1],
F Z_m ≅ Z_(m+1) ⊕ Z_(m+1)[1],       R Z_m ≅ Z_(m−1) ⊕ Z_(m−1)[−1].
```
In particular M_m is first killed at step m+1. All these witnesses are literal summands of the iterated adjoints of the single ordinary M₀, and the same functor on the same connected coefficient preserves a growing infinite string. No field-dependent simple classification is involved. The dimension growth for d=3 is quadratic. This is an ordinary homogenized enveloping-algebra interval, not the exterior Chevalley–Eilenberg interval of the five-vertex model. The elementary representation-theoretic operations below are the familiar contraction and symmetric multiplication operators; there is no claim that taking such summands of the standard tensor representation is a new tensor product rule.

## The algebra and its two adjacent slices

Let A be the graded algebra with degree-one generators u,t,a_ij (1≤i,j≤d). Both u and t are central and
```
[a_kl,a_ij]=u(δ_li a_kj−δ_jk a_il).
```
It is the homogenized enveloping algebra of gl_d plus one central Lie variable t. PBW gives the ordered monomial basis. For completeness the left and right graded simple k at the augmentation has a homogeneous linear projective resolution of length N=d²+2=D+1. Filter separately by the number of Lie generators in a word, assigning zero secondary weight to u: the secondary associated graded is the commutative polynomial algebra on all N generators. In each fixed original degree this is a finite filtration of the bar complex. Its Tor spectral sequence starts with the ordinary exterior Koszul homology of the polynomial ring, concentrated where homological degree equals original degree. The higher differentials preserve original degree and lower total homological degree by one, so none occur. Thus the minimal graded resolution is linear with multiplicities binomial(N,i), ending in homological degree N. The same argument applies on the left. This proof needs PBW and the Koszul resolution of a polynomial algebra only.

The coefficient B is the interval of A on levels 0 through D. Its path space from i to j is A_(j−i) for j≥i and zero otherwise, with multiplication inherited from A. Concretely every degree-one generator is an arrow to the next level with the preceding homogeneous relations whenever they fit. Thus B is ordinary, finite dimensional and directed; its dimension is binomial(2N,N−1), by summing the polynomial-ring Hilbert function over this N-vertex interval. Directly the sum is Σ_(i=0)^(N−1)(N−i) binomial(N+i−1,i)=binomial(2N,N−1).

Write P_j for the right row with values A_(j−i) at the input levels i, and zero in negative degree. It is e_j B for 0≤j≤D; P_(D+1) denotes the truncated next row. The ordinary bimodule with rows P_(j+1) has left action by left multiplication of homogeneous paths; call its derived tensor S. The map of bimodules from the ordinary identity to this one by left multiplication by u gives Id→S. For every affine input X, meaning a gl_d-module with a commuting endomorphism t repeated at the D+1 vertices with u=id, the map X→SX is an isomorphism. Indeed only P_(D+1) needs proof. Take the linear right resolution of the graded simple at level D+1, and restrict it to inputs 0,…,D. Omitting the final simple term gives a projective resolution of P_(D+1) with terms at D,D−1,…,0. On an affine X it is the full homogeneous Koszul resolution evaluated on the graded module X[u,u⁻¹], with the last copy of the evaluation space omitted. The complete complex is acyclic: localizing the bounded free resolution at central u makes it contractible since the simple is killed, so it remains acyclic after tensoring with the localized input. The omitted term identifies the sole cohomology with X, naturally by path evaluation. This identification carries multiplication by u to the identity.

Also SᴿX→X, the adjoint of Id→S, is an isomorphism on affine modules. In the derived right adjoint the i-th component is RHom_B((the slice shift)e_i,X). For i>0 its first argument is the ordinary left projective at level i−1. At i=0 it is the left truncation of the fictitious projective born at −1. Restrict the left linear Koszul resolution at that level to the actual outputs 0,…,D. The same localization proves acyclicity after applying Hom into X[u,u⁻¹]: every such graded map factors uniquely over the localization of its source, and the localized resolution is contractible. The remaining degree-zero maps from the truncated projective correspond to vectors at level −1 by action of positive-degree paths. Composition with the map from the left projective at level zero gives multiplication by u and identifies this with X at level zero. These calculations also identify the component maps naturally on morphisms.

## The ordinary matrix cokernel

Let W=Q^d with standard matrix units E_ij; use the dual coordinate slots on W*. Define the exact functor H on B-modules, layerwise W*⊗X, by
```
 a'_kl=I a_kl−u E_lk,           t'=t−u,         u'=u.
```
These actions satisfy the homogeneous relations because the constant matrices −E_lk give the dual Lie representation. This is an ordinary projective-row bimodule and is exact. Its right adjoint Hᴿ acts layerwise on W⊗Y with a_kl=Ia_kl^Y+uE_kl and t=t_Y+u. The usual tensor–Hom adjunction with the dual standard module checks this also for the full finite interval (the u-adjacent degrees on either side are matched).

The second ordinary bimodule has j-th row W*⊗P_(j+1) and the same primed left actions as H. This is H applied after S; the two exact coordinate operations commute with the slice maps where needed. Between the row W*⊗P_j of H and this adjacent row take the degree-one matrix of left path multiplications
```
Q=(t+(d−1)u)I−(a_ij)_(ij).
```
This commutes across the primed left actions: the commutator of a_kl with the matrix (a_ij) equals u[E_lk,(a_ij)] by the displayed relations. It commutes with t,u as well. Thus Q defines a B-bimodule map H→H∘S (here functor notation means the indicated ordinary kernels). Left multiplication by Q is injective on every homogeneous input component: A is a polynomial algebra in the independent central t over the other generators, and the leading coefficient of Q in t is I. Its cokernel defines the desired single ordinary B-bimodule U. Consequently on the bounded derived category there is a natural triangle
```
H → H S → F → H[1].
```
For affine X, identify SX with X using u to obtain exactly the cone of the affine matrix Q:W*⊗X→W*⊗X with the primed representation at all output levels. The affine adjoint is the corresponding fibre of the mate Qᴿ from SᴿHᴿY to HᴿY. Here HᴿY is affine and the adjunction of Id→S gives the preceding canonical identification with HᴿY. More explicitly the affine normalization of Q by division by u is legitimate on these inputs and targets via the natural isomorphisms just proved. Taking its mate is ordinary tensor–Hom adjunction on these affine spaces. If h:W*⊗X→Y intertwines the primed actions, write h_i for its component on the i-th dual basis vector. The j-th component of the mate sends
```
h_j ↦ t_Y h_j−Σ_i a^Y_ij h_i.
```
Indeed moving t in t+(d−1) past h adds 1 to t_Y, and moving each a^X_ij past h_i gives a^Y_ij h_i+h_j, producing the cancelling d copies of h_j. Thus Qᴿ=t_Y I−(a^Y_ji)_(ij). Equivalently this formula is obtained at all interior columns by ordinary path adjunction and then at the remaining column by the natural invertible u of the two affine objects.

## Evaluation on the two strings

Let V_m=Q[x₁,…,x_d]_m. On M_m put a_ij=x_i∂_j and t=m. For an input vector (v_j) of d polynomials define Div(v)=Σ_j∂_j v_j, and define X(w)=(x_iw)_i. The resulting matrix (a_ij) is X Div. For m>0,
```
 Div X=(m+d−1)id on V_(m−1).
```
The operator Q vanishes on XV_(m−1) and is the nonzero scalar m+d−1 on ker(Div); these are complementary subspaces stable under the primed operators. For instance the j-th derivative of the factor x_i in a_kl(x_iw) is exactly cancelled by the matrix term −E_lk. The zero summand carries M_(m−1), including the shift t'=m−1. In degree m=0 the matrix (a_ij) vanishes and Q=(d−1)I is invertible. The cone therefore gives the first F formula, with the direct sum actually split, not deduced only from cohomology multiplicities.

On Z_m take the contragredient polynomial action a_ij=−x_j∂_i and t=−m−d+1. Write Mult(v)=Σ_i x_i v_i and Grad(w)=(∂_i w)_i. Now (a_ij)=I−Grad Mult, and Mult Grad=(m+1)id on V_(m+1). Therefore Q=−(m+1)I+Grad Mult. Its zero-summand is Grad V_(m+1), the other summand has nonzero eigenvalue. The product rule shows that the primed action on Grad V_(m+1) is the same contragredient action in degree m+1, and t'=−(m+1)−d+1. This proves the second F formula, including m=0.

For the adjoint, on M_m one gets Qᴿ=(m+1)I−Grad Mult, whose zero-summand is Grad V_(m+1) with the positive standard action in degree m+1. On Z_m one gets Qᴿ=−(m+d−1)I+X Div, with zero-summand XV_(m−1) or zero when m=0. The t shift is now +1. Since the adjoint is the fibre instead of the cone, the duplicate is shifted by −1 in both formulas.

In particular F^n M_m≅M_(m−n)⊗(Q⊕Q[1])^⊗n while 0≤n≤m, and vanishes at n=m+1. The same formulas exhibit the growing witnesses inside R^m M₀. For every a choose m≥a. Then F^a F R M_m is the direct sum of two copies of F^a M_m and its shifts by +1 and −1, whereas F^a M_m is nonzero and bounded. Their highest cohomological degrees differ, so the image under F^a of the actual counit at M_m cannot be an isomorphism. The other string gives the adjoint-side analogue. This positive construction has unbounded finite lifetimes and immortal growth, but does not satisfy the finite-counit condition.
