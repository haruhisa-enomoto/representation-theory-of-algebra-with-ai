Date: 2026-07-14T22:10:04+09:00
Agent: codex
Type: synthesis
Strand: semisimple-multi-shell
Campaign: two-simple-interaction
Related strands: marked-ideal-factors, cotilting-factors, op-induction

# Semisimple iteration: the common-factor cocycle and a cooperative A4 shell pair

## 0. Outcome

There are two separate answers to the proposed successive-one-simple picture.

First, semisimple exact factors themselves iterate canonically and independently
of order.  The naive **correction sum**, however, is not even naturally defined:
the successive correction families live on different factor grounds, and a
later kill can erase an earlier new shell.  Hereditary `A2` is already the
minimal warning.

Second, after transporting every prefix to a **fixed final factor**, there is
an exact order-independent cocycle law.  Its individual increments are still
context-dependent.  The complete interaction datum is a shell-support
hypergraph, and a factor subcategory is accepted precisely when the chosen
shells form a transversal.  A mixed hereditary `A4` gives a realizable
rank-one cooperative state requiring two different shells.  Thus scalar
one-simple corrections do not determine the two-simple correction, even
though the corrected total is order-independent.

The permanent computation is

```text
experiments/op-invariance/two_simple_shell_interaction.py
data/op-invariance/two_simple_shell_interaction.json
results/op-invariance/two_simple_shell_interaction.md
```

and is reverified by

```text
uv run python experiments/op-invariance/two_simple_shell_interaction.py
```

## 1. Exact semisimple factors really do commute

Let

```text
R = add(S_1,...,S_r)
```

for pairwise nonisomorphic simples.  Write `F_R` for the exact structure of
`R`-conflations on `mod A`.  A short exact sequence belongs to `F_R` exactly
when applying both `Hom(R,-)` and `Hom(-,R)` preserves exactness.  Since Hom
from a finite direct sum is componentwise,

```text
F_R = intersection_i F_(S_i).                                (1.1)
```

Suppose a prefix `R_i` has already been killed, and put

```text
E_i = (mod A,F_(R_i))/[R_i].
```

For a remaining simple `S`, one has natural isomorphisms

```text
Hom_(E_i)(pi S,pi X) = Hom_A(S,X),
Hom_(E_i)(pi X,pi S) = Hom_A(X,S).                            (1.2)
```

Indeed a map in either Hom space which factors through `R_i` is zero, because
distinct simples have no nonzero maps between them.  Consequently modifying
the exact structure of `E_i` by `pi S` imposes exactly the missing two
`S`-Hom exactness conditions in (1.1).  Ideal-quotient associativity then gives
an exact equivalence

```text
(E_i with pi S-conflations)/[pi S]
    = (mod A,F_(R_i plus S))/[R_i plus S].                    (1.3)
```

Induction proves that the canonical semisimple exact factor is independent of
the order of its simple constituents.  This is stronger than additive ideal-
quotient associativity: the relative exact structures agree as well.

This statement does **not** say that the scalar correction at each stage is
order-independent.  Equation (1.3) transports the category, but the old and
new projective walls change along the way.

## 2. Why the unrestricted correction sum is ill-defined: minimal A2

Take the hereditary AR sequence

```text
0 -> S -> P -> T -> 0.
```

Killing `S` alone produces the new shell `tau^-S=T` and the one-simple plus
correction `q`.  Killing `T` alone has correction zero.  If one tries simply
to add unrestricted stage corrections, the order `S,T` therefore retains a
spurious `q`, whereas the reverse order begins with zero.

But after killing the final packet `S plus T`, the factor has only `P`.  Its
old and full projective walls are both `pi P`, so both profiles are `1+q` and
the actual final correction is zero.  The first-stage shell `T` has itself
been killed.  Hence raw stage corrections live on changing grounds and must
not be summed without a transport/restriction map.

This is the smallest possible warning and is already contained in the
one-simple `A2` certificate.  It is not a failure of (1.3) or of the corrected
cocycle below.

## 3. The correct sequential state on a common final factor

Fix the final semisimple packet `R` and a subcategory `D` of

```text
E_R=(mod A)/[R].
```

For a prefix `R_i subset R`, lift `D` to the subcategory `D_i` of `E_(R_i)`
by adjoining all not-yet-killed simples `R minus R_i`.  Then

```text
E_(R_i)/[D_i] = (mod A)/[R plus D] =: U_D                   (3.1)
```

as an additive category, independently of `i`.  The full projective wall of
`E_(R_i)` maps into this common quotient as

```text
W_i(D) = image of add(A,tau^-R_i) in U_D.                    (3.2)
```

Let `F_i` be the family of final-factor subcategories `D` for which `D_i` is
deflation-closed in `E_(R_i)`.  By the full-wall visibility theorem, this is
equivalent to every object of `U_D` being detected by `W_i(D)`.  Thus

```text
F_0 = ambient quotient-closed lifts above R,
F_r = relative deflation-closed = right rejective subcategories of E_R.
                                                                    (3.3)
```

The walls in (3.2) increase with the prefix after being sent to the common
quotient.  A shell which lies in the final packet or in `D` is already zero
there and contributes no false first-stage correction.  This is exactly the
repair needed by the `A2` example.

For two simples, abbreviate the four common-ground families by

```text
F0, F1, F2, F12.
```

Their indicator functions satisfy the taut but useful cocycle square

```text
(F1-F0) + (F12-F1)
  = (F2-F0) + (F12-F2)
  = F12-F0.                                                  (3.4)
```

Define the interaction

```text
I12 = F12-F1-F2+F0.                                         (3.5)
```

Then

```text
delta_2|1 = delta_2|0 + I12,
delta_1|2 = delta_1|0 + I12.                                (3.6)
```

Thus the total is order-independent, but the labelled individual increments
are context-independent exactly when the corresponding interaction vanishes.

## 4. The exact interaction datum is a transversal hypergraph

Fix `D` and its common quotient `U_D`.  Let `Q_R` be the set of surviving new
projective shells.  For every indecomposable outsider `X` which is not
detected by the old wall, define

```text
H_X(D) = {Q in Q_R : Hom_(U_D)(Q,X) is nonzero}.              (4.1)
```

For a shell subset `T subset Q_R`, old plus `T` detects all outsiders if and
only if

```text
T intersects H_X(D) for every old-undetected X.              (4.2)
```

This is immediate from additivity of Hom from the marked projective wall.
Equivalently, the positive radical-layer computation reads off the same Hom
supports from the marked AR quiver.  Therefore the shell subsets accepting a
fixed `D` are precisely the transversals of the hypergraph

```text
H(D)={H_X(D): X old-undetected}.                             (4.3)
```

This gives the correct multi-shell state beyond any scalar correction
profile.  For two shells, the pointwise values of (3.5) have a transparent
meaning:

- `+1`: the pair is a transversal but neither singleton is; this is genuine
  cooperation;
- `-1`: both singletons are transversals but the old wall is not; this is
  redundancy;
- `0`: one shell suffices uniquely, the old wall already suffices, or even
  the full pair fails.

For more shells the higher interaction terms are simply the Boolean/Mobius
coefficients of this transversal function.  Hence order-independent iteration
does not require scalar confluence; it requires retaining the support
hypergraph, or an equivalent marked-Hom state.

## 5. General semisimple coatom correction

Let `m=|ind E_R|`.  A coatom excludes one indecomposable `X`, so the further
quotient has only `X`.  It is detected by a marked wall exactly when `X`
itself belongs to that wall.  Consequently

```text
[q^(m-1)](F_full-F_old)
  = number of surviving new projective shell isoclasses.     (5.1)
```

For a semisimple packet this is

```text
#{S in ind R : tau^-S exists and tau^-S is not in R}.         (5.2)
```

Distinct surviving translates remain distinct in the ideal quotient, and a
defined `tau^-S` is nonprojective in `mod A`, so it cannot coincide with an
old projective.  Formula (5.1) also shows that every pair interaction has zero
coatom coefficient: cooperation and redundancy begin below the top layer.

This proves the general coatom formula requested at the start of the
semisimple strand, not merely the tested examples.

## 6. Mandatory controls and the first cooperative critical pair

The verifier checks every two-simple packet in:

```text
A3_line, A3_fork, A3_rad2,
A4_line, A4_mixed, D4_star.
```

For every packet, its old-wall family was independently compared with the
exact FAC Horn fiber over `GF(2)`.  All comparisons pass.

The three `A3` controls have no interaction.  In fact none has a killed pair
for which two new shells survive, so they cannot test genuine multi-shell
cooperation.  Both hereditary `A4` controls do have a surviving pair and both
interact.  Thus mixed `A4` is the first/minimal hereditary-Dynkin control after
the exhaustive `A3` boundary; no claim of minimality among all rep-finite
algebras is made.

### Mixed A4

Use the orientation

```text
1 -> 2 <- 3 -> 4
```

and the QPA/marked-AR indexing in the certificate.  Kill the simple vertices
`1,3`; their new shells are `8,9`.  The four profiles on the eight-object
factor are

```text
F0  = [1,2,4,5,6,5,4,2,1],
F1  = [1,4,8,11,11,9,6,3,1],
F2  = [1,3,6,9,10,9,6,3,1],
F12 = [1,6,14,19,19,15,9,4,1].                              (6.1)
```

Hence

```text
I12 = q + 4q^2 + 4q^3 + 4q^4 + 2q^5 + q^6.                 (6.2)
```

There are no redundant states here: every term in (6.2) is cooperative.
Already the rank-one state `D={2}` has old-undetected shell supports

```text
H_6={8,9},  H_7={8},  H_9={9}.                              (6.3)
```

Thus the full pair accepts `D`, shell `8` alone fails at outsider `9`, and
shell `9` alone fails at outsider `7`.  This is a literal realizable
two-shell critical pair, not a cancellation visible only after profiling.

The labelled increments are genuinely context-dependent.  For example the
correction from shell `8` is

```text
delta_8|0 = [0,2,4,6,5,4,2,1,0],
delta_8|9 = [0,3,8,10,9,6,3,1,0],                           (6.4)
```

and their difference is exactly (6.2).  The reverse order has the same total
by (3.4).

### Symmetric D4 control

In outward hereditary `D4`, kill any two of the three active leaf simples.
For the pair `1,2`, the shells are `9,10` and

```text
I12 = q + 3q^2 + 6q^3 + 7q^4 + 6q^5
        + 4q^6 + 2q^7 + q^8.                                (6.5)
```

The rank-one state `D={11}` has essential supports

```text
H_5={10},  H_6={9},                                         (6.6)
```

again forcing both shells.  Arm symmetry gives the same profile for all three
pairs.

## 7. Consequences for the program

The semisimple strand now has a precise division:

1. **Categorical confluence is true.**  The relative exact factor and the
   corrected common-ground total do not depend on the simple order.
2. **Unrestricted scalar iteration is false/ill-defined.**  Shells can die;
   `A2` is the minimal warning.
3. **Surviving shells interact.**  Even after correcting for death, the
   individual increments depend on previous shells; mixed `A4` is a minimal
   hereditary critical pair.
4. **The natural state is combinatorial and intrinsic.**  It is the marked
   shell-support hypergraph `H(D)`, computable from factor Hom or marked AR
   radical layers.
5. **Top correction remains additive.**  Multi-shell interaction starts below
   coatoms, while the top coefficient is the number of surviving shells.

The next useful structural question is therefore not scalar order
independence.  It is whether the transversal hypergraphs arising from
realizable semisimple factors have additional restrictions strong enough to
compare plus and minus sides, compress the state, or support a decreasing
induction.  Any proposed compression should first preserve the mixed-`A4`
hyperedges (6.3), not merely the two one-shell profiles.

## Proposed ledger changes

- Record exact order-independent iteration of semisimple relative factors and
  the fixed-final-factor cocycle state.
- Record the shell-support transversal hypergraph as the exact multi-shell
  interaction datum.
- Record hereditary `A2` as the minimal failure of naively summing
  unrestricted stage corrections.
- Record mixed hereditary `A4` as a certified cooperative two-shell critical
  pair, with `D4` as its symmetric branching control.
- Record the general semisimple coatom correction formula and the vanishing of
  pair interaction at coatom degree.
