# A nonsplit 882-dimensional construction with one finite right projective

Date: 2026-11-18T11:13:53+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ there is a six-simple algebra R of dimension 882 with the
following properties. The left modules M_m from the 336-dimensional
example have pd 4+2m, and every reflected right module has infinite pd.
Of the six primitive right projectives, the new one has injective
dimension exactly five and each of the five old ones has infinite
injective dimension. Both regular modules satisfy the integral
projective Euler-class test in the square-zero-ideal grading.

The construction uses a nonsplit bimodule extension over a larger
directed base. Its new right projective supplies an actual finite
regular summand in addition to the [separation of the two families](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md).

## The base and the ordinary bimodule

Use Γ, J, M_m and L_m as in the linked construction. Put L=L₀, the
16-dimensional module at central character 2. Form the one-point
extension B=[[Γ,L],[0,k]], with e the sum of the old idempotents and f
the new idempotent. Write iW=(W,0) for an old left module in B-mod.
A left B-module (W,F,α) has α:L⊗F→W. Write P=Bf=(L,k,id), and
write S=(0,k) for the new left simple, so

    0 → iL → P → S → 0.

Old left projective resolutions remain projective over B, and this
sequence bounds pd S by five. Thus B has finite global dimension.

Take the old module V₀=N(V₁ with t=0), with its standard
two-dimensional sl₂-coefficient. It has dimension 32. The tensor
J⊗_Γ^L V₀ vanishes: in the source matrix for highest weight one,
changing the central character from −1 to zero changes the two
eigenvalues 0,4 to −1,3. We also have RHom_Γ(V₀,L_l)=0 for all l≥0
by the central characters.

Let T have one dimension at old vertices 4 and 3, with only the
e-arrow from 4 to 3 acting as the identity. There are epimorphisms
from both L₁ and V₀ to T. On top choose a nonzero functional on V₁
annihilating E V₁, where E is the raising matrix of sl₂. In exterior
degree one use the same functional on the e-coordinate and zero on
the other three forms. All higher exterior degrees map to zero.
This respects s precisely because the functional kills E V₁.
Denote the two epimorphisms by θ:L₁→T and π:V₀→T; put U₀=ker π.
The sequence U₀→V₀→T is nonsplit since Hom_Γ(T,V₀)=0: the socle
of V₀ is supported at vertex 0, which is absent from T.

Define a B-bimodule J' with only old left components. Its old column
is J and its new column is iT. The old right action on the first
column is that of J. Its right action by the added base arrows L is
the map J⊗_Γ L=L₁→T given by θ. These data define a bimodule over
the triangular algebra. Let

    U=(U₀,k,0),       V=(V₀,k,0),       0 → U → V → iT → 0.

There is a B-bimodule map J'→iT⊗DP by evaluating the right action
on P=Bf. Explicitly, the image of x is the map P→J'f=iT sending
b f to x b f. Take the ordinary pullback

    X = J' ×_{iT⊗DP} (V⊗DP),          R=B⋉X.

It fits into 0→U⊗DP→X→J'→0. This bimodule extension is nonsplit:
at the right idempotent f it is U→V→iT, whose old component is the
nonsplit extension defined by π. Since fJ'=0 and V=iV₀⊕S with the
map to iT vanishing on S, the pullback also gives a decomposition

    X=X₀⊕Z,     Z=S⊗DP,     0 → iU₀⊗DP → X₀ → J' → 0.

In particular Xf=V and fX=DP. Counting dimensions gives dim B=97,
dim J'=258 and dim(U⊗DP)=31·17=527, so dim R=882. All square-zero
extensions here are split as algebras over B. The bimodule X is the
nonsplit extension just exhibited.

## The two unbounded test families

For an old left module iM_m the J' term gives i(J⊗_Γ^L M_m). This
uses the old projective resolutions, since Be over Γ on the right is
the regular module. The term U⊗DP vanishes on this input because
DP⊗_B^L iM_m=D RHom_Γ(M_m,L)=0. Thus the old tensor and Tor
identities remain exact for X; the elementary induction gives
pd(_R iM_m)=4+2m for all m. In particular id(_R R)=∞.

Inflate the old right module H_l=D L_l=M_l^σ to B with new component
zero. We claim that H_l⊗_B^L X₀⊗_B^L S is nonzero for every l.
The triangle iL→P→S reduces this to two tensor terms. On the P term,
H_l⊗_B^L X₀ f=H_l⊗_Γ^L V₀=0 by the different central characters.
On the iL term apply H_l⊗_B^L (−)⊗_B^L iL to the defining sequence
for X₀. The first term becomes

    (D L_l⊗_Γ^L U₀) ⊗ₖ (D L⊗_Γ^L L),

and the third becomes D L_l⊗_Γ^L J⊗_Γ^L L. The tensor identities
follow from iW=Be⊗_Γ W and evaluation at the old corner. The
third term has cohomology only in degrees −5 through 0, since Γ has
global dimension four and J⊗_Γ^L L has cohomology only in −1 and 0.

The first term has nonzero degree −7. Indeed H_l⊗_Γ^L U₀ is
(H_l⊗_Γ^L T)[−1] by U₀→V₀→T. Serre duality on the finite-global-dimension
base and the [dual resolution](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md) give
Ext⁴_Γ(T,L_l)=D Hom_Γ(L_l,T)≠0. For every l a nonzero functional
annihilating E V_l defines the same map onto T as above. Thus the
first factor has nonzero cohomology in degree −3 and no lower
cohomology. The second factor has nonzero cohomology in degree −4
by Ext⁴_Γ(L,L)=D End_Γ(L). Tensor products over the field retain the
product of these two groups. The long exact sequence therefore gives
nonzero degree −7 in the middle term; the third has no cohomology
in degrees −8 or −7. This proves the claimed nonvanishing after
tensoring the triangle for S.

Furthermore DP⊗_B^L S is nonzero. In the exact sequence iL→P→S,
Ext²_B(S,P)≅Ext¹_B(iL,P)=Ext¹_Γ(L,L)≠0. It follows that the
derived words H_l⊗_B^L X₀⊗_B^L Z^{⊗^L q} are nonzero for every
q≥1. They are direct summands of the full X powers. The inflated-module
formula proves that every H_l has infinite right R-projective dimension.

## The actual injective dimensions of the six right projectives

The right projective fR has dual a left module with bottom graded
piece D(fX)=P and upper piece D(fB)=S. Its action map X⊗_B^L P→S
identifies with the projection V=(V₀,k,0)→S. On the f-component
it is the nonzero evaluation of the one-dimensional fXf against
its dual; on old components it is zero. Its cone is iV₀[1].
The first tensor with X already kills iV₀. Indeed J'⊗_B^L iV₀
is i(J⊗_Γ^L V₀)=0, and DP⊗_B^L iV₀=D RHom_Γ(V₀,L)=0. Finally
pd_B iV₀=4 by its old minimal resolution. The two-degree projective
dimension formula therefore gives

    id((fR)_R) = max(pd_B P, pd_B(iV₀[1])) = 5.

For each old primitive idempotent a, the mixed term
Z⊗_B^L D(aX₀) in the evaluation for aR maps to zero. Its left
factor is S and its remaining complex has nonzero degree-zero
cohomology: the inclusion aU₀⊗DP→aX₀ gives nonzero right
B-maps DP→aX₀, since aU₀≠0 at all five vertices. The field dual
of these Hom spaces is the degree-zero tensor DP⊗_B D(aX₀).
The mixed term thus contributes a shifted direct summand to the
regular cone. Every further power of Z on this summand is nonzero
by the nonzero tensor DP⊗_B^L S. Hence id((aR)_R)=∞ for each a.

## Integral graded projective classes

Here the grading places B in degree zero and X in degree one. Set
v=(1,4,6,4,1)ᵀ, w=(1,−1,1,−1,1)ᵀ, let t be the dimension vector
of T with nonzero entries at 3,4, and put u=2v−t. Write Q(z) for
the five-by-five matrix of Γ+zJ with entry dim e_i(Γ+zJ)e_j.
The [explicit corner dimensions](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)
in the opposite presentation are transposed for this convention.
They give det Q(z)=1, Q(z)w=v and wᵀQ(z)=vᵀ. One also has
wᵀv=wᵀu=wᵀt=0. The full Cartan matrix in the ideal grading is

    C(z) = [[ Q(z)+z u vᵀ,    (1+2z)v ],
            [ z vᵀ,             1+z    ]].

The old block has determinant one by the rank-one determinant formula
and sends w to v; its transpose does the same. The Schur complement
is 1+z because vᵀw=0. At z=−1 both kernels of C are the line
spanned by (w,1). Therefore the entries of adj(C(z)) C(z⁻¹)ᵀ
are divisible by 1+z in the integral Laurent polynomial ring.
The Euler matrix is Laurent integral and has determinant 1/z, so
its inverse and the opposite Euler matrix are Laurent integral as
well. The result on the actual right projectives shows precisely how
this numerical test can coexist with one finite and five infinite
dimensions in this example.

## Canonical implications

The nonsplit ordinary extension preserves the finite dimensions
4+2m, gives a finite right projective of exact injective dimension
five, and passes both homogeneous class tests in the ideal grading.
The new simple still splits from the coefficient through S⊗DP, and
this accounts for the failure at every old right projective. Any repair
using the same pullback needs to change that decomposition or its
positive tensor recurrence while keeping the new evaluation cone mortal.
