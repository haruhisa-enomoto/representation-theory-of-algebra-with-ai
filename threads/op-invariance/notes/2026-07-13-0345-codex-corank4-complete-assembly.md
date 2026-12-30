Date: 2026-07-13 03:45 JST
Agent: codex
Type: proof

# Corank four is proved: independent assembly from rooted walls, marked hooks, raw B4, and ordered E1

## 0. Theorem and scope

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field, use right modules, and put

```text
n=|ind A|.
```

Then the quotient-closed and submodule-closed profiles have the same
corank-four coefficient:

```text
[q^(n-4)] R_Q(A;q) = [q^(n-4)] R_S(A;q).               (C4)
```

Together with the previously audited bottom-rank `0,...,3` and top-corank
`0,...,3` theorems, this gives OP for every such algebra with `n<=8`.

This is a new assembly.  It does not use the old Claude corank-four assembly,
the untracked `0030` note, the refuted Lemma X''', the false constant-weight
self/fold formula, or any malformed synthetic translation quiver.  Its four
load-bearing gates have each been proved and independently audited:

1. the uniform factor-ladder law and Theorem R for rooted sets;
2. the corank-four marked-hook law;
3. the raw scalar B4 balance;
4. the full ordered E1 balance.

## 1. From the coefficient to killed rooted four-sets

Let `Gamma` be the AR quiver of `A`, with projective wall `P`, injective wall
`I`, and translation `tau`.  For a deleted set `D`, call `D` rooted when
every member is reachable inside `D` from a deleted projective.  The uniform
factor-ladder theorem, proved in
`2026-07-12-1725-claude-ladder-reading-answers.md` and independently audited
in `2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md`,
says that the kept complement is quotient-closed exactly when every deleted
member's positive factor ladder reaches a deleted projective.

Let `R_4(Gamma)` be the number of rooted four-sets and let `K_4(Gamma)` be
the number of rooted four-sets for which at least one factor ladder dies
before reaching that wall.  Hence

```text
[q^(n-4)]R_Q(A;q)=R_4(Gamma)-K_4(Gamma).                (1.1)
```

The dual formula for `R_S` uses corooted sets and the reverse ladders.

Theorem R of
`2026-07-12-1737-claude-theorem-r-rooted-wall-identity.md` proves, for every
finite translation quiver and every size, that rooted and corooted set
counts agree.  Its atom inclusion-exclusion is

```text
R_k=sum_(W shaped subset V\P)
       (-1)^c(W) C(n-|W union N^-(W)|,k-|W|),           (1.2)
```

and `W -> tau W` matches it termwise with the reverse expression.  The only
nontrivial zone equality is

```text
|W union N^-(W)|=|tau W union N^+(tau W)|,
```

which follows because a shaped set is a disjoint union of strongly connected
components and its induced heads and tails coincide.  Thus

```text
R_4(Gamma)=R_4(Gamma*).                                 (1.3)
```

It remains to balance `K_4`.

## 2. Marked hooks and the exact overlap correction

For a rooted four-set `D`, a marked hook is a configuration

```text
x->u->w,              tau(w)=x,
N^-(u) cap D={x},      N^-(w) cap D={u},      u notin P. (2.1)
```

The independently completed hook theorem in
`2026-07-13-0320-codex-corank4-hook-law-independent-completion-audit.md`
states:

```text
D is killed iff it contains a marked hook;
m(D)<=2;
m(D)=2 iff D is the rigid both-returns chain.            (2.2)
```

The acyclic clause is a hand proof.  The cyclic clause is a finite
computer-assisted exhaustion whose AR filters R1--R11 were separately
proved and audited; the permanent checker has zero surviving violations,
while removing R11 restores exactly the predicted period-two bridge class.

Let `W4tot_Q` count incidences `(D,h)` of rooted four-sets with marked hooks,
and let `B4_Q` count the rigid two-hook sets.  Since the hook multiplicity is
one or two, (2.2) gives the exact inclusion correction

```text
K4_Q=W4tot_Q-B4_Q,                                      (2.3)
```

and dually on S.

The raw B4 theorem and its independent audit,
`2026-07-13-0311-codex-b4-raw-wall-reassembly-and-balance.md` and
`2026-07-13-0316-codex-b4-raw-reassembly-independent-audit.md`, parametrize a
chain sigma-orbit by

```text
O=(y_0,...,y_L),       beta_e=(y_(e+1)->y_e).
```

For `L>=4`, the two-hook set at the Q wall exists unless the raw descent
`y_(L-4)->y_(L-2)` occurs; the only other putative blocker would make a
2-cycle at a strictly projective wall and is impossible.  At the S wall the
descent is `y_2->y_4`.  Hence

```text
B4_Q=# {chain O:L>=4}-sum_O [y_(L-4)->y_(L-2)],
B4_S=# {chain O:L>=4}-sum_O [y_2->y_4].                 (2.4)
```

For even `L`, the two indicators agree by two mesh rotations along one
parity rail.  For odd `L`, they are target/source activity on an eligible
odd edge; the independently audited active cross-isolation theorem makes
every incident active edge a self-loop, after which the same rail propagation
applies.  Therefore

```text
B4_Q=B4_S.                                              (2.5)
```

It remains only to balance `W4tot`.

## 3. Exact satellite expansion of the total hook incidence

Write an admissible hook mesh as

```text
h=(a,u,b),       a=tau(b),       a->u->b,
u notin P,       b->u absent.
```

Put `A_h=N^-(u)` and `B_h=N^-(b)=N^+(a)`.  The fourth vertex of a rooted
four-set containing this hook is counted exactly as follows:

```text
a in P:
s_Q(h)=|P \ (A_h union B_h)|
      +|(N^+(u) union N^+(b))
          \ (P union A_h union B_h union {b})|,

a notin P:
s_Q(h)=|P cap N^-(a) \ (A_h union B_h)|.                (3.1)
```

This is the direct rooted-satellite classification in
`2026-07-12-1856-claude-monomial-reduction.md`: at a wall, the satellite is
either a projective spectator or a new nonprojective vertex fed by `u` or
`b`; in the interior it must be a projective feeder of `a`.  Every exclusion
in (3.1) enforces distinctness and the two marked-hook predecessor
equalities.

Expand (3.1) by inclusion-exclusion.  Let `q0` count wall hooks; let
`q2,q3` be the two projective wall-intersection terms; let `q5` be the fed
wall term; and let `q6` be the raw interior projective-feeder term.  The
remaining intersection monomials are `q4,q7,q8,q9`.  Lemma V gives

```text
q4=q7=q8=q9=0                                           (3.2)
```

in AR scope: `q4,q7` are CBHR-forbidden transitive triangles, while
`q8,q9` give a 2-cycle whose projective member and nonfixed translated
member contradict the AR 2-cycle lemma.  Therefore

```text
W4tot_Q=|P| q0_Q-q2_Q-q3_Q+q5_Q+q6_Q.                  (3.3)
```

Allocate each of the last four terms to the ordered pair consisting of the
sigma-arrow orbit of the hook arrow and the sigma-arrow orbit of the actual
satellite arrow.  With the literal matrices of `lib/python/subcat/op_packet.py`,

```text
E_Q=-M2_Q-M3_Q+M5_Q+M6_Q,
sum_(O,C) E_Q(O,C)=-q2_Q-q3_Q+q5_Q+q6_Q.               (3.4)
```

Thus

```text
W4tot_Q=|P|q0_Q+sum_(O,C)E_Q(O,C),                     (3.5)
```

and the same formula holds on S after transposing arrows back into the
original orbit space.

## 4. The two monomial balances

The fixed-wall theorem
`2026-07-12-1854-codex-e0-fixed-wall-proof.md` proves

```text
q0_Q=q0_S.                                              (4.1)
```

For each tau-fixed vertex, its neighbour set is closed under every defined
`tau` and `tau^(-1)` step.  Its restricted tau-components are finite chains
or cycles; every chain has one projective and one injective endpoint.  This
equates the fixed-wall correction vertex by vertex.  Subtracting it from
the elementary sigma-orbit wall-arrow equality proves (4.1).  Also
`|P|=|I|` because tau is a bijection off the walls.

The ordered E1 theorem, proved in
`2026-07-13-0320-codex-ordered-e1-foreign-flux-and-sectional-collision.md`
and independently audited in
`2026-07-13-0340-codex-ordered-e1-independent-audit.md`, gives the stronger
entrywise identity

```text
E_Q(O,C)=E_S(O,C)                                      (4.2)
```

for every ordered pair of sigma-arrow orbits.  Its foreign rows are the
boundary equality for the decorated grid

```text
z_(f,e)=[x_f=y_e],       z_(f+2,e+2)=z_(f,e).
```

The only possible one-sided fed-set deletion would either be an immediate
same-orbit return, the diagonal self-exit case, a CBHR triangle, or a
sectional 3-cycle.  Immediate returns satisfy the same grid law; the
diagonal was proved by active scattering; ARS excludes sectional cycles.
The proof separately covers folds, `L=2,3,4,5`, cyclic hook orbits, and
ordered orbit labels.

Equations (3.5), (4.1), (4.2), and `|P|=|I|` now give

```text
W4tot_Q=W4tot_S.                                        (4.3)
```

## 5. Completion of corank four

Combine (2.3), (2.5), and (4.3):

```text
K4_Q=W4tot_Q-B4_Q
    =W4tot_S-B4_S
    =K4_S.                                              (5.1)
```

Together with the rooted-wall equality (1.3), equation (1.1) and its dual
give (C4).  No remaining lemma in this chain is equivalent to corank four:
the hook classification, raw overlap count, and the two explicit monomial
balances have all been discharged independently.

## 6. Immediate consequences for OP

The known bottom-rank theorem gives Q/S equality for ranks `0,1,2,3` and
the corank tower now gives equality for ranks `n-4,...,n`.  These intervals
cover every rank when `n<=8`.  Hence OP holds in that range.

The corank-to-global faithful theorem of
`2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`,
independently audited in
`2026-07-13-0334-codex-four-outsider-induction-independent-audit.md`, can now
be bootstrapped from `c=3` to `c=4`.  Therefore:

```text
r(B)<=5  implies  F_Q(B;q)=F_S(B;q);                    (6.1)
```

OP holds for every `A` such that every factor `A/I` has at most five
faithful outsiders; and any dimension-minimal counterexample to OP has at
least six faithful outsiders.  These are genuine consequences of (C4), not
inputs to its proof.

## 7. Computational controls

The permanent B4 verifier was rerun on 36 AR sides and found 68 eligible
walls, four descents, zero forbidden `ptau` events, six folded eligible
words, and no mismatch.  The ordered E1 verifier was rerun on 18 AR meshes;
all 76 long foreign rows and every complete short/cyclic ordered matrix
agree.  Its sharp translation-quiver boundary has unequal E1 entries exactly
because a foreign blocker forms a sectional triangle; positive AR defects
exclude the object.  These computations check handedness and folds but are
not proof input.

## Proposed ledger changes

None without owner instruction.  If the owner records this progress:

1. add algebraically closed corank four as `proved/agent`, citing this
   assembly and the independent gate audits;
2. extend the small-size OP corollary from `n<=7` to `n<=8`;
3. bootstrap the faithful class to `r<=5`, the factor-hereditarily
   five-outside OP class, and the minimal-counterexample cage `r>=6`;
4. retain general OP as open.
