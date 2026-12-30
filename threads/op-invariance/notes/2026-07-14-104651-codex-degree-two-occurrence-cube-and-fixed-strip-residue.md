Date: 2026-07-14T10:46:51+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; boundary-moment current

# The degree-two occurrence cube and the isolated fixed-strip residue

## 1. Scope

This note reconstructs the occurrence-level mechanism of
`2026-07-13-2151-codex-simple-corank4-proof.md` and proves its first
degree-two lift.  There are four concrete results.

1. A fixed visible hook has an exact formula for its rooted five-set
   extensions.  At a projective wall this splits into an independent-pair
   term and a one-feeder access corridor.  Off the wall it splits into a
   direct-root term and a two-step root stem.
2. The square-shift identity used at corank four has a literal cube version.
   Its signs are faces minus edges plus the corner, so it is exactly the
   occurrence-level sign pattern for hook incidences, pair overlaps, and
   triple overlaps.  Folds and collisions introduce no interior defect when
   occurrence labels are retained.
3. In an actual valuation-one AR quiver, hooks in a rooted five-set have
   multiplicity at most three.  Two hooks are adjacent windows or meet at the
   endpoint/source; three hooks form the full five-vertex hook chain.
4. The old fixed-bounce argument does not acquire an arbitrary weighted
   rise/fall residue: every nonconstant wall-contact word has isolated ones.
   The remaining fixed-bounce gate is therefore the pointwise mismatch of
   fifth-vertex availability at one isolated wall contact, together with its
   repair and suspended-birth terms.

The cube law closes the raw interior transport, not the full boundary
dictionary.  Universal corank five remains open.

Throughout, `Gamma` is the valuation-one AR quiver of a basic
representation-finite algebra over an algebraically closed field.  We use
right modules.  All arrows and contacts below are occurrences, even when two
occurrences have the same underlying vertex.

## 2. Exact rooted two-extension formula for a hook

Let

```text
h=(a,u,b),       a->u->b,       tau b=a,
N_D^-(u)={a},    N_D^-(b)={u},  u notin P              (2.1)
```

be a visible hook in a deleted set.  Put `H={a,u,b}` and define the vertices
which are forbidden in any extension preserving this fixed hook by

```text
F_h=((N^-(u) union N^-(b))-H),
V_h=Gamma_0-(H union F_h).                              (2.2)
```

Thus a five-set containing `H` preserves `h` exactly when its two other
vertices lie in `V_h`.

### 2.1 Wall source

Assume `a in P`.  Since `H` is already rooted, put

```text
S_h=V_h cap (P union N^+(H)).                           (2.3)
```

These are exactly the outside vertices which are reachable in one step from
the rooted core, including new projective roots.  The number of rooted
five-sets in which the fixed hook `h` remains visible is

```text
Ext_2(h)
 = binom(|S_h|,2)
   +#{(s,t): s in S_h, t in V_h-S_h, s->t}.             (2.4)
```

The first term consists of two independently accessible vertices.  The
second is the one-feeder access corridor: the only initially inaccessible
vertex is fed by the accessible one.

Proof.  For `X={x,y} subset V_h`, every vertex of `H` is reached.  If both
members of `X` are in `S_h`, both are reached.  If exactly one, say `s`, is
in `S_h`, the other vertex `t` is reached exactly when `s->t`; there is no
third outside vertex through which to pass.  If neither lies in `S_h`, the
pair has no seed.  These cases are disjoint and give (2.4).

This proof is graph-theoretic and does not use cardinality elsewhere in the
AR quiver.  The cardinality-five input is exactly that two vertices are being
adjoined.

### 2.2 Nonwall source

Assume `a notin P`; then no member of `H` is projective.  Put

```text
R_h=V_h cap P cap N^-(a),
A_p=(V_h-{p}) cap (P union N^+(H union {p}))            (2.5)
```

for `p in R_h`.  Then

```text
Ext_2(h)
 = sum_(p in R_h)|A_p|-binom(|R_h|,2)
   +#{(p,x):
        p in (P cap V_h)-R_h,
        x in (V_h-P) cap N^-(a),
        p->x}.                                          (2.6)
```

The first line is the direct-root channel: a projective `p->a` roots the hook
core and the other vertex is projective or is reached from `H union {p}`.
A pair of direct roots is counted twice in the sum and once is removed.  The
second line is the two-step root stem

```text
p->x->a->u->b.                                         (2.7)
```

Proof.  Any root path into the hook core must first reach `a`, because the
singleton conditions in (2.1) make `a` the only entrance to `u,b`.  With
only two outside vertices, either a projective outside vertex points directly
to `a`, or the path is exactly `p->x->a`.  In the direct case the second
outside vertex must be projective or receive an arrow from the now-rooted
`H union {p}`.  In the second case `p` is not a direct root and `x` cannot be
projective, since otherwise it would itself lie in `R_h`.  This proves the
disjoint alternatives in (2.6).

The primitive subcase of (2.7), after imposing the no-killed-face condition,
is the twice-suspended hook `H_sus` of
`2026-07-14-100321-codex-corank5-primitive-birth-classification.md`.  Formula
(2.6) does not assert that an arbitrary stem is primitive or AR-realizable.

## 3. Square and cube Stokes laws

Let

```text
I={i_-,i_-+2,...,i_+},       J={j_-,j_-+2,...,j_+}
```

be finite step-two intervals.  Suppose an occurrence weight satisfies

```text
z(i+2,j+2)=z(i,j)                                      (3.1)
```

whenever both sides are in `I times J`.  Then

```text
sum_(j in J) z(i_-,j)+sum_(i in I)z(i,j_-)-z(i_-,j_-)
 =
sum_(j in J) z(i_+,j)+sum_(i in I)z(i,j_+)-z(i_+,j_+). (3.2)
```

Indeed, every orbit of the diagonal shift `(i,j)->(i+2,j+2)` meets the box
in an interval.  Its first point lies on the union of the two lower faces and
its last point on the union of the two upper faces.  Inclusion-exclusion for
the two face unions gives (3.2).  This is the abstract form of the raw
square calculation (3.7)--(3.9) in the corank-four proof.

For the degree-two lift take a third step-two interval

```text
K={k_-,k_-+2,...,k_+}
```

and an occurrence weight

```text
c(i+2,j+2,k+2)=c(i,j,k).                               (3.3)
```

Define the three lower face sums, three lower edge sums, and lower corner by

```text
F_i^-=sum_(j,k)c(i_-,j,k),
F_j^-=sum_(i,k)c(i,j_-,k),
F_k^-=sum_(i,j)c(i,j,k_-),

E_ij^-=sum_k c(i_-,j_-,k),
E_ik^-=sum_j c(i_-,j,k_-),
E_jk^-=sum_i c(i,j_-,k_-),

C^-=c(i_-,j_-,k_-),                                   (3.4)
```

and define `F_i^+,F_j^+,F_k^+,E_ij^+,E_ik^+,E_jk^+,C^+`
using the three upper endpoints.  Then

```text
F_i^-+F_j^-+F_k^--E_ij^--E_ik^--E_jk^-+C^-
 =
F_i^++F_j^++F_k^+-E_ij^+-E_ik^+-E_jk^++C^+.           (3.5)
```

The proof is the same orbit-interval argument, now with
inclusion-exclusion for a union of three faces.  Thus the signs are literally

```text
faces - pair intersections + triple intersection.      (3.6)
```

### 3.1 Occurrence specialization

For a hook orbit `H=(y_e)`, and two satellite occurrence orbits
`C=(x_f)`, `C'=(x'_g)`, mesh rotation gives in the interior

```text
[x_f=y_e]=[x_(f+2)=y_(e+2)],
[x'_g=y_e]=[x'_(g+2)=y_(e+2)].                         (3.7)
```

Hence their product is a weight of the form (3.3).  One may multiply it by
any further occurrence predicate preserved by simultaneous mesh rotation,
for example an arrow contact or the exclusion

```text
1-[x_f=x'_g].                                          (3.8)
```

The latter is essential when the two chosen fifth-vertex occurrences fold to
the same underlying vertex.  It is itself shift-invariant.  After excluding
fixed points, division by the swap involution gives unordered pairs.  Thus
folds and same-vertex collisions make edge/corner terms, not an unrecorded
interior error.

If one coordinate is cyclic, it contributes no face; the same proof is read
modulo its occurrence period.  This recovers the cyclic clause of the
corank-four square proof and supplies its degree-two version.

The law (3.5) is support-uniform.  Cardinality five enters only when its
faces, edges, and corner are interpreted as choosing two extra vertices
around a three-vertex hook.

## 4. The overlap signs are exactly the cube signs

For a rooted five-set `D`, let `m(D)` be its number of visible marked hooks.

**Overlap lemma.**  One has `m(D)<=3`.  Two distinct hooks in `D` are of one
of the following two kinds, up to reversing their order:

```text
adjacent windows:
  (v_0,v_1,v_2), (v_1,v_2,v_3);

endpoint/source meeting:
  (v_0,v_1,v_2), (v_2,v_3,v_4).                        (4.1)
```

If `m(D)=3`, the hooks are the three windows

```text
(v_0,v_1,v_2), (v_1,v_2,v_3), (v_2,v_3,v_4).          (4.2)
```

This is an actual-AR statement; it is false if one keeps only the bare local
hook axioms and discards mesh incidence.

Proof.  Write two hooks as `(a,u,b)` and `(a',u',b')`.  Equality of two
sources gives equality of the endpoints by injectivity of `tau`, and then of
the middles by the singleton predecessor condition.  The same argument works
for equal middles or equal endpoints.

Suppose, for example, that the middle of the first is the source of the
second: `u=a'`.  Since `tau b'=u`, full mesh incidence gives

```text
N_D^-(b')=N_D^+(u).
```

The arrow `u->b` from the first hook and the singleton condition
`N_D^-(b')={u'}` from the second force `b=u'`.  Thus the apparent
one-vertex middle/source overlap is actually the adjacent two-vertex overlap.
The other middle/source and middle/endpoint cases are identical after
relabeling.  The only cross-role equality which does not force a second
equality is endpoint equals source, giving the second row of (4.1).

Any two three-subsets of a five-set meet, so all hook segments glue along
these two rules.  Mesh incidence also gives

```text
N_D^+(a)=N_D^-(b)={u},                                 (4.3)
```

so the gluing cannot branch at a hook source.  It is a directed path or a
directed cycle of hook windows.  The cyclic alternative has no projective
vertex and cannot be rooted.  A five-vertex path has only the three
length-two windows (4.2).  This proves the lemma.

Let

```text
W_5=sum_D m(D),
O_2=sum_D binom(m(D),2),
O_3=sum_D binom(m(D),3),                               (4.4)
```

where `D` runs over rooted five-sets.  The number of rooted five-sets with at
least one visible hook is exactly

```text
W_5-O_2+O_3.                                           (4.5)
```

Thus the overlap correction has exactly the face-edge-corner signs of (3.5).
This is why a scalar hook count loses the degree-two current.

## 5. Boundary charges exposed by the cube

The cube law balances the interior occurrence streams.  The places where its
faces change their mathematical meaning are as follows.

### 5.1 Hook destruction: corridor versus endpoint repair

Suppose `D-{x}` contains the hook `(a,u,b)` but the full `D` does not.  Then
`x->u` or `x->b`.  These alternatives cannot occur simultaneously in an
actual finite-type AR quiver.  Indeed, `x->b` and `tau b=a` mesh to `a->x`;
if also `x->u`, then

```text
a->x->u,       a->u
```

is a forbidden transitive triangle.

If `x->u`, then the old hook ladder begins

```text
b,u,x,(theta_D x-tau_D u)_+,... .                      (5.1)
```

This is the middle-feeder death corridor.  The minimal instance is the
five-vertex diamond from
`2026-07-14-100422-codex-convex-boundary-moment-diagonal.md`:

```text
p->a, p->b, a->u, b->u, u->w,
tau u=p, tau w=b,

w,u,a,0.                                               (5.2)
```

It has no visible hook although deleting either appropriate feeder exposes
one.  The ordered memory in (5.1), especially `tau_D u`, is part of the
state; it cannot be replaced by a bare relaxed-hook count.

If `x->b`, the first layer becomes `u+x`, while mesh incidence gives
`a->x`.  This is the endpoint repair/branch face.  Whether its new ladder
dies is a separate occurrence question.  The two cases in this subsection
are exhaustive for loss of a fixed face hook.

### 5.2 Old exceptional packets and primitive endpoints

If a killed rooted four-face is `T` or `F`, a fifth vertex either avoids the
predecessor sets read by its displayed dying ladder, in which case the packet
persists, or meets one of them, in which case it is a lifted `T/F` repair
contact.  These are edge/corner decorations of the old exceptional charges,
not scalar copies of them.

The audited primitive-birth theorem gives the remaining endpoint list.  A
rooted killed five-set with no rooted killed four-face is `H_sus` or `F_sus`.
The first contains the visible hook `(b,c,w)`; the second is hookless with
ladder `w,c,w,0`.  The `tau w!=b` branch would expose a four-support `T`
death, so there is no primitive suspended-`T` endpoint.

Consequently the occurrence boundary list is:

```text
middle-feeder corridors and endpoint repairs;
pair/triple hook overlaps;
lifted T/F persistence and repair contacts;
H_sus and F_sus endpoint births.                       (5.3)
```

This is a list of occurrence charges, not a disjoint partition of five-sets:
a set may expose several killed faces.  The edge/corner signs in (3.5) and
(4.5) are what remove that multiplicity.

## 6. The fixed strip: no long weighted runs

The corank-four fixed-strip lemma fixes a `tau`-fixed center `c`, a periodic
partner orbit

```text
tau x_i=x_(i+1),
```

and a wall chain `P_0,...,P_m=I`, and uses the cyclic contact word

```text
f_i=[P_0->x_i].                                        (6.1)
```

A Q-side `F` packet is a rise `f_(i-1)=0,f_i=1`.  After the known wall-chain
shift, an S-side packet is the corresponding fall.  Corank four used only
that a cyclic binary word has equally many rises and falls.

At corank five the `F` occurrence has a fifth-vertex availability weight.
For the Q core

```text
C_i^Q={P_0,c,x_i,x_(i-1)}                              (6.2)
```

at a rise, the vertices which preserve the displayed `F` ladder are exactly

```text
A_i^Q=
 (P union N^+(C_i^Q))
 -(C_i^Q union N^-(c) union N^-(x_(i-1))).             (6.3)
```

Indeed, one new vertex is rooted exactly when it is projective or receives
an arrow from the rooted core, and the ladder `x_(i-1),c,x_(i-1),0` is
unchanged exactly when no new predecessor enters `c` or `x_(i-1)`.
There is a dual set `A_j^S`, using `I,N^-` for corooted access and avoiding
the corresponding outgoing predecessor sets in the reversed quiver.

For arbitrary weights `alpha_i,beta_i`, the weighted rise/fall difference is

```text
sum_(1-runs [s,t]) (alpha_s-beta_t).                   (6.4)
```

If a common aligned weight word existed, cyclic summation by parts would
rewrite a run contribution as

```text
alpha_s-alpha_t
 =-sum_(i=s)^(t-1)(alpha_(i+1)-alpha_i).                (6.5)
```

In an actual AR quiver, however, every relevant `1`-run already has length
one.  If `f_i=f_(i+1)=1`, then `P_0->x_i` meshes to
`x_(i+1)->P_0`, while the second contact gives `P_0->x_(i+1)`.
Thus `P_0<->x_(i+1)`.  The projective 2-cycle lemma forces

```text
tau x_(i+1)=x_(i+1).
```

But `tau x_i=x_(i+1)` and injectivity of `tau` then give
`x_i=x_(i+1)`.  The partner orbit is the fixed period-one orbit, so `f` is
constant and there is no rise or fall.  Therefore every nonconstant word
which contributes an `F` packet has isolated ones.

The weighted fixed-strip gate is consequently not an arbitrary run
derivative.  It is the pointwise isolated-contact defect

```text
Phi_F^pers
 =sum_(isolated contacts i)
    (|A_i^Q|-|A_(i-m+1)^S|),                           (6.6)
```

with occurrence positions retained in the wall-chain shift.  A vertex which
enters one of the forbidden sets in (6.3) belongs to the lifted-`F` repair
sector, and a fixed bounce which first becomes rooted at five points is the
primitive `F_sus` sector.  Thus the exact remaining fixed-strip identity is

```text
Phi_F^pers + Phi_F^repair + Phi_F^sus = 0.              (6.7)
```

Equation (6.7), after decomposing the availability sets into translated
arrow occurrences, is a precise residual class.  The square/cube law proves
that its generic interior contacts transport, but it does not by itself
identify every repair endpoint with an `F_sus` endpoint.  That endpoint
identification is not proved here.

## 7. Consequence and uniformity audit

The corank-four occurrence proof genuinely lifts one categorical degree:
square shift becomes cube shift, and the overlap signs are forced by boundary
inclusion-exclusion.  The first new information which cannot be recovered
from scalar hook profiles is the ordered middle-feeder state (5.1), together
with the isolated fixed-strip endpoint equation (6.7).

The square/cube laws and their occurrence/fold clauses are support-uniform.
The exact two-extension formulas, the bound `m(D)<=3`, the truncation at the
cube corner, and the primitive endpoint list use five points.  No
support-uniform all-corank conservation theorem has been proved, so the
campaign's automatic full-OP escalation is not triggered.

## Proposed ledger changes

- Add as `proved/agent` the exact rooted two-extension formulas (2.4) and
  (2.6) for a visible hook.
- Add the occurrence square/cube Stokes laws (3.2), (3.5), including the
  fold/collision clause, and the actual-AR five-set hook-overlap lemma
  (4.1)--(4.5).
- Refine route T2: raw degree-two interior transport is controlled; the
  boundary state consists of corridors/repairs, overlap edges/corners,
  lifted `T/F`, and the audited suspended births.  The fixed-bounce subgate
  is the isolated-contact equation (6.7), not a general weighted rise/fall
  problem.
- Keep universal corank five open.  In particular, do not record (6.7) as
  proved.
