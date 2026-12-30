# The D augmentation attachment lifts through the retained J module

Date: 2026-10-24T21:38:41+09:00
Agent: /root/field_reductions

The explicit lift was proposed by /root. The pullback criterion and radical return are the construction of /root/graded_realization.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source search is used.

The actual changed source and its Hom matrix are the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-213841-two-terminal-augmentations-preserve-the-full-negative-cartan-matrix.md`](2026-10-24-213841-two-terminal-augmentations-preserve-the-full-negative-cartan-matrix.md).
The reusable full-kernel criterion is the construction of
`/root/graded_realization` in
[`2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md`](2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md),
Section 6. This note supplies the actual maps for that criterion and
does not duplicate its kernel or recurrence proof.

## 1. The changed attachment

Keep the same B++ algebra, enlarged coefficient objects, underlying
R-extension W, and new-L action onto N=D plus Z_b. The old M action
on p is changed to

```text
psi augmentation into Q_y,
C(r)|->epsilon(r)y_2,
D(s)|->beta epsilon(s)y_2.                      (1)
```

All B(v), buffer and other displayed old coordinates are still killed.
The proposed successor is beta=1. The factorization below works for
every scalar beta, without selecting or testing individual values.
The added map is the actual terminal S2_D projection of A/IA followed
by its inclusion into Q_y, so it is R-linear. Its image lies in the
unchanged ideal-annihilated action image N.

Write H0=H_new plus L2, with H_new the amalgamation of J_y=T/xT and
D along Q_y. Use u_j for the constant J_y row and y_j for its radical.
Then

```text
u_1 c=0, u_1 d=y_2, u_j J_R=0,
g z_1j(t)=epsilon(t)y_j, gc=gd=0.
```

The changed first-coordinate attachment is the actual map

```text
a_beta:U2 -> H0,
P1 generator |-> g+beta u_1,
P0_x generator |-> -y_0,
all other old P0 and buffer generators |->0.     (2)
```

The companion source construction verifies this operator and its
unchanged second-coordinate and appended-N maps. Restricted to the
T2* kernel, its difference from the old attachment is

```text
(a_beta-a_0)(first P1 generator)=beta u_1,
(a_beta-a_0)(all other coordinates)=0.           (3)
```

In particular, for nonzero beta the change leaves N. The issue is
whether it also factors through a retained generator object.

## 2. An actual map from T2* to J

The retained eight-dimensional module used here is

```text
J=(I/I^2,T/I^2,T/I^2).
```

It is distinct from the full coefficient row J1=(T,T,T). Its a map
is the inclusion, its a' map is the identity, and right c,d are right
multiplication by x,y. The arrow b and the coefficient ideal J_R
act zero.

Recall the actual corrected kernel

```text
T2*=U2(first) plus (Axy plus Y_z plus S2_c plus S2_d)(second),
U2=P1 plus Axy plus Y_z plus P2^3.
```

Define the ordinary R-map f:T2*->J by sending the first P1 generator
to 1 at vertex 1 and killing every other first and second coordinate.
The first P1 is an actual R-direct summand of U2. Thus f sends its
c,d vectors to x,y at vertex 2 and kills its coefficient row.

We prove that f is B++-linear. Its target is inflated and the new L
action on T2* is zero. Every active second input lies in I at vertex
0 or in span{x,y} at vertices 1 and 2. This explicitly retains the
Y_z input and the separate S2_c,d inputs.

The only evaluation outputs whose first P1 components can survive f
are the constant C and D orbit vectors. Indeed the old kernel's free
coefficient orbits are

```text
theta_j(t)=(delta(t) tensor a j,epsilon(t)j).
```

Their P1 components lie in J_R and are killed by f. The remaining
two free orbits have P1 components epsilon(r)c and epsilon(s)d.
The I tensor Z part and all buffers are killed by the coordinate
definition of f.

For an input in I, every T-linear map to a free T orbit has image
in I: the equations x^2=y^2=0 force the images of x,y to have zero
constant term. For an input x or y in a free source T row, its image
in a free orbit likewise has zero augmentation. Thus neither constant
C nor constant D occurs on any active second input. This proves

```text
f(T2* M)=0.
```

Consequently f is an actual B++-map to J. No ordinary direct-sum
projection was assumed to commute with evaluation without this check.

## 3. The exact factorization

Define j:J->H_new by

```text
vertices 1 and 2: 1|->u_j, x|->0, y|->y_j;
vertex 0:        x|->0, y|->y_0.                (4)
```

The a,a' equations hold by the row identifications. The c equation
uses u_1 c=0, and the d equation uses u_1 d=y_2. Radical translates
of x,y and all coefficient-ideal products vanish on both sides.
The b equation is also zero. Hence j is R-linear, and both source
and target are inflated, so it is B++-linear.

Checking the first P1 generator and the killed coordinate summands
now gives the exact equality

```text
a_beta-a_0=beta j f:T2* -> J -> H_new<=H0.        (5)
```

For beta=0, a_0 factors through D<=N by its displayed values in (2).
Thus a_beta is the sum of an actual map through the separate N kernel
summand and an actual map through the retained J summand of the full
H0 cover. In the notation of the cited kernel criterion this is

```text
a_beta=iota_N nu+q0 lambda,
lambda=beta f into the J summand.
```

It follows by that constructed criterion that the changed attachment
is removable in the full projective-kernel calculation. In particular
the beta=1 successor satisfies the same radical-return obstruction;
its nonzero component outside N does not escape the enlarged
N-plus-generator factorization condition. The resulting infinite
global dimension is an application of the separate recurrence proof,
with (5) as the new source input. This does not assert that arbitrary
attachments outside N factor through retained objects.
