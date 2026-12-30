Date: 2026-09-08T06:20:49+09:00
Agent: Codex; low-nilpotence reduction and bounded independent stress test by /root/audit_two_object_return
Status: proved/agent for the reductions; low-nilpotence vanishing remains open

# Square-zero loop ideals and simple-path equations

## 1. Scope

Let A_R=R P be the fixed integral categorical companion, R=Z_2,
and F=F2. Write q_x for a generating local radical ray and
c_x for its character in the integer ray-weight lattice. Fix a
positive primitive character chi. Suppose

```text
q_x^2=0 whenever c_x=chi.                            (1)
```

This note does not prove that HH^2(A_F)_chi vanishes. It reduces
that assertion to integral lifting for a specific square-zero coefficient
bimodule and gives a simple-path presentation of the surviving-product
equation group. In particular it does not infer the absence of
torsion from the entries of that presentation matrix.

The inputs are the endpoint chains, the opposite-control span in
[the two-diagram proof](2026-09-08-044232-two-local-diagrams-bound-opposite-endpoint-controls.md),
and the exact lifting formulation in
[the coverage obstruction](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md).
No new source or representation-type classification is used.

## 2. A square-zero ideal with one-dimensional endpoint components

Put

```text
Y={x:c_x=chi},       I=A_R (sum_(x in Y) q_x) A_R,
B_R=A_R/I.                                          (2)
```

The normed ray table makes I a saturated ray-spanned ideal. It
has square zero. Indeed its square is spanned by products with
a subproduct q_x h q_y, where x,y belong to Y. If
either endpoint action on h is zero, the subproduct vanishes. If
both survive, their equal weights identify them in the normed basis:
q_x h=h q_y. Hence q_x h q_y=q_x^2 h=0 by (1).

Every nonzero endpoint component of I is the last line of its
whole Hom chain. To prove this, consider a nonzero basis product
a q_y b. Identity outside factors immediately give a first endpoint
shift controlled by a square-zero generator. With both outside factors
nonidentity, there are two cases. If ab=0, the zero-product span
theorem puts a q_y b in the endpoint socle. If ab is
nonzero, Section 5 of the coverage-obstruction proof transfers the middle
action to an outside endpoint:

```text
a q_y b=q_x(ab) or (ab)q_z,                         (3)
```

with c_x=chi or c_z=chi, respectively. Primitivity makes the transferred
power exactly one. The generating endpoint squares to zero, so this
nonzero first shift is the last ray of a chain of length two.
This proves the assertion about I. Its rays admit no positive
chi-successor. Endpoint socle here means annihilation by the generating
radical rays at the two endpoints. It does not mean annihilation
by every radical map between different objects, or by the scalar 2
over R.

## 3. The remaining coefficient-module lifting problem

A nonidentity ray admitting a chi-successor is the whole generator
of a length-two Hom controlled by an endpoint in Y. Its
successor is that endpoint's first action, so lies in I. Conversely
every whole length-two Hom with such a controlling endpoint is
chi-shiftable. Primitivity and the endpoint-chain description prove these
assertions: a successor of weight chi must be one first action
of a local generator of exactly that character; (1) permits only
the whole ray to be shifted.

Consequently every vertex-normalized weight-chi derivation has image in I
and kills I. Because I^2=0, I is naturally a B_R-bimodule.
Factoring a derivation through the quotient gives canonical identifications

```text
Der_chi(A_R)=Der_chi(B_R,I),
Der_chi(A_F)=Der_chi(B_F,I_F),                        (4)
```

where all derivations fix the split vertex identities. Conversely a
derivation into this quotient bimodule composes with A_R→B_R to give
an A_R derivation into I⊂A_R. These constructions are inverse and
commute with reduction.

The integral Bockstein theorem therefore gives the exact sequence

```text
Der_chi(B_R,I) --reduction--> Der_chi(B_F,I_F)
   --beta--> HH^2(A_R)_chi --> 0.                   (5)
```

Reduction identifies the last group with HH^2(A_F)_chi. Thus the
proposed low-nilpotence vanishing is equivalent to surjectivity of the
first map in (5). Thin endpoint components and I^2=0 do not
by themselves supply that surjectivity. The bimodule is the specific
ideal in (2), rather than an arbitrary thin bimodule.

## 4. Whole rays in longer Homs have simple paths

The following observation does not require (1), primitivity, or characteristic
two. A whole Hom generator f in a Hom of dimension at
least two cannot have a factorization

```text
f=a q_y b                                           (6)
```

through a nonzero local radical generator. If an outside factor is
an identity, (6) is already a positive endpoint layer, contrary to
fullness. Suppose both outside factors are nonidentity. If the whole
Hom containing a is generated at its outside source, the surviving
middle action transfers to a positive source power. This again expresses
f as a proper endpoint layer. The dual argument applies if the
whole Hom containing b is generated at its outside target. In
the remaining case both adjacent Homs are generated only at y.
Their entire product span is in the endpoint socle by the
opposite-control theorem, whereas a whole generator of a longer Hom is
not in that socle. This proves the assertion.

An ordinary path representing f therefore visits each object at most
once: a repeated object supplies a nonidentity local return and hence
a factorization (6). Every proper segment of such a path is
also a whole Hom generator. Otherwise its expression as a proper
endpoint layer gives (6) for f, allowing identity outer factors as
above. This statement concerns whole rays in Homs of dimension at
least two; it does not assert that arbitrary surviving rays have
simple paths.

## 5. The surviving-product group in the low-nilpotence case

Return to (1). Let E be the free abelian group on the
chi-shiftable ordinary arrows. For an ordinary path p representing a
chi-shiftable ray f, define

```text
L_chi(p)=sum of [a] over the arrow occurrences whose
          replacement by a^+ has nonzero product.   (7)
```

Every nonzero replacement product is f^+, by its endpoints and weight.
Section 4 shows that p is vertex-simple and all its proper
segments are whole. Thus every coefficient in (7) is zero or
one. The group G_chi of the coverage-obstruction theorem has presentation

```text
G_chi = E / < L_chi(p)-L_chi(p') :
              p and p' represent the same chi-shiftable ray >. (8)
```

For completeness, the nonzero-product Leibniz relations express every generator
[f] of G_chi by the sum (7) for any chosen path
representing it, using successive path cuts. An unshiftable subpath has
no nonzero successor substitution and contributes zero. Thus E maps
onto G_chi and all relations in (8) hold. Conversely, assign [f]
the class of (7), which is well-defined by (8). Concatenation partitions
the substitution sum into the two factor sums with exactly the
survival masks of the defining Leibniz relation. This constructs the
inverse and proves (8). Zero ray pairs impose no relation in
this partial-derivation group.

Each displayed contour row in (8) has entries zero or plus
or minus one. Such entries do not imply a saturated row
lattice. For example the abstract relations

```text
u+v=w+x,       u+w=v+x                               (9)
```

leave 2(v-w)=0 after eliminating u with a unit coefficient. This
is only an abelian-group example. It is not claimed realizable by
paths of an actual companion. The endpoint types, degrees, and
finite-type restrictions on a network of simple contours remain relevant.

## 6. Audit and consequence

The bounded independent stress test supplied the ideal and coefficient-module
reduction, ruled out repeated vertices in effective paths, and explicitly
left integral lifting open. The lead checked those arguments and supplied
the presentation (8). The exact-text audit then passed, including the
proper-segment statement, the normalized derivation identification, and both
inverse maps in (8) over Z. Neither an actual counterexample to low-nilpotence
vanishing nor a proof of that vanishing is asserted.

This removes repeated paths and repeated-arrow coefficients from the low-
nilpotence case. Its remaining question is compatibility across distinct
simple-path contours. The weaker coverage condition T⊂K from the exact
obstruction theorem is an alternative sufficient target for the full basis
program; it would not itself prove low-nilpotence vanishing. The full
characteristic-two basis goal remains open.
