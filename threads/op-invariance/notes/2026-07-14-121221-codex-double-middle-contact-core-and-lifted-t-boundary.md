Date: 2026-07-14T12:12:21+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; lifted exceptional packets

# The double-middle contact core and the lifted-T boundary

## 1. Outcome and scope

This note treats the strict nonfixed residual left open by
`2026-07-14-115117-codex-cbhr-nonsectional-bypass-correction.md`.  It does
not use a nonsectional-bypass exclusion.

There are four conclusions.

1. The residual word beginning (b,u,x,b+z) has a unique induced
   five-vertex completion, apart from two optional returns into the root.
   Termination forces

   \[
   u\to z,\qquad \tau x=u,\qquad \tau z=x,
   \]

   and the complete word is

   \[
   b,\ u,\ x,\ b+z,\ u,\ 0.                         \tag{1.1}
   \]

2. Ambient length additivity forces a nonempty outside occurrence boundary.
   More precisely, the total composition length of the free outside middle
   terms is exactly (ell(x)).  The five-vertex contact therefore never
   closes as an isolated occurrence component.
3. Of the two formally optional returns (b\to a,z\to a), the second is
   impossible in an actual AR quiver by projective defect plus one mesh
   equality.  The return (b\to a) is not excluded.
4. A fifth-vertex lift of the four-support (T) packet has an exact strict
   contact table.  It gives (T)-persistence, hook transfer, ordinary
   repair (with one translate-marker exception), or the same one-residual
   interlocked corridor already present in the one-hook analysis.  Thus
   lifted (T) introduces no unrelated arbitrary tail, but one live
   corridor and one marker corner remain.

The double-middle core passes all currently proved induced-pattern filters
and its length equations have positive integral solutions.  No actual
algebra realizing it, and no actual-AR nonrealizability proof, is asserted.

## 2. Exact enumeration universe

Let

\[
D=\{a,u,b,x,z\}
\]

be rooted and suppose the face (D-\{x\}) contains the hook

\[
a\to u\to b,\qquad \tau b=a,
\qquad N^-_{D-\{x\}}(u)=\{a\},\quad
N^-_{D-\{x\}}(b)=\{u\}.                              \tag{2.1}
\]

Assume the fifth vertex is a middle feeder (x\to u), not an endpoint
feeder, and the ladder from (b) has

\[
L_0=b,\quad L_1=u,\quad L_2=x,\quad L_3=b+z.          \tag{2.2}
\]

The finite audit used exactly the necessary induced-pattern conditions
already certified in the corank-four checker:

| filter | condition |
|---|---|
| R1 | loop-free, multiplicity-one arrows |
| R2 | (	au) is a partial injection on nonprojectives |
| R3 | if (	au w=v) internally, then (N_D^-(w)=N_D^+(v)) |
| R4 | no transitive triangle |
| R5 | every 2-cycle has a (	au)-fixed member |
| R6 | a projective on a 2-cycle satisfies the forced injective consistency, and dually |
| R7 | no arrow (	au w\to w) |
| R8 | every positive factor ladder terminates; a repeated ordered state is excluded |
| R9 | the period-at-least-three fixed-partner wall exclusion |
| R10 | the descent-wall extra-middle tube exclusion |
| R11 | the period-two fixed-partner bridge exclusion |

Rootedness and death of the displayed ladder were imposed in addition.
Internal injective marks were needed only when R6 forced them; the surviving
patterns have no 2-cycle, so this does not remove a condition from the
survivor audit.  The filters are necessary, not sufficient, for realization
by an actual algebra.

After (2.1)--(2.2), the only initially free directed pairs are

\[
u\to a,z;\quad b\to a,z;\quad x\to a,z;\quad z\to a.
\]

The audit varied all seven bits and all internal/external values of
(	au x,	au z) allowed by R2--R3.  It leaves four labelled patterns,
corresponding exactly to independent choices of (b\to a) and (z\to a).
The following direct proof explains why this finite answer is exhaustive;
the enumeration is only a cross-check.

## 3. Direct exhaustion of the residual

Put (y=\tau u).  Mesh incidence for (a,x\to u) gives

\[
y\to a,\qquad y\to x.                                \tag{3.1}
\]

The equality (L_3=b+z), multiplicity one, injectivity of (	au), R7,
and removal of the fixed 2-cycle boundary imply

\[
y\notin D.                                            \tag{3.2}
\]

Indeed (y=a) duplicates (	au b=a); (y=x) would make the given arrow
(x\to u) equal to (	au u\to u); (y=b) or (z) would cancel one of
the two residual summands; and (y=u) rotates (x\to u) to the fixed
2-cycle (u\leftrightarrow x).

Since the ladder dies, every member of (b,u,x,b+z) is nonprojective.
Rootedness therefore forces

\[
P\cap D=\{a\}.                                       \tag{3.3}
\]

The mesh at (b) gives

\[
N_D^+(a)=N_D^-(b)=\{u\};                             \tag{3.4}
\]

in particular, (a) has no other successor in (D).  The only way to
reach (z) from (a) is then (u\to z).  The alternative (b\to z)
would form the transitive triangle (b\to z\to x) with chord (b\to x),
while (x\to z) is the labelled fixed 2-cycle boundary.  Consequently

\[
N_D^-(z)=\{u\},\qquad
\theta_D(b+z)=2u.                                    \tag{3.5}
\]

The fourth layer is

\[
L_4=(2u-\tau_Dx)_+.
\]

If (	au x\ne u), then (L_4=2u).  The next layer contains one uncancelled
copy of the projective (a): explicitly,

\[
(2(a+x)-\tau b-\tau z)_+
\]

has (a)-coefficient one, because (	au b=a) and injectivity forbids
(	au z=a).  This contradicts death before the wall.  Hence

\[
\tau x=u,qquad L_4=u.                                \tag{3.6}
\]

Now

\[
L_5=(a+x-\tau b-\tau z)_+=(x-\tau z)_+.
\]

If (	au z\ne x), then (L_5=x), and the ordered state ((u,x)) repeats:
the next two layers are again (b+z,u).  R8 excludes this periodic ladder.
Therefore

\[
\tau z=x,qquad L_5=0,                                \tag{3.7}
\]

which proves (1.1).

The induced core is thus

\[
\begin{gathered}
a\to u,\qquad u\to b,z,\qquad b,z\to x,\qquad x\to u,\\
\tau b=a,\qquad \tau x=u,\qquad \tau z=x,qquad
\tau u=y\notin D.                                    \tag{3.8}
\end{gathered}
\]

All remaining strict arrows are excluded by (2.1), (3.4), a transitive
triangle, or a fixed reverse edge, except

\[
b\to a,qquad z\to a.                                \tag{3.9}
\]

Conversely, each of the four formal choices in (3.9) satisfies R1--R11.
R9 and R11 are vacuous because there is no fixed vertex; R10 is not
triggered because there is no internal second inverse translate below the
descent arrow (b\to a).  The five factor ladders have statuses

\[
a:\text{wall},\quad u:\text{wall},\quad
b:\text{dead},\quad x:\text{dead},\quad z:\text{wall},
\]

with

\[
x,\ b+z,\ u,\ 0                                      \tag{3.10}
\]

as the second dying word.  This also verifies exhaustiveness at R8 rather
than merely checking the distinguished ladder.

## 4. Ambient length boundary and the optional returns

Write capital letters for composition lengths, for example
(X=\ell(x)) and (Y=\ell(y)).  Let

\[
e_w=\sum_{q\notin D,\ q\to w}\ell(q)
\quad (w=u,b,z),
\]

and let (e'_x) be the analogous sum at (x) with the forced predecessor
(y) omitted.  The four ambient almost-split sequences give the exact
equalities

\[
\begin{aligned}
Y+U&=A+X+e_u,\\
A+B&=U+e_b,\\
U+X&=B+Z+Y+e'_x,\\
X+Z&=U+e_z.
\end{aligned}                                        \tag{4.1}
\]

Eliminating (A,B,U,Z,Y) gives the particularly sharp boundary budget

\[
\boxed{X=e_u+e_b+e'_x+e_z.}                          \tag{4.2}
\]

Thus at least one free outside predecessor occurrence is present.  Mesh
rotation identifies the four possible positions as

\[
\begin{array}{c|c}
q\to u & y\to q\\
q\to b & a\to q\\
q\to x,\ q\ne y & u\to q\\
q\to z & x\to q.
\end{array}                                          \tag{4.3}
\]

These are occurrence identities, so one outside vertex meeting two meshes
is counted twice, with its two arrow labels.  Equation (4.2) proves that
the double-middle state has a nonempty outside (sigma)-boundary; it does
not pair that boundary after Q/S reversal.

Let (epsilon_b,epsilon_z) mark the two returns in (3.9), and let (e_a)
be the length of the remaining outside radical summands of the projective
(a), omitting (y).  Projective defect and (4.1) give

\[
\begin{aligned}
A&=1+Y+\epsilon_bB+\epsilon_zZ+e_a,\\
U-X&=1+\epsilon_bB+\epsilon_zZ+e_a+e_u,\\
Z&=1+\epsilon_bB+\epsilon_zZ+e_a+e_u+e_z.             \tag{4.4}
\end{aligned}
\]

The last equality makes (epsilon_z=1) impossible.  Hence an actual
realization must satisfy

\[
z\not\to a.                                          \tag{4.5}
\]

No analogous contradiction removes (b\to a).  In fact the length system
itself is feasible in both remaining cases.  With (e_b=1) and all other
free (e)'s zero, formal positive solutions are

\[
\begin{array}{c|c}
\epsilon_b & (A,U,B,X,Z,Y)\\ \hline
0&(2,2,1,1,1,1)\\
1&(3,3,1,1,2,1).
\end{array}                                          \tag{4.6}
\]

These are only additive-function certificates, not algebra realizations.
They show why (4.2) is a boundary theorem rather than a hidden length
contradiction.

## 5. Every rooted face and its sign

The full set (3.8) is hookless.  Its two dying ladders are (1.1) and
(3.10), so it contributes one positive (H_0) unit.  Exactly three of its
four-faces are rooted and killed:

| omitted vertex | unique face hook | face ladder | restored contact | inherited face sign |
|---|---|---|---|---:|
| (x) | ((a,u,b)) | (b,u,0) | (x\to u), middle feeder | (+1) |
| (b) | ((u,z,x)) | (x,z,0) | (b\to x), endpoint branch | (+1) |
| (z) | ((u,b,x)) | (x,b,0) | (z\to x), endpoint branch | (+1) |
| (a) | unrooted | -- | -- | (0) |
| (u) | unrooted | -- | -- | (0) |

The return (b\to a) changes none of these entries.  Thus the contact is
literally one middle-feeder face and two endpoint faces, each with the
positive face coefficient.

These are **face hooks**, not three hooks visible simultaneously in the full
set.  For the full set one has

\[
W_1=C=R=W_3=0,qquad H_0=1.                            \tag{5.1}
\]

Consequently it would be incorrect to call this a (W_3) triple strip or
to import its (3-3+1) hook-overlap allocation.  Before reversal, the
inherited face incidence is (+3), whereas the hookless killed-set unit is
(+1).  A compactified occurrence chain must therefore supply total signed
edge/corner weight (-2), with the universal cube convention

\[
+\text{ faces},\qquad -\text{ pair edges},\qquad
+\text{ triple corner}.                              \tag{5.2}
\]

The exact Q/S matching of those labelled contact edges is not proved here.
Equation (4.2) identifies the nonempty outside boundary on which that
matching must act.

## 6. Exact strict lift of the four-support T packet

Use the four-support (T) core

\[
P\to u\to b\to P,\qquad b\to x\to u,                 \tag{6.1}
\]

with

\[
\tau b=P,\qquad \tau u=b,\qquad \tau x\notin C,
\]

and

\[
N_C^-(b)=\{u\},\quad N_C^-(u)=\{P,x\},\quad
N_C^-(x)=\{b\}.                                      \tag{6.2}
\]

Its two displayed dying words are

\[
b,u,x,0,qquad x,b,u,x,0.                             \tag{6.3}
\]

Let (s) be a fifth vertex.  The contacts read by (6.3) are
(s\to b,s\to u,s\to x).  Any pair is forbidden in the strict sector by
one of the transitive triangles

\[
s\to u\to b,quad s\to x\to u,quad s\to b\to x
\]

with the corresponding chord.  The complete single-contact table is as
follows.

### 6.1 No contact

If (s\not\to b,u,x), the predecessor sets (6.2) and both words (6.3)
persist.  Rootedness only asks that (s) be projective or be reached from
the core.  This is the ordinary lifted-(T) persistence face.

### 6.2 Endpoint contact (s\to b)

Meshing across (	au b=P) forces (P\to s).  If
(s\ne\tau x), then

\[
L_1(b)=u+s,qquad
L_2(b)=\theta(u+s)-P
\]

still contains a copy of (P): both (	heta u) and (	heta s) contain
(P).  The same surviving root repairs the ladder from (x).

There is one labelled exception.  If (s=\tau x), then the (s)-term in
(	heta b=u+s) is canceled in the ladder from (x), and

\[
x,b,u,x,0                                             \tag{6.4}
\]

persists.  This is the translate-marker corner of lifted (T), not an
ordinary repair.  Extra reverse arrows remain separately labelled
return/fixed boundaries.

### 6.3 Middle contact (s\to u)

Meshing across (	au u=b) forces (b\to s).  In the strict sector,
transitive triangles and reverse-edge exclusion give

\[
N_D^-(s)=\{b\}.                                      \tag{6.5}
\]

If (s) is projective, the layer (x+s) reaches the wall.  If (s) is
nonprojective, the ladder begins

\[
b,\ u,\ x+s,\ b,\ (u-\tau s)_+,\ldots .             \tag{6.6}
\]

Unless (	au s=u), the ordered state repeats and violates R8.  Hence
(	au s=u), (6.6) ends in zero, and the full five-set exposes the
replacement hook

\[
(u,b,s),\qquad s,b,0.                                 \tag{6.7}
\]

Thus the nonwall middle contact is a (+T)-to-positive-hook transfer, not a
new hookless species.

### 6.4 Feeder contact (s\to x)

Put (r=\tau x), which is not (s) by R7.  Mesh incidence gives
(r\to b,s), and the first (T) word becomes

\[
b,\ u,\ x,\ s,\ldots .                              \tag{6.8}
\]

If (s) is projective this is a wall repair.  Otherwise (6.8) is precisely
the one-residual interlocked feeder corridor; its later strip, collision,
return, and wall states are the already live (R=z)-type boundary, not a
new lifted-(T) tail.

Since the corank-four (T) term has positive sign, Sections 6.1 and 6.3
respectively retain that positive unit as (T) and transfer it to a
positive hook unit.  Section 6.2 is an ordinary repair except at the
explicit translate marker, and Section 6.4 feeds the live one-residual
current.  This also explains structurally why there is no primitive
suspended (T): every such five-set already has the (T) face (6.1).

## 7. Realizability and adversarial audit

The result is deliberately split into three evidence levels.

1. The induced-core classification (3.8)--(3.9), the death words, the face
   table, and the lifted-(T) table are exact consequences of the stated AR
   conditions.
2. Actual composition-length additivity strengthens the formal core by
   excluding (z\to a) and forcing the outside budget (4.2).
3. Neither R1--R11 nor the positive solutions (4.6) are sufficient
   realizability criteria.  At present the two variants distinguished by
   (b\to a) remain open: no certified actual-algebra witness is recorded,
   and no theorem excludes them.

The load-bearing finite-type inputs are the sectional transitive-triangle
exclusion, fixed-member handling of reverse edges, mesh incidence,
projective defect, and R8 termination.  No nonsectional path is used as a
contradiction.  Folds, fixed reverse edges, translate equalities, and the
outside arrows (4.3) are retained as boundary labels.

## Proposed ledger changes

- Add the exact (R=b+z) reduction as `proved/agent`: in the strict
  nonfixed sector it forces the core (3.8), the two death words (1.1) and
  (3.10), and only the formal returns (b\to a,z\to a).
- Add the actual length refinement (4.2)--(4.5): an outside occurrence arm
  is compulsory and (z\to a) is impossible, while (b\to a) remains
  open.
- Record the three positive face hooks in Section 5 and explicitly warn
  that they are not a full-set (W_3) corner; their compactified Q/S edge
  allocation is still open.
- Add the lifted-(T) contact table of Section 6: persistence, hook transfer,
  ordinary repair with the (s=\tau x) marker, or the existing
  one-residual corridor.
- Keep actual realizability of the two (b\to a) variants, the outside-arm
  occurrence pairing, and universal corank five open.
