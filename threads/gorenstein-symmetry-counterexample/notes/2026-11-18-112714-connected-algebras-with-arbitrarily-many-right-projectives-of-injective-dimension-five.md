# Connected algebras with arbitrarily many right projectives of injective dimension five

Date: 2026-11-18T11:27:14+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For each r≥2 there is a connected finite-dimensional split basic
ℚ-algebra R with r+5 simples whose primitive right projectives have
injective dimensions

    5 at all r new vertices,        ∞ at all five old vertices.

The old left modules M_l have pd 4+2l for every l≥0, and every
reflected right module rH_l has infinite pd. Both regular Euler
matrices are integral in the square-zero-ideal grading. The case
of two new vertices with attaching weights 0 and 1 has dimension 2484.

## Constructing and connecting the regular summands

Use the [permuted pullback](2026-11-18-112714-permuting-the-projective-attachments-still-forces-two-infinite-regular-sides.md) with any r distinct nonnegative
weights s_i, and let π be an r-cycle. Put d_i=s_i+1,
b_j=2d_{π⁻¹(j)}, and choose

    V_{0j}=N(V_{b_j−1} with central character 1/2).

The vector-space dimensions at the old vertices are b_j v, where
v=(1,4,6,4,1)ᵀ. The old bimodule J kills each V_{0j} under derived
tensor. In the [selector calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md)
the two eigenvalues for weight n and character a are −n−a and
n+2−a, with the first eigenvalue absent for n=0. At a=1/2 all
present eigenvalues are nonzero. Likewise RHom_Γ(V_{0j},L_l)=0 for
every l by the different central characters.

Take T_j=T_e for all j, with one dimension at old vertices 4 and 3,
only the exterior e-arrow acting as the identity. There is a quotient
V_{0j}→T_e and a quotient θ_j:L_{s_j+1}→T_e. In each case use a
functional on the coefficient that kills the image of the raising
operator, and on exterior degree one use the same functional on
the e-coordinate. Put U_{0j}=ker(V_{0j}→T_e) and take every β_i=0.
At every old vertex a one has aU_{0j}≠0 because b_j≥2. The
bimodule extension is nonsplit on each new right column: a section
T_e→V_{0j} would give a submodule disjoint from vertex zero, whereas
the socle of V_{0j} is concentrated at zero. On old right columns
the quotient θ_j also cannot lift to V_{0j}, by distinct characters.
The triangular base and hence R are connected because every new
vertex is joined to the connected old base by a nonzero attaching
module.

The ideal decomposes into X'_0 and the r bimodules
Z_i=S_i⊗DP_{π(i)}. The left support of X'_0 is entirely old, and
its kernels over J' are the i_old U_{0j}⊗DP_j.

## All regular summands and both families

For f_i R the dual graded module starts at P_{π(i)}, a projective
left B-module. Its action is the projection
V_{π(i)}=i_old V_{0,π(i)}⊕S_i→S_i. The cone is i_old V_{0,π(i)}[1]
and one tensor with X kills it: the J' term vanishes by the selector,
and every DP_b term vanishes by the distinct central characters.
The old projective resolution has length four. The [two-degree
dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md)
therefore gives id((f_i R)_R)=5 at each new vertex.

On left input S_l the tensor Z_i is nonzero precisely when l=π(i).
Indeed DP_j⊗_B^L S_l=0 for j≠l by the distinct characters.
For j=l the long exact sequence of i_old L_{s_l}→P_l→S_l gives
Ext²_B(S_l,P_l)=Ext¹_Γ(L_{s_l},L_{s_l})≠0. Thus left tensors
follow the cycle backwards and right tensors follow it forwards.
In particular each Z_i has zero derived tensor square, and the
words around the cycle survive in every length.

For each old a the mixed evaluation summand
Z_i⊗_B^L D(aX'_0) maps to zero. It is nonzero because
aU_{0,π(i)}⊗DP_{π(i)} embeds in aX'_0. It therefore contributes a
shift of S_i to the cone. Following the cycle backwards proves
id((aR)_R)=∞ at each of the five old vertices.

The left M_l retain pd 4+2l because all DP_i⊗_B^L i_old M_l vanish.
For each old reflected right module rH_l and each i, the product
rH_l⊗_B^L X'_0⊗_B^L S_i is nonzero. In the triangle
i_old L_{s_i}→P_i→S_i, the P_i term is H_l⊗_Γ^L V_{0i}=0.
For the first term the kernel over J' contributes

    (H_l⊗_Γ^L U_{0i}) ⊗ₖ (H_{s_i}⊗_Γ^L L_{s_i}).

The other kernels vanish by distinct characters. The first factor
has nonzero degree −3 since H_l⊗^L V_{0i}=0 and
Ext⁴_Γ(T_e,L_l)=D Hom_Γ(L_l,T_e)≠0. The same raising-operator
functional gives this quotient for every l. The second factor has
nonzero degree −4 from the identity of L_{s_i} by old Serre duality.
The J' term is H_l⊗^L J⊗^L L_{s_i}, supported in degrees at least −5.
Thus the kernel contribution in degree −7 survives by the long
exact sequence. Starting with X'_0 and then following Z_i and its
successors on the right gives nonzero derived tensor words of every
length. The inflated-module formula proves pd_R(rH_l)=∞.

## The ideal-graded Cartan matrix

Let P be the permutation matrix with P_{ij}=1 for j=π(i), and let
d and b be the column vectors of d_i and b_i. The old corner block
is D(z)=Q(z)+zu vᵀ with u=Σ_j d_j dim U_{0j}. Here Q(z) is the old
matrix of Γ+zJ and w=(1,−1,1,−1,1)ᵀ. It satisfies det Q=1,
Qw=Qᵀw=v and vᵀw=0. Also wᵀu=0 since the alternating dimension
of T_e is zero. Hence D has determinant one and sends w to v on
both sides. In the full algebra the matrix is

    C(z) = [[ D(z),          v(d+zb)ᵀ ],
            [ z(Pd)vᵀ,       I+zP      ]].

Its Schur complement is I+zP since vᵀw=0. Each root α of
det(I+zP)=1−(−z)^r is simple. For any left kernel vector at α,
write its new part as y. Then Pᵀy=−α⁻¹y, Py=−αy, and its old
part is w dᵀy. Applying C(α⁻¹) to this vector gives zero on the
new rows and v(2dᵀ+α⁻¹bᵀ)y on the old rows. This is zero because
b=2Pᵀd. Thus C(z)⁻¹ C(z⁻¹)ᵀ is Laurent integral: the potential
simple poles cancel at all roots and the determinant polynomial
has unit leading coefficient. Its determinant is a signed power of
z, giving integral Euler classes in the other orientation as well.

For r=2, weights 0 and 1, one has dim B=130, dim J'=260, and the
two kernels contribute 63·17 and 31·33. Hence dim R=2484.

## Canonical implications

All but five primitive right projectives can have finite injective
dimension in this connected construction while the original left
finite dimensions remain unbounded and all their reflected right
witnesses have become infinite. The common failure at the old
vertices is an actual cycle of arbitrary prescribed length.
