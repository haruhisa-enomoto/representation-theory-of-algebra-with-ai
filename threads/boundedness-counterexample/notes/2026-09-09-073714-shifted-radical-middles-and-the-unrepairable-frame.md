# Shifted radical middles and an unrepairable simultaneous frame

Date: 2026-09-09T07:37:14+09:00
Agent: /root/boundedness_construction and /root
Status: proved/agent
Provenance: both agents derived the explicit coordinate maps, embeddings
and frame construction. The lead checked the all-degree Ext argument.
The universal obstruction used in Section 7 was independently audited by
/root/gsc_n2 as recorded in its linked proof.
Scope: the fixed polarized data over every field, m>=5. These are actual
finite modules and maps, not a construction of the connecting bimodule.

Use the notation of the [colour-map proof](2026-09-09-073714-colour-map-ext-images-and-unshifted-middle-obstructions.md):

    A=(k[x,y]/(xy,x^p-y^q))^(tensor m), p=m-2, q=m-1,
    U_h=A/K_h, K_h=(x_s-y_s:s!=h), E_h=J U_h,
    C_j=A/I_j, I_j=(x_j,y_s:s!=j),
    z_j=y_j product_(s!=j)x_s.

The map theta_jl:C_j->E_l sending 1 to bar(z_j) generates
underline Hom(C_j,E_l)=k. The first syzygies supply
independent residue functionals, escaping the scalar action of the
unshifted-E middle class. Nevertheless the coordinate maps fail a
different necessary condition, as Section 7 proves.

## 1. The m elementary extension classes are independent after every socle pushout

For t=1,...,m, let Z_t be two-dimensional, with basis v,w, where

    x_t v=y_t v=w,

all other generators kill v, and all generators kill w. This satisfies
the relations of A over every field. Write eta_t for the class of

    0 -> k --1|->w--> Z_t --v|->1,w|->0--> k -> 0.

Every quotient U_h->k lifts to an A-map U_h->Z_t sending 1 to v:
the relations x_s-y_s for s!=h all kill v. Thus eta_t restricts to
zero in Ext_A^1(U_h,k), for every h.

For each j the socle pushouts

    (soc_j)_*(eta_t) in Ext_A^1(k,C_j),   t=1,...,m,

are linearly independent. Indeed a linear combination with coefficients
a_t is represented by the same two-dimensional module with
x_t v=y_t v=a_t w for every t. Its pushout along the nonzero socle
map k->C_j splits only if that socle map extends to this module. For
such an extension, the image c of v would have to satisfy

    x_t c=y_t c=a_t soc(C_j)              for every t.

But x_j annihilates C_j, and y_t annihilates C_j for t!=j. Hence
every a_t must be zero. Finally dim Ext_A^1(k,C_j)=m: each tensor
factor B/xB or B/yB is self-dual with a minimal rank-one resolution,
so its first Ext from k has dimension one and its Hom from k also
has dimension one; apply Kunneth. The displayed classes are therefore
a basis.

## 2. Explicit coordinate maps and monomorphisms

Choose the minimal projective cover

    d_h:P_h=A^(m+1)->E_h

whose generators map to x_h,y_h and y_t for t!=h. Label its coordinates
X_h,Y_h and Y_t (t!=h). Put M_h=Omega E_h=ker d_h. Since this cover
is minimal, M_h is contained in J P_h.

For every t,l define an actual A-map gamma_hl^t:M_h->E_l by

    gamma_hl^t(w)=bar(w_(Y_t))                  if t!=h,
    gamma_hl^h(w)=bar(w_(X_h)+w_(Y_h)).

The bars mean reduction modulo K_l. Coordinates of w belong to J,
so the values lie in E_l, not just U_l.

For every j,t define beta_jh^t:C_j->M_h by sending 1 to z_j in
the following single coordinate and to zero elsewhere:

    Y_t if t!=h;
    X_h if t=h=j;
    Y_h if t=h and j!=h.

These maps are well-defined monomorphisms. First,
ann_A(z_j)=I_j, so the corresponding map into P_h is injective.
For t!=h, multiplication of z_j by y_t is zero in U_h because that
factor is Y with square-zero radical. For t=h=j, x_h annihilates
z_j; for t=h!=j, y_h annihilates z_j. Hence each image lies in
ker d_h as required.

Coordinate evaluation gives the exact identities

    gamma_hl^s beta_jh^t = delta_st theta_jl.             (1)

These are equalities of actual module maps, before taking the stable
quotient. Thus the m functionals induced by gamma_hl^s on
underline Hom(C_j,M_h) are independent for every j,l. In fact this
stable Hom space has dimension m: symmetric stable duality identifies
its dual with underline Hom(E_h,C_j), and the triangle
J->E_h->U_h->k, together with stable orthogonality to U_h, identifies
the latter with Ext_A^1(k,C_j).

The maps are also the explicit lifts of Section 1. Lift the quotient
J->E_h to the covers A^(2m)->P_h by identifying the x_t,y_t coordinates
for t!=h and leaving x_h,y_h separate. A lift of eta_t:J->k to
A^(2m)->A is the sum of the x_t and y_t coordinates. Restricting to
Omega^2 k gives

    gamma_hl^t Omega(J->E_h)=(J->E_l) Omega eta_t.

This verifies the shift and the lift without assuming any general
vanishing theorem for mixed positive and negative Tate products.

## 3. A concrete middle passes the dimension bound and has separate colour maps

Set

    M=direct-sum_(h=1)^m M_h=direct-sum_h Omega E_h.

Define f_l:M->E_l to be gamma_ll^l on the h=l summand and zero
on the other summands. Let beta_j^k:C_j->M be beta_jk^k into the
kth summand. Then

    f_l beta_j^k=delta_lk theta_jl.                     (2)

Each f_l is surjective. In the lth cover, the relation vectors with
X_l-coordinate y_l, with Y_l-coordinate x_l, and with coordinates
X_l=y_s, Y_s=-x_l for s!=l lie in Omega E_l. Their images under f_l
are respectively y_l,x_l,y_s, the generators of E_l.

Thus distinct colours have distinct residue functionals; there is
no compulsory common functional that is automatically killed by the
diagonal equations. For instance the monomorphism

    iota_j:C_j->M^(m-1)

with kth coordinate sum_(h!=k) beta_j^h, for k!=j, satisfies

    f_l pr_k iota_j=(1-delta_lk)theta_jl.               (3)

It is injective because, for any k!=j, its h=j component is the
monomorphism beta_j^j. The diagonal zero required for k=l is exact,
while every permitted residual value is nonzero.

The ordinary Ext-size bound is also met, in every degree n>=3 covered by
that bound. For a
fixed target U_l and n>=3, dimension shifting and the lth summand give

    dim Ext_A^(n-1)(M,U_l)+dim Ext_A^n(M,U_l)
      >= dim Ext_A^n(E_l,U_l)+dim Ext_A^(n+1)(E_l,U_l)
      >= (c_0-1)(b_n+b_(n+1)),

which exceeds the necessary right side
(c_0-1)b_n-2^m a_n-b_(n+1). This does not yet check the stronger
coordinate-intersection bound, which depends on actual B maps.

In contrast, one M_h alone has, at any l!=h, Ext growth with leading
coefficient at most 1/(m-2)!, so the sum of two adjacent degrees is
too small for the coefficient (c_0-2)/(m-2)! required by that bound.
Likewise Omega^2 k alone is excluded. The direct sum over all h is
therefore a substantive change from those single-source middles.

## 4. A projective frame realizes all omitted kernels and the full map basis over C

For this section take k=C. The same construction works whenever
2 and 2p-3 are nonzero in k. The preliminary coordinate construction
and Section 3 remain valid over every field.

In B define q=p+1 elements

    a_1=1,
    a_r=1+x^(r-1)+y^(r-1)                       (2<=r<=p),
    a_q=1+2 sum_(r=1)^(p-1) x^r+y^p.

All constant coefficients are one. The q elements y*a_r form a
basis of yB: their values are y, y+y²,...,y+y^p,y+s, where
s=x^p=y^(p+1). The q elements x*a_r form a projective frame of the
p-dimensional space xB: every p of them form a basis. They are

    x, x+x²,...,x+s, x+2(x²+...+s).

Omitting the last gives a basis. Omitting an intermediate vector gives
determinant equal up to sign to 2; omitting the first gives determinant
equal up to sign to 1-2(p-1)=3-2p. This proves the claim with the stated
field guard.

For each h, assign these q elements bijectively to the indices k!=h,
and write a_(h,k) for the corresponding element in tensor factor h.
Define an embedding iota_j:C_j->M^m with zero coordinate j and, for
k!=j, kth coordinate

    sum_(h!=k) beta_j^h a_(h,k).                        (4)

Here multiplication by a_(h,k) is an A-module endomorphism, since A is
commutative. Equation (2) gives

    f_l pr_k iota_j = a_(l,k) theta_jl        if l!=k,
    f_k pr_k iota_j =0.                                 (5)

For j=l, all q allowed maps in (5) are the basis y_l*a_(l,k), with
the fixed socles in the other tensor factors. For j!=l, the p remaining
maps omit k=j from the projective frame x_l*a_(l,k). They are a basis
too. Thus (5) meets the FULL required map-spanning condition for every
j,l, not only the stable quotient.

There is also exact compatibility among the kernel embeddings. Put

    R=sum_j iota_j(C_j) inside M^m.

This sum is direct, and for every k,

    R intersect M_-k = iota_k(C_k),                     (6)

where M_-k is the coordinate hyperplane with zero kth coordinate.
To prove it, use the one-dimensional socles. The socle generator
of C_j can be chosen as y_j^(q-1) product_(h!=j)x_h^(p-1), whose
product with z_j is the socle generator s_A of A. All a_(h,k) have
constant coefficient one. For j!=k, projection of iota_j(soc C_j)
to the X_j coordinate in the M_j summand of the kth M coordinate is
s_A. The corresponding X_j coordinate is zero for iota_i(soc C_i)
when i!=j,k: those terms use Y_j instead. Hence

    direct-sum_(j!=k) C_j -> M,   (c_j)|->sum pr_k iota_j(c_j)

is injective on its socle, thus injective. This proves (6); considering
two distinct k also proves that the full sum defining R is direct.

Now form the actual module

    L^0=M^m/R

and let B_k^0:M->L^0 be the coordinate inclusions followed by quotient.
Equation (6) says that EVERY omitted kernel is exactly the prescribed
C_k. Its omitted cokernel is, however,

    Q_k=M/pr_k R,

which is much larger than E_k. Equation (5) with l=k shows that
pr_k R is contained in H_k=ker f_k. Thus f_k descends to an epimorphism

    bar(f_k):Q_k->E_k,
    D_k=ker bar(f_k)=H_k/pr_k R.                         (7)

These modules even give an actual partial NRS connecting bimodule.
Take L_3=M, L_2=L^0 and L_1 the Q=k fibre product of the U_i. Define
A_k:L^0->L_1 by projecting to Q_k, applying bar(f_k), and including
the coordinate E_k in L_1. Then A_k B_h=0 for k!=h, the induced
old modules are exactly U_i, the second Tor modules are exactly
direct-sum_(j!=i) C_j, and the chain-level Hom maps from the fixed NRS
resolution have the full basis formula (5). No identification of a
spectral-sequence transgression with these maps is asserted while first
Tor is nonzero. The remaining defect is the FIRST Tor:

    Tor_1^H(V_i,L)=direct-sum_(j!=i) D_j.                (8)

Indeed the E_j images in L_1 are independent for j!=i, so the degree-one
kernel is the sum of the individual ker A_j; quotienting by the
degree-two images leaves precisely (7). The first-Tor groups are not
zero. Section 6 proves directly that this partial construction has
infinite self-Ext tails and is not a Boundedness witness.

## 5. Enlargement has an exact common-submodule formulation

Keep the explicit M, f_i, iota_i and R of Section 4. Write

    a=dim A=D^m, c=dim C_i=q*p^(m-1),
    e=dim E_i=D*2^(m-1)-1,
    d=dim M=m((m+1)a-e).

Then dim R=m*c, dim Q_i=d-(m-1)c and
dim D_i=d-(m-1)c-e. To obtain the required E_i while preserving the
omitted kernels by replacing R with R' containing it, one needs

    R' intersect M_-i=iota_i(C_i),
    pr_i R'=H_i=ker f_i                 for every i.     (9)

Every such R' lies in direct-sum_i H_i, and has dimension

    dim R'=d+c-e.

Equivalently, in L^0=M^m/R one needs a single submodule K=R'/R of
dimension

    dim K=d-(m-1)c-e

whose image under EVERY omitted quotient L^0->Q_i is exactly D_i
and whose restriction to K is injective. Thus each restriction must
be an isomorphism K->D_i. Injectivity is equivalent to the unchanged
hyperplane intersections in (9); surjectivity onto D_i is equivalent
to the prescribed cokernel E_i. This equivalence is for actual finite
A-modules, not just their dimensions or stable classes.

At m=5, a=16807,c=324,e=111,d=503655. The initial R has dimension
1620, whereas R' would have dimension 503868; the required common
submodule K and each D_i have dimension 502248. These numbers are
direct evaluations of the displayed formulas.

If such K exists, quotienting by it retains the maps (5), since R'
lies in direct-sum H_i, and kills exactly the first-Tor defects (8).
It would therefore finish this prescribed-data construction. Section 7
proves that such K cannot exist: every common-arrow realization of
these fixed f_i is excluded, even if the kernel embeddings are changed.

## 6. The unrepaired induced modules have nonzero Ext in every degree at least five

Let Gamma be the triangular algebra of the explicit unrepaired
bimodule in Section 4, and put X_i=V_i tensor_H e Gamma. Write

    S_i=Tor_1^H(V_i,L)=direct-sum_(j!=i)D_j,
    T_i=Tor_2^H(V_i,L)=direct-sum_(j!=i)C_j.

Since f_j on M is supported on the Omega E_j summand,

    H_j=ker(gamma_jj^j) direct-sum
                         (direct-sum_(h!=j) Omega E_h).

Also pr_j R is isomorphic to direct-sum_(i!=j)C_i. The sequence
0->pr_j R->H_j->D_j->0 and positive Ext orthogonality therefore give

    Ext_A^r(D_j,U_l) ~= Ext_A^r(H_j,U_l)       (r>=2).

Whenever l!=j this group has the vector-space direct summand
Ext_A^(r+1)(E_l,U_l).

Here are the precise derived degree bounds. Let P_i^bullet be the
derived induction V_i tensor_H^L e Gamma. It is represented by a
projective Gamma-complex in degrees -2,-1,0. Its head adjunction gives
Hom(P_i^bullet,X_l[n])=Ext_H^n(V_i,V_l), which is zero for n>2.
With Z_i=tau_(<=-1)P_i^bullet, the triangle

    Z_i -> P_i^bullet -> X_i -> Z_i[1]

therefore gives

    Ext_Gamma^n(X_i,X_l) ~= Hom_(D(A))(Z_i,U_l[n-1])
                                                   for n>=4.

The old-corner complex Z_i has the truncation triangle

    T_i[2] -> Z_i -> S_i[1] -> T_i[3].

The two groups adjacent to Ext_A^(n-2)(S_i,U_l) in its Hom sequence
are Ext_A^(n-4)(T_i,U_l) and Ext_A^(n-3)(T_i,U_l). Both vanish
for n>=5 by (1). Thus

    Ext_Gamma^n(X_i,X_l) ~= Ext_A^(n-2)(S_i,U_l)
                                                   for n>=5. (10)

For any i,l choose j different from both, which is possible since
m>=5. Its D_j summand in S_i and the preceding calculation show that
(10) has the vector-space direct summand Ext_A^(n-1)(E_l,U_l).
In particular,

    dim Ext_Gamma^n(X_i,X_l) >= (c_0-1)b_(n-1)>0
                                  for every i,l and n>=5.   (11)

These are all-degree statements about the actual unrepaired modules.
They are not eventual self-Ext-finite. The bound n>=5 matters: at
n=4 the truncation sequence still has a possibly nonzero ordinary
Hom_A(T_i,U_l) term, so the stated isomorphism is not asserted there.

## 7. Projective factorizations exclude every coordinate-map repair

The [universal colour-map theorem](2026-09-09-073714-colour-map-ext-images-and-unshifted-middle-obstructions.md),
Section 6, applies to any omitted-map configuration with kernels C_i
and cokernels E_i. It proves that every composite

    M --f_l--> E_l --u_l--> U_l

must be nonzero modulo maps through projectives and must induce the
stated large Ext images. No epimorphism hypothesis, transgression
condition or restriction on the total cokernel is required.

For every gamma_hl^t in Section 2, its composite with u_l extends to
the free cover P_h by the same coordinate projection or sum. Thus it
factors through a projective. This remains true for every linear
combination of the displayed coordinate maps on arbitrary sums of the
Omega E_h. None can be the prescribed f_l for even one colour in
a valid omitted-map configuration.

In particular the diagonal f_l of Section 3 admit no simultaneous
B-half with these cokernels. Therefore no common submodule K in Section
5 exists. This rules out that repair without imposing a choice of
kernel embeddings, an epimorphism assumption, or a total cokernel.
It does not exclude arbitrary noncoordinate maps from shifted radicals.

## Canonical implications

Sections 1–3 prove that shifted E modules can supply monomorphic kernel
maps and independent nonzero residues. Over C, Section 4 supplies
simultaneous B maps with exact omitted kernels and the full chain-level
Hom basis. Their omitted cokernels are Q_i instead of E_i, with the
explicit nonzero first-Tor defects D_i. The induced modules have
nonzero mutual Ext in every degree at least five, by Section 6.

Section 7 excludes every repair using the coordinate maps, because
their composites into U_l factor projectively. Maps from shifted E
modules with nonzero stable composites are not excluded by this result.
The general prescribed-data realization and Boundedness remain
unresolved. No algebra computation or data output was used.
