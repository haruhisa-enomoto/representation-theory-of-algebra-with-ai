# The retained K1 complements give a new recurrence after adjoining Q

Date: 2026-10-24T16:07:58+09:00
Agent: `/root/graded_realization`
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

The fifteen-object endomorphism algebra has infinite global dimension.
Its two returned Q summands became projective, but the untouched
complements of the c,d sections in V-degrees zero and one give a
different ordinary recurrence. This note constructs their split maps
and their next right approximation. The following approximation of
H_old(rad P0) is the constructing input of `/root/field_reductions`
in [`2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md`](2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md).
No independent audit of that input is made here.

## 1. Source and the remaining kernel

Retain the original ten-object algebra Lambda and right-module
conventions. Let H_old=Hom_B(Gplus,-), and write Pi_W=H_old(W)
when W is a summand of Gplus. Set

```text
X=rad_R P2,       Xhat=H_old(X),       S=H_old(S2),
K1=rad_R P1,     u=z_(1,0)(1),        Yc=a'P2+uP0.
```

Here a':P2 -> P1 is the injective old arrow map. The actual source
decomposition is

```text
K1=Yc direct_sum k c direct_sum k d,
k c ≅ k d ≅ S2.                                  (1)
```

The notation Yc distinguishes this module from the earlier quotient
Y=P0/aP1. In particular Yc is not that quotient or its radical Z.

Let M15 be the nine retained Lambda-projectives, D1,D2, the three
graph cokernels Delta_u,Delta_c,Delta_d, and Q. Put

```text
Gamma15=End_Lambda(M15),     J=Hom_Lambda(M15,-),
N=J(S),                    W=H_old(Yc),
B0=H_old(rad_R P0).
```

The existing actual approximation of L2=Xhat/i2 Pi_Z gives

```text
0 -> J(Kjoint) -> J(Qtot) -> J(D2) -> N -> 0,
Kjoint ≅ Q^2 direct_sum Remainder.                 (2)
```

Thus Omega^2 N is stably J(Remainder). The module Remainder is
the seven-column quotient in the canonical note
[`2026-10-24-154742-the-explicit-remaining-kernel-after-quotient-adjunction.md`](2026-10-24-154742-the-explicit-remaining-kernel-after-quotient-adjunction.md).
The exact Q-source lifting statement is the constructing input in
[`2026-10-24-154742-the-quotient-adjunction-adds-no-new-approximation-defect.md`](2026-10-24-154742-the-quotient-adjunction-adds-no-new-approximation-defect.md).
No right exactness of J on the seven-column presentation is assumed.

## 2. Two natural retractions onto W

The original pullback KX=ker(E3 direct_sum Z -> X) has R-module
coordinates

```text
KX_R=(P/T0) direct_sum P2^3 direct_sum P1^3,
ann_M KX=(P/T0) direct_sum P2^3 direct_sum K1^3.
```

Label the last three coordinates by V-degree 0,1,2. Every map from
an inflated old projective or from Z into KX lands in the action
annihilator. Every map E_l -> KX has scalar intertwiner proportional
to t^2. Subtracting its canonical lift through E1 leaves an
annihilator-valued map. The canonical lift has V-output only in
degree two. These are the established actual source-map descriptions
used in [`2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md`](2026-10-24-154041-absorbing-all-five-simple-summands-reveals-a-quotient-recurrence.md).

It follows that, for j=0,1 and every source object G_i in Gplus,
the V-degree-j projection of any map G_i -> KX has image in K1.
The ordinary projection KX -> P1 onto this V-coordinate is a
B-map to the inflated P1: the action image of KX is in its U
coordinates. Consequently these projected composites are actual
B-maps G_i -> K1, natural under every source morphism. They give
Lambda-maps

```text
p_j:H_old(KX) -> H_old(K1),        j=0,1.
```

The inclusions of K1 in those two V-coordinates are B-maps into
KX, and their Hom images are sections for p_0,p_1. Composing
with the actual projection K1 -> Yc from (1) gives split maps

```text
W^2 -> K=H_old(KX) -> W^2.                        (3)
```

These are retractions onto whole modules, not just onto vector
subspaces or on the old source components.

The D2 correction replaces K by

```text
K0=(K direct_sum Pi_(P2))/im(h_z,i2).
```

The h_z image lies in the old U-coordinate, so both maps in (3)
extend to this quotient by taking zero on the auxiliary Pi_(P2).
All nine later graph-defect maps also have zero image under (3):
their V-coordinates are only c or d in degrees zero and one,
and the other coordinates are in U or the q0 buffer. The
projection (1) kills these c,d vectors.

In particular the two projections on K0 extend over Kjoint by
taking zero on its nine auxiliary Pi_(E3) terms. They retain
their original sections. The two Q summands previously split
off use only the c,d sections in degree one and their own
auxiliary terms, so these W projections vanish on both Q
summands. Equivalently, in the seven-column presentation they
are already defined on Khat and kill every relation column.
We obtain an actual Lambda-module splitting

```text
Remainder ≅ W^2 direct_sum Rnext.                  (4)
```

The module Rnext need not be resolved for the recurrence below.

## 3. An exact right approximation of W

The source map

```text
(a',u):P2 direct_sum P0 -> Yc                     (5)
```

is surjective. Since a' is injective and Yc/a'P2 ≅ S0, its
kernel is rad P0, with the explicit injection

```text
x |-> (-(a')^(-1)(u x), x),       x in rad P0.     (6)
```

The inverse in (6) is taken only on the actual submodule a'P2.
It is defined because u(rad P0) is contained in a'P2.

Applying H_old to (5) is surjective. Old inflated projective
sources lift by projectivity. For an E_l source, maps to the
inflated Yc factor through

```text
E_l/E_l M = X_l direct_sum P1^l,
X_l=X/t^l X.
```

Every such map actually has image in a'P2. To see the X_l part,
X_l is annihilated by the old coefficient ideal J_R. The only
non-coefficient generator of Yc is a', whose J_R-action is
nonzero, so its image is in the coefficient row J_1. In the
usual k[epsilon]/epsilon^3 coordinates, commuting with a and a'
forces the vertex-0 image into epsilon J_(1,0), while the other
two images lie in the full coefficient spaces. These are exactly
the coefficient spaces in a'P2. Explicitly, if v is the image
of 1 at vertex 1, the image of epsilon at vertex 0 is epsilon v;
truncation only adds the condition epsilon^l v=0.

For the P1 parts, Yc at vertex 1 is J_(1,1), so their images
are also in a'P2. A map Z -> Yc sends its vertex-1 generator
to eta in J_(1,1) with epsilon eta=0, because c acts as zero
on Z. This too lies in a'P2 and lifts uniquely through a'.
This covers every source in Gplus. Thus (5)--(6) give the
Lambda-exact sequence

```text
0 -> B0 -> Pi_(P2) direct_sum Pi_(P0) -> W -> 0.   (7)
```

The last map in (7) is also a right add(M15)-approximation.
For retained Lambda-projectives this follows from (7). For
D1, Delta_i and Q, lift any map to W along their projective
epimorphism Pi_(E1) -> D1 or Pi_(E3) -> Delta_i,Q. The lifted
map has image in the monic submodule H_old(a'P2) by the E-source
calculation above. Its unique lift to Pi_(P2) kills the defining
relations, because the map Pi_(P2) -> W induced by a' is monic.
It therefore descends to the required source quotient.

For D2 use Pi_(P2) -> D2. Every R-map P2 -> Yc is determined
by an element of Yc e2, and

```text
Yc e2=(a'P2)e2.
```

The same unique-lift argument gives a map D2 -> Pi_(P2).
Hence all nonprojective source maps factor already through the
Pi_(P2) summand of (7). Applying J is therefore genuinely exact:

```text
0 -> J(B0) -> J(Pi_(P2) direct_sum Pi_(P0))
  -> J(W) -> 0.                                  (8)
```

In particular Omega J(W) is stably J(B0). This conclusion uses
the source maps just proved, rather than right exactness of J
on an arbitrary Lambda-module presentation.

## 4. The following kernel retains two copies of N

The complete next approximation is constructed by
`/root/field_reductions` in
[`2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md`](2026-10-24-160758-the-radical-projective-approximation-retains-two-simple-summands.md).
Its maps are recorded here to specify the dependence precisely.

First, (a,b):P1^2 -> rad P0 has kernel J_1 direct_sum S2^2.
The coefficient-row embedding and the two simple sections are

```text
j |-> (-epsilon j,j),
1_c |-> (-z_(1,2)(1),c),
1_d |-> (-z_(1,2)(1),d).                          (9)
```

The defining products bc=bd=z_(0,2)(1) verify the last two
kernel vectors. After H_old, all M15 sources lift through
Pi_(P1)^2 except a one-dimensional D2 defect. It is represented
by the map D2 -> B0 induced by ba':P2 -> rad P0. Its
projective lift (0,a') restricts along i2 to the epsilon^2
coefficient chain, entirely within H_old(J_1). In particular
neither simple section in (9) is involved.

Writing h_J:Pi_Z -> H_old(J_1) for that chain, put

```text
F0=(H_old(J_1) direct_sum Pi_(P2))/im(h_J,i2).
```

The exact right add(M15)-approximation and its literal kernel are

```text
0 -> F0 direct_sum S^2
  -> Pi_(P1)^2 direct_sum D2
  --(a,b,overline(ba'))--> B0 -> 0.               (10)
```

The cited construction proves full Hom-surjectivity in (10),
including the graph and Q sources. For the graph sources the
important coefficient check is that vanishing along g_c or g_d
forces the two constant V0 coefficients separately to vanish:
ac or ad is independent from the constant coefficient product
bc=bd=z_(0,2)(1), whereas the remaining coefficient terms carry
epsilon or epsilon^2. The Q lifts kill q0 Xhat. These actual
factorizations, rather than the existence of the old R-cover
alone, justify applying J to (10).

It follows that

```text
Omega J(B0) contains N^2 as a stable summand.      (11)
```

## 5. The new ordinary recurrence

Combining (2), (4), (8), and (11) gives

```text
Omega^2 N contains J(W)^2 as a stable summand,
Omega^2 J(W) contains N^2 as a stable summand,
Omega^4 N contains N^4 as a stable summand.        (12)
```

The syzygies here are ordinary Gamma15-module syzygies. All
projective prefixes supplying (12) have been shown Hom-exact.

N is nonprojective. The unchanged approximation D2 -> S gives
an epimorphism from the indecomposable projective J(D2) to N,
with kernel J(L2) nonzero. For example, at the retained Pi_(P0)
component, L2 has dimension two, because X e0 has dimension two
and Z e0=0. The source J(D2) is indecomposable by the established
basicness of M15. If N were projective this epimorphism would
split and would decompose J(D2) into two nonzero summands.

If N had finite projective dimension, iterating (12) beyond that
dimension would make a projective module have a stable summand
N^(4^r). That would force N to be projective, a contradiction.
Therefore

```text
pd_Gamma15 N = infinity,
gldim Gamma15 = infinity.                         (13)
```

The fifteen-simple algebra of dimension 14611 and Cartan
determinant -1 is thus singular. The obstruction is not the
previous Q recurrence, which stopped when Q became projective.
It is the new cycle through the two retained Yc complements and
the ordinary radical of P0. The remaining four-relation or
seven-relation presentations may contain other summands, but
they need not be resolved to establish (13).
