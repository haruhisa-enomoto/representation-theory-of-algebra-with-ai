# Finite endomorphism enlargements retain infinite projective dimension

Date: 2026-09-10T21:40:31+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; independently audited
Scope: arbitrary coefficient fields; finite LEFT A-modules and finite RIGHT endomorphism-algebra modules
Provenance: /root supplied the G=A+DA+M_1 pilot, its Cartan obstruction for Hom(G,S), and QPA evidence of simple summands after two relative kernels. This agent supplied the explicit approximations, the symbolic simple-summand argument, and its extension to every finite set of parameters. The root and independent auditor /root/fresh_arc_route both identified the missing coefficient s in the initial draft's aZ formula; the present text corrects that formula and generates f_s using bZ, valid also when s=0. No new computation or minimalization is used in this proof.

## 1. Statement

Let A be the six-dimensional squaring algebra of HI135, with basis
1,a,b,c,w0,w1 and only nonzero radical products

    ac=ba=w0,       bc=ca=w1.

Write J=rad A, W=J^2=span(w0,w1), and S_0=A/J. For t in k let M_t
have basis e_t,f_t,g_t with

    a e_t=t f_t,       b e_t=f_t+t g_t,       c e_t=g_t,
    J f_t=J g_t=0.

Let Sigma be ANY finite set of distinct elements of k, including the
empty set. Put

    G=A direct_sum DA direct_sum (sum_(s in Sigma) M_s),
    E=End_A(G),       F(X)=Hom_A(G,X).

E uses ordinary composition; F(X) is a right E-module by precomposition.
Then

    pd_E F(M_t)<infinity  iff  t belongs to Sigma,          (1)

and in that case F(M_t) is projective. Thus adjoining the actual injective
cogenerator does not allow any finite family-generator enlargement of
this form to turn the other M_t into finite-pd modules.

More precisely, for t outside Sigma there are two actual right add(G)
approximations

    H_0 -> M_t,       H_1 -> K_t=ker(H_0->M_t),

whose second kernel contains a direct summand S_0^3 if t^2 is outside
Sigma, and S_0^4 if t^2 belongs to Sigma. The endomorphism-algebra module
F(S_0) always has infinite projective dimension. These statements prove
(1) without a finite-resolution computation.

## 2. Dual actions and the elementary Hom spaces

Use the dual basis alpha,xi,eta,zeta,u,v of DA, corresponding to
1,a,b,c,w0,w1. Its LEFT actions are

    a u=eta,       a v=zeta,       a xi=alpha,
    b eta=alpha,
    c u=xi,        c v=eta,        c zeta=alpha,
    w0 u=alpha,    w1 v=alpha,

with every omitted radical action zero. Thus u,v generate DA and
rad(DA)=span(xi,eta,zeta,alpha). An endomorphism of DA induces a scalar
on its two-dimensional top. For example a u=c v=eta forces the off-
diagonal top coefficients to be zero and the two diagonal coefficients
to agree. Equivalently this follows by dualizing the left multiplication
action of A on the right regular module and using J W=0.

Every map DA->M_t kills rad(DA), and can send u,v independently to
arbitrary elements of rad M_t. Indeed b u=b v=0 and ker(b:M_t->M_t)
is rad M_t; the other actions then force the radical images to be zero.
Likewise every map DA->A kills rad(DA) and sends u,v independently into

    soc(_A A)=k b direct_sum W.

Here ker(b:A->A)=k b direct_sum W, which is annihilated by J. In
particular these two Hom dimensions are four and six, respectively.

A map M_s->A is determined by the image of e_s, which belongs to

    k b + k(a+s c) + W.                                 (2)

Indeed the annihilator ideal of e_s is A x(s), with
x(s)=a-s b+s^2 c, and it contains W. Annihilation by W puts the image
in J, and x(s) on J has kernel (2). Every map M_s->DA has image in
rad(DA): W annihilates M_s, while the joint kernel of W on DA is
precisely rad(DA).

For s!=t a map M_s->M_t kills rad M_s and can send e_s to any element
of rad M_t. For s=t the endomorphisms are lambda id plus arbitrary maps
from its one-dimensional top to its radical. In particular End(M_s)
has square-zero radical of dimension two and residue field k. These
Hom statements follow also from

    x(s)e_t=(t-s)(f_t-s g_t).

## 3. A first explicit right approximation

Fix t outside Sigma, put s=t^2, and let epsilon be 1 if s belongs to
Sigma and 0 otherwise. Let p:A->M_t send 1 to e_t. Take two copies
D_1,D_2 of DA and maps

    q_1:D_1->M_t,       q_1(u_1)=g_t, q_1(v_1)=0,
    q_2:D_2->M_t,       q_2(u_2)=0,   q_2(v_2)=g_t,

both killing the radicals. If epsilon=1, take an additional copy of
M_s and let rho:M_s->M_t send e_s to g_t and its radical to zero.
Define

    pi:H_0=A direct_sum D_1 direct_sum D_2
                direct_sum (M_s if epsilon=1) -> M_t

by these component maps.

This is a right add(G) approximation. The epimorphism p handles every
map from A. Maps from DA factoring through p can send its two top
generators independently to the line

    ell_t=k(f_t+t g_t),

using the b component in its images in A. The two q maps supply the
complementary g_t direction, hence all Hom(DA,M_t). Finally p applied
to (2) gives the span of

    f_t+t g_t,       t f_t+v g_t                         (3)

for maps from M_v. These vectors are independent exactly when v!=t^2.
Every v in Sigma differs from t. Thus the only needed extra family map
is rho when v=s=t^2 is actually in Sigma, and it supplies the missing
direction in that case. This proves full universality on add(G).

Here is the kernel K=ker pi in actual coordinates. Include x=x(t) and
w0,w1 in the A component, the radicals of D_1,D_2, and the four vectors

    U_1=(-c,u_1),       V_1=(0,v_1),
    U_2=(0,u_2),        V_2=(-c,v_2).

The entries not named in these expressions are zero. If epsilon=1,
also include the radical of the last M_s and Z=(-c,e_s). These vectors
form a basis together with their specified radical basis elements.
Indeed the f_t coefficient forces the A-component b coefficient to be
-t times its a coefficient; the g_t equation determines the c coefficient.

Directly from the actions,

    JK=W direct_sum rad D_1 direct_sum rad D_2
                  direct_sum (rad M_s if epsilon=1).     (4)

For example c x=w1 and b x=w0+t^2 w1 generate W; the actions on U_i,V_i
then generate all radical basis vectors of the two D_i. When present,
a Z=-w0+s f_s, b Z=-w1+f_s+s g_s, and c Z=g_s. The latter two
identities, together with W, generate the last radical even when s=0.
Conversely all
radical images lie in the space in (4). Thus K has top basis

    x,U_1,V_1,U_2,V_2             if epsilon=0,
    x,U_1,V_1,U_2,V_2,Z           if epsilon=1.            (5)

In particular dim K is 15 or 18, respectively. No minimalization of pi
is needed.

## 4. All maps from the nonprojective generators into K

Every map DA->K has image in JK. To prove this, compose with the
inclusion K->H_0 and project to its summands. Its A-component sends
u,v into k b+W. Its two DA-components induce scalars lambda_1,lambda_2
on their tops. Its possible last M_s-component has image in rad M_s,
so rho kills that component. The equation pi f=0 therefore reads

    p f_A+lambda_1 q_1+lambda_2 q_2=0.

The line ell_t and the vector g_t are independent. Evaluating at u,v
forces both lambdas to vanish and forces f_A to have image in W.
The remaining components lie in their radicals, proving the assertion
by (4).

Now let f:M_v->K, where v belongs to Sigma. Its A-component sends e_v
to beta b+gamma(a+v c)+w, with w in W. Its DA-components have radical
images. The possible last M_s-component has radical image if v!=s;
if v=s it induces a scalar lambda on the top. Hence pi f=0 on e_v is

    beta(f_t+t g_t)+gamma(t f_t+v g_t)
                  + (lambda g_t if v=s and epsilon=1)=0. (6)

If v!=s, (3) is independent, so beta=gamma=0 and f has image in JK.
If v=s=t^2, then (6) gives lambda=0 and beta=-t gamma. Its only possible
nonzero top image in (5) is therefore gamma x. There is an actual
embedding

    j:M_s->K,       (e_s,f_s,g_s) |-> (x,w0,w1)           (7)

in the A component, because A x(t)=M_(t^2). Subtracting gamma j from
f makes its entire image lie in JK. We have proved that the only top
contribution from the family generators occurs when epsilon=1, and
is supplied by this single map (7).

## 5. The second kernel has an actual simple direct summand

When epsilon=0, let Q=A^5 map to the five top generators in (5).
When epsilon=1, let Q=A^5 direct_sum M_s: its five A generators map
to U_1,V_1,U_2,V_2,Z, and its M_s component maps by (7). In both cases
the resulting Q->K induces an isomorphism on tops and is an epimorphism.

Add finitely many copies of DA and the M_v, with maps having image
in JK, to obtain a right add(G) approximation

    theta:H_1=Q direct_sum Q' -> K.                      (8)

This is possible by Section4: take bases of the required Hom spaces,
subtracting scalar multiples of (7) in the one exceptional case.
Maps from A already lift through the epimorphism Q->K. Thus (8) is
an actual finite approximation with all extra top images zero.

Let L=ker theta. Since Q->K is an isomorphism on tops and Q' maps
into JK, the coordinates of every element of L in the five selected
A summands lie in JA^5. When epsilon=1, its coordinate in the selected
M_s summand also lies in rad M_s. Consequently

    projection_(A^5)(JL) is contained in W A^5,
    projection_(selected M_s)(JL)=0    if epsilon=1.      (9)

For epsilon=0 consider the five-dimensional subspace (k b)^5 of the
selected A summands. It is annihilated by J. Under theta its image is
spanned by

    b x=w0+t^2 w1,
    b U_1=-w1, b V_1=0, b U_2=0, b V_2=-w1.

The image has dimension two, so its kernel T_0 has dimension three.
It lies in soc L and, by (9) and k b intersect W=0, has zero intersection
with JL.

For epsilon=1 instead use the seven-dimensional space

    (k b)^5 direct_sum rad(selected M_s).

The five A images span k w1+k(f_s+s g_s), since
b Z=-w1+f_s+s g_s. The selected M_s radical maps by j onto W.
Together the image is W direct_sum k(f_s+s g_s), of dimension three.
Its kernel T_1 has dimension four. It is annihilated by J, and (9)
again shows T_1 intersect JL=0.

For a module over this split local algebra, any subspace T of soc L
with T intersect JL=0 is an ACTUAL direct summand: its injection into
the semisimple quotient L/JL admits a k-linear projection onto its
image; compose with T's inverse identification to obtain an A-linear
retraction L->T. Therefore

    S_0^3 is a summand of L if epsilon=0,
    S_0^4 is a summand of L if epsilon=1.                 (10)

Only a lower bound on simple multiplicity is asserted. No stable
projection, unproved kernel splitting, or minimality of the extra
approximation source is used.

## 6. The simple image has infinite projective dimension

All summands of G are indecomposable and pairwise nonisomorphic, with
residue endomorphism division ring k. The A and DA summands are
distinguished by their left socle dimensions three and one; the
three-dimensional family summands are distinguished by their normalized
annihilator lines. The preceding action calculations show the residue
field statement, including for DA. Thus E is split basic.

In the order A,DA,(M_s)_(s in Sigma), its right-projective columns
are the component dimensions of F applied to these summands. For
r=|Sigma| they form the integer matrix

    C = [[6,6,3 ones^T],
         [6,6,4 ones^T],
         [4 ones,3 ones,I_r+2 ones ones^T]].             (11)

The Hom entries used here are in Section2; Hom(M_s,DA) has dimension
three also by the standard dual-regular Hom identification. The vector
of F(S_0) is

    v=(1,2,1,...,1).

When r=0 the two rows of C are equal, whereas those of v are different;
there is not even a rational solution of Cz=v. For r>=1, subtracting
the first row equation from the second gives sum_s z_s=1. Subtracting
two family-row equations makes all z_s equal. Solving the remaining
equations yields uniquely

    z_A=-1/r,       z_D=1/r-1/3,       z_s=1/r.           (12)

These coordinates are never all integral: for r>=2 the z_s are not
integers, and for r=1 one has z_D=2/3. Equivalently det C=6r for r>=1;
the calculation is over the integers, independently of char k.

A finite projective resolution of F(S_0) would yield an INTEGRAL vector
of alternating projective multiplicities solving Cz=v. This contradicts
the preceding equations. Hence pd_E F(S_0)=infinity for every Sigma.

Apply F to the two right approximations. Their defining factorization
property gives actual exact sequences

    0->F(K)->F(H_0)->F(M_t)->0,
    0->F(L)->F(H_1)->F(K)->0,

whose middle terms are projective over E. If F(M_t) had finite projective
dimension, then F(K) and F(L) would too. But (10) makes F(S_0) a direct
summand of F(L), a contradiction. This proves (1); membership t in
Sigma gives the projective case directly.

## 7. Scalar-family consequence and exact stopping point

Over char k!=2, let V_h be the scalar-algebra family of HI135. Over an
algebraic closure it splits into M_t for all primitive 2^h-th roots t.
For every sufficiently large h these parameters are outside the fixed
finite set Sigma. End_A(G) and Hom_A(G,V_h) commute with field extension,
because their Hom spaces are kernels of finite linear systems. A finite
projective resolution would remain finite after scalar extension, as
would the projective dimension of each direct summand. Equation (1)
over the closure therefore gives

    pd_E F(V_h)=infinity for every sufficiently large h.  (13)

This complements the finite-family Cartan obstruction in Section 8 by
allowing the actual injective cogenerator DA in the generator. For a
generic M_t the Cartan coordinates of F(M_t) itself can be integral;
the simple direct summand of the second relative kernel is the additional
obstruction. The special pilot Sigma={1} has epsilon=1 precisely for
t=-1 outside Sigma, and otherwise epsilon=0, reproducing the observed
four-versus-three simple summands in the bounded GF(17) computation.

The theorem excludes this entire finite generator-cogenerator family
as a route from HI135 to high finite projective dimensions. It does not
exclude arbitrary additional generators outside this family, establish
a general finitistic-dimension bound for E, or resolve another conjecture.
All proof steps are symbolic and use actual finite modules. The proof is independent of the bounded QPA check recorded below.

## 8. The enlargement without the injective cogenerator

The following independent argument is due to /root and was fully checked by /root/fresh_nakayama_route. It treats G without DA; the two generator choices have different endomorphism algebras.

Let A be the six-dimensional algebra of HI135, with only radical products
ac=ba=w0 and bc=ca=w1. Write M_t for the three-dimensional cyclic module
with ae=t f, be=f+t g, ce=g and all radicals killing f,g. Let S be any
finite set of distinct parameters in k and set G=A direct_sum (sum_(s in S) M_s).
Put E=End_A(G), with ordinary composition, so F=Hom_A(G,-) takes values
in right E-modules by precomposition. Then

    pd_E F(M_t) < infinity if and only if t belongs to S.

For t in S the value is zero. Thus no finite enlargement by these family
modules converts any new M_t into a finite-projective-dimension E-module.
The assertion includes S empty, where it reduces to the local length test.

### Hom calculations and the Cartan matrix

The kernel of A->M_s is I_s=A x(s), where x(s)=a-sb+s²c; it contains J².
This is a two-sided ideal: every product x(s) times a radical generator
lies in J². A map M_s->M_t is determined by the image of its top generator.
If s=t this image can be any element of M_t. If s differs from t, then

    x(s)e_t=(t-s)(f_t-s g_t) != 0,

so the image must be in the two-dimensional radical of M_t. Hence

    dim Hom(M_s,M_t)=3 if s=t, and 2 otherwise.

Similarly Hom(A,M_t) has dimension3 and End(A) has dimension6. A map
M_s->A is determined by y in A with I_s y=0. The socle generators force
y in J. Left multiplication by x(s) on J has rank one, since
x(s)c=w0-s w1 and x(s)a=-s(w0-s w1), while x(s)b=0. Therefore this
annihilator has dimension4 and dim Hom(M_s,A)=4.

Each summand of G is indecomposable with residue endomorphism division ring k,
and the M_s are pairwise nonisomorphic by the preceding normalized
annihilator lines. Thus E is split basic, and the dimension vector of
F(X) is (dim Hom(A,X), (dim Hom(M_s,X))_(s in S)). Its indecomposable
projective columns form the integral Cartan matrix

    C = [[6, 3*ones_(1,r)],
         [4*ones_(r,1), I_r+2*ones_(r,r)]],       r=|S|.

Its determinant is6. This follows over Q from the rank-one formula:
det(I+2J)=1+2r and its inverse sends ones to ones/(1+2r), so the
Schur complement is6-12r/(1+2r)=6/(1+2r). This determinant computation
is an integer-matrix statement and imposes no characteristic assumption.

For t outside S the dimension vector of F(M_t) is

    v=(3,2,...,2) = (1/2) C e_A.

Any finite projective resolution gives an integral vector z of alternating
projective multiplicities with C z=v. Nonsingularity over Q forces
z=(1/2)e_A, impossible. This proves infinite projective dimension.

### Consequence for the characteristic-not-two FAC family

Let V_h be the scalar-algebra module of HI135 over char k!=2. After
extension to an algebraic closure, E_h=k[z]/(z^(2^(h-1))+1) splits into
distinct root factors: the derivative is nonzero and has no common root.
Thus V_h extends to a direct sum of M_t for the primitive 2^h-th roots.
The algebra E and its Hom modules commute with field extension, because
all defining Hom spaces are kernels of finite linear systems.

For every sufficiently large h none of those parameters belongs to the
fixed finite set S. If F(V_h) had finite projective dimension over E,
its scalar extension, and each of these direct summands, would have
finite projective dimension. The preceding argument over the algebraic
closure contradicts this. Thus all sufficiently late F(V_h) have infinite
projective dimension even when k itself contains few roots of unity.


## Computational check

The discovery pilot over GF(17), with Sigma={1} and t=16,4,2,3,0, is reproducible by [the QPA experiment](../../../experiments/homological-implications/verify_squaring_relative_kernels_gf17.py). Its two relative kernels are recorded in [the result manifest](../../../results/homological-implications/squaring-relative-kernels-gf17.md). The symbolic proof, including the all-field scope and infinite projective dimensions, does not rely on extrapolating this finite check.

## Independent review

The [audit record](2026-09-10-214031-endomorphism-quotient-and-delooping-proof-audits.md) preserves the independent checks, their authors, and the corrected coefficient in the injective-generator proof. The evidence status is proved/agent; publication novelty and owner verification have not been certified.
