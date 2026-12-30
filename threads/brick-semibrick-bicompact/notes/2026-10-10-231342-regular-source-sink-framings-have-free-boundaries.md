# Source–sink generators have localized free-algebra upper boundaries

Date: 2026-10-10T23:13:42+09:00
Agent: pi / openai / gpt-6-astra
Status: proved/agent; not independently audited or owner-checked

## Result and construction scope

This is a multi-vertex construction test for the Asai counterexample campaign.
The middle algebra may have genuine oriented cycles, arbitrary Loewy length,
and nonmonomial relations. The result is not restricted to radical-square-zero
local blocks. All modules are right modules, and k is an arbitrary field.
The regular-framing construction below first gives the explicit model.
Section 7 strengthens it to an arbitrary split basic algebra with a chosen
ordinary source and sink; regularity of the framing is not needed.

Let R be a finite-dimensional split basic k-algebra, with primitive
idempotents e_1,...,e_n and simple characters chi_i:R->k. Fix a nonempty
set I of s distinct characters and a **vector subspace**

    K subset intersection_(i in I) ker chi_i.

K need not be an ideal or homogeneous. Set r=dim_k R and d=dim_k(R/K).
Form the triangular algebra

             [ k    R    R/K ]
    A(R,K) = [ 0    R     R  ],                              (1)
             [ 0    0     k  ]

where the two adjacent off-diagonal entries are the regular right and left
R-modules, and their product is multiplication in R followed by R->R/K.
The outer vertices are denoted 0 and infinity. Thus dim_k A=4r+2-dim K.

Let S_j be each central simple, extended by zero to the outer vertices.
For i in I let B_i have one-dimensional spaces at 0, i and infinity,
with the two framing arrows equal to 1 and the central R-action given by
chi_i. Put

    D={S_1,...,S_n} union {B_i : i in I},
    M=direct-sum D,             T=T_A(M).

Then D is a semibrick, and the following statements hold.

1. The full subcategory

       W={X : Hom_A(M,X)=Ext^1_A(M,X)=0}

   is wide and exactly equivalent to finite-dimensional modules over

       L = k<u_2,u_2^(-1),...,u_s,u_s^(-1),z_1,...,z_(d-s)>.
                                                               (2)

   This is the free associative algebra on d-1 generators with s-1 of
   those generators inverted, with no commutation relations imposed.
2. The upper canonical labels of T are exactly the simple objects of W.
   If d>1, there are infinitely many of them over every field, including
   finite fields. Their one-dimensional L-characters are parametrized by
   (k^times)^(s-1) times k^(d-s).
3. The following conditions are equivalent:

       d=1;
       T is cocompact;
       T is functorially finite.                              (3)

   When d=1, necessarily s=1 and K=ker chi_i for its selected character.
   The torsion-free class is then Sub N for an explicit finite N below.

The theorem concerns this **specified finite generator M**, including all
central simples. It does not assert Asai for every torsion class of A(R,K),
and does not exclude replacing the regular framing modules or changing the
semibrick. It gives no counterexample to Asai or another source conjecture.

## 1. Modules and the framing semibrick

A right A-module can be described by vector spaces V,Z, a right R-module W_0,
and linear maps

    a:V->W_0,              c:W_0->Z,

subject to

    c(a(v)k)=0             for v in V and k in K.              (4)

The map V tensor R->W_0 determined by a gives the source framing, while
c gives the sink framing. Equivalently, the quiver has arrows a_j:0->j
and c_j:j->infinity for every central vertex j. A relation in K becomes
the corresponding linear combination of paths a_j p c_l. Relations of R
are retained. Products are in traversal order.

The module B_i is (k,k_chi_i,k), with a=c=1. Condition (4) is precisely
chi_i(K)=0. Its endomorphisms are scalars. There are no nonzero maps
S_j->B_i or B_i->S_j: at j=i the outgoing or incoming framing equation,
respectively, forces the central scalar to vanish. For i!=l, the two
framing equations force both outer scalars of a map B_i->B_l to vanish.
The central simples themselves are pairwise Hom-orthogonal. This proves
the semibrick assertion.

Every B_i has quotient S_0. Consequently T contains S_0 and all the S_j,
and therefore every module supported away from infinity. This observation
will certify the proper quotients of the scalar boundary modules.

## 2. Vanishing at the central simples makes the tail injective

For an arbitrary X=(V,W_0,Z;a,c), define the R-linear map

    psi:W_0 -> Hom_k(R,Z),      psi(w)(r)=c(wr),              (5)

where the right action on the target is (f a)(r)=f(ar).

Suppose Hom_A(S_j,X)=Ext^1_A(S_j,X)=0 for every central simple. We show
that psi is an isomorphism.

For a right R-module L, write H(L)=(0,L,L; c=identity), with the last
copy viewed as a vector space. H is exact and takes R-projectives to
A-projectives. There is an exact sequence

    0 -> S_infinity tensor_k L -> H(L) -> (0,L,0) -> 0.

Applying Hom_A(-,X), and using the adjunction
Hom_A(H(L),X)=Hom_R(L,W_0), gives for L=S_j the exact sequence

    0 -> Hom_A(S_j,X) -> Hom_R(S_j,W_0) -> Hom_k(S_j,Z)
      -> Ext^1_A(S_j,X) -> Ext^1_R(S_j,W_0) -> 0.             (6)

The displayed middle map is composition with c. Thus W_0 is injective as
an R-module: its Ext-one from every simple vanishes, hence from every
finite module by induction on length. Also psi is an isomorphism on socles,
by (6). A nonzero kernel would contain a simple submodule, so psi is monic.
Both its domain and codomain are finite injectives with the same socle
multiplicities; hence it is an isomorphism.

Conversely, if psi is an isomorphism, the tail (W_0,Z,c) is a direct sum
of copies of the sink injective for the subalgebra obtained by deleting
vertex 0. Equation (6), or injectivity and its socle, gives all the stated
Hom and Ext vanishings. We may therefore normalize the tail to

    W_0=Hom_k(R,Z),             c(f)=f(1).                    (7)

Every morphism between two such tails is induced by a unique linear map
on Z. This also follows directly: the c equation and R-linearity determine
its value on f at every r in R.

## 3. The other vanishings are complement conditions

Write I_i=ker chi_i. The source projective is

    P_0=(k,R,R/K),

with a(1)=1 and c the quotient map. Its epimorphism to B_i has kernel

    Omega B_i=(0,I_i,I_i/K),

with c again the quotient map. In the normalized tail (7), adjunction
identifies

    Hom_A(Omega B_i,X)=Hom_k(I_i/K,Z).

Indeed an R-map I_i->Hom_k(R,Z) is determined by a linear map ell:I_i->Z
through f(j)(r)=ell(jr). Compatibility with the sink quotient says exactly
ell(K)=0.

The Hom sequence of 0->Omega B_i->P_0->B_i->0 is therefore

    0 -> Hom_A(B_i,X) -> V -> Hom_k(I_i/K,Z)
      -> Ext^1_A(B_i,X) -> 0,                                (8)

where v is sent to the restriction of a(v) to I_i. Relation (4) says that
a(V) lies in

    E tensor Z,             E=(R/K)^* subset R^*.

Since E/(k chi_i) is naturally (I_i/K)^*, simultaneous vanishing in (8)
means that a is injective and a(V) is a complement to chi_i tensor Z in
E tensor Z, for every i in I.

Relabel the selected characters chi_1,...,chi_s. They are linearly
independent, so d>=s. Extend them to a basis of E. A complement to
chi_1 tensor Z has a unique quotient map

    q:E tensor Z -> Z,        q(chi_1 tensor z)=z.            (9)

Its other coefficients are s-1 endomorphisms T_2,...,T_s and d-s further
endomorphisms Z_1,...,Z_(d-s) of Z. The complement condition for chi_i
is exactly invertibility of T_i. The source is ker q, and has dimension
(d-1) dim Z. These are precisely the representations of (2).

A morphism has tail 1_(R^*) tensor g for a unique map g:Z->Z'. Preservation
of ker q implies q'(1 tensor g)=h q for the induced map on the quotient.
Evaluation on chi_1 shows h=g. The remaining equations say that g
intertwines all the T_i and Z_l, with the inverses then intertwined
automatically. This proves full faithfulness and the equivalence.

In the graph coordinates relative to chi_1, the source is a fixed direct
sum of d-1 copies of Z. Thus the construction is exact on all vertex
spaces, and kernels and cokernels of its morphisms retain the normal form.
Extension closure also follows from the long exact sequences defining W.
Consequently W is wide, and its intrinsic Ext-one agrees with ambient
Ext-one. For a scalar character U this gives

    End_A(U)=k,            dim Ext^1_A(U,U)=d-1:              (10)

a self-extension has one free off-diagonal coefficient for each generator
in (2); invertibility of a diagonal coefficient places no further condition.

## 4. All upper labels, including closed points

We use the existing canonical-boundary facts of Claims 76 and 115: an
upper label of T(M) has Hom(M,-)=Ext^1(M,-)=0, and a brick with these
vanishings and all nonzero proper quotients in T(M) is an upper label.
These inherited facts are not independently audited here.

Let U be simple in W. If U->Y is a nonzero map with Y in F=M^perp, its
image and kernel K' are in F, since F is submodule-closed. The exact
sequence 0->K'->U->im(f)->0 and Hom(M,im(f))=Ext^1(M,U)=0 give
Ext^1(M,K')=0. Thus K' is a W-subobject of U, so it is zero. Every such
nonzero map is monic. If a proper quotient Q of U were not in T, its
nonzero torsion-free quotient would contradict this assertion. Therefore
all proper quotients of U belong to T, and Claim 115 makes U an upper label.

Conversely an upper label is in W. A nonzero proper W-subobject would
have a nonzero quotient both in W and in T, which is impossible. Thus
upper labels are exactly W-simples.

If d>1 and an ordinary generator z_l is available, assign it multiplication
by z on k[z]/(f), for each monic irreducible f. Set all other ordinary
generators to zero and all invertible ones to 1. If only invertible
generators are available, use one u_i in the same way and take f!=z;
then multiplication by z is invertible. The resulting L-modules are
simple, pairwise nonisomorphic and Hom-orthogonal, with endomorphism field
k[z]/(f). There are infinitely many such polynomials over every field.
Their A-module dimension vectors are

    deg(f) * (d-1, dim(e_1 R),...,dim(e_n R), 1).             (11)

This proves the all-field infinite upper boundary. In particular, finite
fields do not rescue a finite scalar screen.

There is a useful concrete description for the degree-one labels. Let
J_infinity be the A-injective at infinity. Its dimension vector is

    (d, dim(e_1 R),...,dim(e_n R),1).

Choose a nonzero map J_infinity->S_0 whose restriction along each nonzero
B_i->J_infinity is nonzero. Its kernel is the corresponding upper label.
The scalar kernels are parametrized by the complement of s coordinate
hyperplanes in projective (d-1)-space, or by the chart in the theorem.
Each has simple socle S_infinity and its socle quotient is supported away
from infinity, hence belongs to T. This gives a second direct application
of Claim 115 and is the form used by the finite verifier.

An infinite canonical upper boundary excludes cocompactness. This proves
the negative direction of (3), not merely failure of a chosen finite
right generator.

## 5. The one-dimensional quotient is already functorially finite

Suppose d=1. Then s=1 and K=I_i. Define

    N=(0,Hom_k(R,k),k; c(f)=f(1)).                            (12)

We claim F=Sub N, where Sub uses finite direct sums.

Let X be in F. Hom_A(S_j,X)=0 for all j implies that psi in (5) is
injective: its kernel is an R-submodule of ker c and any nonzero such
submodule would contain a central simple. Relation (4), with K=I_i,
puts psi(a(V)) inside chi_i tensor Z. Since psi is injective, each a(v)
is annihilated by I_i. It therefore defines a map B_i->X with source
value v, so Hom(B_i,X)=0 forces V=0. Equation (5), together with the
identity on Z, now embeds X in N^(dim Z).

Conversely N has zero source and no central simple in its socle, so
Hom(M,N)=0. Submodule closure gives Sub N subset F. This proves the claim.
A torsion-free class of the form Sub N for finite N, and its associated
torsion class, are functorially finite. This completes (3).

## 6. Explicit tests with cycles and higher Loewy length

The simplest nontrivial example is

    0 --a--> v --c--> infinity,      loop x at v,      x^2=0.

It has dimension ten. The lower generator is B plus S_v, where B has
all three vertex dimensions one and a=c=1. The upper category is mod k[z].
In a scalar upper label, use source k, central basis u,w and sink k,
with

    w x=u,  u x=0,       c(u)=1, c(w)=0,       a(1)=w-lambda u.

These give the affine-line family. Replacing lambda by a companion matrix
gives the closed-point labels over finite fields.

For a genuinely cyclic middle algebra take

    R=k(u --x--> v --y--> u)/(xyx,yxy),
    K=span{xy,yx},       I={chi_u,chi_v}.

Then r=6, d=4, dim A=24, and the lower semibrick consists of the two
central simples and B_u,B_v. The upper category is

    mod k<u,u^(-1),z_1,z_2>,

with scalar upper dimension vector (3,3,3,1). Thus adding a cyclic middle
algebra and a second framing brick does not make this torsion class
bicompact. The theorem also permits, for the same cyclic R, the genuinely
nonhomogeneous nonideal subspace

    K=span{e_v+xy, x, y, yx},       I={chi_u}.

Here dim A=22 and the upper category is again mod k[z].

The finite checks additionally use k[x]/(x^4), the four-dimensional
exterior algebra on two generators, and nonmonomial framing relations.
The [verification manifest](../../../results/brick-semibrick-bicompact/regular-framing-boundaries.md)
records eleven regular-framing specifications and two nonregular specifications
over each of Q, F_2 and F_3: 83 scalar boundary modules and nine degree-two
closed-point modules in total. QPA checks the algebras, semibricks, injectives,
kernels, Hom/Ext dimensions, socles and quotients. These fixed tests do not
replace the general proofs.

## 7. The source–sink theorem does not require regular framings

Let A now be any finite-dimensional split basic bound-quiver algebra with a
chosen source 0 and a distinct sink infinity. Here a source has no incoming
arrows, including loops, and a sink has no outgoing arrows. Write

    J=I_infinity,       H=J_0=D_k(e_0 A e_infinity),
    d=dim H>0.

For a nonzero g in H, define B_g to be the submodule of J generated by g.
It has simple top S_0 and simple socle S_infinity, with dimension one at
both endpoints. Conversely every module with this simple top and simple
socle embeds in J and has this form. Distinct lines in H give pairwise
Hom-orthogonal bricks: any map B_g->J extends to J by injectivity, and
End_A(J)=e_infinity A e_infinity=k, so a nonzero map B_g->B_h would force
B_g subset B_h and hence kg=kh.

Choose any finite nonempty set G of distinct lines, represented by
 g_1,...,g_s, and let

    M_G=(sum of all simples away from 0 and infinity)
         direct-sum (direct-sum_(g in G) B_g).

This is a semibrick generator. There is no bound s<=d: the chosen lines
need not be linearly independent. Then T(M_G) is cocompact if and only if
it is functorially finite, if and only if d=1. More precisely, its upper
boundary is the set of finite-dimensional simple modules of a free algebra
on d-1 generators with finitely many nonzero affine linear elements
inverted, described next.

Delete the source and call the remaining algebra C. Let E=rad P_0, a
right C-module, and let J_C be the sink injective over C. An A-module is
(V,Y,alpha), where Y is a C-module and alpha:V tensor E->Y. Hom and Ext-one
from the nonendpoint simples are computed entirely over C. The remaining
simple S_infinity is projective over C. Thus simultaneous Hom and Ext-one
vanishing from all nonendpoint simples is equivalent to

    Y in add J_C.

Indeed all simple Ext-one vanish, so Y is injective, and its socle contains
only S_infinity. Write Y=J_C tensor Z. There is a natural identification

    Hom_C(E,J_C)=D_k(E e_infinity)=H,

so alpha is a linear map V->H tensor Z. The projective kernel of B_g has
infinity component ker(g:E e_infinity->k). Injectivity of J_C gives the
same Hom sequence as (8), with right-hand space (H/kg) tensor Z. The two
vanishings from B_g are therefore exactly the condition that alpha(V) be
a complement to kg tensor Z.

Choose a basis g_1,h_1,...,h_(d-1) of H, and write

    g_i=a_i g_1+sum_j b_ij h_j.

Normalize the quotient q:H tensor Z->Z by q(g_1 tensor z)=z. Its other
coefficients are arbitrary operators Z_1,...,Z_(d-1), subject exactly to
invertibility of

    ell_i(Z)=a_i identity+sum_j b_ij Z_j,       i=2,...,s.     (13)

Thus the full Hom/Ext-one perpendicular is equivalent to modules over

    k<z_1,...,z_(d-1)>[ell_2^(-1),...,ell_s^(-1)],            (14)

where each inverse is two-sided. This notation imposes no commutativity.
The morphism and exactness argument of Section 3 is unchanged. Section 4
then identifies all its simple objects with the upper canonical labels.

If d>1, substitute z_j=t^j into each ell_i. Every resulting polynomial
p_i(t) is nonzero, since its coefficients are coordinates of a nonzero g_i
in a basis. For every monic irreducible f not dividing the finite product
of these polynomials, let t act on k[t]/(f) by multiplication. Then all
p_i(t) are invertible. The module is simple because z_1 already acts as t.
There are infinitely many choices of f over every field, giving infinitely
many upper labels. This also handles finite fields where there are **no**
scalar characters at all.

If d=1, there is only one source line and one B_g. A module X in M_G^perp
has tail Y with socle supported at infinity, so Y embeds in a finite sum
of J_C. Under this embedding its source map takes values in
H tensor Z=kg tensor Z. Every source vector consequently gives a map
B_g->X: its source action kills the projective kernel of B_g, as can be
checked after the tail embedding. Hom(B_g,X)=0 forces V=0. Hence

    M_G^perp=Sub(0,J_C),

which is functorially finite. This proves the stronger criterion.

For a concrete nonregular example take two arrows a,b:0->v and two
arrows c,d:v->infinity, with ac=bd=0. The algebra has dimension nine and
dim(e_0 A e_infinity)=2. Choose the three lines (1,0), (0,1), (1,1) in
H, and include S_v. Formula (14) becomes

    k[z,z^(-1),(1+z)^(-1)].

Over F_2 this category has no one-dimensional character, but it has the
simple object F_2[z]/(z^2+z+1), and infinitely many further closed points.
The verifier checks this four-member lower semibrick, its degree-two upper
label, and the absence of any scalar hyperplane meeting all three
transversality conditions. It also checks the d=1 nonregular algebra with
arrows a,b:0->v and c:v->infinity and relation ac=0.

## Canonical implications and remaining construction gap

Record the stronger source–sink theorem of Section 7; the explicit
free/Laurent model (2) is its regular-framing special case. It does not
subsume Claim 128, whose endpoints carry loops and are not ordinary sources
or sinks. Claim 128 also has its additional open-companion exclusion.

Cyclic central algebras, higher Loewy length, nonregular framing modules,
and adding finitely many more simple-top/simple-socle framing bricks do not
repair the specified source–sink generator. A further attempt must change
another load-bearing condition, for example omit some central simples,
use endpoint multiplicities greater than one, or eliminate the source–sink
structure. No claim is made excluding arbitrary additional higher-multiplicity
canonical labels or all torsion classes of the same algebras. No compatible
counterexample pair is established, and the goal remains active and unachieved.
