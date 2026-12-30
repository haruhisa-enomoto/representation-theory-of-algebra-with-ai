Date: 2026-07-13 06:21 JST
Agent: codex
Type: correction

# Acyclic Iyama route: affine toggle factorization, and a wall-free Nakayama-rail obstruction

## 0. Outcome

I tested the strongest direct ways in which Iyama's Euler/toppling and
Nakayama-pair machinery might turn the acyclic principal-cone criterion into
graded OP.  The result is a useful structural theorem and a sharper route
correction, but not an acyclic OP proof.

Let `A` be basic representation-finite over an algebraically closed field,
use right modules, and suppose the **AR arrow quiver** (not merely the Gabriel
quiver of `A`) is acyclic.  Write

```text
Phi=I-Theta^++Tau^+,       G=Phi^(-1),
Phi^T h=alpha=1_P,         Phi h=beta=1_I.
```

The genuine advances are:

1. the two triangular old-wall tests admit canonical affine Coxeter/toppling
   factorizations

   ```text
   T_Q(x)=h-G^T x,                 T_S(z)=h-Gz;                 (0.1)
   ```

   these are products of the local two-choice toggles in forward and reverse
   topological order;
2. Green propagation gives a canonical **rank-expanding opposite-side
   envelope**: for positive `x` supported on `D`, the support of `G^T x` has
   submodule-closed complement; dually the support of `Gz` has
   quotient-closed complement;
3. neither construction is rank preserving, even on a common strict
   principal cell of hereditary `A_3`;
4. more decisively, full-support Nakayama reflection already fails on the
   real, acyclic crossing AR quiver.  A reflected three-vertex packet has an
   intrinsically strict factor with empty factor translation, but contains
   neither original projective nor original injective vertices.  Both
   old-wall solve vectors are therefore zero.

Thus acyclicity and strict-factor restriction do **not** repair the bare
Iyama rail flip.  The missing operation is a state-dependent coupled packet
move carrying the original-wall marking; its first compulsory example is the
fixed-rank `A_3` cascade

```text
{0,1,2} -> {0,2,4} -> {0,3,4} -> {3,4,5}.                     (0.2)
```

Iyama's papers supply each invertible rail, but not the simultaneous gluing
of overlapping rails required by (0.2) and the `D_4` Boolean cascade.  A
general such packet-gluing statement would still be OP-strength and is not
claimed here.

## 1. Exact source scope

The source passages used are:

- Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*, local TeX
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`:
  `phi^pm`, additive functions, and ladder recursion at lines 403--419;
  Nakayama pairs and the `eta` recursion at lines 421--445; translation-quiver
  incidence and admissibility at lines 817--840; strict Green/Hom functions
  at lines 882--896; the artin-algebra Nakayama-pair endpoints at lines
  701--705; factor rejection tests at lines 1296--1323.
- Iyama, *tau-Categories I: Ladders*, searchable extraction
  `references/derived/text/iyama-tau-categories-i.txt`: invertible ladders
  and their reversed radical layers at lines 1107--1169; the recursion and
  essentiality equations at lines 1365--1398; one-sided strictness implying
  strictness at lines 1454--1479.
- Iyama, *tau-Categories II: Nakayama Pairs and Rejective Subcategories*,
  `references/derived/text/iyama-tau-categories-II.txt`: the two rail supports
  `s^-(A),s^+(B)` and their cardinality-preserving translation bijection at
  lines 499--553; the numerical Nakayama test at lines 2126--2161; the two
  essential-ladder rejection tests at lines 2174--2253.
- Iyama, *Rejective subcategories of artin algebras and orders*, local TeX
  `references/items/arxiv/math-0311281v1/source/CHAIN.tex`: right/left
  rejectivity and the quotient/submodule-closed dictionary, with full trace
  from direct sums, at lines 519--538.

These sources establish the one-sided oracles and the individual ladder
reflection.  None states, nor proves in its arguments, a fixed-cardinality
equidistribution over all vertex subsets.

## 2. Affine topological-toggle theorem

Choose a topological order of the AR arrow quiver.  Every predecessor of a
vertex precedes it.  If `x` is nonprojective, every mesh has arrows

```text
tau x -> y -> x,
```

so `tau x` also precedes `x`.  Hence `Phi` is unit upper triangular in this
order.  In particular every ambient principal block is nonsingular; the
acyclic principal-cone criterion becomes a sign test without a determinant
qualification.

Extend the Q principal solution on `D` by zero outside `D`.  It is the unique
vector `x=x(D)` satisfying

```text
x_i=0                                  (i notin D),
(Phi^T x)_i=alpha_i and x_i>0          (i in D).                (2.1)
```

For a vertex `i`, the two triangular candidates, with all earlier coordinates
fixed, are `0` and

```text
alpha_i-sum_(j<i) Phi_(j,i)x_j.
```

Define the affine local Q toggle by swapping them:

```text
(t_i^Q x)_i=alpha_i-(Phi^T x)_i,       other coordinates fixed. (2.2)
```

Apply these toggles in increasing topological order.  If `y` is the final
vector, then at the moment coordinate `i` is changed all earlier coordinates
already have their final values.  Thus

```text
y_i+sum_(j<i)Phi_(j,i)y_j=alpha_i-x_i.
```

Equivalently,

```text
Phi^T y=alpha-x,
y=Phi^(-T)(alpha-x)=h-G^T x.                                    (2.3)
```

The dual S state is the unique zero extension satisfying

```text
z_i=0                                  (i notin D),
(Phi z)_i=beta_i and z_i>0             (i in D).                (2.4)
```

The local toggle is `(t_i^S z)_i=beta_i-(Phi z)_i`.  Applying it
in decreasing topological order gives

```text
Phi w=beta-z,
w=h-Gz.                                                        (2.5)
```

This proves (0.1).  It is the exact simultaneous affine version of the
Euler/toppling suggestion: each local move swaps the deleted and retained
triangular branch at one coordinate.

### Why the factorization is not the missing bijection

On the hereditary `A_3` fork, in the repository labels,

```text
Phi = [ 1  0  0  0 -1  1 ]       G = [ 1 0 0 1 1 0 ]
      [-1  1 -1  0  1  0 ]           [ 1 1 1 0 1 0 ]
      [ 0  0  1  1 -1  0 ]           [ 0 0 1 0 1 1 ]
      [ 0  0  0  1  0  0 ]           [ 0 0 0 1 0 0 ]
      [ 0  0  0 -1  1 -1 ]           [ 0 0 0 1 1 1 ]
      [ 0  0  0  0  0  1 ],          [ 0 0 0 0 0 1 ],

h=(2,1,2,1,3,1)^T.
```

Take `D={0,4}`.  Its block is

```text
Phi_D=[1 -1; 0 1],
```

and both Q and S solve vectors are `(1,1)`.  Thus this is already a common
Q/S cell, and its factor is strict.  The extended Q vector is
`x=e_0+e_4`, but (2.3) gives

```text
h-G^T x=(1,1,2,-1,1,0)^T.                                    (2.6)
```

The sweep leaves the nonnegative cone and its positive support has size four,
not two.  A Nakayama permutation can only permute these coordinates: it
cannot remove the negative entry or restore the support grade.  Therefore
ordinary topological Coxeter sweeping fails even after restricting to the
common strict locus.

This is stronger than observing that Q and S differ pointwise.  It tests the
canonical simultaneous product of all local Euler toggles and shows exactly
where positivity/grade is lost.

## 3. What the Green operator does give

There is a clean one-sided survivor.

> **Green orthogonal-envelope lemma.**  For any set `U` of indecomposables,
> put
>
> ```text
> U^up   ={Y : Hom_A(X,Y)!=0 for some X in U},
> U^down ={Y : Hom_A(Y,X)!=0 for some X in U}.
> ```
>
> Then `ind A-U^up` is submodule-closed and
> `ind A-U^down` is quotient-closed.  If `c` is any positive vector with
> support `U`, then
>
> ```text
> supp(G^T c)=U^up,                 supp(Gc)=U^down.             (3.1)
> ```

Proof.  If `Y` is in the complement of `U^up` and `Z -> Y` is a
monomorphism, any nonzero map `X -> Z`, `X in U`, remains nonzero after
composition with the monomorphism.  Hence no such map exists and `Z` is also
in the complement.  This proves submodule closure.  The quotient statement
is dual: composition of a nonzero map out of a quotient with its epimorphism
is nonzero.  Finally Iyama's strict Green formula identifies
`G_(X,Y)` with the positive Hom length.  Since `G>=0` and every coordinate
of `c` on `U` is positive, (3.1) follows without cancellation.  QED.

Consequently a Q cell with positive vector `x(D)` has a canonical decorated
S envelope `G^T x(D)`, and dually for S.  The vector map is injective because
`G` is invertible, but forgetting its weights and retaining only the support
is highly many-to-one and enlarges the grade.  For the `A_3` state in (2.6),

```text
G^T(e_0+e_4)=(1,0,0,2,2,1)^T,
```

whose S-accepted support is `{0,3,4,5}`, of size four.  Thus the Green
operator supplies a faithful **decorated** transport, not graded OP.  The
support map is already noninjective on this control: the two Q cells

```text
D={0,2},       x=(1,1),        G^T x=(1,0,1,1,2,1),
D={0,2,4},     x=(1,1,2),      G^T x=(1,0,1,3,4,3)
```

have the same envelope support `{0,2,3,4,5}`.  Such fibres after forgetting
the Hom weights are precisely where a packet cancellation would have to act.

## 4. Acyclic full-rail Nakayama reflection is false

The earlier lollipop obstruction left open the possibility that acyclicity
would make complete Nakayama rails compatible with the old walls.  It does
not.

The stored `crossing` mesh is the QPA-extracted AR mesh of the acyclic gentle
crossing algebra.  The updated permanent verifier computes the following
topological order of the **13-vertex AR arrow quiver**:

```text
3,4,0,9,2,10,1,8,11,12,5,6,7.                                (4.1)
```

Thus this is not merely a claim about the Gabriel quiver of the algebra.

The injective-start Nakayama pair `1 -> 9` has `eta` ladder

```text
11 -> 8 -> 9 -> 0
```

and Iyama's equal-cardinality rails are

```text
s^-(1)={0,1,10},                    s^+(9)={8,9,11}.             (4.2)
```

On the left rail, in the displayed order,

```text
Phi_(s-)=[1  0 -1; 0 1 0; 0 -1 1],
Q solve=(1,2,1),                    S solve=(1,1,1).             (4.3)
```

Hence `s^-(1)` is accepted by both sides.  On the reflected rail,

```text
Phi_(s+)=[1  0 -1; -1 1 0; 0 0 1],
Phi_(s+)^(-1)=[1 0 1; 1 1 1; 0 0 1].                           (4.4)
```

All three ambient translates leave the packet:

```text
tau(8)=0,               tau(9)=3,               tau(11)=10.
```

Therefore the factor translation on `s^+(9)` is empty.  Every surviving
vertex is factor-projective (and factor-injective), so this finite factor
`tau`-category is strict.  Nevertheless the packet contains no **original**
projective and no original injective.  Hence

```text
alpha_(s+)=0=beta_(s+),
Q solve=(0,0,0),                    S solve=(0,0,0),             (4.5)
```

and neither side accepts it.

This distinguishes the two issues cleanly:

- (4.4) and the empty factor translation certify intrinsic factor
  strictness;
- (4.5) fails solely because Iyama's rail reflection has moved the packet
  off both **old ambient walls**.

Thus acyclicity, Nakayama pairing, and common strict-factor machinery do not
prove even this individual rail transport, let alone its graded aggregate.
The second crossing pair `2 -> 10` gives the same phenomenon.

## 5. Exact remaining packet requirement

The failure is not evidence against OP: the crossing profile is symmetric,
and the rail in (4.2) is only one proposed pointwise transport.  What it rules
out is the proof rule

```text
replace every completed s^-(A) rail independently by s^+(nak^-(A)).
```

Already in hereditary `A_3`, the rank-three Q-only state `{0,1,2}` has no
one-pivot S-only neighbour.  It reaches `{3,4,5}` only through the
fixed-rank cascade (0.2), whose middle states enter and leave overlapping
ladder supports.  In `D_4`, three such supports overlap at the central mesh
and the saturated state must discharge the whole `2^3` packet.  These are the
first local moves a viable Eulerian proof must reproduce.

The sharply weaker missing construction is therefore a **local coupled
characteristic packet** which:

1. retains the old-projective/old-injective incidences after every clipped
   factor operation;
2. permits auxiliary common or non-surplus cells, as in (0.2);
3. has zero net boundary except for the Q/S surplus at a fixed cardinality;
4. composes when several Nakayama rails overlap.

Constructing such packets uniformly for every AR mesh would imply acyclic OP
and is not a proved reduction.  Iyama's individual invertible-ladder and
two-sided rejective confluence theorems do not supply item 4.  This is the
precise point at which the literature machinery stops.

## 6. Permanent verification and audit

The pre-existing Nakayama-support verifier was extended, rather than copied:

```text
experiments/op-invariance/nakayama_support_reflection_controls.py
data/op-invariance/nakayama_support_reflection_controls.json
results/op-invariance/nakayama_support_reflection_controls.md.
```

Exact command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/nakayama_support_reflection_controls.py
```

It now checks the AR-arrow topological order, computes every `eta` rail in
the four fixed controls, records every principal block and exact solve, and
asserts the empty factor translation and zero old-wall vectors for the first
crossing failure.  The script compiles and the rerun passes.

Adversarial checks:

- closure semantics enter through the independently audited principal-cone
  criterion, hence use traces from direct sums rather than single-object
  quotients;
- the crossing certificate concerns the actual AR arrow quiver;
- intrinsic strictness and relative old-wall coverage are separated;
- no pointwise failure is called an OP counterexample;
- the uniform coupled-packet statement is explicitly left open and
  class-target-strength.

## Proposed ledger changes

None without owner instruction.  If this route is later recorded, enter the
affine toggle factorization and Green orthogonal-envelope lemma as
`proved/agent`; record full-support Nakayama reflection as refuted already in
acyclic AR scope by the crossing certificate; and leave simultaneous
fixed-rank packet gluing open.
