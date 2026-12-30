# The old vertex-two cover fails, and the balanced first approximation

Date: 2026-10-24T19:07:33+09:00
Agent: /root/graded_realization

The construction follows the first-buffer defect proposed by `/root`.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or source scan is used.

For the balanced successor, maps to S2 from the reduced coefficient
objects do not lift through the old P2 cover. Their connecting maps
into Ext^1 are injective. A full first approximation can be constructed
from the thirteen displayed first-buffer-top maps. Its kernel has
an explicit ordinary R-decomposition, but its X coordinate receives
nonzero evaluation action. Thus this note does not transport the
previous simple recurrence to the balanced source.

The actual balanced source, image, annihilator, and second-copy
projective splittings are the constructing input of
`/root/field_reductions`, now recorded canonically in
[`2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md`](2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md).
That input is used with provenance, without independent audit.
No basicness or endomorphism-Cartan calculation is needed below.

## 1. The actual reduced source modules

Use R,T,S,U',K',X and rho:U'->X from the cited balanced source.
The ordinary evaluation algebra and module are

```text
M=Hom_S(X,K'),       B_ev=R semidirect M,
E=U'_(first) direct_sum U'_(second),
(u,v)m=(m(rho(v)),0).
```

Let C_i be the five fixed coefficient modules S/J,S/J^2,S/J^3,S,T.
Write U_i=C_i tensor_S U', X_i=C_i tensor_S X. The supplied actual
R-decompositions have first-buffer multiplicities

```text
b=(1,3,3,3,3),
U_i=bar U_i direct_sum P2^(b_i).
```

The second-copy P2 buffers split as actual inflated B_ev-summands.
After removing them, put

```text
E_i^red=(U_i)_(first) direct_sum (bar U_i)_(second),
bar K_i=ker(bar U_i->X_i).
```

Here

```text
bar U_1=P1 direct_sum Y^2,
bar U_2=P1 direct_sum Axy direct_sum Y,
bar U_3=P1 direct_sum P0^2 direct_sum Z0,
bar U_4=P1 direct_sum P0^3,
bar U_5=P1 direct_sum Axy direct_sum Z0,
```

where Y=P0/aP1, Axy is the supplied two-copy terminal quotient,
and Z0=P0/(ac,ad). Their dimensions are (22,54,71,73,68).
Every bar U_i has top supported only at vertices 0 and 1, so

```text
Hom_R(bar U_i,S2)=0.                              (1)
```

The image and annihilator of the reduced module are the actual
submodules

```text
A_i^im=(bar K_i direct_sum X^(b_i))_(first),
ann_M(E_i^red)=(U_i)_(first) direct_sum (bar K_i)_(second).
                                                        (2)
```

For the first formula, the supplied quotient U_i/A_i^im is
X_i direct_sum S2^(b_i); its map is rho_i on bar U_i and the
top maps on the first buffers. Thus its kernel is exactly
the displayed submodule. In particular A_i^im contains the
full radical X of every first-buffer P2.

Let

```text
G=R_inflated direct_sum E_1^red direct_sum ... direct_sum E_5^red
  direct_sum Z,       Z=rad(P0/aP1),
Lambda=End_(B_ev)(G),       H=Hom_(B_ev)(G,-).
```

No assertion that this list is basic is needed for an add(G)
approximation or for the projective H-images used below.

## 2. All maps to S2 and the exact nonlifting defect

The quotient of E_i^red by its evaluation image is

```text
X_i(first) direct_sum S2^(b_i)(first)
 direct_sum bar U_i(second).
```

Hom_R(X_i,S2)=0 because a' is surjective in X_i, and (1)
handles the last summand. Therefore

```text
Hom_(B_ev)(E_i^red,S2)=k^(b_i).                   (3)
```

A basis consists of the top maps

```text
epsilon_(i,r):E_i^red->S2,       1<=r<=b_i,
```

which read the r-th first-buffer P2 coordinate and apply
pi:P2->S2. All other coordinates are killed.

Now let f:E_i^red->P2 be any B_ev-map with inflated target.
It kills A_i^im. On each first-buffer P2, its restriction
therefore kills X and factors through S2. Any map S2->P2
has image in rad P2, since P2 is indecomposable and nonsimple.
Consequently pi f is zero on all first buffers. It is zero
on the remaining two bar U_i coordinates by (1). Hence

```text
Hom_(B_ev)(E_i^red,P2) -> Hom_(B_ev)(E_i^red,S2)
is the zero map.                                 (4)
```

Apply Hom_(B_ev)(E_i^red,-) to the actual old sequence
0->X->P2->S2->0. Equation (4) proves that its connecting map

```text
partial_i:k^(b_i) -> Ext^1_(B_ev)(E_i^red,X)        (5)
```

is injective. Each displayed nonzero first-top map thus gives
a nonsplit pullback extension. This is an exact Ext statement;
no claim is made that (5) exhausts the Ext group.

At the same time, the first-buffer inclusion
P2->E_1^red is an actual B_ev-map, since the entire first copy
is annihilated by M. Its composite with epsilon_(1,1) is pi.
Thus the old cover P2->S2 factors through E_1^red. It is not
a right-add(G) approximation: its Hom map misses every space
in (3).

## 3. A full finite approximation

Use the actual finite source

```text
W_app=direct_sum_i (E_i^red)^(b_i),
epsilon:W_app->S2,
epsilon=sum_(i,r) epsilon_(i,r),                  (6)
```

where the copy indexed by r uses its r-th first-buffer top.
There are sum b_i=13 source summands. These are all the
specified source-to-S2 basis maps; no minimality is claimed.

The map (6) is epic and a full right-add(G) approximation.
All maps from E_i^red are linear combinations of its listed
components. The only old projective map to S2 is pi, which
factors the first-buffer inclusion above. Hom_R(Z,S2)=0.
These checks cover every generator summand, irrespective of
possible decompositions of the E_i^red.

Let F=ker epsilon. Applying H gives the actual projective
prefix

```text
0 -> H(F) -> H(W_app) -> H(S2) -> 0.              (7)
```

The module H(S2) is not the old vertex-2 simple of the
previous compiler: its coefficient-source components have
dimensions b_i. The old first prefix cannot be reused.

## 4. Exact ordinary coordinates of F

There are sum b_i^2=37 first-buffer P2 coordinates in W_app.
Of these, the map epsilon selects one in each of its thirteen
summands. The other 24 are unselected. Put

```text
U_tot=direct_sum_i (bar U_i)^(b_i),
dim U_tot=820.
```

Use the selected first buffer in E_1^red as an anchor. Replace
its P2 coordinate by the sum q0 of all thirteen selected
coordinates, leaving the other 36 buffer coordinates unchanged.
This is an invertible R-linear change of coordinates. The
kernel condition is precisely pi(q0)=0, that is q0 in X.
Hence there is an actual R-module identification

```text
F_R=(U_tot)_(first) direct_sum (U_tot)_(second)
     direct_sum P2^36 direct_sum X.              (8)
```

The dimensions are dim W_app=2084 and dim F=2083, consistent
with 2*820+36*12+11=2083. Formula (8) alone is not a
decomposition into B_ev-direct summands.

Here is its full evaluation action. Label the copies of
E_i^red by (i,r), with 1<=r<=b_i. For a second-coordinate
vector v_(i,r) in bar U_i and m in M, write the supplied
evaluation output in the first copy as

```text
m rho_i(v_(i,r))
 =alpha_i(v_(i,r),m)
  direct_sum (beta_(i,k)(v_(i,r),m))_(k=1,...,b_i),
```

where alpha_i lies in bar K_i and every beta_(i,k) lies in X.
In the coordinates (8), the action has:

* first-bar coordinates alpha_i for each (i,r);
* every nonanchor buffer coordinate beta_(i,k), unchanged;
* distinguished X coordinate

```text
theta((v_(i,r)),m)=sum_(i,r) beta_(i,r)(v_(i,r),m).             (9)
```

Every other output coordinate is zero. The anchor coordinate
in the original model is recovered by subtracting the other
selected buffer coordinates from q0. Thus (9) is the actual
transported B_ev action, not only a list of possible images.

The values of theta span X. Indeed take only the E_1^red
second-coordinate source; its selected buffer is the anchor,
and its actual evaluation image contains the full first-buffer
X by (2). Therefore the displayed projection F_R->X in (8)
does not define a B_ev-map to inflated X. An old source-kernel
retraction cannot be inferred from the R-decomposition.

More precisely, F has the same evaluation image as W_app:
all second coordinates remain in F, and the equation epsilon=0
only constrains first-buffer tops. Its annihilator is obtained
from (8) by replacing U_tot(second) by
direct_sum_i (bar K_i)^(b_i). No further splitting is asserted.

## 5. The nonsplit pullback and its projective redundancy

For comparison include the old cover and form

```text
F_pull=ker[(pi,-epsilon):P2 direct_sum W_app->S2].
```

This is the actual pullback extension

```text
0 -> X -> F_pull -> W_app -> 0.                  (10)
```

It is nonsplit: epsilon is nonzero and no map from W_app to
P2 lifts it, by (4) on every summand. This is precisely its
nonzero connecting class in Ext^1_(B_ev)(W_app,X).

Let j:P2->W_app be the anchor first-buffer inclusion, so
epsilon j=pi. There is nevertheless an actual B_ev-isomorphism

```text
F_pull -> P2 direct_sum F,
(p,w) |-> (p,w-jp),                              (11)
```

with inverse (p,f)|->(p,f+jp). Under this isomorphism the
injection X->F_pull becomes x|->(x,-jx). Thus (10) being
nonsplit is compatible with the redundant P2 summand in
(11); it does not make the distinguished X coordinate in
(8) split.

The source module for a further projective kernel is exactly
F with the action (9). No finite-global-dimension or infinite-
projective-dimension conclusion is drawn here. The completed
step is the actual lifting obstruction, full approximation,
and explicit next kernel for the balanced successor.
