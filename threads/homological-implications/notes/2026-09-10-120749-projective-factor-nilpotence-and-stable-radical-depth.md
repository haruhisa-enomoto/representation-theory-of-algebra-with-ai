# Projective-factor nilpotence and stable radical depth

Date: 2026-09-10T12:07:49+09:00
Agent: /root, /root/fresh_nakayama_route and /root/fresh_gsc_route
Status: proved/agent
Scope: finite left modules; arbitrary fields for the nilpotence and conditional Tachikawa results, characteristic different from two for the explicit countertest

The projective-factor bound and the ambient predecessor argument were
proved by /root/fresh_nakayama_route and checked by /root. The lead
supplied the exact-depth refinement and the four-dimensional
countertest; /root/fresh_gsc_route independently verified the latter.
The whole nilpotence and depth argument, including arbitrary ambient
factorizations, was independently audited by /root/fresh_arc_route.
Both other agents also independently checked the countertest.
All calculations below are symbolic proofs, with no finite search or
computation-engine assertion.

## 1. Conclusions and the remaining classical gap

Let A be a finite-dimensional algebra, let ell be its Loewy length,
and let P be the ideal of maps through finite projectives on the full
category of projective-free finite modules. Then

    P^ell=0;
    P^(ell-1)=0 if A is self-injective and ell>=2.                 (1)

The self-injective bound is sharp. Stable quotienting also gives the
exact identity, for fixed projective-free X,Y,

    image(rad_mod^infinity(X,Y))=rad_st^infinity(X,Y),
    kernel=P(X,Y) intersect rad_mod^infinity(X,Y).                 (2)

Here rad_mod is the radical of the entire finite module category,
and rad_st is the radical of its stable quotient.

Now suppose A is symmetric and M is a hypothetical self-orthogonal
stable brick: M is nonprojective, End_st(M)=k, and
Ext_A^i(M,M)=0 for all i>0. Use [1]=Omega^(-1). The
[preceding string theorem](2026-09-10-114734-self-orthogonality-infinite-radicals-and-auslander-reiten-components.md)
provides objects Z_r, with Z_1=M. Their even and odd shifts form two
whole ambient stable Auslander–Reiten components. Within either one,
the stable infinite radical is zero. More precisely,

    rad_st^n(Z_r[2a],Z_s[2b])=0
       if n>=1 and n>2(b-a)+r-s.                                (3)

Whenever the Hom space is nonzero, it is one-dimensional and its
nonzero maps have exactly this radical depth, with the convention
rad^0=Hom. The odd component has the same formula after a common shift.

Restricted to thick_st(M), the ambient stable infinite radical has
square zero. On projective-free ordinary representatives of this
subcategory, let I be the restriction of rad_mod^infinity. Then

    I^(2(ell-1))=0.                                               (4)

Every intermediate object in (4) stays in the stated subcategory.
This is not a nilpotence theorem for the entire module category.

These conclusions do not make the ordinary components generalized
standard. Section 5 gives an actual four-dimensional symmetric algebra
with a nonzero ordinary infinite-radical endomorphism of a stable
brick, even though its stable infinite radical is zero and P^2=0.
That module has nonzero self-Ext in every positive degree. It refutes
the proposed lifting step, not Tachikawa II. The full classical
conjecture and the campaign goal remain open.

## 2. The sharp projective-factor bound and quotient radicals

Write J=rad A. Every map a:X->Q from a projective-free module to a
finite projective module has image in JQ. Indeed, a component into
an indecomposable projective Q_i whose image is not in JQ_i is onto:
the top is simple and Nakayama's lemma applies. That epimorphism
splits and would give X a projective direct summand.

Write a product of n projective-factor maps as

    b_n a_n ... b_1 a_1,
    a_i:X_(i-1)->Q_i,    b_i:Q_i->X_i.

The initial image lies in JQ_1. Every intervening a_(i+1)b_i has
image in JQ_(i+1), and by A-linearity sends J^sQ_i into
J^(s+1)Q_(i+1). Before applying b_n the image lies in J^nQ_n.
Taking n=ell proves the first assertion of (1).

If A is self-injective, every map b:Q->Y into a projective-free
module kills soc Q. For an indecomposable projective Q_i its socle
is simple and essential. A map nonzero on that socle is therefore
monic, and its embedding splits because Q_i is injective. This
would give Y a projective summand. Since J^(ell-1)Q is contained
in soc Q, the same product argument now works for n=ell-1.
For ell=1 the projective-free category contains only the zero object.

Sharpness holds over every field. For ell>=3, take
A=k[x]/(x^ell) and X=A/(x^(ell-1)). Then

    End_A(X)=k[x]/(x^(ell-1)),    P(X,X)=(x).

Indeed maps X->A have image in xA, and multiplication by x factors
through A. Its (ell-2)nd power is nonzero. The bound for ell=2
is P=0. On a category containing projective objects, P instead
contains their identities; (1) cannot be used there unchanged.

Let pi denote stable quotienting. Nilpotence of P shows that a
stable isomorphism between projective-free indecomposables lifts to
an ordinary isomorphism. Thus ordinary and stable radical maps
between these indecomposables correspond under pi. In a radical
factorization, a projective intermediate has zero stable image.
Conversely, every stable radical factorization has ordinary radical
representatives after decomposing its terms into projective-free
indecomposables. Consequently, for every n>=1,

    pi(rad_mod^n(X,Y))=rad_st^n(X,Y).                              (5)

For the fixed pair X,Y the spaces on the left before quotienting
form a descending sequence in the finite-dimensional Hom_A(X,Y).
They eventually stabilize. Intersecting (5) therefore proves (2),
and also

    pi^(-1)(rad_st^infinity(X,Y))
       =rad_mod^infinity(X,Y)+P(X,Y).                             (6)

Neither P being contained in rad_mod^infinity nor their intersection
being zero follows. Both distinctions matter in Section 5.

## 3. The ambient stable radical has explicit finite depth

Assume the symmetric stable-brick hypotheses of Section 1. The
preceding string theorem identifies thick_st(M) with
thick_(D(k[z]))(k), where |z|=2, and sends Z_r to k[z]/(z^r).
Its actual ambient stable AR triangles are

    Z_s[-2] -> Z_(s+1) direct_sum Z_(s-1)[-2]
       -> Z_s -> Z_s[-1],    Z_0=0.                              (7)

Every indecomposable is a shift Z_r[j]. The displayed meshes and
their translates give both incoming and outgoing irreducible
neighbors of every such object in the ambient category. No neighbor
leaves thick_st(M), so its two internal components, distinguished
by the parity of j, are whole ambient stable components. No assertion
about ordinary components being permuted by Omega is required.

Fix X=Z_r[2a]. The polynomial model gives

    Hom_st(X,Z_t[2c]) !=0
       iff max(0,t-r)<=c-a<=t-1,                                (8)

and the Hom space then has dimension one. A map is represented by
the image z^(c-a) of 1. The inequalities say respectively that this
power exists, is annihilated by z^r, and is nonzero in k[z]/(z^t).
A two-generator semifree resolution
has its second generator in odd degree, so it contributes no
additional even-degree maps or homotopy boundaries to (8).

Give Z_t[2c] height h=2c-t. Each predecessor in (7) has height
h-1; its shift index c stays the same or decreases by one. A
predecessor at depth n from Y=Z_s[2b] consequently has height

    h=2b-s-n.

If it has nonzero Hom from X, (8) gives c>=a and t<=c-a+r.
Therefore h>=c+a-r>=2a-r. If n>2(b-a)+r-s, every such Hom space
is zero.

The use of the AMBIENT radical here is essential. If p:E_Y->Y is
a right almost-split map, then rad_st(-,Y)=image Hom_st(-,p).
For all n>=1,

    rad_st^n(X,Y)=p rad_st^(n-1)(X,E_Y).                          (9)

Indeed, write a radical-n product as v u with v radical and
u in rad_st^(n-1). Factoring v=p h puts h u in that same ideal
power, even if v's source lies outside thick_st(M). The reverse
inclusion follows since the indecomposable components of p are
radical. Iterating (9) expresses rad_st^n(X,Y) through the actual
depth-n predecessor paths. The Hom vanishing just proved yields (3).

The bound is exact when Hom_st(X,Y) is nonzero. Put u=b-a and
v=r+u-s. Criterion (8) gives u,v>=0 and u<=s-1. Take u arrows

    Z_j[2c] -> Z_(j+1)[2c+2]

represented by multiplication by the polynomial variable, followed
by v quotient arrows Z_j[2c]->Z_(j-1)[2c]. Their composite is
multiplication by z^u into the length-s target. It is nonzero
because u<=s-1. The path has u+v=2(b-a)+r-s arrows. Equation (3)
excludes membership in the next radical power. If u=v=0 this is
the identity at X=Y, of radical depth zero.

## 4. The restricted infinite radicals

Every map between distinct ambient stable AR components belongs
to every radical power. To see this directly, repeatedly factor
through right almost-split maps as in (9). All predecessors of the
target stay in its component and are nonisomorphic to the source,
so the remaining maps are radical at every finite stage.

On thick_st(M), the ambient infinite radical therefore vanishes
between vertices of the same parity component and equals the full
Hom space between different components. Its square is zero: two
nonzero factors would return to the same component, and their
composite still belongs to the infinite radical there. This also
holds for finite direct sums.

Let C_M be the full category of projective-free ordinary modules
whose stable images lie in thick_st(M). Restrict the ambient
ordinary infinite radical to C_M and call it I. Equation (2) and
the stable square-zero result imply I^2 is contained in P|_(C_M).
Applying (1) gives (4). Restricting instead to the representatives
of one stable component gives the stronger exponent ell-1.

These are restricted ideals: intermediate objects in their powers
belong to C_M. Maps which factor through arbitrary other ambient
objects are not bounded by (4). Adding projectives gives a larger
Frobenius preimage, where P contains projective identities. Neither
that category nor C_M has been shown to be abelian or closed under
all ordinary submodules and quotients. No whole-module-category
nilpotence or representation-type theorem applies without checking
those additional hypotheses.

## 5. A four-dimensional countertest to radical lifting

Let char k!=2 and take the symmetric local algebra

    B=k[x,y]/(x^2,y^2).

The coefficient of xy is a symmetrizing form. For r>=1 put
U_r=k^r direct_sum k^r, and let

    x(u,v)=(0,u),    y(u,v)=(0,J_r u),
    J_r=I+N_r,       N_r e_i=e_(i-1), N_r e_1=0.

Both xy and yx act as zero. Commuting with x and y shows that the
ordinary maps U_r->U_s are exactly

    [[C,0],[D,C]],    C J_r=J_s C,    D arbitrary.                 (10)

In End_B(U_r), the pure-D maps form a square-zero ideal with
quotient k[N_r], a local ring. Thus U_r is indecomposable. It is
nonprojective because xy annihilates it but not B, the only
indecomposable projective. Different r give nonisomorphic modules.

Every map f:U_r->B is given by row vectors b,c as

    f(u,0)=x bJ_r u+y b u+xy c u,
    f(0,v)=xy b v.

A map g:B->U_s is determined by g(1)=(p,q). Their composite is
pure-D with D=J_s H+H J_r, H=p b. Sums of rank-one matrices span
all H, so maps through finite projectives are exactly the image
of this Sylvester operator. It is

    H |-> 2H+N_s H+H N_r.

The last two operators commute and their sum is nilpotent, of
exponent at most r+s-1. Since 2 is invertible, the full operator
is invertible. Thus every pure-D map, and only such a map, factors
through a projective. In particular

    End_st(U_1)=k,    rad_st^infinity(U_1,U_1)=0.                  (11)

Nevertheless the nonzero endomorphism x_(U_1) lies in the ordinary
infinite radical. For n>=2 take f_n:U_1->U_n with C=0,D=e_n.
For j>=2 take q_j:U_j->U_(j-1) with D=0 and C_j the quotient

    C_j e_1=0,    C_j e_i=e_(i-1) for i>=2.

These satisfy (10), and their ordinary composite is

    q_2 q_3 ... q_n f_n=x_(U_1).                                (12)

All n factors are maps between nonisomorphic indecomposables and
are therefore radical. This proves nonzero ordinary infinite
radical at U_1, despite (11). It lies in P(U_1,U_1)=k x_(U_1),
whose square is zero; in fact the whole projective-free P satisfies
P^2=0 since B has Loewy length three.

The example satisfies no self-orthogonality hypothesis. Identify
U_1=B/(y-x). The equalities

    ann(y-x)=(y+x),    ann(y+x)=(y-x)

give a two-periodic minimal resolution, with alternating maps
y-x and y+x. Applying Hom_B(-,U_1) gives alternating differentials
0 and 2x, starting with degree-zero differential zero. Since x
has equal one-dimensional image and kernel,

    dim_k Ext_B^i(U_1,U_1)=1 for every i>=1.                      (13)

This proves the failed lifting statement by an explicit all-degree
argument. It does not refute a stronger bridge using the complete
self-orthogonality hypothesis, and it asserts nothing about the
generalized-standardness of a whole ambient tube.

## 6. Literature and canonical implications

The load-bearing Tate model, interval classification, polynomial
model and ambient AR triangles are the earlier agent proofs in
[HI91's string note](2026-09-10-114734-self-orthogonality-infinite-radicals-and-auslander-reiten-components.md)
and its cited source checks. The new radical bounds and the
four-dimensional countertest are proved above.

The local catalog and exact source were also checked for Kosmas
Diveris and Marju Purin, *Vanishing of self-extensions over symmetric
algebras*, arXiv:1309.1088v1, `source/arxiv-source.tex`, lines
150–171 and 420–430. Their theorem already forces stable type
Z A_infinity from the weaker hypothesis of eventual self-Ext
vanishing over symmetric Artin algebras. Thus the component shape
itself is not a new literature claim. Their theorem does not supply
the missing ordinary radical vanishing. Publication novelty of the
present bounds is not certified.

The stable-brick part of HI91 gains explicit ambient radical depth
and the restricted square-zero conclusion. The general projective-
factor bound, exact quotient identity and lifting countertest are
an independently reusable obstruction. The previous exclusion of
generalized-standard ordinary components remains valid. No new
classical resolution or change to the campaign's completion count
follows.
