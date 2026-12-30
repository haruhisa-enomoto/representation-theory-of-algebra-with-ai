# A one-sided ideal generator and the ordinary36 mirror

Date: 2026-10-10T04:12:25+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.
No QPA computation, enumeration, or GSC counterexample.

There are proper ideals in finite-global-dimension algebras that generate
the perfect category on exactly one side, while the quotient also has
finite global dimension. This note gives an explicit12-dimensional
example with three vertices and its actual quotient-injective mirror.
The latter has dimension36; its corrected regular seeds both survive,
so both regular injective dimensions are infinite. The positive reusable
result is the directional ideal/return construction, not a finite-side
claim for that mirror.

## 1. A general one-sided ideal construction

Let A and A'=A/I₀ be finite-dimensional algebras of finite global
dimension. Assume that I₀ generates the perfect category on both sides.
Let N be any nonzero finite right A'-module, inflated to A. Thus NI₀=0.
Form

    C=[[A,0],[N,k]],
    I=[[I₀,0],[N,0]],
    E=C/I=A'×k.                                                 (1)

This is an actual proper two-sided ideal. Both C and E have finite
global dimension: the diagonal blocks do, and N has finite projective
dimension over A.

Let f select the new k vertex, and let
J:Db(A-mod)→Db(C-mod) be the exact top-inflation functor. Left C-modules
have a top A-module, a bottom vector space, and a structure map
N⊗_A(top)→(bottom). On I that structure map is multiplication NI₀=0.
Consequently its left module decomposition is

    {}_C I = J({}_A I₀) ⊕ (Cf)^(dim_k N).                      (2)

The first term generates J Perf(A); the second is nonzero and generates
the new vertex projective. These two subcategories generate Perf(C),
by the standard top-inflation triangle. Thus I is a left perfect
generator.

As a right C-module, however, I f=0. Right multiplication by f is an
exact functor to complexes of vector spaces. It vanishes on I and on
its entire thick closure, while it does not vanish on the regular C.
Therefore I is not a right perfect generator. Taking opposites gives
the reverse directional example.

This explicitly answers the one-sided ideal-generation question; no
left/right symmetry of that property is available in this method.

## 2. The actual tensor return and its compact right adjoint

Put M=DE, inflated as a right C-module. Then End_C(M)≅E, and the
ordinary quotient-injective mirror is

    R=End_(T(C))(T(C)⊕M).

As in the29-dimensional predecessor, its actual evaluation map is the
canonical injection DE→DC. Thus the return on left C-modules is

    Q=DI⊗_C^L−,       Qʳ=RHom_C(DI,−).                          (3)

Equation (2) makes Q conservative: D(QX)=RHom_C(X,I), and I generates
Perf(C), so vanishing forces X=0.

The right C-action on I factors through the top quotient C→A, and
its underlying right A-module is I₀⊕N. Consequently

    DI=J D(I₀⊕N)

as a left C-module. Since I₀ is a right A-generator, its dual is a
left A-generator. Hence

    thick_C(DI)=J Perf(A),
    ker Qʳ=ker Jʳ=ν_C thick(Cf).                                (4)

The last equality is the standard Serre transport of ker(a)=thick(Cf),
where a is top restriction and a⊣J. In particular this kernel is
nonzero and Qʳ is not conservative.

The maps controlling iteration can also be identified. Put

    Q₀=DI₀⊗_A^L−.

Apply Q to the actual top-inflation triangle

    Cf⊗_k N⊗_A^L X → Ca⊗_A^L X → JX.

The first resulting map on top components is

    DN⊗_k N → DI₀.

It is strictly zero: it is dual to multiplication NI₀=0. Thus there
is an isomorphism of actual return functors

    QJ≅JL,
    L=Q₀ ⊕ (DN⊗_k N⊗_A^L−)[1].                              (5)

The two-sided generator assumption on I₀ makes Q₀ and Q₀ʳ conservative.
In particular Lʳ is conservative, since it has Q₀ʳ as a direct summand.
Taking right adjoints of (5) gives

    JʳQʳ≅LʳJʳ.

Together with (4), this proves the full kernel-filtration statement

    ker((Qʳ)ⁿ)=ker Jʳ       for every n≥1.                       (6)

Indeed vanishing of (Qʳ)ⁿX forces (Lʳ)ⁿJʳX=0 and then JʳX=0;
the converse follows already from (4). The directional return is
therefore genuine, but its nonconservative side has only lifetime1.
This conclusion depends on the actual zero coupling NI₀, not merely
on classes or dimensions.

## 3. The explicit12-dimensional base

Take A=A10 and I₀ from the [29-dimensional construction](2026-10-10-040301-ordinary29-quotient-injective-mirror-has-two-infinite-sides.md). In traversal order,

    a₁,a₂:U→V, b₁,b₂:V→U,       bⱼaᵢ=0,
    A'=A/(a₂,b₁,b₂),
    N=S_U.

The preceding note proves

    (I₀)_A=P_V⊕S_U⁴,
    {}_A I₀=(Ae_V)²⊕S_U,

and hence two-sided generation. The module N is annihilated by I₀.
Thus (1) gives

    dim C=12,       dim I=8,       E=A'×k,       dim E=4.

For an ordinary quiver presentation of C, add a new vertex f and an
arrow n:f→U to the displayed A10 quiver, with the additional relations

    n a₁=n a₂=0.

These express the actual right module N=S_U. There are no other new
paths. The construction has three vertices and finite global dimension
(in fact at most2, using pd_A S_U=1).

The right injective generator DE has three summands: the earlier
X of dimension vector(1,1,0), S_U of dimension vector(1,0,0), and
the new simple S_f of dimension vector(0,0,1). Hence the resulting
ordinary mirror has

    dim R=2·12+2·4+4=36

and six simple modules. All data are defined over every field.

## 4. The corrected ordinary-realization seeds

Distinguish the mirror's triangular base from C:

    B=[[C,0],[DE,E]].

Let a_C be its top restriction and J_C its right adjoint. Canonical
claim20 gives the complete regular tests

    id(R_R)<∞ ⇔ QⁿW=0 for some n,
       W=a_Cν_B²(Bf_E),

    id({}_R R)<∞ ⇔ (Qʳ)ⁿZ=0 for some n,
       Z=J_Cʳν_B⁻¹(Bf_E)=ν_Ca_Cν_B⁻²(Bf_E).                   (7)

Here f_E selects all three E projectives. Since Q is conservative,
the first test is precisely W=0. By (6), the second test is precisely
JʳZ=0 (including the trivial case Z=0), where J is the A-to-C
inflation from sections1–2. It is important that these are the
corrected seeds in (7), rather than an unshifted bottom projective.

## 5. Exact classes deciding both seeds

Use left projective coordinates. On C, in order(U,V,f), the Euler
matrix and Serre matrix are

    H_C=[[5,2,0],
         [2,1,0],
         [1,0,1]],

    S_C=H_C⁻¹H_Cᵗ
       =[[ 1,0, 1],
         [ 0,1,−2],
         [−1,0, 0]].                                          (8)

On B use order(U,V,f; f_X,f_S,f_new). The lower-left block lists
the three dimension vectors of DE and the lower-right block is E
in this summand order. Hence

    H_B=[[5,2,0,0,0,0],
         [2,1,0,0,0,0],
         [1,0,1,0,0,0],
         [1,1,0,1,0,0],
         [1,0,0,1,1,0],
         [0,0,1,0,0,1]].                                       (9)

The Serre matrices S_B=H_B⁻¹H_Bᵗ and its inverse are

    S_B=[[ 1, 0, 1,−1, 1,0],
         [ 0, 1,−2, 3,−2,0],
         [−1, 0, 0, 1,−1,1],
         [−1,−1, 1,−1, 2,0],
         [ 0, 1,−2, 2,−2,0],
         [ 1, 0, 0,−1, 1,0]],

    S_B⁻¹=[[−1, 1,0,−1,−2, 1],
           [ 4,−2,0, 2, 5,−2],
           [ 1, 0,0, 0, 0,−1],
           [ 0, 1,0, 0,−1, 0],
           [ 1, 0,0, 1, 1, 0],
           [ 0, 0,1, 0, 0, 1]].                              (10)

Top restriction a_C selects the first three coordinates. Squaring
the matrices and selecting the last three columns gives

    a_C S_B² |_E = [[ 3,−4, 1],
                    [−6,10,−2],
                    [−3, 4, 0]],

    a_C S_B⁻²|_E = [[ 1,  6,−2],
                    [−3,−15, 6],
                    [−1, −2, 0]].                            (11)

Summing the first matrix's columns gives

    [W]=(0,2,1)≠0.                                            (12)

Summing the second and applying S_C gives the corrected opposite
seed class

    [Z]=S_C(5,−12,−3)=(2,−6,−5).

For the A-to-C inclusion J, the right adjoint satisfies
Jʳ=ν_A a_Aν_C⁻¹. The A10 Serre action is the identity on K0
because its projective Euler matrix is symmetric. Therefore

    (Jʳ)_* = [[0,0,−1],
               [2,1, 2]],
    [JʳZ]=(5,−12)≠0.                                          (13)

These computations are integer path/Hom arithmetic in the explicitly
specified projective bases. They certify nonzero actual objects; no
numerical zero is being promoted to an object-level vanishing.

## 6. Conclusion and the changed construction boundary

Equation (12) and conservativity of Q show that no Q power kills W.
Equation (13), conservativity of Lʳ, and (6) show that no Qʳ power
kills Z. The complete criteria (7) therefore give

    id(R_R)=∞,       id({}_R R)=∞

for the explicit ordinary36-dimensional mirror over every field.

The general family (1) remains a useful positive construction of
one-sided perfect ideal generation. It proves that directional ideal
generation itself is possible and must not be discarded by a presumed
symmetry principle. In this concrete lift, however, the additional
coupling vanishes because NI₀=0, exposing the conservative Q₀ʳ summand
in (5). A finite opposite regular side must change the seed or this
coupling so that the surviving JʳZ component is removed. Simply
using the one-sided ideal property does not control that seed.

## Canonical implications

Proper ideals can generate on exactly one side even when both algebra
and quotient have finite global dimension. The displayed triangular
construction has conservative Q but nonconservative Qʳ, whose kernels
stabilize at1. Its explicit36-dimensional mirror still has two infinite
regular dimensions; the surviving corrected seed must be changed.
