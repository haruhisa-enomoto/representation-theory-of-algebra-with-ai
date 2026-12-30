Date: 2026-07-13 00:49 JST
Agent: codex
Type: proof

# A two-sheet decorated-mesh lift: exact Bass-type factorization, a common strict packet core, and the rooted-wall obstruction

## 0. Outcome

There is an exact nonnegative decorated-arrow lift of the ambient graded mesh
operator

```text
F_D(u)=I-u Theta_D+u^2 T_D,       F_D(1)=Phi[D,D].              (0.1)
```

Here `Theta_D=Theta^+[D,D]` and `T_D=Tau^+[D,D]` are the
**ambient principal** matrices.  A tau shortcut is made into a positive edge
which changes sheets.  The antisymmetric character of the sheet involution is
exactly `F_D`; consequently

```text
F_D(u)^(-1)
 = (same-sheet decorated-walk series)
   - (cross-sheet decorated-walk series).                        (0.2)
```

The determinant of the lift factors into `det F_D(u)` and one symmetric
``ghost'' factor.  This is a genuine Bass/Ihara-shaped determinant identity,
not merely an analogy.

More importantly, Iyama's strict-ladder theorem turns (0.2) into a positive
packet statement on precisely the subsets relevant to OP.  Define

```text
S_str={D : F_D(u)^(-1) is a finite matrix in N[u]}.              (0.3)
```

Then `S_str` is the common transpose-invariant strict-factor core, and

```text
D is Q-accepted
 iff D in S_str and every w in D is reached by a positive ladder packet
     from some old projective p in P intersect D;

D is S-accepted
 iff D in S_str and every w in D reaches a positive ladder packet
     ending at some old injective i in I intersect D.            (0.4)
```

Thus the negative tau terms really can be resolved into positive activity
states, but only **after coefficientwise same-minus-cross packet
cancellation**.  They cannot be replaced by an ordinary positive Dirichlet
network.  An accepted lollipop principal state already has an infinite,
divergent unsigned cover at `u=1`, while its antisymmetric difference is a
short positive polynomial.

Finally, sheet swap plus edge reversal acts perfectly on the unrooted packet
language, taking `G_D(u)` to `G_D(u)^T` and preserving `D` and `|D|`.  It does
not act on the rooted accepted languages: it does not carry the old
projective wall to the old injective wall.  The minimal obstruction is the
three-projective state in hereditary A3.  Hence a proof of OP still needs a
support-changing, state-dependent boundary packet such as the known A3/D4
multi-pivot cascades.

Throughout, `A` is basic representation-finite over an algebraically closed
field, modules are right modules, and

```text
Phi=I-Theta^++Tau^+,     alpha=1_P,     beta=1_I.                (0.5)
```

The principal-cone criterion and its independent audit are
`2026-07-12-2317-codex-principal-cone-green-wall-criterion.md`,
`2026-07-12-2321-codex-principal-cone-proof-correction.md`, and
`2026-07-13-0011-codex-principal-cone-independent-audit.md`.

## 1. The exact two-sheet and arrow-state lifts

Fix `D` and abbreviate `Theta=Theta_D`, `T=T_D`.  Put

```text
             [ u Theta   u^2 T ]
B_D(u) =     [                   ].                              (1.1)
             [ u^2 T     u Theta ]
```

All entries of `B_D(u)` lie in `N[u]`.  Its two copies of `D` are called the
`+` and `-` sheets; an ordinary irreducible-arrow step stays on one sheet and
has weight `u`, while a tau step changes sheets and has weight `u^2`.

> **Proposition 1 (two-sheet character factorization).**  In `Z[u]`,
>
> ```text
> det(I-B_D(u))
>   =det(I-u Theta-u^2 T) det(I-u Theta+u^2 T).                  (1.2)
> ```
>
> Let `R_D(u)=(I-B_D(u))^(-1)` in `M_(2|D|)(Z[[u]])`, and write its
> sheet blocks as `R_(eps,delta)`.  Then
>
> ```text
> G_D(u):=F_D(u)^(-1)
>       =R_(+,+)(u)-R_(-,+)(u)
>       =R_(-,-)(u)-R_(+,-)(u).                                 (1.3)
> ```

Proof.  The sheet-symmetric subspace sees
`I-u Theta-u^2 T`, while the sheet-antisymmetric subspace sees
`F_D(u)=I-u Theta+u^2 T`.  Conjugating by
`[[I,I],[I,-I]]` proves (1.2) over `Q[u]`, hence over `Z[u]` because both
sides are integral polynomials.  Applying `I-B_D(u)` to a vector of the
form `(v,-v)` gives `(F_D(u)v,-F_D(u)v)`.  Comparing the two response blocks
gives (1.3) directly, without dividing by two.  ∎

Formula (1.3) counts walks: its coefficient at `(a,b),u^n` is the number of
weighted length-`n` walks from `b,+` to `a,+` minus the number from `b,+`
to `a,-`.  This is the exact meaning of a negative tau shortcut.

There is also a literal decorated-arrow realization.  Let `E_D` be the
multiset of occurrences of irreducible arrows retained in `D`.  If

```text
S : Z E_D -> Z D       records the source,
H : Z D   -> Z E_D     records the target,
```

then `Theta=SH`.  Put

```text
S_2=diag(S,S),    H_2=diag(H,H),    X=[0 T; T 0],

                    [ u^2 X   S_2 ]
A_D(u) =            [               ].                          (1.4)
                    [ u H_2    0   ]
```

This is a nonnegative transfer matrix on two copies of the vertex states and
two copies of the arrow states.  Eliminating the arrow-state identity block
in `I-A_D(u)` gives `I-B_D(u)`.  Therefore

```text
det(I-A_D(u))=det(I-B_D(u)),                                    (1.5)
```

and the vertex block of `(I-A_D(u))^(-1)` is `R_D(u)`.  An ordinary arrow
has been resolved into its target-to-arrow and arrow-to-source half-steps;
their product has weight `u`.

For comparison, the minimal signed mesh-state companion is

```text
             [ I-u Theta    u T ]
C_D(u) =     [                  ].                              (1.6)
             [   -u I       I  ]
```

Eliminating the lower identity block gives `F_D(u)`.  Hence

```text
det C_D(u)=det F_D(u),
the old-vertex block of C_D(u)^(-1) is G_D(u).                  (1.7)
```

Equations (1.4)--(1.7) distinguish the two roles cleanly: the companion is
the exact signed Schur linearization, while the two-sheet arrow lift is
nonnegative but realizes `G_D` only in its antisymmetric character.

## 2. The ambient-versus-factor tau correction

The distinction in this section is load-bearing.  For arbitrary `D`, the
actual factor tau-category can delete a translation term at a zero-middle
pair

```text
x,tau x in D,                 Theta_D e_x=0.                    (2.1)
```

Thus its graded Euler polynomial can differ from the ambient principal
`F_D(u)`.  The lift above deliberately uses the **ambient** `T_D`, because
the fixed principal-cone theorem uses `Phi[D,D]`, not the corrected factor
matrix.

There is no hidden error on accepted states.  The principal-cone audit proves
that Q- or S-acceptance excludes (2.1), after which ambient and factor mesh
data agree.  Conversely, the graded lift detects (2.1) immediately.  The
coefficient of `u^2` in the formal inverse is

```text
[u^2]G_D(u)=Theta_D^2-T_D.                                     (2.2)
```

At (2.1), the whole `x` column of `Theta_D` is zero, so

```text
([u^2]G_D)_(tau x,x)=-1.                                       (2.3)
```

Consequently a zero-middle anomaly can never belong to the nonnegative
polynomial core (0.3).  On that core the ambient graded operator is exactly
the correct factor graded operator.

## 3. The common strict packet core

> **Theorem 2 (strict-core and positive-coverage characterization).**  For
> every `D subset ind A`, the following are equivalent:
>
> 1. `G_D(u)=F_D(u)^(-1)` belongs to `M_D(N[u])`;
> 2. the ambient restriction has no zero-middle anomaly and the finite factor
>    tau-category `(mod A)/[ind A-D]` is strict.
>
> On this common core write
>
> ```text
> G_D(u)=sum_(n>=0) L_(D,n) u^n,       L_(D,n)>=0.              (3.1)
> ```
>
> Then
>
> ```text
> D is Q-accepted
> iff for every w in D there are p in P intersect D and n>=0 with
>     (L_(D,n))_(p,w)>0;                                       (3.2)
>
> D is S-accepted
> iff for every w in D there are i in I intersect D and n>=0 with
>     (L_(D,n))_(w,i)>0.                                       (3.3)
> ```

Proof.  The factor is artinian because it has a finite additive generator
with finite-dimensional endomorphism ring.  Iyama's *tau-Categories I*,
Section 7.2, defines the positive ladder matrices by

```text
theta_0=I,  theta_1=Theta,
theta_n=(Theta theta_(n-1)-T theta_(n-2))_+.
```

See `references/derived/text/iyama-tau-categories-i.txt`, lines 1400--1413.
For a finite artinian translation quiver, Iyama's Proposition XDB says that
strictness is equivalent to dropping the positive-part operation for every
`n`; it also says that `theta_n=0` eventually.  See
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 830--840.
Therefore strictness, together with the absence of (2.1), gives

```text
F_D(u)^(-1)=sum_(n>=0) theta_n u^n in M_D(N[u]),                 (3.4)
```

by multiplying the two sides by `F_D(u)`.

Conversely, the coefficients of a nonnegative polynomial inverse obey the
raw recursion in (3.4), are eventually zero, and (2.3) excludes a
zero-middle pair.  They therefore coincide inductively with Iyama's
positive-part ladders.  XDB gives strictness of the actual factor.

Now suppose D is Q-accepted or S-accepted.  The audited principal-cone proof
already supplies factor strictness and excludes (2.1), so D lies in the core.
On the core, coefficientwise nonnegativity turns

```text
alpha_D^T G_D(1)>0,             G_D(1) beta_D>0                 (3.5)
```

respectively into (3.2) and (3.3).  Conversely, (3.2) or (3.3) gives the
corresponding strict inequality in (3.5); evaluating the polynomial identity
at `u=1` shows that `Phi_D` is invertible with inverse `G_D(1)`.  The ambient
principal-cone theorem then gives Q- or S-acceptance.  ∎

This theorem is stronger structurally than merely rewriting the two
principal inequalities.  Both sides live on the **same** core: transposition
sends `G_D(u)` to `G_D(u)^T`, so membership in (0.3) is transpose invariant.
The remaining asymmetry is entirely the old-wall coverage in (3.2)--(3.3).
It is nevertheless still an OP-strength aggregate problem.

In terms of Proposition 1, (3.1) says coefficientwise that there are at least
as many same-sheet walks as cross-sheet walks, and that the two numbers become
equal in all sufficiently large weighted degrees.  Iyama's `L_(D,n)` are the
positive surviving ladder packets.  The theorem proves their multiplicities;
it does not manufacture a canonical sign-reversing involution on raw walks.

## 4. The three mandatory controls

### 4.1 Hereditary A3: the first mesh cancellation

For the full A3 fork, at the two-arm mesh with `x=4` and `tau x=1`, there
are two ordinary length-two paths from `4` back to `1`.  Hence

```text
(Theta^2)_(1,4)=2,      T_(1,4)=1,
[u^2]G_(1,4)=2-1=1.                                      (4.1)
```

In the double cover, the same-sheet count is `2` and the cross-sheet count
is `1`; one positive ladder packet survives.  This is the smallest local
instance of mesh-relation cancellation.

### 4.2 Hereditary D4: the branching packet coefficient

At the central three-arm mesh `x=8`, `tau x=0`, the corresponding numbers
are

```text
(Theta^2)_(0,8)=3,      T_(0,8)=1,
[u^2]G_(0,8)=3-1=2.                                      (4.2)
```

Equivalently the same/cross double-cover counts are `3` and `1`.  Thus the
lift sees the local branching packet which underlies the alternating-star
slice.  It does not by itself pair the eight support states in the terminal
`2^3` cascade; that is a boundary/support operation, not an unrooted path
cancellation.

### 4.3 Lollipop: finite positive difference of divergent positive series

For the accepted principal set

```text
D=(1,3,5,6),
```

the restricted matrices are

```text
Theta_D = [0 1 0 1; 0 0 1 0; 1 0 0 0; 0 0 1 0],
T_D     = [0 0 1 0; 0 0 0 0; 0 0 0 1; 0 0 0 0].              (4.3)
```

Direct multiplication gives

```text
G_D(u)=
[1+u^3  u+u^4  u^2  u;
 u^2    1+u^3  u    0;
 u      u^2    1    0;
 u^2    u^3    u    1].                                      (4.4)
```

The old projective `1` reaches every column in (4.4), and the old injective
`3` is reached from every row, so this state passes both rooted coverage
tests.  On the other hand the symmetric ghost factor is

```text
det(I-u Theta_D-u^2 T_D)=1-4u^3.                              (4.5)
```

Thus the unsigned double cover contains cycles, its spectral radius at
`u=1` is at least `4^(1/3)>1`, and its ordinary positive Neumann series
diverges there.  Nevertheless the antisymmetric difference (4.4) is a finite
entrywise-positive polynomial.  This is the sharp warning: evaluate only
after packet cancellation.  Ordinary numeric reachability at `u=1` is not
the OP mechanism.

The calculations (4.1)--(4.5) use the committed meshes in
`data/op-invariance/ladder_law_full_verification_v1.json` and are displayed
completely here; no new census claim is being made.

## 5. Why a direct positive Schur/quotient lift is impossible

The two-sheet lift evades two general obstructions by using a character
difference.

> **Proposition 3 (positive Dirichlet Schur no-go).**  Fix `u>0`.  Suppose a
> grounded positive directed network, with arbitrarily many auxiliary states,
> has a nonsingular M-matrix `Z`, and eliminating its auxiliary principal
> block has Schur complement `F_D(u)` on the old vertices.  Then `F_D(u)` is
> itself a nonsingular M-matrix, in particular all its off-diagonal entries
> are nonpositive.

This is the standard closure of nonsingular M-matrices under principal Schur
complements.  It contradicts every pure internal tau shortcut.  In the three
controls one has respectively

```text
A3:       F_(0,5)(u)=u^2,
D4:       F_(0,8)(u)=u^2,
lollipop: F_(0,3)(u)=u^2.                                     (5.1)
```

Therefore no ordinary positive Dirichlet network can have `F_D` as its
effective old-vertex operator.  Proposition 1 works only because `F_D` is an
antisymmetric character factor rather than a positive Schur complement.

There is an even more local obstruction.  Call a **signless local mesh
quotient** a realization in a pointed real cone `C` which sends every
length-two path through a mesh middle to a nonzero vector of `C` and imposes
the mesh relation additively.  At a split mesh with paths `p_1,...,p_r`, the
relation can be normalized in characteristic zero as

```text
lambda_1 p_1+...+lambda_r p_r=0,       lambda_j>0.              (5.2)
```

If their images `v_j` all lie in `C`, then (5.2) and pointedness force every
`v_j=0`.  For `r>=2` this contradicts retention of the nonzero
`r-1`-dimensional mesh quotient.  The two-arm A3 mesh is already the minimal
example; D4 has `r=3`, and the lollipop again has `r=2`.  Hence no local
signless path quotient can model all mesh paths as positive reachability
states.  A sheet character, signed forest, or equivalent packet difference
is unavoidable.

The minimal companion (1.6) shows the same obstruction as an unbalanced sign
cycle: for a paired mesh arrow `tau x -> y -> x`, its old-arrow edges and the
`x -> auxiliary -> tau x` gadget contain one sign inconsistent with switching
all off-diagonals to nonpositive.  Enlarging the gadget cannot evade
Proposition 3 if the final operation remains positive Schur elimination.

## 6. Sheet swap and edge reversal: exact unrooted action, minimal rooted failure

Let `s` exchange the two sheets.  It commutes with `B_D(u)`.  Reversing every
decorated edge transposes `B_D(u)` and sends

```text
G_D(u) -> G_D(u)^T.                                             (6.1)
```

This preserves the vertex support `D`, its OP grade `|D|`, every internal
weight `u^n`, and membership in the strict packet core.  Thus sheet
swap/reversal is an exact symmetry of the **unrooted** packet language.

It does not exchange the rooted languages (3.2)--(3.3).  Reversal changes
the endpoints of a path but leaves its base-vertex label on the old
projective wall; sheet swap changes no base label at all.  The S language is
rooted at the old injective wall instead.

The minimal failure is hereditary A3 with

```text
D={0,1,2}=the three old projectives.
```

Here `T_D=0` and

```text
G_D(u)=[1 0 0; u 1 u; 0 0 1].                                 (6.2)
```

The Q wall is `alpha_D=(1,1,1)`, so every column is covered.  The S wall is
`beta_D=0`, so no column can be covered: this `D` is Q-accepted and not
S-accepted.  A sheet swap and edge reversal which retains `D` cannot change
an empty old-injective wall into a nonempty one.

Nor can this be repaired on A3 by one fixed base-vertex anti-automorphism.
The old-projective induced arrow diagram is the source fork

```text
1 -> 0,       1 -> 2,
```

whereas the old-injective induced diagram is also the source fork

```text
4 -> 3,       4 -> 5.
```

An arrow-reversing map from the first would require a sink fork on the second.
Hence no wall-swapping anti-automorphism of the decorated mesh exists.  This
is the path-language version of the known support-level surplus
`{0,1,2}` versus `{3,4,5}`: the repair must change several vertices at once.

Even the full ambient Nakayama pairing is not coefficientwise fixed in the
internal ladder degree.  For example in full A3, with `nu(0)=3`,

```text
row_0 G(u)=(1,0,0,u^2,u,0),
col_3 G(u)=(u^2,0,0,1,u,0)^T.                                 (6.3)
```

They agree at `u=1` and are related by degree reversal, not by a
weight-preserving edge reversal.  Invertible-ladder/Nakayama reversal may
therefore be useful inside a complete packet, but it still has to repair the
old-wall support after deletion.  The alternating-star terminal cascade is
exactly the kind of state-dependent boundary move absent from (6.1).

## 7. Campaign consequence

The signed-Eulerian route now has a concrete positive state space:

1. use the nonnegative decorated-arrow double cover (1.4);
2. cancel same/cross walks coefficientwise into Iyama's finite positive
   ladder packets (3.1);
3. impose old-projective or old-injective coverage (3.2)--(3.3).

The next missing theorem is no longer “make all tau edges positive.”  That is
impossible in the direct Schur/local-quotient senses of section 5.  It is a
**rooted boundary activity conservation law on the common strict packet
core**.  Such a law must change support state-dependently, pass the A3
three-vertex jump, reproduce the D4 `2^3` terminal cascade, and handle the
lollipop's cancellation of infinite same/cross walk families before
specializing `u=1`.

This remaining conservation law is still OP-strength.  No general OP theorem
or counterexample is claimed here.

## Proposed ledger changes

None without owner instruction.  If later recorded, Propositions 1 and 3 and
Theorem 2 are `proved/agent`.  Record the two-sheet/arrow lift and the common
strict packet core as a genuine mechanism; record sheet-reversal/root-wall
failure and the M-matrix/local-cone statements as route obstructions.  Leave
the rooted boundary activity conservation law and general OP open.
