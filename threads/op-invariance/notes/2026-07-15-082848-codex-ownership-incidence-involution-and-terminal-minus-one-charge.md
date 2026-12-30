Date: 2026-07-15T08:28:48+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: closure-activity-duality
Related strands: cumulative-marked-activity, native-relative-op, exact-euler-characteristics, lethal-configurations

# Ownership is an involutive incidence transform of native closure, and `q=-1` is a terminal full-zone charge

## 0. Outcome

The overlapping mandatory cells admit an exact incidence-algebra structure
which was invisible after specializing immediately to incidence multiplicity.
For a ground member `R`, let

```text
O_R^epsilon(z)
  = sum_(B admissible, R in [B-sigma_B^epsilon,B])
      z^(|B|-|R|)                                         (0.1)
```

be its **owner polynomial**, graded by the distance to the cell top.  If
`F_R^epsilon(z)` is the native relative deflation/inflation-closure profile
in `U_R=E_R/[R]`, then

```text
O_R^epsilon(z)
 = sum_(P superset R) z^(|P|-|R|) F_P^epsilon(-z),         (0.2)

F_R^epsilon(z)
 = sum_(P superset R) z^(|P|-|R|) O_P^epsilon(-z).         (0.3)
```

Thus the Boolean transform in (0.2) is literally an involution.  At `z=1`
it is the overlap/native-minus-one identity proved independently in
`2026-07-15-081659-codex-overlap-incidence-native-minus-one-theorem.md`.
Keeping `z` gives more: the full marked polynomial has the signed ownership
expansion

```text
M_epsilon(q,t)
 = sum_R q^|R| O_R^epsilon(q(t-1)).                         (0.4)
```

Under pointwise multiplicity equality and cross-cell top-rank purity, every
owner polynomial agrees pointwise.  Equations (0.2)--(0.3) then force the
**full native relative polynomial identity at every prefix**, not only its
value at `-1`.  The exact fourteen-control computation in the cited overlap
note therefore certifies this stronger conclusion on those controls.  This
is a derived computational certification, not a universal theorem.

The equivalent `q=-1` form exposes a second mechanism.  Theorem M and the
wall-free pairing reduce translation-quiver reversal at `-1` exactly to a
single signed sum over **wall-containing, full-zone lethal configurations**.
All `122` already stored asymmetric synthetic translation-quiver witnesses
nevertheless have equal values at `-1`; every profile difference is divisible
by `1+q`.  This is new evidence for a translation-quiver-level scalar theorem,
but the remaining wall charge is not proved invariant.

Two tempting shortcuts fail precisely.

1. Owner packets are full-mark packets only for the Boolean prefix function
   sliced above `R`; they are not, in general, intrinsic full-mark packets
   obtained by recomputing the native exact structure in `U_R`.  Hereditary
   `A_2` already distinguishes the two notions.
2. The Lotka--Volterra/Poincare--Hopf interpretation has uncontrolled outside
   invasion signs already for hereditary `A_2`, so its local index is not the
   unweighted support parity.

No general OP identity, native `-1` identity, or terminal-charge balance is
proved here.

## 1. Setup

Let `X=ind A` and let `Acal` be the common admissible packet locus from
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md`.
For `B in Acal`, write

```text
I_B^epsilon=[B-sigma_B^epsilon,B].                          (1.1)
```

The audited prefix indicator is

```text
h_B^epsilon(P)=1_(sigma_B^epsilon subset P),   P subset B. (1.2)
```

For every `P subset X`, the native-prefix dictionary of
`2026-07-15-075257-codex-native-prefix-fubini-and-alternating-mode-obstruction.md`
gives

```text
F_P^epsilon(z)
 = sum_(B superset P) h_B^epsilon(P) z^(|B|-|P|).           (1.3)
```

On the plus side this is the deflation-closed rank profile in `U_P`; on the
minus side it is the inflation-closed rank profile.  Definition (0.1)
retains the full incidence multiplicity and the rank of every cell top.

## 2. The ownership--native involution

### Theorem 2.1

For each side `epsilon` and every `R subset X`, equations (0.2)--(0.3) hold.

### Proof

Fix an admissible packet `B`.  From (1.2), upper Boolean Mobius inversion
gives

```text
1_(R in I_B^epsilon)
 = sum_(R subset P subset B)
     (-1)^(|B|-|P|) h_B^epsilon(P).                         (2.1)
```

Indeed, the right side sums over `P` containing `R union sigma_B`.  It is
one exactly when `R union sigma_B=B`, equivalently
`B-R subset sigma_B`, and is zero otherwise.

Multiply (2.1) by `z^(|B|-|R|)` and sum over `B`.  Interchanging `B` and `P`
and using (1.3) gives

```text
O_R^epsilon(z)
 = sum_(P superset R) z^(|P|-|R|)
     sum_(B superset P)(-z)^(|B|-|P|)h_B^epsilon(P)

 = sum_(P superset R) z^(|P|-|R|)F_P^epsilon(-z),
```

which is (0.2).

For a family of polynomials `f=(f_P)`, define

```text
(Tf)_R(z)=sum_(P superset R)z^(|P|-|R|)f_P(-z).             (2.2)
```

Applying `T` twice, the coefficient of `f_Q(z)` is

```text
z^(|Q|-|R|)
sum_(R subset P subset Q)(-1)^(|Q|-|P|),                    (2.3)
```

which vanishes unless `Q=R`, when it is one.  Hence `T^2=1`, and applying
`T` to (0.2) proves (0.3).  QED.

### Corollary 2.2: multiplicity is the native `-1` transform

Set

```text
m_R^epsilon=O_R^epsilon(1)
 = #{B:R in I_B^epsilon}.
```

Then

```text
m_R^epsilon=sum_(P superset R)F_P^epsilon(-1),              (2.4)

F_R^epsilon(-1)
 = sum_(P superset R)(-1)^(|P|-|R|)m_P^epsilon.             (2.5)
```

These are exactly the formulas in the independent overlap note, now seen as
the `z=1` slice of an involutive polynomial transform.

## 3. Signed ownership expansion and the Fubini bridge

### Theorem 3.1

The marked polynomial satisfies (0.4).

### Proof

For one cell `I_B=[B-sigma_B,B]`, the Boolean binomial theorem gives

```text
sum_(R in I_B) q^|R| [q(t-1)]^(|B|-|R|)
 = q^|B| t^|sigma_B|.                                      (3.1)
```

Summing (3.1) over admissible `B` and interchanging the owner and member
sums proves (0.4).  QED.

At `t=0`, this becomes the exact signed ownership formula for ordinary OP:

```text
R_epsilon(A;q)=sum_R q^|R|O_R^epsilon(-q).                  (3.2)
```

At `t=1`, only top ownership remains, recovering the common admissible-packet
profile.

Substituting (0.2) into (0.4), or simply summing the Boolean interval, gives
the earlier Fubini identity

```text
M_epsilon(q,t)
 = sum_P (qt)^|P|F_P^epsilon(q(1-t)).                       (3.3)
```

Equivalently, under `q=x+y`, `t=y/(x+y)`,

```text
sum_R (x+y)^|R|O_R^epsilon(-x)
 = sum_P y^|P|F_P^epsilon(x).                               (3.4)
```

Thus ownership and native relative closure are not competing
reformulations: (2.2) is the exact Boolean incidence change of coordinates
between them.

## 4. Rank-pure multiplicity upgrades to every relative polynomial

### Theorem 4.1

Let two finite families of mandatory cells satisfy

```text
m_R^+=m_R^-                         for every R,             (4.1)
```

and suppose every nonempty plus/minus cell intersection has equal top rank.
Then

```text
O_R^+(z)=O_R^-(z)                   for every R,             (4.2)

F_R^+(z)=F_R^-(z)                   for every R.             (4.3)
```

Consequently the two marked polynomials agree.

### Proof

Fix `R`.  If it has no owner, (4.1) makes both owner polynomials zero.
Otherwise choose one owner on each shore.  Every plus owner and every minus
owner contains `R`, so every cross pair of those cells intersects at `R`.
Rank purity therefore gives one common top rank `rho(R)` for all owners on
both shores.  Hence

```text
O_R^epsilon(z)=m_R^epsilon z^(rho(R)-|R|).                  (4.4)
```

Equation (4.1) proves (4.2); the involution (0.3) proves (4.3); and (0.4)
proves marked equality.  QED.

This uses exactly the hypotheses of Theorem 1.1 in
`2026-07-15-081659-codex-overlap-incidence-native-minus-one-theorem.md`, but
its conclusion is genuinely sharper.  That theorem proves componentwise
equality of interval-dimension histograms.  Theorem 4.1 retains the Boolean
position of every incidence and yields every full native relative profile.
The two conclusions are not merely equivalent: for example, the single
cells `[empty,{a}]` and `[empty,{b}]` have the same dimension and lie in one
rank-pure intersection component, but their owner polynomials differ at
`{a}` and `{b}`.  The stronger pointwise multiplicity hypothesis is what
makes (4.4) available.

The permanent fourteen-control computation cited in the overlap note checks
(4.1) and cross-rank purity exactly.  Therefore Theorem 4.1 derives the new
scope statement

```text
F_R^+(z)=F_R^-(z) for every prefix R
```

on all fourteen stored controls, including cyclic Nakayama and
loop-two-exits where the cells overlap.  This is an exact consequence of
finite computations plus Theorem 4.1; it is not evidence that either
hypothesis holds universally.

## 5. Owner packets are sliced full marks, not intrinsic native full marks

Fix `R subset B` and put `D=B-R`.  Restrict the ambient cumulative prefix
function to the Boolean interval above `R`:

```text
g_(B,R)^epsilon(T):=h_B^epsilon(R union T),       T subset D.
```

Equation (1.2) gives

```text
g_(B,R)^epsilon(T)
 =1_(sigma_B^epsilon-R subset T).                           (5.1)
```

Thus the mandatory mark of this **sliced cumulative function** is

```text
sigma_(B|R)^epsilon
 =sigma_B^epsilon-R
 =sigma_B^epsilon intersect D.                              (5.2)
```

Consequently

```text
R in I_B^epsilon
 iff sigma_(B|R)^epsilon=D.                                 (5.3)
```

So `O_R` is intrinsically the rank generating function of sliced full-owner
packets `D=B-R`.  Under the hypotheses of Theorem 4.1, all such plus and
minus packets have one common size.  This gives a concrete target for a
context-sensitive `tau`/Nakayama transport.

There is a load-bearing qualification.  The sliced mark (5.2) is not in
general the mandatory mark obtained by first forming native
`U_R=E_R/[R]` and then recomputing a second native relative structure there.
Ledger row 65 and
`2026-07-15-072136-codex-cumulative-mandatory-wall-independent-audit.md`
explicitly distinguish cumulative refinement from native Markov iteration.

Hereditary `A_2` is already decisive.  Use the hand mesh

```text
0 -> 1 -> 2,                  tau(2)=0.                      (5.4)
```

At `R={1}`, the plus owner is `B={0,1}` with sliced packet `D={0}` and full
sliced mark; the minus owner is `{1,2}` with sliced packet `{2}`.  But after
killing `R`, the two surviving vertices have no factor arrow: `0` is an old
projective and a cut injective, while `2` is a cut projective and an old
injective.  Intrinsic native mandatory marks are therefore empty.  This
rules out the unqualified statement that owners are intrinsic full-mark
packets in `U_R`.

The A2 pair `{0}<->{2}` is nevertheless the cleanest sliced full-owner
prototype.  It does not rescue the bare slide.  The map

```text
B -> (B-sigma_B) union tau^-(sigma_B)
```

is the already tested proposal of Section 6 in
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md` and
has many failures.  Any viable transport must retain the prefix context or
add a characteristic/packet correction.

## 6. A general signed implication-cover formula

There is a closure-theoretic `q=-1` formula which does not require an
antimatroid.  Let a finite closure family on `Y` be presented by implications

```text
S_j -> r_j,                 j in Jcal,                       (6.1)
```

meaning that a set `C` is closed exactly when
`S_j subset C` implies `r_j in C` for every `j`.  For
`J subset Jcal`, put

```text
S(J)=union_(j in J)S_j,       R(J)={r_j:j in J}.             (6.2)
```

### Proposition 6.1

If `F(q)=sum_(C closed)q^|C|`, then

```text
F(-1)
 = sum_({J subset Jcal :
          S(J) intersect R(J)=empty,
          S(J) union R(J)=Y})
     (-1)^(|J|+|S(J)|).                                    (6.3)
```

### Proof

The bad cylinder for implication `j` is

```text
A_j={C:S_j subset C, r_j notin C}.
```

Apply inclusion--exclusion to the complement of their union.  The
intersection indexed by `J` is empty if `S(J)` meets `R(J)`.  Otherwise its
signed rank sum is

```text
sum_(S(J) subset C subset Y-R(J))(-1)^|C|
 =(-1)^|S(J)|(1-1)^(|Y-(S(J) union R(J))|).                 (6.4)
```

Only complete covers `S(J) union R(J)=Y` survive, proving (6.3).  QED.

Formula (6.3) is a signed Cech/forbidden-cylinder residue.  It explains why
the rank-alternating scalar is not the ordinary Euler characteristic of the
order complex of a closure lattice.  A proof of native `-1` equality could
instead compare the complete implication-cover complexes on the two sides.
No such chain equivalence is constructed here.

Standard antimatroid/Tutte activity does not supply it automatically.  Its
closure fibers are disjoint Boolean intervals, whereas the mandatory cells
in the cyclic-Nakayama and loop controls overlap.  The owner polynomial is
the exact multiplicity correction for that overlap.  This does not rule out
a new arithmetic or multicover Tutte object; it rules out importing the
ordinary disjoint activity partition without an additional construction.

## 7. The exact terminal full-zone reduction at `q=-1`

For a finite translation quiver with vertex set `V`, Theorem M in
`2026-07-12-1814-claude-mu-expansion-theorem.md` gives

```text
LP_Gamma(q)
 =(1+q)^|V|
  +sum_(C lethal)
      mu(C)q^|C|(1+q)^(|V|-|zone(C)|).                      (7.1)
```

Assume `V` is nonempty.  Evaluating at `q=-1` kills the Boolean bulk and
every lethal term with a free spectator.  Therefore

```text
LP_Gamma(-1)
 =sum_({C lethal:zone(C)=V})mu(C)(-1)^|C|.                  (7.2)
```

The wall-free theorem and its termwise reversal pairing in
`2026-07-12-1839-codex-wall-free-lethal-pairing.md` preserve `mu`, size,
and zone.  Hence all wall-free terms in (7.2) cancel under reversal.  Define
the terminal wall charge

```text
chi_wall(Gamma)
 =sum_({C lethal: zone(C)=V, C intersect P nonempty})
      mu(C)(-1)^|C|.                                       (7.3)
```

On the reversed side, `P` is replaced by the injective wall and the arrows
are reversed.  Equations (7.1)--(7.3) prove the exact equivalence

```text
LP_Gamma(-1)=LP_(Gamma^op)(-1)
 iff chi_wall(Gamma)=chi_wall(Gamma^op).                    (7.4)
```

This is a materially narrower mechanism than full graded reversal: every
nonterminal packet carrying a factor `1+q` is gone.  The remaining statement
is still equivalent to the scalar target and is open, but its objects are
now the wall-containing configurations whose zones cover the entire quiver.

The permanent verifier

```text
uv run python experiments/op-invariance/translation_quiver_minus_one_probe.py
```

with paired artifacts

```text
data/op-invariance/translation_quiver_minus_one_probe.json
results/op-invariance/translation_quiver_minus_one_probe.md
```

reads the six stored synthetic mismatch corpora.  All `122` asymmetric
profile pairs satisfy (7.4) numerically: there are zero failures at `-1`.
The `(1+q)`-adic order distribution of their nonzero differences is

```text
order:  1  2   3   4   5   6   7   8  9
count:  2  4  22  25  27  14  13  12  3.                   (7.5)
```

The all-visible-axiom seed-101 specimen has

```text
LP(q)-LP_rev(q)=-q(1+q)^5,                                 (7.6)
```

while the connected BDBC middle-only witness has

```text
LP(q)-LP_rev(q)=q^4(1+q)^6(q^2+q+1).                       (7.7)
```

This scope includes nonrealizable synthetic translation quivers and proves
no universal theorem.  Its force is diagnostic: every stored aggregate
graded defect disappears at the terminal specialization.  It does not say
that every individual asymmetric lethal packet has a free spectator; full-zone
terms could still balance only after a further signed packet cancellation.

## 8. The Lotka--Volterra index needs an invasion-sign correction

The bounded-harmonic criterion gives a dynamical reformulation.  On the Q
side put

```text
f_i^Q(y)=y_i(alpha_i-(Phi^T y)_i).                          (8.1)
```

For a Q-good support `D` with complement `K`, the positive equilibrium is
`y_D=g_D`, `y_K=0`, where

```text
Phi_D^T g_D=alpha_D.
```

Writing `delta=h-g`, the outside invasion vector is exactly

```text
r_K^Q=alpha_K-(Phi^T g)_K=(Phi^T delta)_K.                  (8.2)
```

The S formula is the transpose version
`r_K^S=(Phi epsilon)_K`.

These rates are not sign-controlled.  In hereditary `A_2` with the mesh
(5.4),

```text
Phi=[1 -1  1],       h=(1,2,1),       alpha=(1,1,0).
    [0  1 -1]
    [0  0  1]
```

The Q-good support `D={0}` has `g=(1,0,0)` and
`delta=(0,2,1)`, but

```text
(Phi^T delta)_{K={1,2}}=(2,-1).                             (8.3)
```

Dually, the S-good support `{2}` has outside rates `(-1,2)`.  Thus failure
of nonnegativity occurs before branching, already in the smallest hereditary
line control used in the cumulative-mark computation.

More precisely, at a nondegenerate support the Jacobian, ordered as `D,K`,
is block triangular and has determinant

```text
det J_D^Q
 =(-1)^|D| (product_(i in D)g_i)
   det(Phi_D) (product_(k in K)r_k^Q).                      (8.4)
```

Every accepted principal block in the exact battery has determinant one,
but (8.3) contributes an additional invasion-sign factor.  If any outside
rate is zero, the equilibrium is nonhyperbolic and has no ordinary isolated
local index.  Therefore the unweighted sign `(-1)^|D|` is not the
Poincare--Hopf contribution of (8.1).  A degree theorem may still exist
after a boundary perturbation or a wall-zone correction, but that correction
would be new mathematics; ordinary LV complementarity does not prove native
`-1` equality.

This sharpens the complementary-residual obstruction already recorded in
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md`, where the
same one-sided sign failure was counted on the larger exact battery.

## 9. The smallest abstract overlap obstruction

The ownership formalism also isolates what common domain and rank purity do
not control.  The permanent verifier

```text
uv run python experiments/op-invariance/abstract_marked_ownership_obstruction.py
```

with paired artifacts

```text
data/op-invariance/abstract_marked_ownership_obstruction.json
results/op-invariance/abstract_marked_ownership_obstruction.md
```

exhausts ground sizes at most two under the common endpoint constraints and
finds no counterexample.  On `X={0,1,2}`, take common admissible tops

```text
empty, {0,1}, {0,2}, X.
```

Give `{0,1}` and `{0,2}` the plus marks `{1}` and `{2}`; give them the minus
marks `empty` and `{2}`; endpoint marks are empty.  The interval domains are
equal and every cross-intersection is rank-pure, but

```text
M_+(q,t)=1+2q^2t+q^3,
M_-(q,t)=1+q^2(1+t)+q^3.                                   (9.1)
```

At `R={0}`, the plus side has two rank-two owners and the minus side one.
Thus pointwise ownership multiplicity is genuinely necessary in the abstract
overlap problem.

The ground-size minimality also has a short proof.  At size at most two,
the endpoint cells are singletons.  A nonempty mark on a rank-one cell would
contain the empty member, making it intersect the rank-zero endpoint cell
and violating cross-rank purity.  Hence every remaining cell is also a
singleton, and common domain forces the marked polynomials to agree.

The three-point witness is purely Boolean.  No translation-quiver, exact
category, or algebra realization is claimed.

## 10. Tool assessment and live targets

The exact reformulations clarify the current boundary.

1. **Incidence algebra:** successful.  Equations (0.2)--(0.4) are a genuine
   involutive change of coordinates and upgrade the multiplicity theorem.
2. **Closure topology:** (6.3) gives the appropriate signed forbidden-cylinder
   residue.  Ordinary order-complex Euler characteristic is not the rank
   alternating sum.
3. **Antimatroid/Tutte theory:** ordinary disjoint closure-fiber activity is
   too small for the observed overlaps.  A multicover/arithmetic refinement
   would have to reproduce `O_R`, not only the common interval union.
4. **Exact/Hall antipodes:** (2.4) locates the desired scalar in every exact
   principal-filter model, but the coordinate-support obstruction in
   `2026-07-11-1634-hall-coideal-antipode-obstruction.md` and
   `2026-07-11-1702-hall-antipode-final-support.md` still blocks an
   off-the-shelf Hall antipode proof.
5. **Dynamical degree:** the A2 calculation (8.3) rules out uncorrected
   Poincare--Hopf parity.  The extra boundary sign may nevertheless be a
   dynamical avatar of the terminal wall charge (7.3).

The two most concrete live mechanisms exposed here are therefore:

- construct a context-sensitive transport of the sliced full-owner packets,
  with the failed bare `tau^-` slide treated as the first correction test;
- prove or refute reversal invariance of the wall-containing full-zone lethal
  charge (7.3), possibly by identifying the necessary invasion-sign/boundary
  correction in (8.4).

These are equivalent-strength routes, but they bring additional incidence,
closure-cover, translation-quiver, and dynamical tools which the scalar OP
statement itself does not display.

## 11. Status

- The ownership--native transform (0.2)--(0.3), its involutivity, the signed
  marked expansion (0.4), Theorem 4.1, the sliced-mark statement (5.1)--(5.3),
  the implication-cover formula (6.3), the terminal reduction (7.4), and the
  A2 LV obstruction are `proved/agent`.
- Full native relative polynomial equality at every prefix is
  `verified-computationally` on the exact fourteen-control scope by combining
  the activity artifact with Theorem 4.1.
- The `122/122` synthetic `q=-1` equalities and divisibility distribution
  (7.5) are `verified-computationally` on the explicitly listed stored corpus.
- The ground-three abstract obstruction and ground-size-at-most-two
  minimality are certified by the paired artifact and the hand argument in
  Section 9.
- Universal incidence multiplicity equality, universal rank purity, full
  relative OP, marked OP, ordinary OP, intrinsic-native full-owner transport,
  terminal wall-charge balance, and a corrected dynamical degree theorem all
  remain open.

## Proposed ledger changes

- Add the owner polynomial and involutive Boolean incidence transform
  (0.2)--(0.3), together with the signed marked expansion (0.4).  Treat
  (2.4)--(2.5) as its multiplicity/native-minus-one specialization.
- Strengthen the conditional overlap theorem: pointwise multiplicity equality
  plus cross-rank purity implies pointwise owner-polynomial equality and hence
  the full native relative profile identity at every prefix.  Record the
  fourteen-control conclusion only as derived computational certification.
- Record that owners are full marks of the sliced cumulative prefix function,
  not automatically intrinsic native full marks in `U_R`; retain the failed
  bare `tau^-` slide and native-Markov warning.
- Add the exact `q=-1` terminal full-zone lethal-charge reduction and the
  `122/122` stored synthetic verification, keeping the wall-containing charge
  identity open.
- Record hereditary A2 as the first exact outside-invasion sign obstruction to
  an uncorrected Lotka--Volterra/Poincare--Hopf proof.
- Preserve the minimal abstract three-point ownership obstruction, explicitly
  without a realizability claim.
