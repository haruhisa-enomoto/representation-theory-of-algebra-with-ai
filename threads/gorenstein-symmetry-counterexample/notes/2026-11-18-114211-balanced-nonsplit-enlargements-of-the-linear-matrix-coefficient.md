# Balanced nonsplit enlargements of the linear matrix coefficient

Date: 2026-11-18T11:42:11+09:00
Agent: Codex /root
Status: proved/agent for the construction and stated obstructions, without independent audit or owner check.

The following 1104-dimensional split basic algebras over ℚ have five
simple modules and ideal-graded Cartan determinant one. The correction
has cohomology of dimension m+2 in each of two degrees on M_m, and
the reflected endpoint H₀ still proves infinite right regular injective
dimension. No nonzero bimodule direct summand lying in the added
kernel splits off the ideal. In one configuration a third extension
nevertheless proves infinite left regular injective dimension.

## Enlarging the Tor without splitting off a coefficient

Use the [four-dimensional matrix module T₂](2026-11-18-113803-two-borel-weights-and-a-matrix-coefficient-with-linearly-growing-cohomology.md), writing T=T₂.
Let K=Tor₁(J,T). The old right-projective bimodule presentation,
tensored with T, gives an exact sequence of left modules

    0 → K → I₀⁴ → P → 0,       dim K=(4,20,40,36,12)ᵀ,
                                dim P=(0,0,0,4,8)ᵀ.

Here I₀ is the indecomposable injective at old vertex zero. Indeed
the term Q tensored with T consists of four copies of the left module
with row i equal to E_{5−i}, after removing alternating row signs.
Multiplication into E₅ gives the perfect pairings with E_i. In the
normal form α+βs, a nonzero β pairs with a complementary exterior
form and a nonzero pure α pairs with a complementary form times s.
This identifies the module with I₀. The module P is the old F term
tensored with T. In its row three, P₃ is the four-dimensional space
of b-generators k²⊗T₃. We denote the epimorphism I₀⁴→P by π.

For a nonzero semisimple direction D in sl₂ conjugate to H, take
two modules with top k at row three. In the first, restrict the
exterior arrows to the two directions D and the central t, and
adjoin s as a third independent exterior generator. In the second
restrict to D alone and adjoin s as a second exterior generator.
Concretely these are the regular exterior algebras on their indicated
generators, with left wedge action and downward grading from vertex
three. The differential d₀ restricts to zero on the abelian directions,
so their arrows satisfy the Γ relations. Write them as V₃(D) and
V₂(D), with dimension vectors (1,3,3,1,0) and (0,1,2,1,0).

Choose eight V₃ and four V₂ at twelve distinct directions, none
proportional. Write V for their sum. They are indecomposable with
endomorphism ring k and have zero Hom between different summands.
An ordinary map is fixed by its top scalar. A nonzero scalar requires
all exterior linear forms annihilating the source top to annihilate
the target top, which fails for different directions in either
order. Also RHom(N(W),V)=0 for every finite g-module W, by
contraction with the formal s-coordinate in the old cochain complex.
The cochain differential is exterior multiplication by s minus
the source actions times their respective exterior forms; none
of the latter uses this independent coordinate.

For each summand V_i choose a map g_i:V_i→P through its one-dimensional
top at vertex three, with image vector γ_i in P₃. A map from a V₂
to I₀⁴ is zero by injectivity and (V₂)₀=0. For V₃ at D=H the possible
images of a lift at its top in E₂⊗k⁴ are exactly ef⊗k⁴. Indeed e,f
annihilate the top and the normal forms force their common
annihilator in E₂ to be k ef. Its image in P₃ under π is, up to sign,

    (D_e⊗T_f − D_f⊗T_e)(k²⊗k²)
       = span(e₁⊗e₁, e₂⊗e₂).

Here e₁,e₂ denote the coordinate basis, and the equality uses the
matrices of T. For D conjugate to H the excluded plane is its
transport under the action on the return coefficient and its dual.
Choose γ_i outside this plane for each V₃ and nonzero for each V₂.
For instance transport e₁⊗e₂ for the V₃ modules.

Let U be the pullback of π along g=⊕g_i. This gives
0→K→U→V→0. Its extension class is nonzero on every summand of V
by the lifting calculation. The ensuing map K→U is injective and
dim U=12v, where v=(1,4,6,4,1)ᵀ. Push out the universal extension
along this injection to obtain

    0 → U⊗D T → X → J → 0.

Its class is K→U under the tensor–Hom adjunction. Let R=Γ⋉X.
It has dimension 336+192·4=1104. Its ideal-graded Cartan matrix is
C₀(y)+12y v (dim T)ᵀ. Since C₀(y)⁻¹v=(1,−1,1,−1,1)ᵀ, whose
product with dim T is zero, its determinant is one.

No nonzero direct summand of U⊗D T splits off X. Since End(T)=k,
a bimodule projection on this kernel comes from a projection on U.
If a nonzero summand split off X, the induced extension class on
it would be zero, so the corresponding projection on U would kill
K. That would split a nonzero summand of V in U. Every idempotent
on V selects a subset of its twelve summands, and none of their
extension classes vanishes.

The right derived tensor kills H₀. Indeed H₀⊗^L K=0 by the old
factor J and H₀⊗^L V=0 by old Serre duality and contraction with s.
Thus H₀⊗^L U=0, and H₀⊗^L J=0 as well. Ordinary right powers still
surject onto H₀, giving id(R_R)=∞ by the
[regular comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md). All old two-sided-annihilated Lie
inputs are invisible to the right coefficient, and the corrected
left tensor term on M_m is U tensored with two field spaces of
dimension m+2. The [sublinear obstruction](2026-11-18-113803-sublinear-changes-cannot-repair-the-regular-resolution-along-a-growing-family.md) therefore leaves
room for a finite left side here.

## A column test for the left regular module

More generally, suppose X is the pushout for any φ:K→U and T is
supported at old vertices 3,4. For a=0,1,2 put P_a=J e_a. The left
regular summand R e_a has graded dual starting with D P_a as a right
module, since X e_a=P_a. If D T survives all right tensor powers,
finite id(_R R) requires injectivity in all degrees of

    Extʲ_Γ(U,P_a) → Extʲ_Γ(K,P_a).                              (1)

In fact the connecting map of the triangle for D P_a⊗^L X factors
through (D P_a⊗^L K)[1]⊗D T and then the map induced by φ. A
proper cohomology cokernel of D P_a⊗^L K→D P_a⊗^L U splits over
the field. Its tensor with D T is a summand of D P_a⊗^L X supported
on the added coefficient. The regular evaluation to D(Γ e_a)
kills that summand because (U⊗D T)e_a=0. A shift of D T therefore
splits from the regular cone. Field duality gives (1), and the
[regular dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md)
proves the implication.

Here D T does survive all powers of X. The epimorphism
H⁰(Xⁿ⊗^L M_n)→M₀ followed by a nonzero M₀→T detects their tensor
with D T. The last map exists since Hom(M₀,T) has dimension two.

## Third extensions at a shared nilpotent direction

Take D_i=H−2i E for i=1,…,12, using the first eight directions for
V₃. They are distinct conjugates of H. The exterior f-arrow vanishes
on every V_i. Let B be the cyclic module starting at vertex three
obtained from E by imposing f=0 on its generator, truncating below
vertex zero. Thus B maps by the top quotient to each V_i.

The module P₀=J e₀ has two dimensions at vertices 1 and 0, with
maps D_e,D_f,D_h,I,0 on its top. This is immediate from the left
action on w₁ in the source presentation. The module B has a linear
projective resolution with one projective at each successive vertex
from three to zero, whose maps are given by f. More generally each
V_i is obtained by killing a space A_i of two or three independent
exterior one-forms on the generator. Its resolution has
Γ e_{3−j}⊗Symʲ A_i at stage j=0,…,3, with the usual symmetric-power
differential in the killed exterior generators. Indeed E is free
as a right exterior module by the normal forms Λ⊕sΛ. Induction from
the ordinary exterior Koszul resolution, followed by the vertex
truncation, gives the displayed exact complexes.

It follows that Ext³(B,P₀)=coker D_f is one-dimensional. The pullback
Ext³(V_i,P₀)→Ext³(B,P₀) is surjective. In the last cochain group
it restricts a homogeneous cubic on A_i to the line k f, which is
surjective and commutes with the preceding differential. Consequently

    Ext³(V,P₀) → ⊕_i Ext³(B,P₀) ≅ k¹²

is surjective. By contrast the image of the connecting map
Ext²(K,P₀)→Ext³(V,P₀) has rank at most four after this restriction.
It factors through Ext³(P,P₀) by the pullback description of U.
All the maps B→V_i→P factor through the same top quotient B→S₃ and
are parametrized by γ_i in the four-dimensional space P₃. Evaluating
any fixed class on them therefore gives at most a four-dimensional
space of functions of i. Thus some nonzero class in Ext³(V,P₀)
survives in the kernel of (1) at a=0, j=3. The left regular
injective dimension is infinite for every admissible choice of the
twelve γ_i in this configuration.

The repeated-direction calculation uses a common nilpotent f. A
second specified configuration takes D_i=g_i H g_i⁻¹ with columns
(1,2i)ᵀ and (1,2i+1)ᵀ for g_i. These twelve matrices have pairwise
disjoint eigenlines. Use the transported e₁⊗e₂ for V₃ and a basis
of P₃ for the four V₂. All statements through (1) still apply. The
common f used above is absent, but a single two-form summand gives a
different obstruction for this configuration and every choice of its
directions.

## A single two-form summand

Work over an algebraic closure and conjugate its direction to H.
The forms annihilating the top of V₂(H) are spanned by e,f,z.
For a killed exterior form x let B_x be the cyclic module at row
three with the single relation x. If D_x is singular and γ_i lies
in xP₄, the map B_x→V_i→P factors through Γ e₄. Indeed choose a
row-four vector with x-image γ_i. The inclusion B_x→Γ e₄ sends
the top generator to x and is injective since E is free as a right
module over the exterior algebra on x. All pulled-back positive
extensions from P then vanish. But Ext³(B_x,P₀)=coker D_x≠0 and
Ext³(V_i,P₀) surjects onto it by restriction of cubics to x.
This contradicts (1) in degree three.

For any vector γ_i, such an x exists. In the coordinate basis set

    x=u² e+v² f+2uv z,         (u:v)∈ℙ¹.

Then D_x=2(u,v)ᵀ(v,u), and T_x=2(v,−u)ᵀ(u,−v). The two blocks
of x:P₄→P₃ have images im D_x⊗k² and k²⊗im T_x, respectively,
by the old F presentation. Identifying γ_i with a two-by-two
matrix, it lies in their sum precisely if

    (−v,u) γ_i (u,v)ᵀ=0.

This homogeneous quadratic has a projective zero, also when it
is identically zero. At that point D_x has rank one. Finite
projective dimension of the dual regular summand would ascend
under field extension, so the obstruction proves infinite left
regular dimension over ℚ. In particular splitting the twelve
eigenline pairs apart changes the responsible extensions while
leaving both regular dimensions infinite.

## Canonical implications

An ordinary nonsplit ideal on the original five vertices can reach
linear multiplicity on M_m and graded determinant one simultaneously,
with no split kernel coefficient and a proved infinite right side.
An annihilating nilpotent form common to twelve attachments exhibits
a failure at the old vertex zero. On the full family every two-form
summand supplies a singular exterior form through which its own map
factors. A third extension again puts a copy of D T in the regular
cone, even for pairwise disjoint eigenlines.
