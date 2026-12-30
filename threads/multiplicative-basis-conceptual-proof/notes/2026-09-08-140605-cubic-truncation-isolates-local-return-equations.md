Date: 2026-09-08T14:06:05+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the characteristic-two basis theorem remains open

# Cubic truncation isolates the local return equations

## 1. The integral presentation theorem

Let A0=kP be an actual categorical companion over an algebraically closed
field of any characteristic. Fix a positive primitive ray-weight character
chi. Set Y={x:c_x=chi}, and write q_x for the local radical generator
at x∈Y. Products are composed left to right. A whole ray generates
its entire endpoint Hom bimodule; the identity is the whole local generator.
Successive endpoint powers have depths zero, one, and so on.

Let G_chi(A0) be the integral group on nonidentity chi-shiftable rays,
with the masked Leibniz equations for nonzero products. It does not impose
the equations at zero products. Put

```text
J_n=(q_x^n:x∈Y),        C_n=A0/J_n,        n≥3.
```

At each surviving supporting vertex, the new fine character eta_x=c_x^(C_n)
maps to chi under the natural map of ray-weight lattices. Write Xi_n
for the set of distinct such characters and set

```text
G_n = direct sum_(eta∈Xi_n) G_eta(C_n).              (1)
```

All eta are positive primitive. Their supporting local generators have
nilpotence index at most n. The characters in Xi_n need not agree.

A local nondeep return means a pair of whole rays e:x→y of
type L and l:y→x of type R satisfying

```text
e l=q_x²,        q_x³≠0.                           (2)
```

For every pair (2), the variables z_x=[q_x], [e], and [l] all
survive in G_3. Define

```text
n_(e,l)=2z_x-[e]-[l].                               (3)
```

We prove canonical integral presentation isomorphisms

```text
G_chi(A0) ≅ G_3 / <n_(e,l): all pairs (2)>,          (4)
G_chi(A0) ≅ G_n                         for n≥4.    (5)
```

Each relation (3) belongs to the single summand for eta_x in (1).
Thus (4) also splits by the new fine characters. In (5), the map
from G_n to the original group sends each retained variable to itself;
all removed variables are recovered by endpoint power formulas.

In particular the complete nonzero-product problem has a uniform quartic
cutoff, and cubic truncation loses precisely the additional local-return relations
in (3), after the forced power substitutions. Neither the groups G_eta(C_3)
nor the quotient in (4) are asserted free. This is an exact reduction,
not yet indicator coverage or the full characteristic-two basis theorem.

## 2. Retained rays, equations, and fine characters

The [loop-truncation theorem](2026-09-08-133610-loop-truncation-and-local-return-equations.md),
Sections 2–3, gives the precise geometry of J_n. It removes exactly
chi-controlled endpoint depths at least n. A formerly shiftable ray retains
its successor exactly when its depth is at most n−2. For a
local Hom the identity is excluded from coefficient variables: q_x has
depth one and is a retained variable exactly when its square is nonzero.

The quotient is an actual companion with its surviving ray table, by
the projective-ray comparison and quotient interface matched in that theorem.
Sending surviving quotient ray weights to their old weights gives a map
of fine ray-weight lattices. The new character eta_x maps to primitive chi,
so it is primitive; it is positive because it is the weight of
an actual local radical generator. Any vertex supporting eta_x maps to
an old vertex of Y, and its local ring is truncated at n.

Every retained old chi-successor is a first endpoint action by one eta_x.
At a masked equation all effective terms have the same successor output,
so their new weight differences agree. Conversely, a new eta_x-successor maps
to an original chi-successor. These statements identify (1) exactly with the
quotient's nonzero-product equation group for the inherited chi-successors. They do
not identify different eta_x by assumption.

Every row in G_n is an original row on retained variables. Its
output successor survives, so every shifted input that contributes survives as
well; otherwise its nonzero product would belong to the quotient ideal.
The original and quotient substitution masks therefore agree. This gives a
homomorphism G_n→G_chi(A0).

In the original group, (2) and the local multiplication row give

```text
[e]+[l]=[q_x²]=2[q_x].                              (6)
```

Thus this map factors through the right side of (4). All three
variables in (3) have their quotient successor given by q_x, placing
the relation in the eta_x summand.

## 3. Reconstructing coefficients and all endpoint actions

We give the reverse map in (4). Let H denote its right-hand
side, allowing torsion. Regard its retained generators as coefficients of a
normalized weight-chi cochain on ZP with values in ZP⊗H. Write d_r
for the coefficient at r, so D(r)=d_r r^+ on a shiftable
nonidentity ray, and D is zero on identities and unshiftable rays.

A Hom admitting a chi-successor is generated at an endpoint whose local
character is chi, by endpoint generation and primitivity in Section 4 of
[the unequal-action theorem](2026-09-08-033956-unequal-endpoint-actions-contain-positive-obstructions.md).
For its whole nonlocal generator f define

```text
d_(q_x^a f)=d_f+a z_x,        d_(q_x^a)=a z_x.        (7)
```

Use the right endpoint version when it controls the Hom. For a≥1
a shiftable displayed ray forces q_x²≠0, so z_x exists. When a=1
and f is nonlocal, (7) is already the retained row for q_x f:
its successor q_x² f survives C_3. For a two-sided Hom of dimension
at least three, the two retained rows give

```text
d_(q_x f)=z_x+d_f=d_f+z_y=d_(f q_y),
```

hence z_x=z_y. Both endpoint versions of (7) therefore agree. Every proper
one-sided shiftable ray has depth one and is already retained, by the
[proper-product theorem](2026-09-08-123852-proper-whole-products-and-cyclic-return-corners.md),
Section 2. Formula (7) defines the missing higher two-sided coefficients without
changing any retained coefficient.

All local endpoint Leibniz equations now hold. Indeed, a nonzero action
by an endpoint that does not generate a Hom lands in its socle,
by [the unequal endpoint-action restriction](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 1. Such an output is unshiftable. Every local radical action with
shiftable output is consequently a power of the generating chi-action, or
its equal action at the other endpoint of a two-sided Hom. Equation
(7) gives its Leibniz coefficient by adding the power exponent. Every
local factor contributing to such a row is itself shiftable: the Hom
length is at most the length of its generating local ring, and
the output still has a successor. Local-local products obey the same formula.

At zero pairs with a local input every shifted substitution is zero.
The [product masks](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md),
Section 2, allow an active zero pair only with input types R,L;
a shiftable local ray is two-sided, and an unshiftable input cannot be
in an active zero pair. Consequently the normalized cocycle

```text
mu=dD,        mu(r,s)=rD(s)-D(rs)+D(r)s              (8)
```

vanishes whenever either input belongs to a local ring, for zero and
nonzero products alike. The identity d²=0 holds with the coefficient group H,
including its torsion. Applied to a local element b, it gives

```text
mu(br,s)=b mu(r,s),       mu(r,sb)=mu(r,s)b,
mu(rb,s)=mu(r,bs).                                  (9)
```

Thus only relativity over the product of local rings is needed. No
simultaneous normalization of full cyclic-corner actions has been assumed.

## 4. Products of whole generators

Take whole nonidentity inputs r,s with rs≠0. A whole shiftable output
has its row in G_3; an unshiftable output has zero value in
(8) by the product masks.

For a proper shiftable output, the proper-product theorem exhausts BB, BL,
RB, and LR. The first three cases have depth one, so the
output and its successor survive C_3 and their row is already imposed.
The [local-return transport theorem](2026-09-08-133610-loop-truncation-and-local-return-equations.md),
Sections 5–6, gives depth two in the LR case. A local output
is exactly (2), and (3) makes its value in (8) zero.

For a nonlocal LR output the same theorem gives either

```text
r=f a,       a s=q_z²;        or
s=b f,       r b=q_x²,                              (10)
```

with f whole and the displayed local product a whole nondeep return.
In the first case, the cocycle identity on f,a,s reads

```text
f mu(a,s)-mu(fa,s)+mu(f,as)-mu(f,a)s=0.
```

Here mu(a,s)=0 by the local-return row, mu(f,as)=mu(f,q_z²)=0 by
(9), and mu(f,a)=0 because its output r is whole and shiftable.
Hence mu(r,s)=0. The other case is dual. This argument uses local
endpoint relativity, rather than the stronger full cyclic-corner normalization.

We have proved vanishing on every nonzero product of whole inputs.

## 5. All proper inputs reduce to whole inputs

Let rs=t≠0 be any remaining pair. Unshiftable outputs again give zero.
Assume t is shiftable. The product masks provide an exhaustive short reduction.
A whole generator and any of its shiftable proper layers have the
same type: a common pair of first endpoint actions continues to agree
on powers, and an action already zero stays zero.

If t is B, its inputs are BB or LR. Write their endpoint
powers using the outside endpoints:

```text
r=q_x^a r0,        s=s0 q_z^b,
```

where r0,s0 are whole. Their product is nonzero since rs is nonzero.
By (9), mu(r,s)=q_x^a mu(r0,s0)q_z^b=0.

If t is L and r is B, then s is L. Write
r=q_x^a r0=r0 q_y^a and s=q_y^b s0. Balancing the middle
power and transferring it across the two-sided r0 gives
mu(r,s)=q_x^(a+b)mu(r0,s0)=0.

If t and r are both L, their depths agree by Section 2
of the proper-product theorem, using the depth-preservation lemma in Section 4
of [the external-chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md).
Write r=q_x^a r0. Then r0s=t0≠0 and q_x^a t0=t; equality
of the depths forces t0 whole. Its successor survives because that of
t survives. The [whole-factor theorem](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
Section 4, makes s whole as well. Equation (9) reduces to the
whole-input pair r0,s. This includes an initially arbitrary unshiftable second input.
The R-output cases are dual. Identity and local inputs were already handled.

Thus (8) vanishes on every nonzero product. Since ZP⊗H is the
direct sum of copies of H indexed by rays, its successor coefficient
is the corresponding row in H up to sign. Every original row therefore vanishes
in H, giving G_chi(A0)→H. The maps are inverse on retained generators;
all other original variables satisfy (7) by their endpoint rows. This proves (4).

## 6. The quartic cutoff and the remaining compatibility problem

For n≥4 repeat Sections 2–5 with H=G_n and without adding relations
(3). Formula (7) already holds on all retained deeper variables, by repeated
endpoint multiplication within C_n. Every whole-input product has depth at most
two when shiftable; its successor has depth at most three and survives
C_n. Thus Section 4 needs no extra local-return equation. The proper-input
reduction is unchanged, proving (5).

There is also an exact formulation using the original full cyclic-corner
subalgebra B: take all high chi-corners and local rings at other objects.
All original rows are generated by rows with an input in B,
whole-output rows, and the local-return rows (2). To see this directly,
use the universal quotient by those rows in (8). Internal shiftable rays
are B-type, so internal zero pairs give zero and (9) holds for
all b∈B. Section 5 still reduces proper inputs. Every proper whole
BB, BL, or RB product has an internal factor by the proper-product
theorem; LR products reduce by (10). This proves integral generation, including
torsion coefficients, without asserting that this presentation is saturated.

The next problem is the cube-zero-support presentation G_3 and its relations
(3), together with the active zero-pair rows used in the exact coverage
criterion. Those are the original active zero-pair equations transported through
(4); their equality with the quotient's active zero-pair equations is not
asserted. The separate freeness of the whole-output equations does not establish
freeness here. Neither does the existing existence of a representative with
all internal actions fixed establish compatibility with whole-output normalization.
Equations (4)–(5) remove higher powers from this uncertainty exactly; they do
not solve the remaining integral compatibility problem.

## 7. Passing indicator coverage back from the quartic quotient

Assume characteristic two. Every active zero pair of a new eta in C_n
is an original active zero pair of chi. Indeed, a retained coefficient
variable has the same L/R/B type in the quotient: equal two-sided actions
survive together and identify their new characters, while zero actions remain
zero. A quotient active pair consequently has original types R,L, with
its nonzero middle insertion already surviving in A0. If its original
product were nonzero, the product masks would forbid that insertion: L
outputs require a first input of type L or B, R outputs require
a second input of type R or B, and B outputs require BB
or LR. Thus the original product is zero too, proving the assertion.

Let K_n be the direct sum of the spans of active zero-pair rows
in G_eta(C_n)/2G_eta(C_n), and let K_A be the corresponding original span.
The map G_n→G_chi(A0) sends K_n into K_A; equality is not needed.
For n≥4 it is an isomorphism and therefore carries the image T_n
of full 2-primary torsion onto the original image T_A. Hence

```text
T_n⊂K_n   implies   T_A⊂K_A.                        (11)
```

By the [exact coverage theorem](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md),
Sections 2–4, coverage for every eta in Xi_4 implies coverage for the
original chi. Consequently it suffices to establish coverage for positive primitive
characters whose supporting local generators have nilpotence index at most four
in every actual companion. The existing integration and marking transport would
then give the full normed basis, with the original nonbasic matrix sizes.
This is a sufficient reduction of the full goal to that bounded local
length range; it does not establish coverage within the range.

## 8. Dependencies and audit

The proof uses exact endpoint truncation and its quotient-companion interface,
fine-character primitivity, the product masks, the unequal endpoint socle restriction,
depth preservation, whole-factor extraction, and the depth and local-return transport
of proper whole products. Each is a previously reconstructed result with
its declared proof dependencies. The present argument introduces no diagram,
classification result, literature source, or computer calculation. It does not use
a characteristic-two basis or standardness theorem.

The bounded independent audit checked the integral universal-coefficient argument,
all endpoint power substitutions, unequal-action socle outputs, the complete proper-input
reduction, and local LR transport using only endpoint relativity. It checked
fine-character splitting, that each additional local-return row stays in one summand,
and both directions of the cubic and quartic presentation maps. The assembled
proof and the separate transport of active zero-pair rows also passed. This
is a bounded audit of these reductions and their cited interfaces, not
a fresh correctness or source-dependency audit of the entire characteristic-two program.

## Canonical implications

The full nonzero-product group is now determined by a quotient with supporting
local lengths at most four, or by one with lengths at most three
plus the explicit local-return relations (3). All nonzero rows also reduce
integrally to full internal-action, whole-output, and local-return rows. Indicator coverage
for supporting local lengths at most four suffices in general. General indicator
coverage and the characteristic-two normed multiplicative-basis theorem remain open.
