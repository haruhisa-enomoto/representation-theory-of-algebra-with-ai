Date: 2026-07-14T13:38:50+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: mechanism-guided realization/refutation; occurrence-current conservation

# The strict `R=b+z` core forces a defect-zero affine-D5 section and a one-or-three wall continuation

## 1. Outcome

Let the strict double-middle core be

```text
a->u,       u->b,z,       b,z->x,       x->u,
tau(b)=a,   tau(x)=u,     tau(z)=x,      tau(u)=y outside D,
```

with `D={a,u,b,x,z}` and `a` projective.  In every actual
representation-finite AR quiver over an algebraically closed field:

1. `y` is nonprojective;
2. the mesh at `x` has no predecessor besides `b,z,y`;
3. the mesh at `u` has exactly one outside predecessor, namely
   `q=tau(y)`;
4. the full induced subgraph on

   ```text
   F0={q,a,y,x,b,z}
   ```

   is exactly the bipartite affine-D5 section

   ```text
           q   a
            \ /
             y ---> x
                  /   \
                 b     z

   arrows: y->q,a,x and b,z->x.
   ```

   Here the drawing is only undirected incidence; the displayed arrow list is
   authoritative.  In particular the formerly optional return `b->a` is
   impossible: it has a forced sectional bypass.

The Bautista--Brenner affine defect of this section is exactly zero, and its
Coxeter parameter is `m=3`.  Hence its replication is forced to have one of
exactly two wall shapes:

```text
(W0) b or z is injective already in F0; replication number 1;

(W2) b and z are noninjective; F1 has no injective, while F2 has an
     injective at one or both of its two new outer leaves; replication
     number 3.
```

Thus the affine section does **not** exclude the strict core.  It forces a
precise injective-wall continuation at distance zero or two.  Igusa--Todorov
condition A and Todorov's periodic-module theorem add no local exclusion.

## 2. First force `y` off the projective wall

Mesh rotation from the core gives

```text
y->a,x,       u->y.
```

Suppose `y` were projective.  Since `y=tau(u)`, it is noninjective.  Its
inverse-tau chain begins

```text
A0=y,       A1=u,       A2=x,       A3=z,
```

and has the descent arrow `A1->A0`, namely `u->y`.  At the mesh of `A2=x`,
the arrow `b->x` is an extra middle satisfying the exact R10 hypotheses:

```text
b notin {A0,A3},       b nonprojective,
tau(b)=a notin {A0,A1,A2,b}.
```

The independently proved descent-tube exclusion R10 therefore gives a
contradiction.  The complete proof, including the depth-two endpoint, is
`2026-07-12-2121-codex-r10-audit-period2-gap.md`, lines 25--149.  Hence

```text
y is nonprojective,       q:=tau(y) is defined.             (2.1)
```

Rotation of `u->y` first gives `q->u` and then `y->q`.  The vertex `q` is
distinct from all five core vertices and from `y`.  Equality with `a,u,x`
contradicts injectivity of `tau`; equality with `y` gives a loop; equality
with `b` or `z` would turn the forced arrow `q->u` into one of the forbidden
strict-core arrows `b->u,z->u`.

## 3. Four Terms closes the two relevant meshes

Write capitals for composition lengths.  The projective-defect identity from
the core gives, even before the present refinements,

```text
U-X = 1 + epsilon_b B + e_a + e_u > 0.               (3.1)
```

The Four Terms theorem is Bautista--Brenner, *On the number of terms in the
middle of an almost split sequence*, in *Representations of Algebras*
(Puebla 1980), LNM 903, Springer, 1981, pp. 1--8.  The exact local extraction
is
`references/derived/text/bautista-brenner-four-terms.txt`: the theorem is at
lines 7--26 and the stronger irreducible-source form is Proposition 4 at
lines 443--468.  Four middle summands force one projective-injective summand.

### 3.1 No fourth predecessor at `x`

The three forced predecessors are `b,z,y`.  Suppose a fourth distinct
predecessor `r->x` existed.  It is counted in `e'_x`, so `R<=X`.  Mesh
rotation gives `u->r`.  If `r` were projective-injective, projective defect at
`r` would give

```text
R >= U+1 > X,
```

a contradiction.  The other three middle terms cannot be
projective-injective: `b,z` are nonprojective, while `y` is nonprojective by
Section 2.  Four Terms therefore excludes `r`.  Five or more middle terms
are excluded directly.  Thus

```text
N^-(x)={b,z,y},       e'_x=0.                         (3.2)
```

### 3.2 A unique outside predecessor at `u`

The forced predecessors of `u` are `a,x,q`.  If a fourth distinct term
`r->u` existed, the boundary budget would again give `R<=X<U`.  Were `r`
projective-injective, the irreducible map `r->u` could not be epic by length,
so it would be monic; a monomorphism from an injective splits, contrary to
irreducibility.  Thus `r` is not projective-injective.  Neither are `a,x,q`:
`a=tau(b)` and `q=tau(y)` are noninjective, and `x` is nonprojective.
Four Terms again excludes the fourth term.  Consequently

```text
N^-(u)={a,x,q},       N^+(y)={a,x,q},       e_u=Q.    (3.3)
```

All arrows are unvalued.  One may either use the standing split-field
convention or combine Igusa--Todorov condition D
(`igusa-todorov-numerical-characterization.txt`, lines 169--172) with the
equality of the two valuations over an algebraically closed field.

## 4. The six vertices form a full affine-D5 section

Equations (3.2)--(3.3) give the displayed five arrows.  The remaining issue
is fullness: an affine subgraph obtained by simply forgetting an ambient
chord would not be a sectional subgraph in the Bautista--Brenner sense.  The
necessary chord audit uses the forced spine

```text
a->u,       x->u,       b,z->x,       u->y,       y->a,x,q.  (4.1)
```

Crawley--Boevey--Happel--Ringel, *A bypass of an arrow is sectional*,
Arch. Math. 58 (1992), 525--528, Proposition 2, excludes an arrow with a
sectional bypass in a representation-finite AR quiver.  The checked source is
`references/derived/text/crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt`,
lines 101--133.  This is exactly the safe direction of the theorem: no
nonsectional bypass is discarded.

For every `v` in `{a,x,b,z}`, a putative direct arrow `v->q` has the forced
alternate path

```text
a->u->y->q,
x->u->y->q,
b,z->x->u->y->q,                                      (4.2)
```

respectively.  These paths are sectional.  Their only nontrivial tests are

```text
tau(u)=y != b,z,
tau(y)=q != a,x,
tau(q) != u.                                          (4.3)
```

The last inequality is vacuous if `q` is projective; otherwise it follows
from `tau(x)=u`, injectivity of `tau`, and `q!=x`.  The endpoint-neighbor
conditions in the definition of a sectional bypass are also immediate.
Thus no vertex in `{a,x,b,z}` points to `q`.

The same spine excludes the other possible outside chords.  In particular,

```text
b->a  has bypass  b->x->u->y->a,
z->a  has bypass  z->x->u->y->a,
x->a  has bypass  x->u->y->a,

a->y  has bypass  a->u->y,
x->y  has bypass  x->u->y,
b,z->y have bypass b,z->x->u->y.                      (4.4)
```

All are sectional; at the endpoint `a` there is no final translation test
because `a` is projective.  Translation incidence now removes the reverse
possibilities:

```text
q->b iff a->q,       q->z iff x->q,       q->a iff a->y.
```

Also `q->y=tau(y)->y` is impossible, and (3.2) excludes `q->x`.  The original
strict-core directed-pair audit removes every arrow among `a,x,b,z` except
the displayed `b,z->x` and the formerly optional `b->a`; the latter is now
removed by (4.4).  Hence the induced arrow set on `F0` is exactly

```text
y->q,a,x,       b,z->x.                              (4.5)
```

It is connected, acyclic, and bipartite with sources `{y,b,z}` and sinks
`{q,a,x}`.  There is no directed path of length two inside it, so the
sectionality condition is vacuous.  Thus `F0` is a genuine full sectional
subgraph of simply-laced type affine D5.

This also corrects the status in
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`:
`b->a` is formally compatible with the local core and its length equations,
but not with the ambient finite-type sectional-bypass theorem.

## 5. Coxeter parameter and zero defect

Order the vertices as

```text
(y,x,q,a,b,z).
```

The minimal null root is

```text
delta=(2,2,1,1,1,1).
```

For the bipartite reflection convention

```text
c=(s_y s_b s_z)(s_q s_a s_x),
```

direct reflection gives

```text
    [ 2 -1 -1 -1  1  1 ]
    [ 1 -1  0  0  1  1 ]
c = [ 1  0 -1  0  0  0 ]
    [ 1  0  0 -1  0  0 ]
    [ 1 -1  0  0  0  1 ]
    [ 1 -1  0  0  1  0 ].                            (5.1)
```

Let `pi` swap `q<->a` and `b<->z`, fixing `y,x`.  Then

```text
c^3 = pi + delta (2,-2,-1,-1,1,1).                   (5.2)
```

For `c` itself, its `q`-column minus any permutation column is not a
multiple of `delta`.  For `c^2`, the `q`-column is
`(-1,-1,0,-1,-1,-1)^T`; subtracting a permutation column cannot make its
two central entries equal even integers.  Hence no smaller positive power
has the Bautista--Brenner form, and

```text
m=3,       alpha(Y,X,Q,A,B,Z)=2Y-2X-Q-A+B+Z.          (5.3)
```

The opposite Coxeter convention changes the sign/conjugates the displayed
defect; its vanishing below is convention-independent.

With (3.2)--(3.3), the four core mesh equations are

```text
Y+U=A+X+Q,
A+B=U+e_b,
U+X=B+Z+Y,
X+Z=U+e_z.                                           (5.4)
```

Substitution gives

```text
alpha(ell(F0)) = Q+e_b+e_z-X.                         (5.5)
```

The already proved boundary identity, now with `e'_x=0` and `e_u=Q`, is

```text
X=Q+e_b+e_z.                                         (5.6)
```

Therefore

```text
alpha(ell(F0))=0.                                    (5.7)
```

The definition of replication, Coxeter correction, defect, and the exact
wall theorem are in the Bautista--Brenner extraction at lines 113--177,
206--293, and Proposition 2 at lines 294--375.  Proposition 3 at lines
376--414 gives the compatible replication bound `r<=2m-3=3`.  (The old OCR
drops underlines on `<=`; the same artifact prints the Four Terms bound
`n<=4` as `n<4`.)

## 6. Exact one-or-three wall continuation

Because `alpha=0`, Bautista--Brenner Proposition 2(a) says that one of

```text
F0, F1=(TrD)F0, F2=(TrD)^2 F0
```

contains an injective.  The section `F0` already contains the projective
`a`, so there is no negative replicate.

The four vertices `q,a,y,x` of `F0` are noninjective because they lie in the
image of `tau`.  Hence an injective in `F0` is precisely `b` or `z`.  This is
case (W0), and the replication number is one.

Suppose instead that both `b,z` are noninjective.  Put

```text
t_b=tau^(-1)b,       t_z=tau^(-1)z.
```

Then

```text
F1={u,z,y,b,t_b,t_z},

arrows: u->y,b,z and t_b,t_z->z.                     (6.1)
```

The two new arrows follow by translating `b,z->x`.  Both new lengths occur
in the outside predecessor budget `e_z`, while the core equation gives

```text
ell(t_b),ell(t_z) <= e_z < Z=U-X+e_z.                 (6.2)
```

Thus each irreducible map `t_b,t_z->z` has shorter source and is a proper
monomorphism.  If its source were injective the monomorphism would split,
contradicting irreducibility.  Hence `t_b,t_z` are noninjective.  Every other
vertex of `F1` is already known noninjective, so `F1` contains no injective.

It follows that `F2` exists.  Write

```text
s_b=tau^(-1)t_b,       s_z=tau^(-1)t_z.
```

Then

```text
F2={x,t_z,u,t_b,s_b,s_z},

arrows: x->u,t_b,t_z and s_b,s_z->t_z.               (6.3)
```

The vertices `x,u,t_b,t_z` are noninjective.  Proposition 2 therefore forces

```text
at least one of s_b,s_z to be injective.              (6.4)
```

This is case (W2), with replication number exactly three.  In particular
there is no replication-number-two branch.

A small size corollary is safe: in case (W2), the union of the core and the
three sections contains at least ten distinct indecomposables.  The six
vertices of `F0`, together with `u,t_b,t_z`, are distinct, and the injective
member of `{s_b,s_z}` is new because all nine preceding vertices are
noninjective.  One must not claim eleven without more work: the other
second-generation leaf could in principle coincide with `q` if its unknown
forward translate permits it.

No status of `q` as projective versus nonprojective is forced by this
argument.  The only wall-status conclusion is the one-or-three dichotomy
above.

## 7. Todorov and Igusa--Todorov do not exclude the packet

Todorov, *Almost split sequences for TrD-periodic modules*, LNM 832 (1980),
600--631, proves that the diagram associated to a TrD-periodic module in
finite representation type is Dynkin when one keeps nonisomorphic modules;
see
`references/derived/text/todorov-almost-split-sequences-trd-periodic.txt`,
lines 94--119.  The present affine section is not a stable periodic diagram:
it contains the projective `a` and terminates at an injective in `F0` or
`F2`.  Thus that theorem supplies no contradiction.  The wall-existence
input usually called Riedtmann--Todorov is already built into the proof of
Bautista--Brenner Proposition 2; see the Bautista--Brenner extraction at
lines 206--223 and 315--374.

Igusa--Todorov condition A is termination of the Euler recurrence
`chi_m=chi_(m+1)=0`; see
`references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt`,
lines 107--119.  Its Corollary 1.17, lines 210--213, only forces some
injective endpoint detectable from each vertex.  It neither excludes `F0`
nor identifies the endpoint within two parallel shifts.  The
Bautista--Brenner defect computation is the sharper local statement, and the
wall in (W0)/(W2) is compatible with condition A.  Therefore the earlier
bounded A--D failures cannot be promoted to a general nonrealizability
theorem through this affine section alone.

## 8. Campaign consequence

The strict `R=b+z` morphology survives, but its compulsory outside arm is no
longer arbitrary.  It closes to a defect-zero affine-D5 section and then to
one of two exact injective-wall interfaces.  A mechanism-guided
realization/refutation search may therefore split only into:

```text
b-injective or z-injective at F0; or
both noninjective with an injective s_b/s_z at F2.
```

The first branch is the only one possible on nine or fewer indecomposables;
the second needs at least ten.  This is a strict search reduction, not a
positive census extension and not a proof of corank five.

## Proposed ledger changes

- Strengthen the strict double-middle row: `y` is nonprojective,
  `e'_x=0`, `e_u` is carried by the unique vertex `q=tau(y)`, and the
  formerly optional return `b->a` is excluded by its forced sectional
  bypass.
- Add the full defect-zero affine-D5 section and its exact one-or-three
  replication theorem as `proved/agent`.
- Replace the unrestricted outside-arm realization gate by the two wall
  interfaces `(W0)/(W2)`; retain actual realizability and signed-current
  allocation as open.
- Record that the `(W2)` branch needs at least ten indecomposables, while no
  eleven-vertex lower bound is claimed.
