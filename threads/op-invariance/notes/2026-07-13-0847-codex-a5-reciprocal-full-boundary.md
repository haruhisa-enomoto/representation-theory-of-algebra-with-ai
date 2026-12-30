Date: 2026-07-13 08:47 JST
Agent: codex
Type: proof

# A5 classifies and closes the full reciprocal two-branch boundary

## 0. Outcome

The reciprocal-overlap topology left by the reduced two-branch
classification has a much sharper actual boundary than the PI packet
`Omega(C,L,R)` of the 07:32--07:40 notes.

Write its four central vertices as

```text
a -> u -> b -> d,              tau(b)=a,       tau(d)=u,       (0.1)
```

and its two branching meshes as

```text
pred(b)={u} disjoint_union X,
pred(d)={b} disjoint_union Y,                                 (0.2)
```

where `X,Y` are nonempty.  In the finite acyclic exact multiplicity-free
scope, with these as the only branching meshes and with the positive
additive/wall condition A5, the boundary is forced as follows.

> **A5 reciprocal classification.**  The vertices `a,d` are respectively
> projective and injective, while `u,b` are both
> nonprojective-noninjective.  Every arm in `X` is injective and every arm
> in `Y` is projective.  Up to reversal, there is an integer `c>=1` such
> that
>
> ```text
> X consists of c PI arms,
> Y consists of exactly one projective-noninjective arm.       (0.3)
> ```
>
> The reverse possibility has one injective-nonprojective arm in `X` and
> `c` PI arms in `Y`.

Thus A5 does **not** force every exclusive reciprocal arm to be PI.  It
forces precisely one one-sided arm, on the side opposite a nonempty pure PI
fan.  The old packet with `u` projective and `b` injective is actually
A5-impossible.

The complete wall-ended transfer also has an exact identity before A5 is
imposed.  It permits arbitrary PI/I-only arms on the first fan and arbitrary
PI/P-only arms on the second.  Its polynomial is a contraction by the fixed
symmetric kernel

```text
M=[ -t(1+t)     (1+t)^2
     (1+t)^2    -(1+t) ].                                  (0.4)
```

This proves reversal invariance for the entire minimally wall-completed
reciprocal boundary, not only for `(0.3)`.

Finally, the global sigma-normalization theorem of the 12:05 note, with its
12:20 correction, applies: every nominal projective tail is a free Q
coordinate of the wall-completed tensor, every nominal injective successor
is dually free on S, and the two central wall counts agree.  Hence arbitrary
finite singleton continuations at those nominal walls are absorbed by the
complete sigma-root multiset.  Therefore the reciprocal-overlap gate is
closed for finite acyclic exact multiplicity-free exactly-two-branch TQs
with full Q/S coverage, CBHR/no transitive triangle, and A5.  In particular
it is closed for an actual AR quiver in this scope.  This is not a theorem
for three or more branching meshes, cyclic/valued/multiple-arrow TQs, or a
general OP theorem.

## 1. A5 forces the connector statuses

Let `f>0` satisfy

```text
f(tau z)+f(z)=sum_(w->z)f(w)                    (z nonprojective),
sum_(w->P)f(w)<f(P)                             (P projective),
sum_(I->w)f(w)<f(I)                             (I injective). (1.1)
```

If `u` is nonprojective, any nonprojective `y in Y` would put both `a` and
`tau(y)` in the mesh ending at `u`, a third branching mesh.  Hence

```text
u nonprojective  => every y in Y is projective.             (1.2)
```

Dually, if `b` is noninjective, every `x in X` is injective.  Moreover,

```text
u projective     => f(u)>f(a),
u nonprojective  => f(u)<f(a),
b injective      => f(b)>f(d),
b noninjective   => f(b)<f(d).                              (1.3)
```

The nonwall inequalities use the singleton mesh forced by `(1.2)` and its
dual.

Mixed connector statuses are impossible.  If `u` were projective and `b`
noninjective, every `x in X` would be injective, while the first branch
equation would give

```text
sum_X f=f(a)+f(b)-f(u)<f(b),                               (1.4)
```

contradicting `f(x)>f(b)` for every injective `x->b`.  The case `u`
nonprojective and `b` injective is dual.

Suppose next that both are on the wall: `u` projective and `b` injective.
Equation `(1.4)` shows that every `x in X` is noninjective, and the dual
branch equation shows that every `y in Y` is nonprojective.  Put
`n=|X|,m=|Y|`.  For `x in X`, let `s_x=tau^(-1)x`; its singleton mesh gives

```text
f(s_x)=f(b)-f(x).
```

The injective wall inequality at `b`, together with the arrow `b->d`, is

```text
f(b)>f(d)+sum_X f(s_x)
     =f(d)+(n-1)f(b)-f(a)+f(u).                            (1.5)
```

Since `f(u)>f(a)`, this forces `n=1` and then

```text
f(a)+f(b)>f(u)+f(d).                                      (1.6)
```

The projective wall inequality at `u` is the exact dual.  It forces `m=1`
and

```text
f(u)+f(d)>f(a)+f(b),                                      (1.7)
```

contradicting `(1.6)`.  Thus the wall-wall connector of the old PI packet
cannot satisfy A5.

We are left with `u` nonprojective and `b` noninjective.  Hence `(1.2)` and
its dual give

```text
X subset I,                         Y subset P.             (1.8)
```

Let `p=tau(u)`.  The singleton mesh ending at `u` gives

```text
f(p)+f(u)=f(a),                     f(p)<f(a).              (1.9)
```

If `a` were nonprojective, its nonbranching mesh would contain the
predecessor `p`, hence would be singleton and would give
`f(tau a)+f(a)=f(p)`, contradicting `(1.9)`.  Therefore `a` is projective.
The reverse argument, starting from `s=tau^(-1)b` and
`f(b)+f(s)=f(d)`, proves that `d` is injective.  This proves the central
status statement in the theorem.

## 2. A5 makes each exclusive fan uniform

Write

```text
A=f(a),       U=f(u),       B=f(b),       D=f(d),
p=A-U>0,                          s=D-B>0.                 (2.1)
```

The branch equations become

```text
sum_X f=p+B,                         sum_Y f=U+s.           (2.2)
```

Every `x in X` is injective.  If it is PI then `f(x)>A,B`; if it is
I-only then

```text
B<f(x)<A.                                                   (2.3)
```

Let `c,v` be the PI and I-only counts in `X`.  Equations `(2.2)`--`(2.3)`
give

```text
p+B=sum_X f>cA+vB.                                         (2.4)
```

If `c,v` were both positive, the right side would be at least
`A+B=p+U+B>p+B`, impossible.  Thus `X` is uniform.

If all its arms are I-only, the projective wall inequality at `a` includes
`p=tau(u)` and every `tau(x)`, where `f(tau x)=A-f(x)`.  It gives

```text
A>p+sum_X(A-f(x))=vA-B,
```

so `B>(v-1)A`.  Since `(2.3)` also gives `A>B`, necessarily

```text
v=1.                                                       (2.5)
```

If instead `X` has `c>=1` PI arms, `(2.4)` implies `B>U`.

The dual argument says that `Y` is either a pure PI fan or a pure P-only
fan; a P-only fan has exactly one arm, while a PI fan forces `U>B`.  Hence
a PI fan in `X` forces the unique P-only arm in `Y`.  If `X` is its unique
I-only arm and `Y` were also its unique P-only arm, `(2.2)` would read

```text
f(x)=p+B<A=p+U       => B<U,
f(y)=U+s<D=B+s       => U<B,
```

a contradiction.  Therefore `Y` is a nonempty PI fan.  This proves the
classification `(0.3)` and its reverse.

## 3. The full wall-completed reciprocal packet

The transfer identity is useful beyond the A5 locus.  Define the packet
`R(c,v;d,w)` by the central string

```text
p -> a -> u -> b -> d -> s,
tau(u)=p,       tau(b)=a,       tau(d)=u,       tau(s)=b.  (3.1)
```

Here `p,a` are projective, `d,s` are injective, and `u,b` are
nonprojective-noninjective.  The first exclusive fan has

```text
c PI arms,                       v I-only arms,             (3.2)
```

and every I-only arm has its immediate projective tail.  The second has

```text
d PI arms,                       w P-only arms,             (3.3)
```

and every P-only arm has its immediate injective successor.  The arrows are
exactly the two fans `(0.2)` plus the forced singleton tails and successors.
Formal reversal sends

```text
(c,v;d,w) -> (d,w;c,v).                                   (3.4)
```

Put `r=1+t`.  For a side with `c` PI arms and `v` one-sided arms define

```text
B(c,v)=r^(c+v)
       +tr { r^v(r^(c+v)-1)-v t^2 r^(v-1)},

S(c,v)=r^(c+v)+t r^v {1+r(r^(c+v)-1)}.                    (3.5)
```

The harmless `r^(-1)` display in `B(c,0)` is multiplied by the zero
coefficient `v`.  Then the complete deleted-set polynomial is

```text
F_R(c,v;d,w)
 =[B(c,v),S(c,v)]
   [ -tr   r^2 ] [B(d,w)]
   [  r^2  -r  ] [S(d,w)].                                (3.6)
```

The kernel is symmetric, so `(3.6)` proves reversal invariance.

The identity is also multivariate in PI decorations.  If the selected PI
arms on one side have arbitrary weights `z_gamma`, replace every occurrence
of `r^c` in `(3.5)` by

```text
X=product_gamma(1+z_gamma).                               (3.7)
```

The proof below treats `X` as a formal symbol.  In particular the ordinary
rooted-star decoration from the one-branch normalization has
`z_gamma=t r^(e_gamma)`.

### 3.1 Exact Boolean states

On the first side, factor the free projective choices of `p` and the `v`
one-sided tails as `r^(v+1)`.  Let

```text
sigma=1_(a selected),             xi=1_(u selected),
k=# selected I-only arms,
C=[some PI arm selected].                                  (3.8)
```

Selected `u` or a selected I-only arm requires `sigma=1`.  Define

```text
H_0=C or [sigma=1 and k>=2],
H_1=C or [sigma=1 and xi+k>=2].                            (3.9)
```

The endpoint `b` is selectable exactly when `H_1`.  If it is selected, the
flux reaching the second fan after the reciprocal `u` term is removed is
the bit

```text
z=1_(b selected) H_0.                                    (3.10)
```

For fixed `z`, summing the second arms, `d`, its central successor, and all
P-only successors gives exactly

```text
z=0: B(d,w),                    z=1: S(d,w).              (3.11)
```

For `z=0`, a selected `d` needs a nonempty selected arm set, and the
successor of a uniquely selected P-only arm is the sole distinguished
failure; this is the correction in `B`.  For `z=1`, the incoming flux covers
`d` even with no selected arm and covers every P-only successor; the central
successor remains selectable exactly when an arm is selected.  These cases
give the second formula in `(3.5)`.

### 3.2 The symmetric kernel

Before choosing `b`, the total allowed first-state weight is

```text
A_0=r^c+t r^(c+v+1).                                     (3.12)
```

The total weight of the states with `H_0=1` is

```text
E=(r^c-1)(1+t r^(v+1))+tr(r^v-1-vt).                     (3.13)
```

There is one exceptional stratum with `H_1=1,H_0=0`: one selected I-only
arm together with selected `a,u`.  Its weight before choosing `b` is
`v t^3`.  Therefore `(3.10)`--`(3.13)` give

```text
F_R=r^(v+1){(A_0+v t^4)B(d,w)+tE S(d,w)}.                (3.14)
```

Direct collection using only `r=1+t` gives

```text
[ r^(v+1)(A_0+v t^4) ]   [ -tr   r^2 ][B(c,v)]
[ r^(v+1)tE           ] = [  r^2  -r  ][S(c,v)].          (3.15)
```

Substituting `(3.15)` in `(3.14)` proves `(3.6)`.  Since the calculation
uses only the empty/nonempty PI event, the same algebra proves the formal
replacement `(3.7)`.

As mandatory controls, `(c,v;d,w)=(1,0;0,1)` has nine vertices and profile

```text
[1,4,9,15,19,19,15,9,4,1].                              (3.16)
```

An independent literal triangular-wall enumerator agreed with `(3.6)` and
with reversal for every tuple `0<=c,v,d,w<=2` having both fans nonempty and
at most sixteen vertices.  This bounded scratch check is diagnostic only;
the proof is `(3.8)`--`(3.15)`.

## 4. The A5 specialization and arbitrary singleton completion

For the A5 orientation `(0.3)`, set `v=d=0,w=1`.  Let `X` be the PI product
in `(3.7)` and put

```text
H=1+tr=1+t+t^2.
```

Then

```text
B(X,0)=HX-tr,
B(0,1)=r(1+t^2),               S(0,1)=r B(0,1).          (4.1)
```

Formula `(3.6)` collapses to the positive product

```text
F_R=r^2 H(1+t^2)(HX-tr).                                 (4.2)
```

For undecorated PI arms `X=r^c`.  The reverse A5 orientation has the same
polynomial by the symmetric kernel.

The wall completion in Section 3 promoted the following boundary
occurrences:

```text
Q side: p and the v nominal projective tails,
S side: s and the w nominal injective successors.         (4.3)
```

Their counts agree after including the genuine central walls.  Indeed both
central wall counts are

```text
W=2+c+v+d+w.                                             (4.4)
```

More importantly, `(3.8)`--`(3.14)` show coefficientwise that every
promoted Q occurrence in `(4.3)` is a free coordinate: all of them were
factored as `r^(v+1)`.  The reverse calculation gives the same statement for
the promoted S occurrences.  If one of these nominal roots is not yet an
actual wall, its external sigma orbit cannot re-enter either nonlinear fan:
on the Q side its last arrow has target the genuine projective `a`, and on
the S side the statement is dual at the genuine injective `d`.  All further
meshes are singleton.

Thus the normalized completion lemma of
`2026-07-13-1205-codex-two-branch-sigma-endpoint-normalization.md`, with the
arrow-level correction
`2026-07-13-1220-codex-sigma-endpoint-normalization-scope-correction.md`,
applies verbatim.  Peeling a promoted occurrence divides the wall-completed
local tensor by `r` and decreases its central wall count by one, so the
normalized tensor `F^wc/r^W` is unchanged.  The complete external sigma
strings then contribute the same rooted-star degree multiset on Q and S,
and the remaining degree-zero roots balance because `|P|=|I|`.

This independently checks the load-bearing hypotheses of that lemma for the
reciprocal packet; it is not an assertion that a nonwall tail may be replaced
by a local polynomial multiplier.  Consequently arbitrary finite singleton
tails/successors in `(4.3)` add no residual reciprocal transfer state.  The
A5 reciprocal-overlap gate is fully closed in the scope stated in Section 0.

## 5. Scope and relation to the earlier reciprocal theorem

The PI packet `Omega(C,L,R)` in the 07:32--07:40 notes has the connector
statuses

```text
u projective,                         b injective.
```

Section 1 proves that this status row is absent from the A5 locus.  Its
Euler-defect identity remains a valid pure marked-TQ theorem, but it is not
the actual reciprocal boundary under A5.  The new packet has the opposite
connector row and necessarily includes one-sided exclusive arms as in
`(0.3)`.

The present theorem assumes the reciprocal topology already isolated by the
reduced-core proposition, in particular CBHR/no transitive triangle so that
no shared wall arm or serial rail coexists with the reciprocal overlap.  It
does not classify a transitive-triangle packet in which these topologies are
superposed.

## Proposed ledger changes

None without owner instruction.  If later recorded, the A5 reciprocal
classification, the symmetric-kernel wall-completed identity, and the
sigma-normalized reciprocal two-branch theorem should be `proved/agent`.
General two-branch OP and general OP remain open.
