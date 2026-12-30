# The five old simple summands are absorbed, but two copies of Q split off

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/graded_realization`
Status: proved/agent over every field; not independently audited or
owner-checked. No computation or source search.

The actual fourteen-simple, dimension 12148, determinant-minus-one source
is constructed by `/root/geometric_orientation` in
[`2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md`](2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md).
Its full joint approximation is the constructing work of
`/root/field_reductions` in
[`2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md`](2026-10-24-154041-three-relation-graphs-have-an-exact-nine-map-correction.md).
The Q cover used below is the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md`](2026-10-24-154041-relative-projective-dimension-and-the-common-quotient-cover.md).
This note supplies the exhaustive split-S inventory, the actual Q
summands, and the resulting ordinary recurrence.

## 1. The five split maps

Use the original Lambda-module S=H_old(S2) and K=H_old(KX), where
KX=ker(E3⊕Z→X). Its source annihilator is

```text
ann_M KX=(P/T0)⊕P2^3⊕K1^3,
P=rho^(-1)(jZ),
T0=span{(-ac,0,d),(ad,-ac,0),(0,ad,0)}.
```

The three K1 copies have V-coefficient degrees 0,1,2. Let s_U be
the section (xac,−ba') in E3⊕Z. Let s_c0,s_d0,s_c1,s_d1 send
the S2 generator to c or d in the indicated V-layer and zero elsewhere.

These five sections have actual Lambda-linear retractions
p_U,p_c0,p_d0,p_c1,p_d1. The old retraction p_U reads the sum of
the xac and zd coefficients on P/T0. Each V-retraction reads its
indicated directed-path coefficient in K1. They are zero on all
other annihilator coordinates and have zero components at the new
source objects.

For the V maps, naturality follows from the actual source maps:
every E_l→KX has scalar intertwiner proportional to t^2; subtracting
its canonical lift r:E1→KX leaves an annihilator-valued map. That
canonical lift has V-output only in degree two. The remainder
composes trivially to S2 because Hom_B(E_l,S2)=0. Maps from Z
compose trivially because Hom_R(Z,S2)=0. Thus the five retractions
are Lambda-linear, and their pairings with the five sections form
the identity matrix.

## 2. Exhaustiveness for K

An R-map ann_M KX→S2 is determined by its vertex-2 top
coordinates. There are fourteen:

```text
P/T0: two, represented by s=xac=zd and w=xaa'−zc;
P2^3: three buffered tops q0,q1,q2;
K1^3: nine coordinates a',c,d in degrees 0,1,2.
```

The images of the canonical r:E1→KX force exactly four of these
functionals to vanish for naturality: the q0 top and all three
K1 top coordinates in degree two. The image in P/T0 is (ya)P1
and already lies in the kernel of every R-map to S2. All remaining
new-source maps land in the annihilator after subtracting their
canonical lift and impose no further conditions, by the Hom
vanishings in Section 1. Hence Hom_Lambda(K,S) has dimension ten,
with coordinate functionals

```text
s,w,q1,q2, V0 a',V0 c,V0 d,V1 a',V1 c,V1 d.         (1)
```

Only five pair nontrivially with maps S→K. The w vector has
nonzero J-action; so do the buffered projective tops and the V a'
vectors. Their products belong to distinct coefficient rows and
cannot cancel. Thus none occurs with nonzero coefficient in an
S2-socle vector. The five surviving pairings are precisely
s,V0 c,V0 d,V1 c,V1 d.

For completeness, the S2-socle dimensions of the three annihilator
parts are 11,9,15. In P/T0 its directed simple vectors are s and
xad=yac, but the latter lies in the radical via ya·c and pairs
with none of (1). The coefficient-row socles also pair with none.
Thus Hom_Lambda(S,K) has dimension 35, and the composition pairing
Hom(K,S)×Hom(S,K)→End(S)=k has rank exactly five.

That rank is the multiplicity of S as a direct summand. Indeed a
nonzero composition through an indecomposable different from S would
split off S, which is impossible; the S summands contribute the
identity pairing. Therefore

```text
K≅S^5⊕Kres,       Kres has no S direct summand.      (2)
```

## 3. The earlier D2 correction adds no split copy

The earlier corrected kernel is

```text
K2plus=(K⊕Pi_(P2))/im(h_z,i2).                     (3)
```

The coefficient-row map h_z is killed by every functional (1).
Hence Hom(K2plus,S) has dimension eleven: (1) plus the top quotient
on the auxiliary Pi_(P2), equivalently the quotient through D2.

There is no extra split S in (3). Represent an S-socle vector at
the old P2 component by (k,p0). A nonzero e2 coefficient in p0
would give a nonzero product with J20 in the auxiliary P2. It
cannot be absorbed by (h_z,i2), since i2Z has no vertex-0 space.
Thus p0 lies in J22 and its radical products vanish. Since i2
is monic, the remaining socle condition forces k itself to be an
old S-socle vector. The extra top functional kills these auxiliary
J22 vectors, so the pairing still has rank five.

Thus K2plus has exactly the same five split S copies. Its six
other Hom-to-S directions are

```text
w,q1,q2,V0 a',V1 a',D2 top.                        (4)
```

This is an exhaustive inventory before the joint correction.

## 4. The joint defects hit all five old copies

Let g_u,g_c,g_d:Pi_(P2)→Pi_(E3) have source vectors
q0+xac, q0+c in V0, and q0+d in V0, and let their cokernels
be Delta_u,Delta_c,Delta_d. They have the same restriction g0
on H_old(X)=rad Pi_(P2), namely the plain q0 inclusion.

The complete defect basis from THREE-GRAPH-APPROXIMATIONS has
the following evaluations under the five split retractions:

```text
Delta_u: h_u→U, h_t→0;
Delta_c: h_c0→c0, h_c1→c1, h_s→U;
Delta_d: h_d0→d0, h_d1→d1, h_s→U, h_t→0.
```

Here h_c1=s_c1 pi2 and h_d1=s_d1 pi2 literally, with
pi2:Pi_(P2)→S the simple quotient. This table has rank five.
Since Hom(Delta_i,S)=0, the connecting map gives

```text
dim Hom_Lambda(Kjoint,S)=11−5=6.                   (5)
```

All these maps kill the entire old split S^5. Thus none of those
five section embeddings remains retractable. The residual directions
are (4). This alone would not exclude fresh socle lifts; no such
inference is made from (5).

## 5. Two actual Q summands replace the degree-one V sections

Define the actual Lambda-module

```text
Q=Pi_(E3)/g0(H_old(X)).                            (6)
```

Choose the split decomposition
K2plus=s_c1(S)⊕s_d1(S)⊕Khat. In the nine-column correction
presentation, the h_c1 relation uses only s_c1(S) and its own
Pi_(E3) correction copy. The h_d1 relation uses only s_d1(S)
and its own copy. Every other defect has zero component in these
two S coordinates. The corresponding quotient blocks therefore
split off as actual Lambda-modules. They are

```text
(S⊕Pi_(E3))/im(pi2,g_c),
(S⊕Pi_(E3))/im(pi2,g_d).
```

Both are canonically Q: send (s,e) to e−g_i(u) modulo g0(H_old(X)),
where pi2(u)=s. The result is independent of the lift u because
g_i restricts to g0 on the radical. Consequently

```text
Kjoint≅Q^2⊕Kremaining                             (7)
```

is an actual direct-sum decomposition, not only a quotient or a
stable decomposition. Kremaining is explicitly the quotient of
Khat⊕Pi_(E3)^7 by the other seven graph relations. No resolution
closure for that complement is asserted.

## 6. The completed Q cover gives an ordinary recurrence

Put Mnew=Tbar⊕Delta_u⊕Delta_c⊕Delta_d and
Jnew=Hom_Lambda(Mnew,-). Let N=Jnew(S) and
L2=H_old(X)/i2 Pi_Z. The constructing calculation in
RELATIVE-DIMENSION-AND-Q proves the actual right approximation
Pi_(E3)⊕D2→Q, given by the quotient and induced q0, with
actual Lambda-kernel Pi_(P2)⊕L2. Therefore

```text
Omega Jnew(Q) ≅ Jnew(L2) modulo projectives.
```

The projective cover Jnew(D2)→N has kernel Jnew(L2). Hence

```text
Omega Jnew(Q) ≅ Omega N modulo projectives.          (8)
```

Jnew(L2) is nonprojective by a direct component check. Its components
at Pi_(P0),Pi_(P1),Pi_(P2) are (2,2,2). Every indecomposable
projective has positive Pi_(P0) component. The only ones with
component two there are Jnew(Pi_(P2)) and Jnew(D2): the old
P0,P1 values are four and three; E_l has values
9,18,26,29,32,35; D1 has value nine; and each graph cokernel has
value 24. A projective with that component two must therefore be
exactly one of the two candidates. Their old triples are (2,3,4)
and (2,2,3), neither equal to (2,2,2).

The full joint right approximation gives a projective prefix for N
whose second kernel is Jnew(Kjoint). By (7), that kernel contains
Jnew(Q)^2 as an actual summand. Using (8),

```text
Omega^3 N contains (Omega N)^2 as a stable summand,
Omega N is nonprojective.                          (9)
```

This proves that N has infinite projective dimension. It is an
ordinary module recurrence for the fourteen-simple endomorphism
algebra, not an assertion that the five old S summands survived
unchanged.

The separate finite-relative-projective-dimension obstruction also
closes the graph enlargement. Equations (7)–(9) identify its actual
new return: all five old split copies are absorbed, but two copies
of Q supply a new tail. No further graph or source operation is
performed here.
