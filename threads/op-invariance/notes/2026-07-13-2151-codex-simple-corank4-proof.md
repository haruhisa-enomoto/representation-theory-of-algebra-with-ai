Date: 2026-07-13 21:51 JST
Agent: codex
Type: proof

# A short corank-four proof

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field, let `n=|ind A|`, and use right modules.  Write

```text
R_Q(A;q)=sum_(C quotient-closed) q^|C|,
R_S(A;q)=sum_(C submodule-closed) q^|C|.
```

We prove

```text
[q^(n-4)]R_Q(A;q)=[q^(n-4)]R_S(A;q).                  (0.1)
```

For `n<4` this is vacuous, so assume `n>=4`.

Write `Gamma`, `P`, `I`, and `tau` for the AR quiver and its projective and
injective walls; `P,I` are vertex sets.  For a vertex set `S`, `N^-(S)`
and `N^+(S)` are the ambient in- and out-neighbor sets (vertices of `S` may
belong), while `N_D^-(S)=N^-(S) cap D` and
`N_D^+(S)=N^+(S) cap D`.  We use the following standard local AR facts: valuation
one and no loops; mesh incidence and injectivity of `tau`; no transitive
triangles or sectional oriented cycles; every 2-cycle has a `tau`-fixed
member; and a projective (injective) on a 2-cycle is injective (projective).
In particular `tau z->z` is impossible, and a projective in the image of
`tau` cannot lie on a 2-cycle.  These facts are invariant under passage to
the opposite algebra.

For checkability, the imported results are only the following.  Iyama,
*Tau-categories II*, Section 1.4(2), identifies the AR species of a factor
category with the restricted species (including the zero-middle rule), and
*Tau-categories I*, Theorems 7.1--7.3, gives the positive recursion and
termination.  The no-bypass input is Chaio--Bautista--Hernandez--Rizzo,
*Arch. Math.* 58 (1992), Proposition 2 and its application; absence of a
sectional cycle is Auslander--Reiten--Smalø, VII.2, Corollary 2.6.  The two
elementary 2-cycle facts are proved in
`2026-07-12-1234-claude-corank3-theorem-complete.md`, Section 1, and
`2026-07-12-1859-codex-strict-wall-two-cycles-impossible.md`.

For completeness, here are those two 2-cycle arguments.  Write `ell X` for
composition length.  First, if `P<->z` with `P` projective, then `tau z=z`.
(A 2-cycle between two projectives is impossible by the strict length
inequalities for irreducible maps between projectives.)  Indeed `z->P` and,
by meshing `P->z`, also `tau z->P`, make `z,tau z` summands of `rad P`.  If
they were distinct, the almost-split sequence ending at `z` would give

```text
ell(rad P)>=ell z+ell(tau z)=ell E(z)>=ell P,
```

contrary to `ell(rad P)<ell P`.  Dually, an injective on a 2-cycle has a
`tau^(-1)`-fixed partner.

Now let `y<->z` be any 2-cycle.  If a translate reaches a wall, the preceding
argument and injectivity of `tau` give a fixed member on the original rung.
Otherwise, assuming neither member fixed, the translated rungs
`y_i<->z_i` are periodic.  The meshes at `y_i,z_i` give

```text
ell y_i+ell y_(i+1) >= ell z_i+ell z_(i+1),
ell z_i+ell z_(i+1) >= ell y_i+ell y_(i+1).
```

Equality forces the displayed two partner terms to be the complete middle
terms at every rung.  The finite periodic family is then closed under all
predecessors and successors, hence is an AR component without a projective,
impossible in `mod A`.  Thus every 2-cycle has a `tau`-fixed member.

Finally suppose `P<->z` and `P` were noninjective.  We just proved
`tau z=z`, and the boundary arrows give `ell P>ell z`.  Follow the unique
wall chain `P=P_0,...,P_m=I`, `tau P_j=P_(j-1)`, to its first injective.
Mesh rotation transports `P_j<->z` along the chain.  The dual boundary
argument gives `ell I>ell z`.  Since the fixed mesh ending at `z` contains
the distinct summands `P` and `I`,

```text
2 ell z=ell E(z)>=ell P+ell I>2 ell z,
```

a contradiction.  Hence a projective on a 2-cycle is injective; the dual
statement follows by reversal.

## 1. Deleted sets and ladders

For a four-set `D subset ind A` put `K=ind A-D`.  In the factor category
`(mod A)/[add K]`, let, on formal nonnegative sums,

```text
theta_D x = sum_(y in D, y->x) y,
tau_D x = tau x if tau x in D and theta_D x !=0, and 0 otherwise.
```

Iyama's radical-layer ladder is

```text
L_0(x)=x,  L_1(x)=theta_D x,
L_r(x)=(theta_D L_(r-1)(x)-tau_D L_(r-2)(x))_+.
```

The positive part is coordinatewise.  Iyama's recursion and Artinian
criterion say that every such ladder terminates and that its layers are the
radical layers of the relevant factor representable.  Here is the direct-sum
safe closure criterion.  Put

```text
t_K(x)=sum_(f:Y->x, Y in add K) im f,      H_K(x)=x/t_K(x).
```

Then `H_K(x)=(mod A)/[add K](A,x)`, and `K` is quotient-closed iff
`H_K(x)!=0` for all `x in D`.  Indeed, `H_K(x)=0` says exactly that `x` is
a quotient of an object of `add K`.  Conversely, a nonzero `H_K(x)` receives
a nonzero map from an indecomposable projective.  A kept projective map would
lift to `x` and hence vanish modulo `t_K(x)`, so this projective is deleted.
The ladder therefore says:

```text
K is quotient-closed
  iff every ladder starting in D contains a vertex of P cap D
      before its first zero layer.                              (1.1)
```

Call `D` rooted when every vertex is reached inside `D` from `P cap D`, and
call it killed when it is rooted but some ladder reaches zero without first
meeting `P cap D`.  Thus

```text
[q^(n-4)]R_Q=R_4-K_4,                                  (1.2)
```

where `R_4` and `K_4` count rooted and killed rooted four-sets.  The dual
statement uses corooted sets and reversed ladders.

Rooted and corooted `k`-sets are equinumerous.  Indeed, inclusion-exclusion
over the minimal unfed strongly connected parts gives

```text
R_k=sum_(W shaped)(-1)^c(W)
       binom(n-|W union N^-(W)|,k-|W|).
```

The empty set is included.  A nonempty `W subset Gamma_0-P` is shaped when
the strongly connected components of `Gamma[W]` have no arrows between
distinct components; `c(W)` is their number.  To see the formula, use the
events

```text
E_S:  S subset D and D cap (N^-(S)-S)=empty,
```

where `S` runs through strongly connected sets off `P`.  The minimal events
present in a fixed `D` are exactly its source strongly connected components
not containing a projective.  Compatible events are precisely the
components of a shaped `W`, and their intersection forces `W subset D` and
avoids `N^-(W)-W`, giving the displayed binomial term.

Mesh rotation maps `W` to `tau W` and gives
`N^-(W)=N^+(tau W)`.  It also preserves shaped components.  Finally
`W cap N^-(W)` and `tau W cap N^+(tau W)` each consist exactly of the
vertices in nonsingleton components (there are no loops).  Therefore

```text
|W union N^-(W)|=|tau W union N^+(tau W)|.
```

The inclusion-exclusion formula consequently matches the corooted formula
term by term.

## 2. Four-support lemma

A marked hook is

```text
x->u->w, tau_D w=x,
N_D^-(u)={x}, N_D^-(w)={u}, u notin P.
```

It kills the ladder `w,u,0`.  Let `m(D)` be the number of marked hooks.
Two distinct hooks can overlap only consecutively.  Hence `m(D)<=2`, and
`m(D)=2` precisely for

```text
P->u_1->u_2->u_3,  tau u_2=P, tau u_3=u_1,
N_D^-(u_i)={u_(i-1)}.
```

Call this a double hook.

There are exactly two hookless deaths.  In both, `P cap D={P}`.

```text
F (fixed bounce):
  P->a, c<->a, c<->v, tau v=a, tau c=c, P-/->v;
  tau a=v or tau a outside D; the chord v->P is optional;
  N_D^-(v)={c}, N_D^-(c)={a,v};
  ladder v,c,v,0.

T (descent strip):
  A1->P->A2->A1, A1->x->A2,
  tau A1=P, tau A2=A1, tau x outside D;
  N_D^-(A1)={A2}, N_D^-(A2)={P,x}, N_D^-(x)={A1};
  ladders A1,A2,x,0 and x,A1,A2,x,0.
```

Only the displayed predecessor sets matter; extra arrows forced beyond the
four-set lie outside it.

Proof.  Three projectives cannot kill.  With two projectives, a dead vertex
`w` has a sole nonprojective feeder `u`.  To avoid a projective in the next
layer one must have `tau w=P` and

```text
N_D^-(u)={P}  or  {P,w}.
```

The first case is the hook `(P,u,w)`.  In the second `u<->w`; the fixed-member
lemma makes `u` tau-fixed, and the fixed mesh turns `P->u` into `u->P`.
But `P=tau w` is a noninjective projective on a 2-cycle, contrary to the
strict-wall lemma.  Hence a hookless killed set has one projective `P`.

Let `delta(z)` be the shortest distance from `P` to `z`, and first let a dead
vertex `w` have distance three.  There is a shortest Hamilton path

```text
P->a->b->w.
```

Shortestness gives

```text
N_D^-(w)={b},   N_D^-(b)={a}+epsilon{w}.
```

The ladder starts

```text
w,b,(a+epsilon w-tau_D w)_+.
```

If `tau_D w=a`, absence of a hook gives `epsilon=1`.  Unless `tau_D b=b`,
the ordered state `(w,b)` repeats, contrary to termination.  This is `F`.
Here injectivity and `tau z->z`-freeness leave only `tau a=w` or
`tau a` outside `D`; distance gives `P-/->w`, while `w->P` is harmless.

Suppose `tau_D w!=a`.  The third layer contains `a`; avoiding the root in
the next layer forces `tau_D b=P`.  Mesh incidence then forces
`epsilon=0`, since otherwise `P->w`, contradicting the Hamilton distance.
If `N_D^-(a)={P}`, then `(P,a,b)` is a hook.  An arrow `b->a` would make
`a<->b`; the fixed-member lemma forces `tau a=a`, whence the fixed mesh
gives `a->P`.  The strict-wall lemma would make `P` injective, contradicting
`P=tau b`.  Therefore

```text
N_D^-(a)={P,w}.
```

The ladder is now `w,b,a,w,...`.  It terminates only if `tau_D a=b`, in
which case it is `T`; otherwise the ordered state repeats.  This proves the
distance-three branch.  Injectivity, `tau z->z`-freeness, and the fixed-mesh
identity force `tau w` outside `D` in the `T` case.

It remains to start with a dead vertex `w` of distance two.  Write
`P->a->w`, with `b` the fourth vertex.  If `b->w`, then cancellation can
only use `tau w=P`; mesh incidence then makes `P` feed both `a` and `b`, so
two projective copies occur and one survives.  Hence `N_D^-(w)={a}`.
Deadness gives `tau w=P` and `N_D^+(P)={a}`.  Hooklessness, the fixed-member
lemma, and the strict-wall lemma give the following: `w->a` would make the
2-cycle `a<->w`, whose fixed member forces a 2-cycle at the noninjective
projective `P`; while without `b->a`, `(P,a,w)` is a hook.  Hence

```text
N_D^-(a)={P,b},       Y_2(w)=b.
```

Rootedness gives `a->b` or `w->b`.  In the first case `a<->b`.  Its fixed
member cannot be `a`, since the fixed mesh would put `a` in a 2-cycle with
the noninjective projective `P`; hence `tau b=b`, and the next two ladder
layers contain `a` and then `P`.  Thus `w->b`, and then
`N_D^-(b)={w}`.  If `tau a!=w`, termination either gives the hook
`(a,w,b)` (when `tau b=a`) or fails because the ordered state repeats.
Consequently `tau a=w`.  Now `tau b=P,w` are excluded by injectivity,
`tau b=a` is the hook, and `tau b=b` would force the chord `b->w` in the
triangle `b->a->w`; hence `tau b` lies outside `D`.  Relabelling
`(A1,A2,x)=(w,a,b)` gives `T`.  This exhausts all possible distances.

For completeness, two distinct hooks cannot have the same middle or the
same endpoint: singleton predecessor sets and injectivity of `tau` would
make them equal.  If their four middle/endpoint vertices were distinct,
all four vertices of `D` would be nonprojective, contradicting rootedness.
Thus an endpoint of one is the middle of the other, and its singleton
predecessor identifies the other source.  The hooks are the consecutive
windows

```text
(P,u1,u2), (u1,u2,u3),   tau u2=P, tau u3=u1.
```

There is no room for a third.  This proves the overlap assertion.

Consequently

```text
K_4 = W_4^tot-B_4+F_4+T_4,                            (2.1)
```

where `W_4^tot=sum_D m(D)` counts hook incidences and `B_4` counts
double-hook sets.

## 3. Decorated-strip conservation

For an arrow occurrence `c->d` put
`sigma(c->d)=(tau d->c)`.  Its orbits are chains from the projective wall
to the injective wall, or cycles.  Use occurrences, not bare vertices, so
folds cause no ambiguity.

Call `h=(a,u,b)` an admissible mesh hook when its vertices are distinct,
`u notin P`, `tau b=a`, `a->u->b`, and the induced predecessor sets on
`{a,u,b}` are `{a}` at `u` and `{u}` at `b`.  Put `A_h=N^-(u)` and
`B_h=N^-(b)=N^+(a)`.  Once these three vertices are fixed, the fourth rooted
vertex is counted exactly by

```text
a in P:
 |P-(A_h union B_h)|
 +|(N^+(u) union N^+(b))-(P union A_h union B_h union {b})|;
a notin P:
 |P cap N^-(a)-(A_h union B_h)|.                       (3.1)
```

After taking `|P|` as the main term for a projective-based hook, the
remainder has four signed channels

```text
E=-M_2-M_3+M_5+M_6.                                   (3.2)
```

The definition is literal.  If `a in P`, set

```text
M_2(h)=|P cap A_h|,       M_3(h)=|P cap B_h|,
M_5(h)=|(N^+(u) union N^+(b))
          -(P union A_h union B_h union {b})|,
M_6(h)=0;
```

if `a notin P`, set `M_2=M_3=M_5=0` and

```text
M_6(h)=|(P cap N^-(a))-(A_h union B_h)|.
```

There is no hidden multiplicity: a satellite in both `A_h,B_h`, or one
reached from both `u,b`, would form a transitive triangle.  Assign every
term to `(O,C)`, where `O=Orb_sigma(a->u)` and `C` is the orbit of its unique
satellite arrow.  Let `q_0(Q)` be the number of admissible triples with
`a in P`; define `q_0(S)` dually with wall `I`.  Then

```text
W_4^tot(X)=|wall_X| q_0(X)+sum_(O,C)E_X(O,C),           (3.3)
```

where `X=Q,S`.  A wall-based admissible hook is the penultimate mesh of a
chain `sigma`-orbit of length at least three.  Thus `q_0(Q)=q_0(S)`; also
`|P|=|I|`.

**Decorated Stokes lemma.**  Allocate a double hook to its unique hook
orbit and a `T` set to its unique wall-hook/satellite pair.  Then

```text
sum_(O,C)E_Q(O,C)-sum_O B_Q(O)+T_Q
 =sum_(O,C)E_S(O,C)-sum_O B_S(O)+T_S.                  (3.4)
```

Proof.  We begin with the diagonal.  Write a chain hook orbit as

```text
O=(y_0,...,y_L), beta_e=(y_(e+1)->y_e), tau y_e=y_(e+2).
```

For `L>=4` put

```text
delta_Q=[y_(L-4)->y_(L-2)],       delta_S=[y_2->y_4].
```

Let a self-contact be a pair `(f,e)` with `0<=f<=L-1`, `0<=e<=L` and
`y_f=y_e`, retaining the two positions.  The southwest packet cut is
`f=2` or `e in {2,3}`, and the northeast cut is `f=L-2` or
`e in {L-3,L-2}`; a corner carries both indicated channel marks.  Call a
`sigma^2`-component crossing when it meets both cuts.  On such a component
the difference `d=f-e` and the parity `epsilon=e mod 2` are constant.

If `d!=0`, transpose a representative `(f,e)` to `(e,f)`; this sends the
component `(d,epsilon)` to `(-d,epsilon+d mod 2)`.  A terminal contact with
`e=L` causes no ambiguity because a crossing component already has a
representative with `e<=L-4`.  The only interval-end failures of
transposition would have `d=L-3` with `e` even, or `d=L-4` with `e` odd
(and their negatives).  They would force respectively
`y_2=y_(L-1)` or `y_3=y_(L-1)`, impossible because the left vertices are
nonprojective and `y_(L-1)` is projective.  Thus transposition pairs all
off-diagonal crossing components.  For `d=0`, the shift
`(f,e)->(f+1,e+1)` pairs the even and odd diagonal components.  This is a
fixed-point-free involution, with folds retained as separate occurrences.

Put `c(O)=1/2` times the number of crossing components.  In every paired
pair exactly one component reaches the projective satellite arrow
`beta_(L-2)`, at a contact `(L-2,e)` with `2<=e<=L-2`; conversely every
diagonal `M_6` term is obtained once in this way.  Hence `M_6=c(O)`.

For the own exits, split the word into its even and odd `tau`-rails.  If
`L=2m`, the odd rail is the complete wall-to-wall rail; the even rail is
simple or periodic.  Directly listing its visits to the two packet cuts
gives `r=1` in the simple case and
`r=1+floor((m-2)/p)` for least period `p>=2`.  If `L=2m+1`, both rails are
simple: disjoint rails give `r=1`, while rails meeting with offset `h>=1`
give `r=1+[h<=m-2]`.  Reversing the occurrence word preserves `p` or `h`,
so this is the common number `r(O)` of raw own-exit candidates, including
the base.  Thus `M_5=r(O)-delta_X`.  The blocker trichotomy below shows that
all nonbase candidates survive.  Directly from the four channels,
`M_2=1`, `M_3=0`, while the base exit is suppressed precisely by
`delta_X`.  The only other possible
blocker of the double-hook window is a 2-cycle at the strict wall and hence
does not occur.  Therefore

```text
E_X(O,O)=c(O)+r(O)-delta_X-1,
B_X(O)=1-delta_X,
E_X(O,O)-B_X(O)=c(O)+r(O)-2.                           (3.5)
```

The hard ascent indicator has canceled algebraically.  The short words give

```text
L<=2: E_X-B_X=0;       L=3: E_X-B_X=-1;
L=4:  E_X=B_X=1-delta_X.                              (3.6)
```

Thus the whole diagonal is balanced without comparing the two ascent
indicators.

Now let `C=(x_0,...,x_M)` be a foreign chain satellite, with

```text
gamma_f=(x_(f+1)->x_f),       tau x_f=x_(f+2),
x_1 in I,                     x_(M-1) in P.
```

Write `z_(f,e)=[x_f=y_e]`, retaining the two occurrence labels.  Missing
indices and empty sums below mean zero.  Mesh incidence is the square shift

```text
z_(f+2,e+2)=z_(f,e).                                   (3.7)
```

Before deleting an exit because of an incoming return, the literal signed
boundary sums for `L>=5` are

```text
U_Q=sum_(e=2)^(L-4) z_(M-2,e)
    +sum_(f=1)^(M-1)(z_(f,L-3)+z_(f,L-2)),
U_S=sum_(e=4)^(L-2) z_(2,e)
    +sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).                 (3.8)
```

Every finite square-shift diagonal has one northeast mark in `U_Q` and one
southwest mark in `U_S`; the corner double marks are precisely the negative
`M_2,M_3` channels.  More literally, the first sum is
`M_6-M_2-M_3` and the second is raw `M_5`, with the dual interpretation for
`U_S`.  Thus `U_Q=U_S`.  The short raw rows (`sum_f` means
`1<=f<=M-1`) are

```text
L=3:
 U_Q=-z_(M-2,0)-z_(M-2,1)+sum_f(z_(f,0)+z_(f,1)),
 U_S=-z_(2,2)-z_(2,3)+sum_f(z_(f,2)+z_(f,3));
L=4:
 U_Q=-z_(M-2,1)+sum_f(z_(f,1)+z_(f,2)),
 U_S=-z_(2,3)+sum_f(z_(f,2)+z_(f,3)).                 (3.9)
```

The same shift proves equality.  If `C` is cyclic, it has no satellite-wall
channels `M_2,M_3,M_6`.  Reading `f` modulo the occurrence period, the
cyclic square shift directly bijects

```text
sum_f(z_(f,L-3)+z_(f,L-2))
   with sum_f(z_(f,2)+z_(f,3)),
```

with the analogous short slots.  Thus the raw equality also holds for a
cyclic satellite.

It remains to classify deletion of a raw `M_5` exit.  At a strict wall hook

```text
P->u->b,       tau b=P,
```

let an exit from `u` or `b` to `x` be blocked by a return from `x` to `u`
or `b`.  For `u->x->u`, the middle `u` is not `tau`-fixed (otherwise
`P->u` would rotate to a strict-wall 2-cycle), so the fixed-member lemma
makes `x` fixed; the two arrows are consecutive in one satellite orbit.
For `b->x->b`, the same lemma again makes `x` fixed, but mesh rotation then
gives the forbidden 2-cycle `P<->x`; this case does not occur.  The
possibility `u->x->b` is a transitive triangle with chord `u->b`.  The only
case left is `b->x->u`; together with `u->b` it is an oriented 3-cycle.
It cannot be sectional.  Its three possible failures of sectionality are

```text
tau b=x,              tau x=u,              tau u=b.  (3.10)
```

The first says `x=P`.  The second is the diagonal base contact in (3.5).
In the third case, unless already in an earlier case, injectivity and CBHR
give `tau x` outside `D={P,u,b,x}`.  Mesh rotation also gives `b->P`, and

```text
N_D^-(u)={P,x},       N_D^-(b)={u},       N_D^-(x)={b}.
```

This is exactly the `T` diagram, with ladder `x,b,u,x,0`.  The trichotomy is
exhaustive.

The `T` satellite is genuinely foreign.  Let `H` be the hook orbit and `C`
the orbit of `b->x`.  The terminal arrow of `H` is `b->P`.  With
`x_1=tau x`, the terminal arrow of `C` is `P->x_1` if `x_1` is projective,
and otherwise `x_2->P`, where `x_2=tau x_1`.  Equality in the latter case
would give `tau x_1=b=tau u`, hence `x_1=u`, contrary to `tau x` being
outside `D`; the former has the wrong endpoints.  Thus `C!=H`, even when
their bare vertex rails meet.

Let `T_X(H,C)` mark this unique exceptional deletion and set

```text
Etilde_X(H,C)=E_X(H,C)+T_X(H,C).
```

Let `R_X(H,C)` count all incoming-return deletions and `R_X^ord(H,C)` the
ordinary fixed-center ones.  The trichotomy says, for a foreign row,

```text
R_X(H,C)=R_X^ord(H,C)+T_X(H,C).                        (3.11)
```

Thus `Etilde` restores exactly the single raw `+M_5` mark deleted at each
`T` tangency.
For an ordinary return, the fixed center `x` remains a 2-cycle partner as
the hook middle is translated.  If `L` is even this propagation bijects the
two wall returns along the same parity rail.  If `L` is odd it reaches an
injective nonprojective wall vertex, impossible because an injective on a
2-cycle is projective; hence both sides have no ordinary return.  For
`L=3` this contradiction is immediate, and for `L=4` the two sides use the
same middle occurrence.  Thus ordinary U-turns have equal zero-charge
subtractions, component by component; equivalently their indicators obey
(3.7).  The diagonal return has already been combined with `B` in (3.5).
Using (3.11), the raw equalities (3.8)--(3.9) now give

```text
E_Q(H,C)+T_Q(H,C)=E_S(H,C)+T_S(H,C).                  (3.12)
```

There is no missed satellite corner.  If `z=tau x` in a `T` packet,
successive `sigma`-steps give

```text
x->u, b->x, z->b, P->z,
```

and, when `z` is nonprojective, one more arrow `tau z->P`.  Hence `C` is a
chain and the return source is exactly the `M-2` or `M-3` corner already
present in (3.8)--(3.9).

Folds do not branch a component,
because `(alpha,e)->(sigma^2 alpha,e+2)` is a partial injection on decorated
occurrences.  If the two vertex rails really merge, write
`tau A_i=A_(i-1)`, `A_0=P,A_1=b,A_2=u`, and `x=A_d`, `d>=4`.  At the
injective end `A_m`, the reverse quiver has the dual `T` set

```text
{A_m,A_(m-1),A_(m-2),A_(m-d)},
```

whose outside translate is `A_(m-d+1)`.  Thus the folded endpoint is paired,
not a new boundary term.

Finally suppose the hook orbit is cyclic.  A `tau`-fixed head makes every
prospective hook inadmissible; otherwise only `M_6` occurs.  A cyclic
satellite has no wall charge.  For a chain satellite, moving from its unique
projective-source occurrence to its injective-target occurrence shifts the
cyclic hook position by a fixed residue.  The chain length is necessarily
even: an odd length would put its injective endpoint on the wall-free cyclic
`tau`-rail.  The residue shift therefore has the required parity and is a
bijection on decorated positions.
Thus cyclic rows balance and have no `B` or `T` term.  This proves (3.4).

Conceptually, (3.4) is a discrete Stokes theorem: interior contacts cancel,
ordinary tangencies have zero charge, `T` restores the one exceptional
tangency, and the diagonal ascent cancels against `B` before the walls are
compared.

Equations (3.3)--(3.4), `q_0(Q)=q_0(S)`, and `|P|=|I|` give

```text
(W_4^tot-B_4+T_4)_Q=(W_4^tot-B_4+T_4)_S.
```

**Fixed-strip lemma.**  The numbers of fixed-bounce packets `F` agree after
reversal.

Fix a `tau`-fixed center `c` and a partner orbit

```text
tau x_i=x_(i+1)                         (i modulo r).
```

Every `x_i` is joined to `c` in both directions.  This orbit cannot meet a
wall: a projective 2-cycle partner is projective-injective and therefore
cannot lie in the image of `tau`, and dually.  It is consequently periodic.
Fix also a wall chain `P_0,...,P_m=I`, with `tau P_k=P_(k-1)`, and put

```text
f_i=[P_0->x_i],             g_i=[x_i->I].
```

Mesh rotation transports a contact through the alternating bridge

```text
x_(i-k+1)->P_k->x_(i-k)                 (0<=k<=m),
```

and the initial/final arrows give the converse implication, so
`g_(i-m+1)=f_i` (indices modulo `r`).  On the reversed quiver the
translation is `tau^(-1)`.  The four-support lemma says that
a Q-side `F` packet at `i` is exactly

```text
f_(i-1)=0, f_i=1,
```

where the zero is the singleton-predecessor condition; the optional chord
to `P_0` is the unrestricted bit `f_(i-2)`.  Dually, an S-side `F` packet is
exactly `g_i=1,g_(i+1)=0`.  Thus Q counts cyclic rises in the binary word
`f`, while S counts cyclic falls in a shifted copy.  Every cyclic binary
word has equally many rises and falls.  Summing over the uniquely determined
center, partner orbit, and wall chain gives `F_Q=F_S`.  Period two and
multiple wall contacts are included.

The first lemma gives
`(W_4^tot-B_4+T_4)_Q=(W_4^tot-B_4+T_4)_S`; the second gives
`F_Q=F_S`.  Equation (2.1) therefore gives `K_Q=K_S`.
Together with rooted/corooted balance this proves corank four.

## Audit and dependency comparison

The proof was reconstructed independently by two agents at the motif and
orbit levels, then read adversarially twice.  The final hostile audit found
no load-bearing gap, direct-sum problem, handedness reversal, fold collision,
or motif counterexample.  Its requested occurrence-level parity check,
predecessor-set displays, cyclic residue check, and fixed-strip endpoint
convention are incorporated above.

No finite enumeration is a proof input.  In particular this proof does not
use the 6,837-pattern certificate, the old R9--R11 classification, or a
separate tube lemma.  Relative to
`2026-07-13-1947-codex-rank4-corank4-consolidated-proof.md`, the computer
case split is replaced by the four-support lemma, the diagonal cancellation
`E-B`, the decorated Stokes identity with the single `T` correction, and
the cyclic rise/fall proof for `F`.

Status: `proved/agent`, pending owner check.

## Proposed ledger changes

None without owner instruction.  If the owner later records this as
progress, use this computer-free argument as the primary corank-four proof
(status `proved/agent` until owner-checked) and retain the earlier exhaustive
certificate as independent corroboration.  No rank-four row is changed.
