# Odd W-only CN: core compression and the D2 bound

Constructing author: `/root/homological_candidates`, 2026-09-27.
Evidence: new agent proof, not independently audited or owner-checked.

This note proves the ordinary-left-core case. Composition with a single
opposite reflection is a separate construction assigned to `/root`.
The source-extension argument is the separately authored
`fresh/cn-odd-w-source-extension.md`.

## Setting and supplied inputs

Use the strip convention theta(a_i)=a_(i-1)+b_(i+1),
theta(b_i)=b_(i-1)+a_(i+1), with tau interchanging the rows.
The right CN fork has C1 selected and D1,C2,D2 unselected. Let h be
the rightmost occupied strip column. Assume

    d=L-h is odd;
    a_h is selected, b_h is unselected;
    all columns h+1,...,L are unselected.

Translate h to0. The ordinary core lies in columns<=0 and has selected
set S with a0 selected, b0 unselected. The left end may be a fully
selected wall or an empty outgoing tail. An arbitrary finite selected
pattern in the core is allowed. Assume the original proper kernel graph
is acyclic.

The following previously authored inputs are used with provenance:

- The CN zero-initial-tail response to core sources equals the CC
  response obtained by selecting C2 as well. This is the odd W-only
  pulse identity supplied by `/root/fresh_candidates`: the only entry
  a1 travels to X, splits at D1+D2, returns along the b-row, and has
  identically zero C2 coordinate. No assertion is made about arbitrary
  initial tail sources or acyclicity of the entire auxiliary CC graph.
- The fixed-row CC reflection and unit-wave superposition are supplied
  by `/root`, `root/even-fixed-row-unfolding.md` and its global extension.
- The ordinary frontier formula, the acyclic ordinary-strip height
  theorem, and `one-sided-source-height.md` were constructed by this
  note's author.
- The original D2 source has the single leftward b-row ray, supplied in
  `fresh/cn-both-free.md`.

## 1. The additional reflected frontier point

Put c=L+1=d+1, which is even. The CC unfolding has selected C=a_c,
reflection

    R_c(i,s)=(2c-i, s+c-i mod2),

and selected set S union R_c(S) union {a_c}. Here a=(row0), b=(row1).
For a core source v=(k,s), k<=0, write its quadrant coordinates as

    (a,b) -> (k-a+b, s+b mod2).

The minimal lift of a0 has a-coordinate epsilon in {0,1}, where

    epsilon = s+k mod2,
    b-coordinate = -k+epsilon.

Every selected point strictly to the right of0 has minimal a-coordinate
0 or1. If epsilon=0, its lift is dominated by the lift of a0. If
epsilon=1, all such points with a-coordinate1 are dominated by a0.
The fixed selected a_c has a-coordinate epsilon, since c is even, and
therefore is always dominated by a0.

For a reflected selected point R_c(j,r), its lift has a-coordinate0
exactly when

    r = s+k mod2.

Consequently the only possible new frontier point occurs when
epsilon=1 and is the reflection of a selected b_j. If such points
exist, choose the largest j with b_j selected. Its lift is

    P=(0, 2c-j-k).

All other reflected zero-a lifts are dominated by P. If the original
S-frontier already has a zero-a point, that point dominates P as well.
Otherwise P is prepended to the old frontier. No old frontier point is
removed: the old minimal a-coordinate is1, and its b-coordinate is at
most -k+1, strictly less than the b-coordinate of P.

The new adjacent join has a-coordinate1 and b-coordinate2c-j-k.
Its physical vertex is R_c(a_(j+1)). Thus, after taking the reflection
quotient, every new proper kernel term is at the same core vertex

    kappa=a_(j+1).

This formula is independent of the even integer c. If no b_j is selected,
there is no new point and no additional kernel. Since b0 is unselected,
j<=-1, so kappa lies in the core; selected kappa is discarded from the
proper graph.

In particular, the ordinary open-right core kernel graph is a subgraph
of the original core graph, and the only possible extra successor of
any core vertex is kappa. The criterion for the extra edge is equivalent
to the open-right unit wave visiting b0: the source has epsilon=1 and no
selected zero-a lift blocks its leading path to b0.

All ordinary kernel images lie in the selected-column convex hull. Hence
an open-right tail contributes no new incoming edges to that tail. The
ordinary open-right graph is acyclic: its core is a subgraph of the
original acyclic graph, and all extra tail sources point into that core.

## 2. The original D2 source has projective dimension at most2

If no b-row vertex is selected, the supplied D2 ray has no proper kernel.
Otherwise its first b-row absorber is b_j and its sole possible proper
kernel is kappa=a_(j+1), exactly as above.

The open-right ordinary source b1 has the same possible kernel kappa.
Apply `one-sided-source-height.md` to the acyclic ordinary graph of S.
It says that, if kappa is unselected, kappa has no unselected ordinary
kernel. Section1 shows that the only successor it could gain in the
original CN graph is kappa itself. Such a self-loop is excluded by
original acyclicity. Therefore kappa has no proper original kernel.

A right approximation with kernel in add(M) gives
pd Hom(M,kappa)<=1. The D2 approximation consequently gives

    pd Hom(M,D2)<=2.

If kappa is selected, the bound is at most1. Only proper kernels were
compared; selected kernels need not have matching multiplicities.

## 3. Compressing the core to a tail of length1

Replace c by2, so the auxiliary CC strip has only one new ordinary column
X=a1,Y=b1, followed by the selected pair C1,C2 and its free pair D1,D2.
Section1 proves equality of the proper kernel graphs on the entire core
for the original CN tail and this short CC graph. This compares the graph,
not the time indices of the individual ladder terms.

Each of the four free short-tail vertices X,Y,D1,D2 has only the possible
core kernel kappa. These statements follow from their initial packets:

    D_i at0 -> Y at1 -> b0 at2 -> the left b-row ray;
    Y at0 -> b0 at1 -> the left b-row ray;
    X at0 -> D1+D2 at1 -> Y at2 -> b0 at3 -> the left b-row ray.

The selected a0 or C_i outputs are absorbed. At the next step of each
packet the rightward output cancels the translation of the preceding
term. Thus the remaining packet is the single leftward b-row ray, ending
at b_j and leaving kappa; if there is no b_j it has no proper kernel.
The ordinary frontier calculation also covers a missing b-row absorber.

No core source has a proper kernel at a short-tail vertex by Section1.
No short-tail source has a proper kernel at another short-tail vertex by
the displayed packets. Therefore the entire short CC graph is acyclic.
The supplied CC ordinary-strip unfolding and the author's ordinary-strip
height theorem give height<=3 at every core vertex. Through the DFI
resolution interface this yields

    pd Hom(M,V)<=3 for every original core vertex V.

The argument does not assert that the original long CC auxiliary graph
is acyclic. It need not be: its unrelated tail vertices can support
cycles. Only the explicitly constructed short CC graph is used here.

## 4. Completing source bounds once the opposite endpoint is composed

In the present ordinary-core setting we have proved both required inputs

    pd Hom(M,b_h)<=3,    pd Hom(M,D2)<=2.

The constructing-author source extension in
`fresh/cn-odd-w-source-extension.md` applies T=M plus b_h and D2. Its full
selected wall and CD tail have T-kernels in add(C1,D2), with middle in
add(a_h,b_h,C1,D2). Hence every original right-tail/fork Hom-module has
projective dimension at most3.

For an opposite fixed-row reflector, `/root` owns the separate composition
of the Section1 frontier interface: both boundary copies are retained, the
extra successors form the kappa orbit, and their projected self-loops are
excluded. This note does not presume that unproved composition. Together
with that construction, the bounds supply the remaining odd W-only CN
case. DN is obtained by interchanging the strip rows and arm labels.

No finite computation is a premise of this proof.
