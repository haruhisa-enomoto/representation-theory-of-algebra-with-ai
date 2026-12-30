# Quantum orbit endomorphisms and the nonclassical conjecture pool

Date: 2026-09-11T09:50:41+09:00
Agent: /root
Status: proved/agent for the endomorphism-family theorem and applications;
proved/literature for the precise stable telescope case specified below.
No independent review of the new family theorem has been performed.

The owner clarified that further counterexample searches using the rank
example should cover every eligible conjecture in homological-implications,
including categorical and nonclassical assertions. The preceding
[transfer-obstruction note](2026-09-11-093952-quantum-rank-example-transfer-obstructions.md)
was not a sufficient investigation of that scope.

## An entire family satisfies derived delooping

Let k be any field, q in k* of infinite order, and

    S=k<x,y>/(x^2,y^2,xy+qyx).

Use LEFT S-modules C(t) with xe=tf, ye=f, xf=yf=0. Choose nonzero
parameters t_1,...,t_r in distinct q^Z-orbits, with r>=1. Set

    G=S direct_sum C(t_1) direct_sum ... direct_sum C(t_r),
    E=End_S(G), F=Hom_S(G,-).

Composition is ordinary, so F takes values in RIGHT E-modules. Then

    findim_left E = BigFindim_left E = ddell_right E = dell_right E = 2. (1)

More strongly, for every h>=1 the simple at S has h-delooping level at
most one, and each simple at C(t_i) has h-delooping level at most two.
Thus the maximum of the simple h-delooping levels is exactly two.

The h-delooping level of X is the least d>=0 for which Omega_E^d X
is a stable summand of Omega_E^(d+h) Y for some finite E-module Y.
All witnesses below are actual isomorphisms, so no stable cancellation
assumption is required.

The case r=1, including its two exceptional band steps, was proved with
independent audits in
[the earlier exact-delooping note](2026-09-11-012953-exact-delooping-of-a-quantum-exterior-endomorphism-algebra.md).
The main new point is a uniform construction for the simple at S when r>=2.

### Relative syzygies for the simple at S

Write z=yx. For n>=1 let U_n have top basis e_0,...,e_n and radical
basis f_0,...,f_(n-1), with

    x e_j=f_j (j<n), x e_n=0,
    y e_0=0, y e_j=f_(j-1) (j>=1),

and x,y killing the radical. Put U_0=k. These are S-modules because
all products of two radical generators act by zero. U_1 is isomorphic
to J=rad S: take e_0=-q^(-1)y, e_1=x, f_0=z.

Let L_S be the simple top of F(S). Then

    Omega_E L_S=F(J)=F(U_1).                            (2)

Indeed every noninvertible endomorphism of S has image in J, and every
map C(t_i)->S has image in J. This identifies the radical of F(S).

For n>=r, put m=n+1-r. We prove

    Omega_E F(U_n)=F(U_m).                             (3)

Define top vectors v_i=sum_(j=0)^n t_i^(n-j)e_j and radical vectors
w_i=sum_(j=0)^(n-1) t_i^(n-1-j)f_j. Sending e to v_i and f to w_i
is a map C(t_i)->U_n, since xv_i=t_i w_i and yv_i=w_i.
Let

    A_n=S^m direct_sum C(t_1) direct_sum ... direct_sum C(t_r)

map to U_n by sending the regular generators to e_0,...,e_(m-1),
and the remaining summands by these maps. Its map on tops is an
isomorphism: the last r coordinates of the v_i form a Vandermonde
matrix in the distinct parameters t_i.

This epimorphism is a right add(G)-approximation. Any map C(t_i)->U_n
is a scalar multiple of the displayed top map plus a socle map.
Every socle map factors through S: use the embedding

    j_i:C(t_i)->S, e |-> x-(t_i/q)y, f |-> z,

and the surjectivity of x-(t_i/q)y from the top of U_n onto its radical.
A map S->U_n lifts through the epimorphism A_n->U_n. Hence the top maps
and these factorizations account for all maps from G. Since the map
on tops is an isomorphism, an endomorphism fixing A_n->U_n induces the
identity on the top of A_n and is invertible. Thus the approximation
is right minimal. Applying F gives a projective cover.

We identify its ordinary kernel K explicitly. Its elements have zero
top in A_n. Apart from arbitrary coefficients of the m vectors z_j,
write the coefficients in the regular summands as a_j x+b_j y and
in C(t_i) as c_i f. Projection to the pair (a,b) identifies the quotient
of K by span{z_j} with

    H={(a,b): sum_j (a_j x e_j+b_j y e_j) belongs to W},
    W=span{w_1,...,w_r}.

The w_i are independent since r<=n, so the c_i are uniquely determined.
The intersection W with span{f_0,...,f_(m-1)} is one-dimensional, and
its nonzero generator w has nonzero last coordinate. To see this, the
last r rows (indices m-1,...,n-1) of the w_i form an invertible
Vandermonde matrix. Thus the intersection with the smaller span through
f_(m-2) is zero; the dimension formula forces the asserted intersection.

Consequently H has free coordinates b_0,...,b_(m-1),h, with

    a_j=h w_j-b_(j+1) (j<m-1), a_(m-1)=h w_(m-1).

Let J_0 be the nilpotent left shift on k^m. On H, the radical actions
into span{z_j}=k^m are therefore

    x(b,h)=-q b,       y(b,h)=-J_0 b+h w.               (4)

The vectors w,J_0 w,...,J_0^(m-1)w are a basis, since w_(m-1) is nonzero.
For explicit normalization choose top vectors

    a'_0=(0,1),
    a'_j=(-q^(-j) J_0^(j-1)w,0), 1<=j<=m,

and radical vectors f'_j=q^(-j)J_0^j w, 0<=j<m.
Equation (4) gives xa'_0=0, xa'_j=f'_(j-1), ya'_j=f'_j for j<m,
and ya'_m=0. Reversing the top and radical bases gives exactly U_m.
Thus K=U_m and (3) follows. These are symbolic identities over the
stated field, with no finite computation involved.

For any h>=1, take n=1+(h+1)(r-1). Repeated use of (3), always with
input index at least r, gives

    Omega_E^(h+1) F(U_n)=F(U_1)=Omega_E L_S.

This proves h-delooping level at most one for L_S when r>=2. The case
r=1 uses the periodic F(J) from the earlier note.

### Relative syzygies for the other simples

Let L_i be the simple top of F(C(t_i)). All nonisomorphisms from G
to C(t_i) factor through its ordinary projective cover S->C(t_i).
For the diagonal socle endomorphism the factor is nonzero because
composition with j_i has coefficient t_i(1-q^(-1)). For another selected
parameter the stable Hom is zero by the distinct-orbit hypothesis.
Thus F(S)->rad F(C(t_i)) is a projective cover, with kernel F(C(qt_i)):

    Omega_E^2 L_i=F(C(qt_i)).                          (5)

The band syzygy chain proved for the r=1 case remains valid after adjoining
the other selected modules. Indeed every map from another C(t_j) into
any term in the t_i-orbit thick subcategory factors through a projective
S-module, by the all-shift stable orthogonality of distinct orbits. Each
ordinary epimorphism in that chain therefore remains a right approximation
for the larger G. Minimality and the ordinary kernels are unchanged.

Explicitly, for N>=1 the inherited identity is

    Omega_E^(N+1) F(C(q^(-N)t_i))=F(C(qt_i)).

It uses ordinary band covers except for two steps, whose kernels are
C_2(t_i) and C(qt_i), checked in the earlier note in every characteristic.
Taking N=h+1 and using (5) proves the h-delooping bound of two.

### Lower bound and equality

The generator-cogenerator G has a nonzero first self-extension, so
Mueller's formula gives domdim E=2. For an exact source locator and side
conventions, see the previous transfer-obstruction note, section 2.
Start the finite left regular injective resolution as

    0->E->I^0->I^1->K_2->0,

where I^0,I^1 are projective-injective. Write K_1=coker(E->I^0).
Since E is not selfinjective, 0->E->I^0->K_1->0 does not split, and
Ext_E^1(K_1,E) is nonzero. Dimension shifting gives Ext_E^2(K_2,E)
nonzero. The displayed sequence is a projective resolution of length two,
so pd_E K_2=2. Combining this with the upper bounds and claim 41 gives (1).
The maximum of the simple h-levels is at least its h=1 value, and hence
is also two for every h.

## The Extension Conjecture and the ordinary corner quotient

For r>=2 the Gabriel quiver of E has no loops. At each C(t_i) vertex,
the radical of its endomorphism ring is spanned by the socle map, which
factors as C(t_i)->S->C(t_i) with nonzero coefficient. Thus it belongs
to rad(E)^2. At the S vertex, the two-step composites through C(t_i)
have images of 1 equal to x-(t_i/q)y modulo J^2. Two distinct parameters
span J/J^2, while J^2 already lies in rad(E)^2. Hence there is no loop
at that vertex either. This checks every vertex.

For r=1 the simple at C(t_1) still has no first self-extension. The
simple at S satisfies dim Ext_E^n(L_S,L_S)=1 for all n>=1: the prior
periodic radical proof gives P_n=F(S) direct_sum F(C(t_1)) at every
positive degree in its minimal resolution. Therefore the Extension
Conjecture holds for E for every r>=1, vacuously at every vertex when r>=2.
Its hypothesis is on a SIMPLE ordinary-algebra module; the original C(t)
is not such a witness. A primary formulation is Cibils--Lanzilotta--Marcos--
Solotar, arXiv:2509.05135v2, source lines 1192--1209.

If e is the idempotent of the S summand, then

    E/EeE = End_stable(S)(direct_sum_i C(t_i)) = k^r.

The diagonal stable endomorphism rings are k, and cross-orbit stable Hom
vanishes. Thus killing the projective corner makes the surviving simples
semisimple; it discards the first self-extension instead of transporting it.
The triangulated quotient W retains that extension, and is not Db(k^r).

## Stable telescope: a positive theorem explicitly covers S

Jan Stovicek, *Telescope conjecture, idempotent ideals, and the transfinite
radical*, Trans. Amer. Math. Soc. 362 (2010), 1475--1489,
DOI 10.1090/S0002-9947-09-04812-0, arXiv:0802.2189v2, proves the stable
telescope conjecture for selfinjective Artin algebras with vanishing
transfinite radical. The exact theorem is at source `arxiv-source.tex`,
lines 493--506. Compact objects here are stable finite modules, line 493.

The source's examples, lines 637--679, explicitly include algebras
Lambda_(n,qbar) with relations x_(i+1)y_i+q_i y_(i+1)x_i=0,
x_(i+1)x_i=y_(i+1)y_i=0. Setting n=1 and q_1=q gives precisely S.
The source assumes an algebraically closed field in this family. Thus over
C (and every algebraically closed field with the specified q) the usual
stable telescope conjecture HOLDS for S. This is an exact literature
application, not a new proof or a counterexample.

In particular the localizing closure of W in the stable category of ALL
S-modules is generated by its finite generators. The absence of adjoints
for T inside Db of finite modules does not contradict this: the large
stable category allows infinite modules in approximation/localization
triangles. The stronger source result covers every smashing localizing
subcategory of this large stable category, not just the one constructed
from W. No claim about every nonstable torsion pair is made here.

Official source: https://arxiv.org/abs/0802.2189v2. Its versioned source
was fetched through the repository helper and cataloged automatically.

## Disposition within the full pool

- Derived delooping: the entire E family has exact value two by (1), so
  adding arbitrarily many distinct parameter orbits does not give a
  counterexample. This extends the previous one-orbit result.
- Extension / Very Strong No Loop: the entire E family satisfies the
  conjecture, as just proved. The ordinary corner quotient is semisimple.
- Stable telescope: a checked published theorem covers the base algebra
  over an algebraically closed field; nonadmissibility of T is insufficient.
- Compact Wakamatsu-silting: claim 28 applies because the base S has
  findim zero and the E family has left findim two. The corresponding
  compact Wakamatsu-silting statements therefore hold by that fixed-algebra
  implication. Failure of strong generation of T does not supply the
  required compact Wakamatsu-silting object.
- Proper semi-Gorenstein-injective relative resolutions: the short-local
  base and its one-point extensions remain in the positive scopes of
  claims 51 and 145. The prior ordinary/proper distinction is retained.
- Keller's singular Hochschild comparison: these split basic algebras are
  already within claim 66's positive scope. Their pathological subcategories
  do not contradict that comparison.
- Rank and eventual regular Ext: retain the independently proved rank
  result and the existing Li refutation. Neither is counted again.

This is a broader targeted test of the existing construction, not an
exhaustive exclusion of every construction or conjecture in the pool.
Same-orbit collections, longer band modules, and different gluing need
separate analysis; the distinct-orbit hypothesis is essential to the
band-transfer proof. No new universal conjecture resolution was obtained.

## Canonical implications

Strengthen claim 147 from one orbit to arbitrary finite collections of
distinct orbits, add the loop and ordinary quotient statements, and preserve
the earlier independent audits only for their original one-orbit scope.
Record the exact stable telescope literature in claim 151. The current
free goal remains open and no manuscript work is authorized by this note.
