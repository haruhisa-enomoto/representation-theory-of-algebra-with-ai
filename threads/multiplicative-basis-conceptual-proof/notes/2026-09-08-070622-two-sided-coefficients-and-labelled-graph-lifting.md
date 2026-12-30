Date: 2026-09-08T07:06:22+09:00
Agent: Codex; relative lifting and bounded independent audit by /root/audit_two_object_return
Status: proved/agent for relative lifting and the graph presentations; general two-sided coefficient lifting remains open

# Two-sided coefficients and labelled-graph lifting

## 1. The relative lifting theorem

Let A_R=R P be the fixed normed categorical companion, R=Z_2,
F=F2, and chi a positive primitive ray-weight character. Put

```text
q=sum_(c_x=chi)q_x.
```

Every chi-shiftable nonidentity ray r has a unique successor r^+,
equal to qr or rq. Label r by L when only qr
survives, by R when only rq survives, and by B when
both survive. Write B_chi for the set of rays of the
last type; this is a set of rays, not the cyclic-corner
subalgebra appearing in the earlier relative-normalization theorem.

Every vertex-normalized weight-chi derivation of A_F that vanishes on all
the B_chi rays has an actual integral lift vanishing on those
rays exactly. More generally, if its B_chi coefficient tuple is the
reduction of a tuple occurring in an actual integral derivation, the
given derivation lifts while preserving that specified integral tuple.

Thus no additional lifting obstruction occurs within a fibre of the
restriction to two-sided coefficients. This does not assert that arbitrary
tuples on B_chi extend integrally. The latter extension problem is
described by an explicit labelled graph below.

## 2. The exact product equations

Write a normalized cochain as D(r)=d_r r^+ on shiftable nonidentity
rays, and zero on unshiftable rays and identities. The product-mask
argument of
[the one-sided lifting theorem](2026-09-08-065113-one-sided-successors-admit-integral-derivation-lifts.md)
extends to all three types.

Let r,s be composable nonidentity rays and rs=t≠0. If t
has type L, then qrs≠0. Hence r has type L or
B, and r^+s=t^+. If r has type L, the other
shifted term vanishes: a type-R or type-B shift of s would
give tq≠0, while a surviving type-L shift would force rq≠0.
The equation is d_t=d_r.

If instead r has type B, associativity sharpens the apparent alternatives:
qrs=(r q_y)s≠0 at the middle object y. Therefore q_y s≠0
and the second shifted term also survives. The ray s must
be L-only, since type B would transfer this action to the
target and make tq nonzero. The equation is d_t=d_r+d_s.
The type-R output case is dual.

If t has type B, both outside actions survive. Thus r
has type L or B, s has type R or B, and
both shifted terms equal t^+. If r has type B, the
same middle-action transfer forces s to have type B; the dual
argument applies when s has type B. Hence the only possible
input types are (B,B) and (L,R). In both cases
d_t=d_r+d_s. In particular the apparently possible singleton equations after
setting B coefficients to zero do not occur.

An unshiftable nonzero output gives no equation, since a surviving shifted
input product would itself be its chi-successor. Identity-factor products give
tautologies. Positive-degree nonidentity products cannot be identities.

At rs=0, an input of type B cannot contribute: its shift
can be expressed as an outside endpoint action, which kills rs.
Any surviving shifted term therefore uses the middle generator and forces
r of type R and s of type L, with

```text
r^+s=rs^+=r q_y s≠0.
```

Its equation is d_r+d_s=0. Otherwise the pair gives none. This
is the full set of ordinary derivation equations, including zero products;
no first-insertion or contour classification is needed for its derivation.

## 3. Lifting while fixing the two-sided values to zero

Set d_b=0 for every b in B_chi. The equations of Section
2 become:

* same-type equalities between L variables or between R variables;
* sums of one L and one R variable;
* tautologies.

Replace d_r by c_r on L rays and by -c_r on R
rays. Every nontrivial equation becomes a difference of two c variables.
There are no coordinates pinned to zero. The resulting integral abelian
presentation is free on the connected components of this equality graph.
Choose an integral lift of the common modulo-two value on each
component and restore the signs. This gives an actual derivation fixing
all B_chi values to zero, and proves the first assertion.

For the more general assertion, choose an integral derivation realizing
the prescribed B_chi tuple. Subtract its reduction from the given
derivation. Their difference vanishes on B_chi and has a lift just
constructed. Adding back the chosen integral derivation proves the claim
without changing its specified two-sided values.

## 4. The precise cohomological consequence

Let W be the image of normalized weight-chi derivations of A_F
under restriction to their coefficient tuples on B_chi. Let W_int
be the subspace consisting of such restrictions of reductions of actual
integral derivations. The
[integral Bockstein theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md)
and Section 3 give canonical isomorphisms

```text
W/W_int ≅ HH^2(A_R)_chi ≅ HH^2(A_F)_chi.             (1)
```

Indeed, two derivations with the same restricted tuple differ by one
covered by Section 3, so their Bocksteins agree. This defines a
surjection from W to the middle group in (1). Its kernel
is W_int, because the Bockstein kernel is exactly the reductions
of actual integral derivations. Reduction supplies the last isomorphism.

Equation (1) identifies the remaining obstruction; it does not prove
W=W_int. No choice of one-sided coefficients can change the Bockstein
once the realizable tuple on B_chi is fixed.

## 5. Prescribed two-sided coefficients and graph periods

There is a concrete integral presentation for the tuples occurring in
(1). Let E_B be free abelian on symbols [b], b in
B_chi. Keep the sign-changed one-sided variables c_r from Section 3.
Use the following graph on the one-sided rays; an edge v→u
with label ell in E_B means c_u-c_v=ell(d).

| Product case | Edge | Label |
| --- | --- | --- |
| rs=t of type L, r of type L | r→t | 0 |
| rs=t of type L, (r,s) of types (B,L) | s→t | [r] |
| rs=t of type R, s of type R | s→t | 0 |
| rs=t of type R, (r,s) of types (R,B) | r→t | -[s] |
| rs=t of type B, (r,s) of types (L,R) | s→r | [t] |
| rs=0 with surviving middle insertion, (r,s) of types (R,L) | r→s | 0 |

In addition retain the direct two-sided rows

```text
[t]-[r]-[s]=0       when rs=t has types (B,B,B).     (2)
```

Section 2 proves that this table and (2) are exhaustive. Parallel
edges and all their cycle constraints are retained. A prescribed tuple
d_b over any coefficient ring extends to an actual derivation exactly
when it satisfies (2) and every signed cycle-label sum in the
graph is zero after evaluation at that tuple.

Necessity follows by summing edge differences around a cycle. For
sufficiency choose a spanning forest and an arbitrary c value at
each component root. Its unique tree paths define the other c
values by adding signed edge labels. Every remaining edge is then
satisfied by its fundamental-cycle equation. This works integrally, with no
division or saturation assumption.

For a presentation statement, let M_B be the quotient of E_B
by (2) and by the labels of all integral graph cycles.
Let H_chi be the complete abelian presentation for actual normalized
derivations. Integral spanning-forest elimination gives

```text
H_chi ≅ M_B ⊕ Z^(number of graph components).       (3)
```

The isomorphism depends on the forest and root choices; the map
from E_B has kernel exactly the listed direct rows and cycle
labels. Thus torsion of H_chi is contained in the subgroup generated
by its two-sided rays. Formula (3) does not say that M_B
is torsion-free.

The partial nonzero-product group G_chi has the same construction after
deleting precisely the last row of the graph table, namely the
zero-product edges. All deleted labels are zero, but adding those edges
can close paths whose existing labels have nonzero sum. If M_B^nz
uses the remaining graph and its cycles, then

```text
G_chi ≅ M_B^nz ⊕ Z^(number of nonzero-product graph components). (4)
```

Put V=G_chi/2G_chi and let T⊂V be the image of the full
2-primary torsion subgroup of G_chi. The earlier coverage criterion asks
T⊂K, where K⊂V is the F2-span of the deleted zero-pair equations.
Equations (3)–(4) eliminate all one-sided variables without solving this
remaining condition.

## 6. Audit and remaining work

The bounded independent audit checked the relative product-mask argument and
the absence of apparent singleton cases using the surviving middle action.
It checked actual lifting with all two-sided coefficients fixed to zero,
preservation of a specified realizable integral tuple, and the quotient (1).
The exact-text audit also checked all six edge orientations and both
integral forest decompositions, and requested the explicit ambient space V
in the coverage criterion above. That clarification is incorporated.
The graph-period presentation isolates the additional step required for arbitrary
tuples: its direct two-sided equations and cycle-label constraints must be
solved integrally with the specified reduction.

No theorem that makes those constraints saturated has been imported. The
central-q quotient theorem does not automatically supply their lifts in the
original algebra. The two-sided rays can include local powers as well
as bitransit cross Homs; neither their mere presence nor (1) locates
a return-chain detector. Universal indicator coverage and the full characteristic-
two normed-basis theorem remain open.
