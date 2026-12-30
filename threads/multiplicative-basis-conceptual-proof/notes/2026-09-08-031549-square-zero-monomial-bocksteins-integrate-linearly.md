Date: 2026-09-08T03:15:49+09:00
Agent: Codex; independent proof audit and analytic counterexample by /root/audit_two_object_return
Status: proved/agent; general square-zero representatives and normed bases remain open

# Square-zero monomial Bocksteins integrate linearly

## 1. Exact scope

Let R=Z_2 and let A_R have a finite normed multiplicative basis,
including split primitive identities. Let D be an R-linear map
that fixes these identities at zero, preserves endpoints, and sends
each basis element to another basis element or zero. Assume that
its reduction Dbar is a derivation and satisfies Dbar^2=0.
Then

```text
mu(a,b)=(D(a)b+aD(b)-D(ab))/2                         (1)
```

is an integral, normalized two-cocycle. Each value on a basis pair
is itself a basis element or zero. More strongly,

```text
a *_T b=ab+T mu(a,b)                                 (2)
```

is an associative unital multiplication on the free module
A_R[T]. It has no higher corrections. If D has positive homogeneous
weight chi, so does mu, and (2) is a positive filtered deformation.
Its first-order reduction is the Bockstein of Dbar.

This is a conditional explicit construction supplementing the
[Bockstein theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md).
That theorem does not prove that every residual class has a
square-zero derivation representative. Nor does (2) give a normed
basis: when both terms on its right survive, their sum need not
be a displayed basis element. No such universal assertion is made.

## 2. The monomial identities

Write dD(a,b)=D(a)b+aD(b)-D(ab). On a basis pair its
coefficients belong to {-1,0,1,2}. They are even because Dbar
is a derivation. The only possible nonzero value is therefore
twice one basis element: the two positive terms coincide and
the negative term vanishes. This proves that mu is monomial
with coefficients zero or one. The identity d^2=0 and
two-torsion-freeness give d mu=0.

The composite D^2 is also monomial with coefficients zero or
one. Since it reduces to zero, it is zero over R itself.
Apply the same coefficient argument to dD(Da,b). Its first
positive term is D^2(a)b=0, so the remaining coefficients are
in {-1,0,1}. They are even and hence all vanish. Likewise
dD(a,Db)=0. Thus

```text
mu(Da,b)=mu(a,Db)=0,
D(Da b)=D(a Db)=Da Db.                               (3)
```

Applying D to dD=2 mu, using D^2=0 and (3), and
cancelling two gives

```text
D mu(a,b)=Da Db.                                     (4)
```

Finally dD(Da,Db)=-D(Da Db) is even and has coefficients
zero or minus one. Consequently D(Da Db)=0.

## 3. Associativity without higher terms

Put nu=D cup D, so nu(a,b)=Da Db. Transport the original
multiplication along 1+tD, whose inverse is 1-tD. Equations
(3)--(4) give the exact transported product

```text
m+2t mu-t^2 nu.                                      (5)
```

There is no cubic term because D(Da Db)=0. With the convention

```text
(mu circle mu)(a,b,c)=mu(mu(a,b),c)-mu(a,mu(b,c)),
```

the coefficient of t^2 in associativity of (5) reads

```text
4(mu circle mu)=-d nu.
```

The Hochschild cup-product differential gives
d nu=2(mu cup D-D cup mu), hence

```text
2(mu circle mu)=D cup mu-mu cup D.                    (6)
```

On a basis triple each of the two terms on the right is
zero or one basis element. Their difference has coefficients in
{-1,0,1}; being divisible by two, it is zero. Equation (6)
and torsion-freeness yield mu circle mu=0. Together with
d mu=0 this proves associativity of (2). Normalization of
D and the split endpoints proves its unit and vertex assertions.

The proof is integral. Reduction and scalar extension preserve every
identity; no cohomology base-change statement enters this lemma.

## 4. Thin homogeneous lines do not replace square-zero

Here is an analytic counterexample to dropping Dbar^2=0 under
only the monomial and grading hypotheses. It is not a counterexample
within the representation-finite ray companions.

Take four ordered objects 0,1,2,3 and their identity basis elements.
There are no reverse Hom spaces, and the radical bases are

```text
A(0,1): a0,a1,a2        A(1,2): b0,b1,b2
A(2,3): c0,c1           A(0,2): p1,p2
A(1,3): q0,q1,q2        A(0,3): r.
```

All unlisted radical products are zero. The nonzero products,
written left to right, are exactly

```text
a1 b0=a0 b1=p1,         a2 b0=a0 b2=p2,
b0 c0=q0,              b0 c1=q1,
b2 c0=b1 c1=q2,
p2 c0=p1 c1=r,
a2 q0=a1 q1=a0 q2=r.                                 (7)
```

This is an associative free R-algebra of rank 18. The only
triples requiring a check are a_i,b_j,c_k. Both parenthesizations
give r exactly when

```text
(i,j,k)=(2,0,0), (0,2,0), (1,0,1), (0,1,1),
```

and give zero otherwise. The table is therefore a normed
multiplicative basis.

Give a_i,b_i,c_i degree 1+i, give p_i,q_i degree 2+i,
and give r degree five. Every endpoint/degree line has rank
at most one. Define the degree-one monomial map D by the chains

```text
a0 -> a1 -> a2 -> 0,    b0 -> b1 -> b2 -> 0,
c0 -> c1 -> 0,          p1 -> p2 -> 0,
q0 -> q1 -> q2 -> 0,
```

with D(r)=D(1_i)=0. Direct substitution in (7) gives dD=2 mu,
where the only nonzero values of mu are

```text
mu(a0,b0)=p1,          mu(b1,c0)=q2,
mu(p1,c0)=r,           mu(a1,q0)=r,
mu(a0,q1)=r.                                         (8)
```

Thus Dbar is a derivation. However,

```text
mu(mu(a0,b0),c0)=r,
mu(a0,mu(b0,c0))=0.                                  (9)
```

Consequently m+T mu is not associative, over R or over F2.
The endpoint rings in this example are semisimple whereas several
Hom spaces have rank greater than one. After reduction their endpoint subbimodules
are therefore not chains. In particular the example does not
refute a stronger theorem using the actual companion's uniserial
endpoint structure and representation-finiteness.

There is a further exact scope restriction: mu in this example
is a coboundary even over R. Define H by

```text
H(b0)=b1, H(c0)=c1, H(q0)=q1, H(q1)=q2,
```

and set it to zero on the other basis elements. Substitution
in (7) gives dH exactly as in (8). Equivalently E=D-2H
is an integral derivation lifting Dbar. Thus the example concerns
associativity of this stipulated monomial Bockstein representative;
it does not obstruct choosing an integrable representative of its
cohomology class, for which zero already works. This additional
identity was checked independently on all composable radical pairs.

## 5. What the endpoint structure does and does not supply

For a residual primitive character chi in an actual companion,
every available weight-chi shift of a ray is multiplication by one
generating endpoint loop of character chi. Here we use the
[cyclic endpoint conclusion](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md),
Section 2: one endpoint generator makes the whole Hom chain cyclic,
not just the chain condition on its subbimodules. Its successive rays
differ by positive multiples of that generating endpoint character; a
positive integer divisor of primitive chi must be one.

There is a useful sufficient condition for associativity without
square-zero: for all flagged composable rays b,c, require

```text
Db Dc!=0  implies  Db c=b Dc!=0.                     (10)
```

To verify sufficiency, suppose mu(mu(a,b),c)=v!=0 and set
u=mu(a,b). The monomial defect rule gives u=Da b=a Db,
v=Du c=u Dc, and D(uc)=0. In particular
v=a Db Dc, so (10) gives w=Db c=b Dc!=0. The same
defect rule gives D(bc)=0 and mu(b,c)=w. Since aw=uc
and Da w=v, the mod-two derivation identity with D(aw)=0
forces a Dw=v. Thus mu(a,w)=v. The reversed argument proves
the converse implication, establishing associativity.

In the endpoint-generated setting the obstruction to a quick proof
of (10) is the right-generated/left-generated case

```text
Db=bq,       Dc=qc,       bq^2c!=0,       bqc=0.     (11)
```

The inference bq^2c!=0 implies bqc!=0 is invalid for a
middle insertion: it is not multiplication of bqc at an outer
endpoint. The other three choices of generating sides do give
(10), using equal-weight ray lines when both endpoint actions
are nonzero. Excluding (11) in the required generality has not
been established. Condition D^2=0 already prevents this failure
for flagged rays, by (3), which is why the proved construction
does not need a separate insertion analysis.

## 6. Independent audit and literature boundary

The independent auditor proved Sections 2--3 with the stipulated
monomial lift, supplied the complete table (7)--(9), and checked
the associativity propagation in Section 5. The lead checked the
nonzero products, all possible composable triple types, the displayed
defect table, and the proof identities analytically. No computation,
new normalization theorem, or new literature input proves these results.

A targeted source check also tested a possible derivation-based shortcut:
R.-O. Buchweitz and S. Liu, *Hochschild Cohomology and
Representation-Finite Algebras*, Proceedings of the London Mathematical
Society 88 (2004), 355--380,
[DOI 10.1112/S0024611503014394](https://doi.org/10.1112/S0024611503014394).
The proof of Lemma 4.2, printed page 376, obtains its Riedtmann
contour presentation directly from reference [6], Section 9.6.
Reference [6] is Bautista--Gabriel--Roiter--Salmeron's 1985 multiplicative-basis
paper. The continuation also invokes that paper's Sections 2.5,
2.7, 6.4, 9.2, and 7.7. This is not an independent route
to the exceptional loop and is not used here.

The Benson source is
`maths-papers/br/buchweitz-liu/Hochschild-cohomology-and-representation-finite-algebras.pdf`.
Its reusable derivative is
`references/derived/text/buchweitz-liu-hochschild-representation-finite.txt`;
Lemma 4.2 is on derivative page 22, lines 1604--1633, and
the bibliography identifying [6] is on lines 1787--1789. The
load-bearing citation on printed page 376 was checked against the
rendered source page. This source check excludes a shortcut; it
does not add a mathematical assumption to Sections 1--5.

## Canonical implications

Square-zero monomial derivations now have an explicit linear integral
integration with zero/one correction values. General monomial derivations
do not share that property merely because homogeneous Hom lines are thin.
The companion-specific possibility remains open, with a concrete second
middle insertion identified as an obstacle to the proposed interchange
argument. Neither the general square-zero choice nor the normed-basis
conclusion has been obtained.
