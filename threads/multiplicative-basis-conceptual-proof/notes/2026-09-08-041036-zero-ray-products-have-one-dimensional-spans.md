Date: 2026-09-08T04:10:36+09:00
Agent: Codex; endpoint-socle audit and finite-type counterexample by /root/audit_two_object_return
Status: proved/agent; the full normed multiplicative-basis theorem remains open

# Zero ray products have one-dimensional span products

## 1. Statement

Let A be basic and representation-finite over an algebraically closed
field, in any characteristic. Write P for its ray category and
A0=kP for its categorically graded projective companion. Composition
is left to right. For composable rays r:x->y and s:y->z with
rs=0, let q_y be the generating radical ray of the local ring
at y. If that ring is scalar, all the conclusions below hold
with no positive insertions.

There is at most one h>=1 for which

```text
u=r q_y^h s != 0.                                   (1)
```

If it exists, u is annihilated by both outer local radicals.
It is the last ray in the whole endpoint chain P(x,z).
For any basic representation-finite algebra B with the same ray
category P and endpoint subbimodules U_r and U_s, their span product is

```text
U_r U_s = 0, or U_u with dim U_u=1.                 (2)
```

Thus the literal product of representatives of a zero ray pair is
always zero or a scalar multiple of one prescribed ray representative.
It cannot be a sum of that ray and a deeper ray. This applies
to arbitrary ray transversals, not just to a specially normalized one.

There is no primitivity or characteristic-two hypothesis. The proof
uses the previously established restriction on unequal endpoint actions.
The assertion is about annihilation by the two local radicals;
annihilation by the full radical of A is false, even in a small
representation-finite monomial example proved below.

## 2. A first insertion lies in the endpoint socle

Suppose rs=0 but r q_y s!=0. In particular r q_y!=0.
Consider the whole Hom space A0(x,y), which is cyclic over at
least one endpoint ring. If it were cyclic at x, multiplication
by q_y on this Hom would equal multiplication by a power q_x^a,
with a>=1. Homogeneity and its normed chain basis give an exact
power, and its nonzero action rules out a scalar outer ring.
This identity holds on every ray of the whole Hom, including r.
It would give

```text
r q_y s = q_x^a(rs) = 0,
```

a contradiction. Thus the whole Hom is cyclic at y, and is
not cyclic at x. Write its basis as f,f q_y,...,f q_y^(l-1).
If the outer radical generator acts nontrivially, its action is

```text
q_x f = f q_y^a, a>=2.
```

The [unequal-action theorem](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 1, gives l=a+1. Hence q_x f q_y=0, and therefore
q_x r q_y=0 for every ray r in this Hom. If the outer
action is zero, the same conclusion is immediate. Consequently
q_x(r q_y s)=0.

The dual argument gives (r q_y s)q_z=0. Scalar endpoint rings
have zero radical and need no separate argument. Cases with a
coincident middle and outer object are already excluded by the
cyclic-at-the-outer-endpoint contradiction above.

The whole Hom A0(x,z) is uniserial over its endpoint tensor
algebra. Its socle is one-dimensional. A nonzero ray annihilated
by both endpoint radicals is therefore its last ray.

Notice that the first contradiction uses any power q_x^a. It
does not require a=1 and does not use a primitive character.

## 3. Uniqueness and transport to arbitrary forms

Let h be the least positive integer for which (1) survives.
The ray r'=r q_y^(h-1) is nonzero, r's=0, and
r'q_y s=u!=0. Section 2 applies and puts u in the last
ray of A0(x,z).

Any subsequent surviving insertion r q_y^j s, j>h, would have
the same endpoints and strictly larger categorical degree, since
g(q_y)>0. Endpoint ray degrees increase strictly along the chain.
There is no such degree above its last ray. Thus no later
insertion survives. This does not exclude a preceding gap of zeros:
h need not equal one.

The [intrinsic span-product theorem](2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
Section 4, identifies U_r U_s in every B with these rays as
the subbimodule of the first surviving insertion, or zero when
none survives. The last-ray subbimodule has dimension one. This
proves (2) and the assertion about arbitrary representatives.

In a finite free polynomial family whose scalar fibres are representation-finite,
with a basis specializing to the prescribed ray transversal in every fibre,
the same statement
holds over the polynomial ring. Every coefficient outside u vanishes
at every scalar fibre and hence is the zero polynomial. The
infinite algebraically closed base field suffices, also for several
parameters. Thus the whole product is f(T)b_u(T), or zero.

For the homogeneous one-parameter family of a positive primitive
character chi, write c_y for the character of q_y. Homogeneity
further implies that any nonzero scalar coefficient has the form

```text
f(T)=alpha T^n,       n chi=h c_y.                  (3)
```

Since chi is primitive in a free lattice, (3) requires
c_y=m chi with an integer m>=1 and n=hm. In a descended
F2 family, alpha is zero or one. At T=1 every zero-ray pair
therefore already multiplies to zero or one basis element with
coefficient one. Products of nonzero ray pairs can still have sums;
this result does not normalize those products.

## 4. Global radical annihilation is false

Consider the monomial algebra with quiver and relations

```text
x --b--> y --c--> z --d--> w,
          q:y->y,
q^2=0, bc=0.
```

Its fourteen surviving paths are the four identities and

```text
q,b,c,d; bq,qc,cd; bqc,qcd; bqcd.
```

In particular bc=0 and u=bqc!=0, while ud=bqcd!=0.
The outer local rings at x,z are scalar, so this respects the
endpoint-socle theorem. We give an elementary proof of finite type
to certify the counterexample without a string-classification input.

A module is a diagram (X,V,Z,W;B,Q,C,D), with Q^2=0 and
CB=0, where the displayed letters are linear maps in the direction
of the quiver. Forget Q temporarily. Interval decomposition of the
line x->y->z->w, obtained by choosing bases for successive kernels
and images, splits off the four possible interval types with V=0.
They remain direct summands after restoring Q, since Q acts only
on V. In the remainder B is injective, C is surjective, and D
is surjective. It is equivalently the vector space V with Q^2=0
and a flag

```text
0=F_0 subset F_1=U subset F_2=K subset F_3=L
      subset F_4=V,
X=U, Z=V/K, W=V/L,
U=im B, K=ker C, L=ker(DC).
```

There are no additional restrictions on Q and this flag.
Every square-zero Q has a Jordan basis adapted to any such flag.
Indeed choose a basis of im Q simultaneously adapted to the two
flags im Q intersect F_i and Q(F_i). Any two flags admit a
common adapted basis by successively splitting their intersections.
Extend that basis to ker Q, adapted to ker Q intersect F_i.
For each chosen image basis vector u, let j be the first index
with u in Q(F_j) and choose a preimage v in F_j.
The chosen kernel vectors and all these preimages form a Jordan
basis. They are adapted to F_i: their kernel part spans
ker Q intersect F_i and the images of the preimages chosen in
F_i form a basis of Q(F_i).

It follows that (V,Q,F) splits into blocks of dimension one or
two. A singleton has one of four filtration positions. A Jordan
pair Qu=v, Qv=0 has two ordered filtration positions, giving
at most sixteen types. Along with the four intervals avoiding y,
this gives at most twenty-four indecomposable types. Hence the
algebra is representation-finite over every field.

The positive path grading and the displayed endpoint chains identify
the monomial basis with its rays, as in
[projective-ray comparison](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md),
Section 2. There are no nonzero path identifications, so ray weights
are freely specified by the four arrow weights; in particular the
loop character is primitive. The example disproves global right
radical annihilation even at a primitive character. Its opposite
disproves global left annihilation.

## 5. Zero-product cocycles integrate simultaneously

Call a vertex-normalized two-cochain mu supported on zero-product
stems if mu(r,s)=0 when rs!=0 or when no middle insertion
survives, and otherwise mu(r,s) is a scalar multiple of the
unique stem u in (1). This is a condition on its values,
not an assertion that these cochains form a cochain subcomplex.

For any two such cochains mu and nu, every insertion vanishes:

```text
mu(nu(a,b),c)=0,       mu(a,nu(b,c))=0.              (4)
```

Indeed a nonzero value u of nu is killed by both endpoint
radicals. If uc!=0, mu(u,c)=0 by its support condition.
If uc=0, every middle insertion u q^j c is zero too,
so this pair has no stem and again mu(u,c)=0. The
other equality is dual. Bilinearity proves (4) on all inputs.

Consequently, if mu_1,...,mu_d are Hochschild two-cocycles with
this support, then

```text
a*b=ab+sum_i T_i mu_i(a,b)                           (5)
```

is associative over the full polynomial ring: the linear associator
coefficients are their cocycle equations and all quadratic coefficients
vanish separately by (4). There are no higher coefficients.
The original split identities remain identities. Positive homogeneous
cochains give a positive filtered deformation of A0.

Over F2, every specialization T_i in {0,1} has a normed
multiplicative basis on the original ray labels. Surviving P-products
are unchanged. A zero P-product has at most one possible output
u across all summands, and its coefficient lies in F2, hence is
zero or one. The positive-deformation and ray-comparison theorems identify
these basis elements with the prescribed rays after extension to k.
They therefore form a basis on intersection with every ordinary
radical power. No square-zero assumption on an auxiliary derivation
is needed for this construction.

In particular, suppose for each residual character chi_Gamma we can
find such a homogeneous F2 cocycle whose ordinary Hochschild class
is nonzero. Their simultaneous family (5) realizes every binary
marking. To check this without inferring it merely from tangent
spaces, apply the polynomial module lifting and mesh normalization
of the [marking-polynomial proof](2026-09-07-192501-independent-middle-families-and-a-linear-marking-criterion.md),
Sections 3–4, to this free positive family. Each mesh parameter
is a homogeneous polynomial over F2 of character chi_Gamma.
The residual characters form part of an integer basis, so the
only possible monomial is T_Gamma. Its coefficient is one by
the nonzero first-order class and the projective restriction isomorphism.
Thus its marking polynomial is exactly T_Gamma. The existing
binary-form classification then supplies the normed basis for the
given algebra; the original matrix enlargement treats the nonbasic case.
Existence of these cocycles for every residual character remains open.

## 6. A sufficient integral lifting problem

The [Bockstein theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md)
represents every positive residual class by a derivation Dbar of
F2 P. Fix its primitive character chi. It is sufficient to
find a vertex-normalized, weight-chi integral cochain D on Z_2 P
lifting Dbar and satisfying only the nonzero-product Leibniz equations

```text
D(rs)=D(r)s+rD(s)        whenever rs!=0.             (6)
```

The lifting problem deliberately imposes no Leibniz equation on a
zero pair. Since Dbar is an actual derivation, mu=dD/2 is
an integral Hochschild cocycle. By (6) it vanishes on surviving
ray products. For a zero pair rs=0, a possible term D(r)s
is a first endpoint successor of r, multiplied by s: primitivity
and whole-Hom endpoint generation give exactly one generating loop.
An outer-loop successor contributes q_x(rs)=0. A middle-loop
successor contributes a scalar multiple of r q_y s. The dual
description applies to rD(s). Thus mu is supported on the
zero-product stems of Section 5, and its reduction gives the desired
cocycle with its original nonzero Bockstein class.

This reduces basis existence to finding the lifts in (6) for
one Bockstein representative per residual character. Surjectivity of
reduction for all solutions of the nonzero-product equations would
be a sufficient stronger assertion. Neither assertion has been proved.
This is a smaller system than the full derivation-lifting problem:
the known characteristic-two obstruction is allowed to remain on its
zero products, where Section 5 converts it directly into a normed family.

## 7. Audit and canonical implications

The independent auditor first proved the arbitrary-ray endpoint-socle
statement under a primitive-character assumption. The lead identified
that the outer-generation contradiction works for every power; the
auditor checked the stronger statement, uniqueness, and transport by
the intrinsic span-product theorem. The auditor supplied the analytic
four-object example and its flag-basis finite-type proof; the lead
checked both the path table and the linear-algebra decomposition.
An exact-text audit passed after explicitly retaining representation-finiteness
of the scalar fibres in the polynomial assertion.
The auditor then checked Sections 5–6 separately, including all mixed
insertions, the polynomial marking argument over F2, and the sufficient
nonzero-product lifting condition. These sections passed without a repair.
No source black box or computation is added.

The theorem removes tail sums from every zero-ray product at all
orders, including nonprimitive middle characters and several parameters.
Sections 5–6 give a sufficient first-order construction with no further
integration obstruction: represent each residual class by a cocycle
supported on zero-product stems. The nonzero-product integral lifting
problem is one route to that construction. Existence of such representatives,
simultaneous normalization of surviving ray products in a given form,
and critical-corner occurrence all remain open.
