# Two-sided coefficient action over the Auslander coefficient algebra

Date: 2026-10-25T00:14:27+09:00
Agent: /root/graded_realization
Recorded by: /root
Constructing attribution: /root/graded_realization.
Coauthor construction: /root proposed the new left c,d actions and
co-developed the mixed-path obstruction. The previous strict source is
the constructing input in
`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`.
Status: proved/agent over Q, not independently audited or owner-checked.
No computation is used in this symbolic construction.

This note changes multiplication in the source algebra. It does not
reuse the old zero-left-action kernel as an R-module. The new source
destroys its old pure terminal simples, but another mixed path supplies
an actual threefold simple return.

## 1. The new associative source

Retain the coefficient algebra T with basis e,f,s,t,w, arrows s:e→f,
t:f→e, relation st=0, and w=ts. Its augmentation is epsilon(e)=1,
and I=span(f,s,t,w). Put x=f,y=s+t. The source quotient Gamma has
a,b:0→1 and a',c,d:1→2, with bc=bd=0. Its square-zero coefficient
bimodule Jc has T in every position except Jc20=I.

The right actions remain a,a' as identity transports, b as zero,
c as right multiplication by f, and d as right multiplication by y.
The NEW left actions are

```text
a,a': identity transports,
b:L_f,       c:L_e,       d:L_s.               (1)
```

These are legitimate Gamma-bimodule actions. The left relations hold
because fe=fs=0, and all left/right actions commute by associativity
of T. At the exceptional position (2,0), multiplication by e or s
takes I into the target copy of T, as required. Retain the cocycles

```text
bc=z02(1),          bd=z02(y),          Jc²=0.   (2)
```

No three directed arrows are composable. The outputs in (2) have
position (0,2), so no further directed radical multiplication can
extend them on either side. Thus the same bimodule cocycle identities
prove associativity. In particular (1) changes products such as
c z2j(u)=z1j(eu) and d z2j(u)=z1j(su), rather than introducing a new
relation in the directed quotient.

The Peirce spaces have not changed. The actual source R is split basic,
has dimension 56, and its RIGHT-PROJECTIVE-ROW Cartan is

```text
        [6 7 9]
C =     [5 6 8],       det C=-1.
        [4 5 6]
```

The coefficient ideal still has square zero, and (rad R)^6=0.

## 2. The strict minimal cover is retained, with a changed R-kernel

The right representation X=rad P2=(I,T,T) is unchanged: a is inclusion,
a' is the identity, b=0,c=R_f,d=R_y, and Jc annihilates X. Its cover
is U=(I tensor P0)⊕P1, with rho(i tensor e0)=i and rho(e1)=1.
The arrow a:P1→P0 remains injective, including on the new directed
vectors c,d and their coefficient products. Therefore the strict left
T action and its vertexwise section remain valid:

```text
u(i tensor p,v)=(ui tensor p+delta(u) tensor av,epsilon(u)v).
```

In particular dim U=107, dim X=14, dim K=93 for K=ker rho, and as
left T-modules X=T²⊕I, U=T^19⊕I^3, K=T^17⊕I². These are left-module
statements. The R-action on K must be computed anew.

The coefficient submodule of K is

```text
Ccoef=(I tensor J0)⊕J1.
```

It has dimension 75. Outside it, the vertex-one vectors are
B_r=r tensor b for r in I. At vertex two take the vectors

```text
B'_r=r tensor ba',
C_r=r tensor ac-rf tensor aa',
D_v=v tensor ad-vy tensor aa',
C_*=c-f tensor aa',
D_*=d-y tensor aa'.                            (3)
```

Here r,v range over I, and the unlabelled c,d in C_*,D_* belong
to the P1 coordinate. The dimensions of K at vertices 0,1,2 are
25,29,39. Thus Ccoef, B_r and the fourteen terminal coordinates
in (3) account for all of K.

The right directed actions are B_r a'=B'_r,
B_r c=r tensor z02(1), B_r d=r tensor z02(y); all other terminal
directed products vanish. The coefficient rows have the ordinary
right coefficient-row action and are killed by Jc. For u in the
position-(2,j) coefficient space, the NEW terminal products are

```text
B'_b z2j(u) = (b tensor fu,0),
C_r z2j(u)  = (r tensor eu-rf tensor u,0),
D_v z2j(u)  = (v tensor su-vy tensor u,0),
C_* z2j(u)  = (-f tensor u,eu),
D_* z2j(u)  = (-y tensor u,su).                 (4)
```

The two entries denote I tensor J0j and J1j. Equations (3)–(4),
together with the coefficient rows, specify the full R-module K.

## 3. The old pure terminal simples disappear, but a mixed path survives

Consider a general directed terminal vector

```text
B'_b+C_r+D_v+alpha C_*+beta D_*.
```

Its product with z2j(u) is

```text
(
 b tensor fu+r tensor eu+v tensor su
       -(rf+vy+alpha f+beta y) tensor u,
 (alpha e+beta s)u
).                                             (5)
```

For annihilation by all of Jc it suffices and is necessary that (5)
vanish at j=1,u=1. The second coordinate gives alpha=beta=0. Set
mu=rf+vy. Since 1=e+f and e,f,s are independent, the first coordinate
then gives r=mu, b=mu, v=0. Hence

```text
b=r=rf,       v=alpha=beta=0.                  (6)
```

In particular, if the B' contribution is disallowed, there is no
nonzero pure C,D terminal socle vector. This verifies the intended
effect of the changed left actions. However (6) is nonzero: the space
If=Tf=span(f,s,w) has dimension three. For every r in this space,

```text
q_r=B'_r+C_r=r tensor(ba'+ac-aa')               (7)
```

belongs to K and is annihilated by rad R. The path in parentheses
has coefficient action f+e-1=0. It is a genuine nonzero directed
combination, not a relation imposed in Gamma.

There is an explicit R-retraction onto these three simples. Kill all
coefficient rows, all B and B' coordinates, all D coordinates and
C_*,D_*. On C_r send the vector to rf in the three-dimensional space
If, regarded as copies of S2. This is R-linear: the directed part of
K rad R at vertex two consists only of the B' coordinates, and all
coefficient products in (4) are killed. Its section sends r to q_r.
Therefore

```text
K ≅ S2^3 ⊕ K_red                              (8)
```

as actual R-modules. In fact these are all simple direct summands
of type S2: the coefficient rows at vertex two lie in K rad R via
a', the B' coordinates do too, and (6) describes the entire remaining
terminal socle. The retained threefold splitting uses the mixed
ba' direction, not the old sixfold pure terminal splitting.

Since 0→X→P2→S2→0 and U→X is the minimal source cover, (8) gives an
ordinary second-syzygy recurrence for S2. Thus this new R still has
infinite global dimension. A relative End return requires checking
the relevant source approximations; (8) alone is not silently applied
to a changed generator.

## 4. The radical-P0 kernel is a new nonsplit extension

Let R0=rad P0, of dimension 21. The map (a,b):P1²→R0 remains onto.
As a vector space its kernel K0 has the coefficient row J1 and two
terminal generators, embedded by

```text
j ↦ (-f j,j),
c0=(-z12(1),c),
d0=(-z12(y),d).                               (9)
```

These vectors have dimension 15+2=17, equal to dim P1²-dim R0.
Unlike the old zero-left-action case, their coefficient products are

```text
c0 z2j(u) = image_J1(eu),
d0 z2j(u) = image_J1(su).                      (10)
```

The equations use fe=fs=0 and follow directly from (1). Thus

```text
0→J1→K0→S2²→0                                (11)
```

is a nonsplit extension. Adding any coefficient-row vector to a lift
of alpha c0+beta d0 cannot change its Jc products, while those products
include alpha e+beta s. Hence no nonzero vector in the quotient S2²
has a coefficient-annihilated lift, and K0 has no S2 direct summand.

There is a useful actual partial decomposition. The products in (10)
land in the e-row J_e=(eT,eT,eT). The complementary coefficient row
J_f=(fT,fT,fT) is stable under all right actions and is disjoint from
c0,d0. Consequently

```text
K0=J_f⊕K_e,
0→J_e→K_e→S2²→0,
dim J_f=9,       dim K_e=8.                    (12)
```

The final extension is still nonsplit for the same reason. In
particular one may not transfer the old decomposition J1⊕S2² or
the old J1/R0 relative recurrence into this source.

## 5. Exact boundary of this multiplication repair

The new source is associative and retains its negative unit Cartan.
It genuinely changes both ordinary kernels: the pure terminal socle
of K vanishes, and K0 becomes the nonsplit module (11). Nevertheless
the load-bearing simple return is not eliminated. The equality
L_b L_a'+L_a L_c-L_a L_a'=L_f+L_e-1=0 produces (7), and the
coefficient constraint rf=r leaves three independent simple summands.

The conclusion here is only this precise failure of the specified
Auslander two-sided action. No claim is made for other left actions,
for a coefficient algebra with independent left path operators, or
for an arbitrary completed evaluation generator.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `6bdc5daffbe817eb966c564af0ca66a00c38753107ed74cdb81fb38df98f384e` before date, link, and
record normalization.
