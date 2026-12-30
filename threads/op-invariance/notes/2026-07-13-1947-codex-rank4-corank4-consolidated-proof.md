Date: 2026-07-13 19:47 JST
Agent: codex
Type: proof

# Consolidated bottom-rank-four and top-corank-four proofs

## 0. Theorems, scope, and dependency boundary

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field.  Use right modules and put `n=|ind A|`.  Then

```text
[q^4]R_Q(A;q)=[q^4]R_S(A;q),
[q^(n-4)]R_Q(A;q)=[q^(n-4)]R_S(A;q).                  (0.1)
```

The first equality is a human proof.  The second has one explicitly bounded
computer-assisted lemma: an exhaustive classification of rooted induced
four-vertex AR patterns.  The exact permanent command is

```text
bash tools/uv-run python \
  experiments/op-invariance/cyclic_hook_law_constrained_check.py \
  --include-acyclic --write-certificate
```

It checks `6,837` terminating patterns, rejects `48` patterns by an actual
repeated ladder state rather than a numerical cutoff, and finds zero hook-law
violations and zero nonstandard multiple-hook patterns.  The paired certificate
is

```text
data/op-invariance/cyclic_hook_all_patterns_exact_v1.json
results/op-invariance/cyclic_hook_all_patterns_exact_v1.md.
```

This note is self-contained in the following ordinary mathematical sense: all
new reductions, local classifications, and counting identities are stated and
proved here; the finite lemma is specified down to its enumeration universe and
filters.  The only imported theorems are:

1. ORT's hereditary-Dynkin OP theorem (Theorem 2.1 in
   `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`);
2. Ringel's equality between the numbers of indecomposable torsionless and
   co-torsionless modules (Corollary 5 in
   `references/items/papers/ringel-torsionless-modules/source/torsionless.txt`);
3. Iyama's factor-category ladder and nilpotence theorems for finite
   tau-categories (`references/derived/text/iyama-tau-categories-i.txt`);
4. the CBHR theorem that a bypass of an arrow is sectional
   (`references/derived/text/crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt`),
   and ARS VII.2 Corollary 2.6 excluding sectional cycles
   (`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
   lines 11883--11897).

Algebraic closedness is essential to the present proof: the AR meshes are
unvalued, hence every displayed middle coefficient is one.  No arbitrary-field
or valued-species claim is made.

## Part I. Bottom rank four

## 1. Annihilator induction

Write `c_*^4(B)=[q^4]R_*(B;q)` and let `f_*^4(B)` count faithful closed
four-sets, for `*=Q,S`.  Every closed subcategory has one annihilator, and
inflation identifies its annihilator-`I` cell with the faithful subcategories
of `mod(B/I)`.  Therefore

```text
c_*^4(B)=sum_(I two-sided ideal of B) f_*^4(B/I).       (1.1)
```

We prove ordinary and faithful rank-four equality simultaneously by strong
induction on `dim_k B`.  All nonzero `I` in (1.1) give smaller
representation-finite factors, so

```text
c_Q^4(B)-c_S^4(B)=f_Q^4(B)-f_S^4(B).                   (1.2)
```

If `B=product B_i` is disconnected, closure splits componentwise and
`R_*(B)=product R_*(B_i)`.  Its degree-four coefficient uses degree four in
one smaller component, covered by induction, and degrees `0,1,2,3` in the
others, covered by the established universal bottom-rank theorem.  Thus the
disconnected step is noncircular.  It remains to prove faithful equality for
connected `B`.

## 2. The faithful core

The unique minimal faithful quotient-closed and submodule-closed classes are

```text
K_Q=ind Fac(inj B),                 K_S=ind Sub(proj B). (2.1)
```

Indeed the faithful normal form forces every faithful closed class to contain
the indicated core, and each core is itself faithful and closed.  Ringel's
Corollary 5 gives

```text
|K_Q|=|K_S|=:m.                                           (2.2)
```

For `m>4` both faithful counts vanish; for `m=4` the core is the unique
faithful four-set.  Suppose `m<=3`, and let `v` be the number of simples.
All indecomposable projectives lie in `K_S`, so `v<=m`.

If `m=v`, every indecomposable torsionless module is projective.  Every right
ideal is therefore projective, so `B` is hereditary; connected finite type
over an algebraically closed field makes `B` a Dynkin path algebra, covered by
ORT.  If `v=1`, two loops would give the projective line of nonsplit
length-two self-extensions of the simple.  Hence there is at most one loop and
`B=k[x]/(x^L)`, a Nakayama algebra.  The only unresolved numerical case is

```text
v=2,                  m=3,                              (2.3)
```

with a unique nonprojective indecomposable torsionless module `T`.

## 3. Classification of the three-object torsionless core

For a Gabriel arrow `alpha:i->j`, the cyclic right ideal `alpha B` has simple
top `S_j`, hence is indecomposable and torsionless.  Thus

```text
alpha B is P_j or T.                                    (3.1)
```

There is at most one arrow for every ordered vertex pair: two independent
extension classes give infinitely many nonisomorphic length-two middle terms
parametrized by a projective line.  A loop ideal `xB` cannot be projective,
because `xB subset P_iJ subsetneq P_i` and it has the same simple top as
`P_i`.  Hence every loop ideal is `T`, and loops cannot occur at both vertices.
With no loop, the connected quiver is one arrow or an oriented two-cycle; it
has at most one outgoing arrow at each vertex and `B` is Nakayama.

Suppose there is a loop `x:1->1`.  A connecting two-cycle

```text
x:1->1,             a:1->2,             b:2->1          (3.2)
```

is impossible.  Here `xB=T`, `aB=P_2`, and the two proper embeddings that
would follow from `bB=P_1` give contradictory projective lengths, so `bB=T`.
Restriction of `P_2 -> P_1` gives

```text
abB isomorphic to bB isomorphic to T isomorphic to xB.  (3.3)
```

Let `J=rad B` and `H=(J^3,x^2,xa,bx,ba)`.  The element `ab` survives in
`B/H`: otherwise

```text
ab=cx^2+xr+abs,              r in J^2, s in J,
```

and the unit `1-s` gives `abB subset xB`.  Their equal lengths force equality,
contradicting `abB subset J^2` while `x notin J^2`.  Consequently `B/H` has
basis `e_1,e_2,x,a,b,ab`, with

```text
x^2=xa=bx=ba=0,             J^3=0,             ab!=0.  (3.4)
```

For every `lambda in k^x`, the usual left quiver representation

```text
V_1=k^2=<e_1,e_2>, V_2=k=<f>,
x(e_2)=e_1, a(e_2)=f, b(f)=lambda e_1                 (3.5)
```

is indecomposable: its endomorphism ring consists of matrices
`[[c,d],[0,c]]`, hence is local.  An isomorphism between parameters forces
`lambda=mu`.  Thus (3.5) gives infinitely many left modules; `k`-duality
gives infinitely many right modules, contradicting finite type.

Up to passage to the opposite, the remaining quiver is

```text
x:1->1,             a:1->2.                            (3.6)
```

If `x^2!=0`, then `x^2B` is a second nonprojective indecomposable torsionless
module, properly contained in `xB`; hence `x^2=0`.  There are precisely two
relation variants:

```text
L_0: (x^2,xa),                 L_1: (x^2).              (3.7)
```

Their full trace/joint-kernel tables are as follows.  For `L_0`, with simples
`S_1,S_2`, loop string `X`, arrow string `A`, and fork projective `P`,

```text
K_Q={X,A,S_1},                 K_S={P,S_2,S_1};
Q singleton outsiders: P,S_2; S singleton outsiders: X,A. (3.8)
```

For `L_1`, the seven strings are

```text
S_1,S_2,X=x,A=a,U=xa,W=x^(-1)a,P=a^(-1)xa,
K_Q={X,U,S_1},                 K_S={P,S_2,A},            (3.9)
```

and the relative closures outside the cores are

```text
Q: P->{P,W,A}, W->{W,A}, A->{A}, S_2->{S_2};
S: X->{X,W,S_1}, W->{W,S_1}, S_1->{S_1}, U->{U}.       (3.10)
```

These are traces from the whole selected direct sum and joint kernels of all
maps to that sum, not single-summand tests.  The Hom equations contain only
coordinate-zero and coordinate-equality equations with unit pivots, so the
table is field-independent.  In both variants exactly two singleton
extensions of the three-object core occur on each side.  Passage to the
opposite preserves `m=3` by duality together with (2.2), and swaps the tables.

Finally, for a Nakayama algebra, choosing a quotient-closed subcategory means
choosing an initial segment in each fixed-top uniserial chain, while choosing
a submodule-closed subcategory means choosing an initial segment in each
fixed-socle chain.  Direct sums introduce no new forcing: an epimorphism from
a sum to a uniserial target has an epic component, and dually a monomorphism
into a sum has a monic component.  Hence

```text
R_Q(B;q)=product_i(1+q+...+q^(c_i)),
R_S(B;q)=product_j(1+q+...+q^(d_j)),                   (3.11)
```

where `c_i` and `d_j` are projective and injective lengths.  Counting
length-`l` indecomposables by top and by socle gives
`#{i:c_i>=l}=#{j:d_j>=l}`, so the two length multisets agree.

Sections 1--3 exhaust the faithful induction and prove the first equality in
(0.1).

## Part II. Top corank four

## 4. Factor ladders and rooted sets

Let `Gamma` be the AR quiver, with projective and injective walls `P,I` and
translation `tau`.  For a kept set `K` and deleted set `D=ind A-K`, put

```text
t_K(w)=sum_(f:X->w, X in add K) im f,
H_K(w)=w/t_K(w).                                        (4.1)
```

Then `H_K(w)` is the factor-category representable
`(mod A)/[add K](A,w)`.  The set `K` is quotient-closed iff every
`H_K(w)`, `w in D`, is nonzero.  The forward implication is immediate from
`H_K(w)=0`: then `w` is a quotient of `add K`.  Conversely, if `H_K(w)!=0`,
some indecomposable projective maps nontrivially to it.  If that projective
were kept, projectivity would lift the map to `w`, putting its image inside
`t_K(w)`; hence a deleted projective maps nontrivially to `H_K(w)`.

Iyama's factor-category ladder computes this condition entirely inside `D`.
Starting from `Y_0=w`, take the internal predecessor sum for `Y_1`, and then
recursively take the internal predecessor sum of `Y_i`, subtract the internal
translate of `Y_(i-1)`, and retain the coordinatewise positive part.  The
ladder represents successive radical layers of (4.1), is nilpotent in the
finite factor tau-category, and `H_K(w)!=0` exactly when it reaches an
original deleted projective before dying.

Call `D` rooted if every vertex is reachable inside `D` from `D cap P`, and
call it killed if it is rooted but some factor ladder dies.  Therefore

```text
[q^(n-4)]R_Q=R_4-K_4,                                  (4.2)
```

where `R_4` counts rooted four-sets and `K_4` killed rooted four-sets.  The
dual formula uses corooted sets and reverse ladders.

Rooted and corooted counts agree in every size.  Here is the full argument.
A top part of `D` is a nonempty `S subset D-P` with no arrow from `D-S` into
`S`.  Its minimal top parts are precisely the unfed strongly connected
subsets, and distinct minimal parts are disjoint.  Calling `W subset V-P`
shaped when its induced graph is a disjoint union of strongly connected
components with no arrows between components, inclusion-exclusion gives

```text
R_k=sum_(W shaped) (-1)^c(W)
        C(n-|W union N^-(W)|, k-|W|).                  (4.3)
```

For nonprojective `u,v`, two mesh rotations give

```text
u->v iff tau(u)->tau(v),       N^+(tau W)=N^-(W).       (4.4)
```

Thus `W->tau W` bijects shaped subsets off `P` with shaped subsets off `I`.
For a shaped `W`, the heads and tails of its induced arrows are the same
union of nonsingleton strongly connected components; hence

```text
|W union N^-(W)|=|tau W union N^+(tau W)|.             (4.5)
```

The terms of (4.3) match the reversed formula one by one.  In particular,

```text
R_4(Gamma)=R_4(Gamma*).                                (4.6)
```

## 5. The exact four-vertex hook lemma

A marked hook in a rooted four-set `D` is a triple of distinct vertices

```text
x->u->w, tau(w)=x,
N^-(u) cap D={x}, N^-(w) cap D={u}, u notin P.          (5.1)
```

It kills the ladder at `w`, whose first layers are
`w,u,(x-tau(w))_+=0`.

The converse and overlap statement are the single computer-assisted lemma:

```text
D is killed iff D contains a marked hook;
m(D)<=2;
m(D)=2 iff D is the rigid both-returns chain.           (5.2)
```

For completeness, here is the exact proof certificate.  On four labelled
vertices the program enumerates all `2^12` loop-free arrow sets, every
nonempty projective marking `Pi`, and, for each nonprojective vertex, every
internal value of `tau` or `None` when its translate lies outside `D`.  It
retains rooted patterns and imposes exactly these necessary AR conditions:

| filter | condition and justification |
|---|---|
| R1 | loop-free, multiplicity-one arrows; finite type over an algebraically closed field has trivial AR valuation |
| R2 | `tau` is defined off `Pi` and is injective |
| R3 | if `tau(w)=v` internally, `N^-(w) cap D=N^+(v) cap D` |
| R4 | no transitive triangle: its length-two bypass is sectional, contrary to CBHR in finite type |
| R5 | every 2-cycle has a tau-fixed member |
| R6 | a projective on a 2-cycle is injective, hence is not in `im tau`, and dually |
| R7 | `tau(w)->w` is impossible because mesh incidence would give a loop |
| R8 | the exact positive ladder terminates; a repeated ordered ladder state is certified nontermination and is excluded by Iyama nilpotence |
| R9 | a projective cannot feed a period-at-least-three partner orbit of a tau-fixed vertex |
| R10 | a descent wall triangle admits no nonprojective extra middle whose translate is outside `D` |
| R11 | a projective cannot feed the period-two partner orbit of a tau-fixed vertex |

The local AR facts used here are short length arguments.  For R5, translate a
2-cycle along `tau`.  If it reaches a wall, the wall version gives a fixed
partner.  Otherwise it is periodic; mesh additivity in both directions forces
the resulting finite set to contain every predecessor and successor, producing
an AR component without a projective, impossible.  For R6, a projective
`P<->u` makes `u` tau-fixed.  If `P=A_0,...,A_m=I` were a nontrivial tau-chain,
all `A_j` would also be two-cycle partners of `u`, while projective defect,
interior positivity, and injective codefect give

```text
2 ell(u)>=sum_j ell(A_j)>=2 ell(u)+m+1,                 (5.3)
```

a contradiction.

R9 follows similarly.  All translates of the nonfixed partner remain partners
of the fixed vertex.  A projective feeding one translate forces its length to
be at least `ell(u)+1`; the fixed mesh contains the whole period.  For period
at least three the two neighbouring partner lengths already sum to at least
`ell(u)`, so its mesh gives `2ell(u)>=2ell(u)+1`.

R10 and the odd-wall arguments below use one tube lemma.  If an ascent-active
wall-to-wall chain `A_0=P,...,A_m=I` has an external rail `x_j`, the first four
meshes give

```text
xi_1+xi_2>=a_0,
a_0>=1+a_1+xi_2,
a_1+a_0>=a_2+xi_1,
a_2+a_1>=a_0+xi_0+[a_3],                              (5.4)
```

and hence `a_k>=1+a_(k+2)`.  If the external rail becomes injective at its
first vertex, before the `A`-wall, or aligned with the wall, its codefect and
the next mesh give respectively

```text
a_1>=2+a_2(+a_3),
a_(j+2)>=1+a_j,
a_(m-1)>=2+a_m,                                       (5.5)
```

contradicting the adjacent mesh or the propagated inequality.  If it has not
ended, the terminal cross mesh gives the same contradiction.  Extra summands
only strengthen these inequalities.

For R11, write the period-two partners as `v,w`, the fixed vertex as `u`, and
the adjacent projective/injective wall as `P,I`.  With all multiplicities and
extra middle terms retained, the four almost-split sequences are

```text
0->v->P^r+u^a+E->w->0,
0->w->u^b+I^r+F->v->0,
0->u->v^a+w^b+H->u->0,
0->P->w^r+G->I->0.                                    (5.6)
```

Length defects force `a=b=r=1`.  Eliminating their four `K_0` identities
gives `[v]=[E]+[F]+[H]+[G]` and `ell(w)>ell(u)>ell(v)`.  A summand of `G`
violates the projective defect after one rotation; rotations pair any summand
of `E` with one of `F`, whose two lengths would sum to at least `ell(w)` but
are bounded by `ell(v)`; the remaining `H` budget gives
`ell(u)>=2ell(v)+1` while a mesh through an `H` summand gives
`ell(u)<=2ell(v)`.  Thus (5.6) is impossible.

The program does not assume an injective marking; it imposes only the forced
injective consistency in R6, thereby checking a harmlessly larger universe.
Its `48` nonterminating calls have exactly two pattern types and actual
period-three layers `e_1,e_0,e_2,e_1,...` and
`e_1,e_0,e_3,e_1,...`; the repaired program detects these repeated states
directly.  With all R1--R11 filters it returns the counts stated in Section 0.
If R11 is removed it returns `5,068` cyclic terminating patterns and exactly
`24` violations in one isomorphism class, the bridge excluded by (5.6).
This proves (5.2), including acyclic, cyclic, folded, and periodic patterns.

Let `W4tot_Q` count pairs `(D,h)` and `B4_Q` the rigid two-hook sets.  Then

```text
K4_Q=W4tot_Q-B4_Q,                                    (5.7)
```

and dually.

## 6. Raw balance of the double-hook correction

Let a maximal chain orbit of arrow occurrences have word

```text
O=(y_0,...,y_L), beta_e=(y_(e+1)->y_e), tau(y_e)=y_(e+2).
```

Every rigid double hook is the unique four-set at a chain wall with `L>=4`.
At the Q wall its only possible internal blockers are
`y_(L-4)->y_(L-2)` and `y_(L-3)->y_(L-2)`.  The latter rotates to a 2-cycle
at the strictly projective wall and vanishes by R6.  Thus

```text
B4_Q=#{O:L>=4}-sum_O [y_(L-4)->y_(L-2)],
B4_S=#{O:L>=4}-sum_O [y_2->y_4].                       (6.1)
```

For even `L`, the two indicators are ascents on one parity rail and two mesh
rotations propagate either ascent to the other.  For odd `L`, the word is an
edge from its projective-ending tau-component to its injective-starting
component.  If either component is ascent-active, the tube lemma (5.4)--(5.5),
and its opposite-algebra version, force that edge to be a self-loop.  Ascent
propagation on the common component gives the other indicator.  Hence

```text
B4_Q=B4_S.                                             (6.2)
```

## 7. Total hook incidence and decorated wall flux

For an admissible hook `h=(a,u,b)`, with `a=tau(b)` and `a->u->b`, put
`A_h=N^-(u)` and `B_h=N^-(b)=N^+(a)`.  Its fourth rooted vertex is counted
exactly by

```text
a in P:
 |P-(A_h union B_h)|
 +|(N^+(u) union N^+(b))-(P union A_h union B_h union {b})|;
a notin P:
 |P cap N^-(a)-(A_h union B_h)|.                       (7.1)
```

The first line is a projective spectator or a new nonprojective vertex fed by
`u` or `b`; the second is a projective feeder of `a`.  Inclusion-exclusion
gives

```text
W4tot_Q=|P|q0_Q-q2_Q-q3_Q+q5_Q+q6_Q.                  (7.2)
```

The four omitted intersection terms vanish: two are transitive triangles;
the other two give a 2-cycle whose projective member is strict and whose
translated member is nonfixed, contradicting R5--R6.

Allocate every term to `(O,C)`, the arrow-occurrence orbit of the hook arrow
and that of the actual satellite arrow.  Here `M2,M3` count the two projective
wall intersections `s->u,s->b`; `M5` counts a surviving wall exit
`u->s` or `b->s`; and `M6` counts an interior projective feeder `s->a`.
Define

```text
E=-M2-M3+M5+M6.                                       (7.3)
```

Then (7.2) is `W4tot_Q=|P|q0_Q+sum_(O,C)E_Q(O,C)`.

First, `q0_Q=q0_S`: after R6 removes fixed/backarrow exceptions, a Q wall
hook is exactly the penultimate arrow of a chain orbit of length at least
three, while the dual wall hook is its second arrow.  Thus both count the
same chain orbits.

We now prove `E_Q(O,C)=E_S(O,C)`.  Let a long chain hook word be
`O=(y_0,...,y_L)`, `L>=5`, and a foreign chain satellite word be
`C=(x_0,...,x_M)`.  Set `z_(f,e)=[x_f=y_e]`, retaining occurrence labels
under folds.  Mesh incidence gives

```text
z_(f+2,e+2)=z_(f,e).                                   (7.4)
```

Before incoming-return subtraction, the literal signed channels are

```text
B_Q=sum_(e=2)^(L-4) z_(M-2,e)
    +sum_(f=1)^(M-1)(z_(f,L-3)+z_(f,L-2)),
B_S=sum_(e=4)^(L-2) z_(2,e)
    +sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).                 (7.5)
```

Every finite diagonal of (7.4) has one northeast boundary mark in `B_Q` and
one southwest mark in `B_S`; corner double marks are exactly the `M2,M3`
subtractions.  A foreign exit can be deleted only by an immediate return in
the same satellite orbit.  Indeed the other possibilities are a CBHR
transitive triangle, the diagonal case `C=O`, or the cycle
`s->u->b->s`; if the last were sectional it would contradict ARS, and each
nonsectional alternative is projective, diagonal, or the same-orbit return.
Immediate returns obey the same shift (7.4), so their boundary sums also
agree.  Cyclic satellite words use the same argument modulo their period.

For `C=O`, decorated self-crossing components are paired without fixed points:
transpose `(f,e)` with `(e,f)` off the diagonal and pair the two parities on
the diagonal.  Hence

```text
M2=1, M3=0, M6=(number of self crossings)/2.            (7.6)
```

The raw own-orbit `M5` candidate count is the same from either wall.  Every
nonbase candidate survives by R5 and CBHR.  The base is suppressed only by

```text
a_Q=[y_(L-4)->y_(L-2)],       a_S=[y_2->y_4].          (7.7)
```

These agree by parity-rail propagation for even `L` and by the tube lemma for
odd `L`, exactly as in Section 6.  Thus the diagonal entries agree.

The short residues are not hidden in the long rectangle.  For `L=2` the row
is zero.  For `L=3`, with missing indices interpreted as zero,

```text
B_Q=-z_(M-2,0)-z_(M-2,1)+sum_f(z_(f,0)+z_(f,1)),
B_S=-z_(2,2)-z_(2,3)+sum_f(z_(f,2)+z_(f,3)).           (7.8)
```

The square shift pairs all raw terms.  A reverse U-turn has no endpoint
residue because the unmatched satellite vertex would be an injective or
projective wall and cannot be tau-fixed.  The only other foreign return is
`b->s->u` with `tau(u)=b`.  Its endpoint forces satellite length four or
five.  At length four, projective defect and injective codefect give
`U+B>=A+S`, `A>=B+1`, `S>=U+1`, impossible.  At length five it is an odd
edge incident with the complete active wall component, so the tube lemma
identifies two injective starts or two projective ends and creates a loop.
Thus the return sums in (7.8) agree; the diagonal value is `-1` on both sides.

For `L=4`,

```text
B_Q=-z_(M-2,1)+sum_f(z_(f,1)+z_(f,2)),
B_S=-z_(2,3)+sum_f(z_(f,2)+z_(f,3)).                   (7.9)
```

The `e=2` sum is common and the other two sums shift into one another.  At an
outer contact the exceptional return would put an injective in `im tau`; at
the central contact Q and S use the two adjacent arrows, so a reverse return
suppresses both.  The diagonal suppression indicators are sigma-square
translates.  Hence all length-four entries agree.

Finally let the hook orbit be cyclic.  If it has a tau-fixed head, every
possible mesh has the fixed middle or the alternating backarrow and is
inadmissible, so the row is zero.  Otherwise only `M6` can occur.  A cyclic
satellite has no wall contribution.  For a chain satellite, moving in the
same decorated arrow word from its unique projective-source arrow to its
unique injective-target arrow translates the cyclic hook occurrence by one
fixed residue, a bijection preserving folds and the satellite-orbit label.
Thus every ordered row agrees:

```text
E_Q(O,C)=E_S(O,C).                                     (7.10)
```

Since `|P|=|I|`, equations (7.2), (7.3), and (7.10) give

```text
W4tot_Q=W4tot_S.                                       (7.11)
```

## 8. Completion and independent controls

By (5.7), (6.2), and (7.11), `K4_Q=K4_S`.  Combining this with the rooted
identity (4.6) and the coefficient formula (4.2) proves the second equality
in (0.1).

Three independent audits found no mathematical gap.  The bounded controls
were rerun sequentially:

```text
2 op_packet tests passed;
bottom small-core: four L0/L1/opposite cases, faithful rank four 2=2;
B4: 36 sides, 68 walls, four descents, zero ptau, zero mismatch;
E1: 18 controls, 76 foreign rows, zero mismatch;
complete corank assembly: 32 sides, rooted 505=505, killed 178=178,
  good complements 327=327.
```

The old general-translation-quiver T4 assertion, the spiral-feeder exclusion
`X'''`, and the constant self/fold packet formula remain refuted and are not
used anywhere above.

## Proposed ledger changes

None without owner instruction.  If the owner records this result:

1. add bottom rank four over algebraically closed fields as `proved/agent`,
   independently reconstructed twice;
2. add top corank four in the same scope as `proved/agent`, explicitly marked
   computer-assisted at the exact four-pattern hook lemma;
3. cite this consolidated note and the paired exact hook certificate as the
   primary proof objects;
4. retain general OP and the genuinely valued arbitrary-field rank/corank-four
   extensions as open.

## Post-audit completion of the compressed branches

The final independent readers found no counterexample, but correctly identified
several arguments which were stated too tersely above for the claimed
self-contained status.  This append-only section supplies them.  It is part of
the proof, and supersedes any shorter wording above.

### A. Complete input list and the faithful normal form

In addition to the four literature inputs in Section 0, the induction uses the
already established universal bottom-rank identities in ranks `0,1,2,3`.
R1 uses the standard finite-type AR fact that over an algebraically closed
field every irreducible space has dimension at most one; an exact source is
Assem--Simson--Skowronski, *Elements of the Representation Theory of
Associative Algebras I*, Proposition IV.4.9
(`references/derived/text/assem-simson-skowronski-elements-I.txt`, lines
10198--10224).  The factor-category preservation statement used in Section 4
is Iyama, *Tau-categories II*, Section 1.4(2)
(`references/derived/text/iyama-tau-categories-II.txt`, lines 395--436); Tau
Categories I supplies the ladder recursion and nilpotence.

Here is the promised proof of the faithful normal form.  If a quotient-closed
class `C` is faithful and `X` is the sum of its indecomposables, then `A`
embeds in `X^r` for some `r`.  For every injective `I`, maps `A->I` extend
across this embedding, so the trace of `X^r` in `I` is all of `I`.  Thus
`I in Fac(add C)=C`.  Conversely the sum of all injectives contains the
faithful module `D(A)`, so every quotient-closed class containing the
injectives is faithful.  Taking quotient closure gives
`K_Q=ind Fac(inj A)`.  Dually a submodule-closed class is faithful iff it
contains every projective, giving `K_S=ind Sub(proj A)`.

The step in the six-dimensional quotient is also literal.  Modulo `J^3`,
`x^2` is the only length-two path parallel to `ab`, and every path in
`e_1J^3e_1` begins either with `x` or with `ab`; hence

```text
e_1J^3e_1 subset xJ^2+abJ.
```

This is exactly what yields `ab=cx^2+xr+abs` in Section 3.

For the lollipop table, give every occurrence in the strings (3.9) its
one-dimensional coordinate, with the identity matrix on every displayed
letter and zero elsewhere.  A morphism `F:M->N` is exactly a pair satisfying

```text
F_1 x_M=x_N F_1,             F_2 a_M=a_N F_1.          (A.1)
```

Solving (A.1) for the seven listed strings, taking the span of all images for
Q and the intersection of all kernels for S, gives (3.10).  Gaussian
elimination uses only coordinate-zero/equality equations and unit pivots, so
the answer is independent of the field.  The complete direct-sum computation,
including both opposites, is independently executable by

```text
bash tools/uv-run python \
  experiments/op-invariance/bottom_rank4_small_core_control.py
```

and is recorded in
`data/op-invariance/bottom_rank4_small_core_control.json` and
`results/op-invariance/bottom_rank4_small_core_control.md`.

### B. Exact factor-ladder convention

The elementary equivalence around (4.1) is as follows.  If `K` is
quotient-closed and `H_K(w)=0`, then `w` is a quotient of `add K`, a
contradiction.  If all `H_K(w)` are nonzero but `K` is not quotient-closed,
an indecomposable quotient `w notin K` of `add K` has `H_K(w)=0`, again a
contradiction.  Moreover a nonzero `H_K(w)` receives a nonzero map from a
projective.  A kept projective map would lift through `w->H_K(w)` and have
image in `t_K(w)`, so the projective must be deleted.  This proves every
equivalence used in Section 4.

In the factor category, the restricted translate has the zero-middle rule

```text
tau_D(v)=tau(v) if the internal predecessor sum theta_D(v) is nonzero,
tau_D(v)=0      if theta_D(v)=0.                         (B.1)
```

Thus the positive recursion subtracts `tau(v)` only in the first case.  The
permanent checker implements (B.1) in `ladder_dead`; no boundary translate is
silently subtracted.

### C. R9 really has a period-at-least-three orbit

R9's code allows the translate following the displayed partner to lie outside
the four-set, so periodicity must be justified.  Mesh rotation makes every
defined translate of the nonfixed partner another 2-cycle partner of the
tau-fixed vertex.  If this orbit met a projective wall, R6 would make that
projective injective; it cannot then be an internal image of `tau`.  The dual
argument excludes the injective wall in the other direction.  Finiteness
therefore makes the partner orbit periodic.  The R9 predicate explicitly
excludes return after two steps, so its period is at least three and the length
argument following (5.3) applies literally.

### D. The missing projective branch of R10

In the notation of (5.4), first suppose `x_1=tau(x)` is projective.  Projective
defect at `x_1`, the mesh at `A_1`, and projective defect at `A_0` give

```text
xi_1>=1+a_0,
a_1+a_0>=a_2+xi_1,
a_0>=1+a_1.                                             (D.1)
```

Hence `a_1>=1+a_2` as well as `a_0>=1+a_1`.  The mesh at each `A_(k+1)`
contains `A_(k-1)` and `A_(k+2)`; the two bases in (D.1) propagate down the
two parities.  At the injective end they give
`a_(m-1)>=1+a_m`, while codefect along `A_m->A_(m-1)` gives the reverse strict
inequality.  This is impossible.  If `x_1` is nonprojective, equations
(5.4)--(5.5) and their terminal alternative give the contradiction already
written above.  These two branches exhaust the exact R10 predicate.

### E. The preliminary wall depths in R11

Before the depth-one sequences (5.6), the alternating bridge has

```text
tau(u)=u, tau(v)=w, tau(w)=v,
u<->v, u<->w, v->P->w.                                  (E.1)
```

Put `U=ell(u),V=ell(v),W=ell(w)`.  If `P` is projective-injective, its two
wall defects and the mesh at `w` give

```text
ell(P)>=1+max(V,W),             min(V,W)>=U+1,
```

contrary to the fixed mesh inequality `2U>=V+W`.

Otherwise let `P_k=tau^(-k)P`, `0<=k<=m`, with `P_m` the first injective.
Rotation of (E.1) gives alternating bridges

```text
v->P_k->w for k even,          w->P_k->v for k odd.
```

Let `E=sum_(k even)ell(P_k)` and `O=sum_(k odd)ell(P_k)`.  The three periodic
meshes give

```text
V+W>=U+E,              V+W>=U+O,              2U>=V+W. (E.2)
```

Also `p_0>=1+V`.  If even `m>=2`, injective codefect gives
`p_m>=1+W`; both endpoints lie in `E`, contradicting
`E<=V+W-U`.  If odd `m>=3`, codefect gives `p_m>=1+V`, while
`E>=p_0` forces `W>=U+1`.  At least two disjoint odd bridge meshes give
`E+O>=2W>2U`, contradicting (E.2).  Therefore only `m=1` remains, exactly
the adjacent strict wall `tau(I)=P` treated by (5.6).  This completes every
R11 case.

### F. Cyclic-row parity and q0

For a cyclic hook orbit with no fixed head, a contributing chain satellite
must have even length.  If its length were odd, moving from its
projective-source arrow to its injective-target arrow would put the injective
head on the wall-free cyclic hook tau-orbit.  Thus the fixed-residue bijection
in the last paragraph of Section 7 has the asserted head/tail parity.

Finally, the q0 sentence in Section 7 is already exact: its wall projective is
`a=tau(b)`, hence strictly projective.  A tau-fixed middle or a backarrow
creates a 2-cycle at `a` (using R5 in the backarrow case), and R6 would make
`a` injective.  Thus the exceptions vanish individually and both sides count
the same length-at-least-three chain orbits.

## Proposed ledger changes

The proposals above are unchanged.  The primary proof object is this complete
note including the post-audit branches, together with the exact all-pattern
hook certificate.  No ledger edit is applied without owner instruction.

## Final factor-translate convention correction

In (B.1), “internal” includes survival of the translate.  The exact rule is

```text
tau_D(v)=tau(v) iff v is ambient-nonprojective, tau(v) is in D,
                        and theta_D(v) is nonzero;
tau_D(v)=0 otherwise.                                  (B.2)
```

The checker enforces the two independent conditions by `tv=t.get(v)` and the
nonempty internal predecessor test.  Formula (B.2), not a rule based only on
the middle term, is the convention used throughout the proof.

## Proposed ledger changes

Unchanged: record nothing without owner instruction; if recorded, use the four
items in the first Proposed ledger changes section, with this complete note and
the exact hook certificate as the primary proof objects.
