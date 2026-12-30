Date: 2026-09-08T05:55:23+09:00
Agent: Codex; bounded independent audit and packed module families by /root/audit_two_object_return
Status: proved/agent; universal occurrence of detecting return chains remains open

# Nondeep return chains and a three-object detector

## 1. Statement

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field. Write R_b=k[r]/(r^N),
with N>=3, and suppose the character c_b=chi of r is primitive
in the integer ray-weight lattice. Let S_b be its cyclic return
corner from the
[primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md).
All ray representatives below are the fixed normed homogeneous ones,
and products are composed left to right.

Let X be the set of objects x outside S_b whose whole Hom
generators e_x:b->x and l_x:x->b satisfy

```text
e_x l_x!=0,             r e_x l_x!=0.               (1)
```

Assume X is nonempty. Then the following statements hold in every
characteristic.

1. N=4 and every return in (1) is r^2.
   Both cross Homs have dimension two, generated only at b.
   At x the local ring is either k or k[w_x]/(w_x^2),
   with w_x=l_x r e_x and c_x=3 chi in the latter case.
2. For all x,y in X one has l_x e_y=0.
3. There is a total order X={x_1,...,x_t} and homogeneous comparison
   rays h_ij:x_i->x_j for i<=j, with h_ii the identities, such that

```text
e_i h_ij=e_j,       h_ij l_j=l_i,
h_ij h_jk=h_ik                  (i<=j<=k).           (2)
```

   Every insertion z_ij=l_i r e_j factors as

```text
z_ij=h_it v h_1j,              v=l_t r e_1.          (3)
```

In characteristic two, if v!=0, the global indicator of the zero-pair
class containing (l_t,e_1) has nonzero ordinary Hochschild class. Hence
chi is a residual character, this family marks its component, and
restriction detects the class on the full corner on b,x_1,x_t.
When t=1 this is the earlier two-object detector. Other indicators
of character chi have zero ordinary image, and all detecting return
chains of this character give the same zero-pair class.

Thus a detecting witness may use two distinct nonbase objects. The
argument does not require a nonzero diagonal insertion l_i r e_i.
It does not prove that an actual example without such a diagonal
insertion exists, or refute the former possible two-object injectivity.
Existence of a detecting chain for every residual character remains open.

## 2. A stronger consequence of the existing star

The five-object star in Section 4 of
[the opposite-control proof](2026-09-08-044232-two-local-diagrams-bound-opposite-endpoint-controls.md)
gives the following stronger vanishing. Suppose whole Homs with generators
mu:u->c and nu:c->v are generated only at c, whose radical
generator is q. If

```text
mu q!=0,             q nu!=0,             q^2!=0,
```

then mu nu=0.

Indeed, if mu nu!=0, the same star has all four nonzero
length-two path images mu nu, mu q, q nu, q^2. Its
projection argument uses only these nonvanishings. Failure of outside
generation gives the reverse-product inclusions into (q^2), and fullness
excludes factoring mu or nu through a deeper endpoint layer. These
are precisely its four fork checks. Neither mu q^2 nor q^2 nu
is used in that star argument. Its explicit brick family and
the already proved labelled-category transfer give a contradiction.
No new source shape or transfer theorem is needed.

## 3. Every external nondeep return has order two

Fix x in X and write e=e_x,l=l_x and el=r^a. The
nonzero r el makes re and lr nonzero. If a whole cross
Hom were generated at x, its nonzero b action would be
re=e t^j, or the dual equation, for j>=1. Primitivity gives
chi=j c_x and hence j=1. That Hom is then bitransit.
The bitransit-return theorem forces the whole reverse generators to
return to the primitive generators and places x in S_b, contrary
to the definition of X. Thus both Homs are generated only at b.
In particular a=1 is impossible: el=r and r el!=0 would
again give the primitive bitransit return. Hence a>=2 and r^3!=0.

The complete two-object reduction in Sections 1–2 of
[the two-object restriction proof](2026-09-07-232918-two-object-restrictions-detect-exactly-critical-corners.md)
applies to this static table. Here r is an ordinary loop in
that corner, since all returns through x start at r^a. If
the local radical at x is nonzero, its generator must have
the form

```text
t=l r^s e,                    s>=0.                (4)
```

Otherwise the two ordinary loops and opposite cross arrows give
the established infinite family in a radical-square-zero quotient.
The case s=0 is excluded by Section 2: both re and lr,
and also r^2, are nonzero, so le=0.
For s>=1 the existing higher-insertion reduction gives exactly the
critical corner: a=2,N=4, cross lengths two, t=lre, t^2=0,
and c_x=3 chi. Only these static local reductions are being used;
no global restriction injectivity is an input.

It remains to treat R_x=k. Then le=0, and associativity gives
r^a e=l r^a=0. The two cross lengths m,n satisfy 2<=m,n<=a.
If a>=3, put d=g(r), E=g(e), and in a sufficiently large
finite grading cover select

```text
B_i=(b,i d), i=0,1,2,3,
X_+=(x,E+d),       X_-=(x,E+(2-a)d).
```

This is the same full six-object corner as Section 3 of
[the higher-return reduction](2026-09-07-225448-higher-returns-force-an-order-two-corner.md):

```text
B_0 -> B_1 -> B_2 -> B_3,
       |       ^
       v       |
      X_+     X_-.
```

The top arrows are r, and the other two are e,l. Its
path images are the appropriate powers through r^3, together with
re and lr. All are nonzero. The degree checks excluding
other cross Homs are unchanged from the cited proof; here the
two X lifts have no nonidentity endomorphism maps at all. Thus
the corner is the path category of that six-vertex tree.
The explicit family with two-dimensional central spaces, an identity
central map, incoming coordinate columns, and outgoing rows (1,1)
and (1,lambda) contradicts finite type. This reuses the same family,
with no new diagram or case catalogue.

Therefore a=2, m=n=2. From r^2 e=0 one obtains r^4=0,
while r^3!=0 by (1). The scalar-endpoint corner has basis

```text
1_b,r,r^2,r^3;       1_x;       e,re;       l,lr,     (5)
```

with el=r^2 and every reverse product zero. This proves part 1.
In both cases the x radical annihilates e and l. Applying
Section 2 with mu=l_x,nu=e_y,q=r proves part 2, including
distinct x,y.

## 4. The return partners form one chain

For x!=y in X, say x<y if a ray h:x->y satisfies
e_x h=e_y. Nonzero cancellation gives the equivalent equation
h l_y=l_x, since both products with e_x are r^2. Conversely
that equation gives the first by cancellation against l_y.
Such a ray has degree E_y−E_x, where E_x=g(e_x), so it
can exist in only one direction. It is unique in the
homogeneous ray basis and is the whole Hom generator. Indeed a
proper endpoint layer would disappear when composed with e_x or
l_y, since their outside radical actions are zero.

We prove comparability. If neither x<y nor y<x, then in
the full three-object corner on b,x,y the four rays
e_x,e_y,l_x,l_y and the loop r are ordinary arrows. The
loop cannot factor through x or y because all such returns
start with r^2. An e_x cannot factor through a whole e_y
by incomparability, or through its proper layer re_y because
(re_y)h=r(e_yh) is a proper layer or zero. The dual
argument applies to l_x,l_y. Endpoint radical factors are likewise
proper or zero. These exhaust factorizations in that three-object
corner.

Pass to its radical-square-zero quotient and kill any extra arrows.
The five remaining arrows have an elementary infinite family. Put
k^2_top⊕k^2_soc at b and k_top⊕k_soc at each of x,y.
All arrow maps kill socles. Let r identify the two b spaces;
let e_x,e_y map b_top to the respective leaf socles by
the rows (1,1),(1,lambda); and let l_x,l_y map the leaf
tops to b_soc by the columns (1,0)^T,(0,1)^T.

Every radical-square relation holds. Every endomorphism preserves the
radical spaces. Its diagonal b blocks agree by r, become diagonal
by the two columns, and become scalar by the row (1,1).
The remaining top-to-socle blocks form a square-zero ideal. Thus the
endomorphism ring is local. An isomorphism at two parameters has
the same scalar diagonal blocks; the second row forces equality
of the parameters. This infinite family contradicts finite type.
Extra arrows were killed in a quotient; the full three-object
corner was not assumed to have only the five displayed arrows.

Hence all partners are comparable. Transitivity follows from
e_i(h_ij h_jk)=e_k, which proves the product nonzero; its degree
then identifies it with h_ik. This gives (2) after ordering X.
In particular e_i=e_1 h_1i and l_i=h_it l_t, proving (3).
The comparison maps need not be unique as arbitrary representatives:
adding a surviving proper forward layer can preserve both equations
in (2). Only their homogeneous normalized representatives are used.

## 5. The full corner on the chain

The preceding argument already suffices for the detector below. There
is also an explicit description of every remaining Hom in the full
corner on {b}∪X. For i<j it is

```text
A0(x_i,x_j): h_ij, and z_ij if nonzero;
A0(x_j,x_i): z_ji if nonzero, otherwise zero.        (6)
```

The forward assertion follows from fullness of h_ij and the local
rings of length at most two: their equal actions are
w_i h_ij=h_ij w_j=l_i r e_j. An absent w is interpreted
as zero. For the reverse assertion, write Δ=E_j−E_i. Since
0<E_i,E_j<2d, one has 0<Δ<2d. A nonzero z_ji has
degree 3d−Δ, strictly between zero and 3d. A proper endpoint
layer would add 3d to the degree of a positive-degree Hom
generator, so z_ji is full. Its endpoint radical actions vanish
by r^4=0. It therefore spans that entire reverse Hom.

If z_ji=0, the equations h_ij z_ji=w_i and z_ji h_ij=w_j
make both endpoint rings scalar. Suppose a reverse ray g existed.
Then h_ij g=g h_ij=0, hence e_jg=0 and g l_i=0. In
the full corner on b,x_i,x_j the rays r,e_i,l_j,g are
ordinary: g cannot factor through b because every l_j r^s e_i
is zero, while e_i and l_j cannot factor using g by the
displayed vanishings. After passing to radical square zero and killing
other arrows, these four arrows give a separated square.

Its elementary family has one-dimensional top spaces at b,x_j and
one-dimensional socle spaces at b,x_i, with three arrow coefficients
one and the fourth lambda in k*. At b pack its top
and socle into one two-dimensional space. The ratio around the
square distinguishes parameters, and the endomorphism ring is scalars
modulo its square-zero top-to-socle ideal. This contradicts finite type
and completes (6).

Together with the root and cross bases of Section 3, formula (6)
is the whole corner table. Its further products are determined by
(2), the local r powers, the endpoint actions, and

```text
h_ij z_jk=z_ik,       z_ij h_jk=z_ik,
z_ij z_jk=0,          e_i z_ij=0=z_ij l_j,           (7)
```

whenever the h in a formula is forward and the products are
defined. The nonzero z pattern is retained from the actual algebra.
The full corner on X alone is a cyclic Nakayama category if
v!=0, with forward chain arrows and closing arrow v; if v=0
it is the path category of the forward chain. Every forward path
survives. A path with one occurrence of v has its displayed z
value, and every path with two occurrences of v vanishes by (7).
No assumption
that every diagonal w_i survives is made.

## 6. A three-object Hochschild detector

Now assume characteristic two and v=l_t r e_1!=0. Let E
be the global zero-pair equivalence class containing (l_t,e_1), and
let mu_E be its integral indicator cocycle from
[the affine-family theorem](2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md).
It has character chi. Put e=e_1,l=l_t,h=h_1t. If
t=1, take h to be the identity. We have

```text
e h l=r^2,             l e=0,             l r e=v!=0. (8)
```

There is no weight-chi successor of h: the nonbase local
generators, when present, have character 3 chi. Suppose mu_E were
an ordinary coboundary. Normalize a primitive D at the split vertices
and take its weight-chi component. Endpoint chains force

```text
D(r)=c r^2,       D(e)=a re,       D(l)=b lr,
D(h)=0.                                             (9)
```

Since mu_E vanishes on every surviving ray product, dD(r,r)=0
gives D(r^2)=2c r^3. Next dD(e,h)=0 gives
D(eh)=a reh. Finally dD(eh,l)=0, together with (8), gives

```text
a+b=2c.                                             (10)
```

At the zero pair (l,e), the equation dD(l,e)=mu_E(l,e)=v
instead gives

```text
a+b=1.                                              (11)
```

Equations (10)–(11) contradict characteristic two. This proves a
nonzero ordinary class by restriction to at most three objects.
It does not assert that every other zero-pair coefficient on
that corner vanishes: surviving contexts of v can give additional
values of the same indicator. Nor is any unexamined value of
D on a composite ray being discarded; the four displayed differential
equations determine exactly the values needed for the contradiction.

The positive Hochschild classification identifies chi with a unique
residual character. The existing polynomial marking argument makes the
family m+T mu_E mark precisely that component, and its binary
fibre is normed with all the required radical and ray properties.
No fold isolation or classification of other contours is used.

## 7. Uniqueness of the detected indicator

Whenever z_ij!=0, (3) and the cocycle identities with the
nonzero forward comparisons force (l_i,e_j) to belong to E.
Explicitly, first use the triple (h_it,l_t,e_1), then
(l_i,e_1,h_1j), omitting identity cases. All indicator values on
the surviving adjacent pairs are zero, so the remaining equations
identify exactly these coefficients. Nonvanishing of z_ij ensures all
intermediate products needed for the two identifications survive.

In the chosen two- or three-object corner, every active zero
pair of character chi is among these (l_i,e_j): its middle
must be b, whose two full incoming and outgoing generators are
the l_i,e_j. Local factors have no active zero span. A
different global indicator of character chi therefore restricts to zero.
Since the restriction just proved is nonzero on a one-dimensional
global cohomology space, it is injective. All those other indicators
have zero ordinary global image. Any other detecting return chain
of character chi has a nonzero indicator by Section 6, so its
class must be this same E. This extends the earlier uniqueness
consequence for a critical two-object witness.

## 8. Audit, proof cost, and remaining target

The independent auditor checked the weakened hypotheses of the existing
star projection; the scalar-endpoint reuse of the six-object corner;
primitivity in the endpoint reduction; the ordinary-arrow test under
incomparability; and the packed infinite families. It also checked
the homogeneous comparison maps, transitivity, the extreme-insertion
factorization, the optional complete Hom table, and the four-equation
non-coboundary argument. The exact-text audit also checked Section 7;
its distinction between paths with one and two occurrences of v
is incorporated above. These are bounded checks, not an audit of
a completed characteristic-two theorem.

The proof reuses the previous five-object star and six-object tree.
The separated tree and square contradictions are supplied by explicit
modules above. There is no new cleaving source or generated certificate,
and no imported global contour or normalization theorem. The old
completed-fold proof suggested comparing all return paths, but neither
its occurrence theorem nor its isolation conclusions are inputs.

For the full basis theorem it now suffices to find, for every
residual character, one primitive base with a nonempty external nondeep
return chain and a nonzero extreme insertion. Every marking would then
be reached by the established affine normed family. This remains open.
The broader exact obstruction T/(T∩K) from the preceding note is
also still open in general. No finite-type counterexample to universal
two-object restriction has been proved here; the three-object detector
avoids requiring that stronger localization assertion.
