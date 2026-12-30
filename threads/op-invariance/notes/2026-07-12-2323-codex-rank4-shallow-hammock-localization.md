Date: 2026-07-12 23:23 JST
Agent: codex
Type: proof

# Rank four from the bottom: shallow localization, the first simple-hammock sector, and the exact deep Euler residue

## 0. Outcome

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field, let `J=rad A`, and use right modules.  This note
does **not** prove the rank-four coefficient identity.  It proves three
universal pieces which isolate its first genuinely new part.

1. **Shallow localization.**  Rank-four closed classes all of whose members
   are annihilated by `J^2` have equal Q- and S-counts.  They are literally
   the rank-four classes of `A/J^2`, so the radical-square-zero OP theorem
   applies.
2. **The first simple-anchored hammock sector.**  If `U` is uniserial of
   length three, its quotient chain plus one new simple gives `v-1`
   quotient-closed rank-four classes, while its submodule chain plus one new
   simple gives `v-1` submodule-closed classes.  Summed over `U`, this is the
   common contribution

   ```text
   U_3 (v-1).                                                   (0.1)
   ```

3. **At most two deep objects and an exact Euler formula.**  Call an
   indecomposable `deep` if `MJ^2 != 0`.  Every rank-four closed class has at
   most two deep members.  Consequently the whole remaining deep sector on
   either side is exactly

   ```text
   D_* = I_* - P_* ,                 * in {Q,S},                 (0.2)
   ```

   where `I_*` counts incidences (deep object, rank-four closed class) and
   `P_*` counts closed rank-four packets containing a pair of deep objects.
   Formula (0.2), refined in section 4 to principal closures and one-step
   extensions, is direct-sum safe.

The equality `I_Q-P_Q=I_S-P_S` is the remaining deep rank-four target, not a
proved reduction.  Its merit is that it places the old “straight chains
versus staggered hooks” gap exactly: principal deep packets contribute to
`I`, while pairs of straight chains contribute to both `I` and the Euler
correction `P`.

On the six required controls, (1) and (2) account for every rank-four class
except one class on each side of the lollipop.  The last pair is the two
boundaries of one pushout diamond: the Q packet is the staggered hook and the
S packet is a straight uniserial chain with a second arm.

## 1. Direct-sum-safe simple anchoring

For a set `X` of indecomposables write

```text
cl_Q(X)=ind Fac(add X),             cl_S(X)=ind Sub(add X).
```

The following elementary fact is useful at every bottom rank.

### Lemma 1.1 (a simple is inert away from the simple targets)

If `C` is quotient-closed and `T` is simple, then `C union {T}` is
quotient-closed.  Dually, adjoining a simple to a submodule-closed class
preserves submodule-closedness.

#### Proof

Let `Y` be nonsimple indecomposable.  Every map `T -> Y` has image in
`rad Y`: otherwise a simple submodule survives in the top and splits off,
contrary to indecomposability.  If the trace from `C union {T}` covers `Y`,
then

```text
Tr_C(Y)+rad Y=Y.
```

Nakayama gives `Tr_C(Y)=Y`, so `Y` was already forced by `C`.  Simple
targets cause no problem except for the newly adjoined `T` itself.  This
uses the sum of **all** Hom images and hence quotients of arbitrary direct
sums, not single-member quotients.

The S statement follows by duality.  Directly, every map from a nonsimple
indecomposable `Y` to a simple kills `rad Y`.  A nonzero joint kernel for the
old targets is a nonzero submodule and meets `soc Y`, which is contained in
`rad Y`; adjoining simple targets therefore cannot make that joint kernel
zero.  QED.

More generally, separating the nonsimple members `X` from the simple
members gives the exact Boolean factorization

```text
C=X disjoint-union T is Q-closed
iff X is closed against nonsimple targets and
    T contains every simple occurring in top(X).                 (1.1)
```

The dual statement uses `soc(X)`.  Formula (1.1) is only an organization of
the problem: the nonsimple closure still contains the hard direct-sum trace
conditions.

## 2. The shallow rank-four sector is already balanced

Put `B=A/J^2`, and identify `mod B` with the full subcategory of `mod A`
annihilated by `J^2`.  Inflation preserves indecomposability.  If every
member of `C` is a `B`-module, then every quotient and every submodule of a
finite direct sum of members of `C` is again annihilated by `J^2`; moreover
the A- and B-Hom spaces are identical.  Therefore

```text
C is Q-closed in mod A  iff C is Q-closed in mod B,
C is S-closed in mod A  iff C is S-closed in mod B.              (2.1)
```

Since `B` is a factor algebra of a representation-finite algebra, it is
representation-finite.  The radical-square-zero theorem gives

```text
R_Q(B;q)=R_S(B;q)=P_W(q)/(1+q)^v
```

for the Weyl group of its separated Dynkin graph.  I rechecked the
load-bearing point of that theorem for this use: its top-coverage test uses
the trace of the whole direct sum, and the separated-graph comparison keeps
that entire trace subspace, not just individual quotients.  Taking the
coefficient of `q^4` in (2.1) proves:

> **Theorem 2.2 (shallow rank-four equality).**  The numbers of Q- and
> S-closed four-sets contained in `ind(A/J^2)` are equal for every
> representation-finite `A` over an algebraically closed field.

This is a proper universal slice of rank four.  It contains all the
three-peak, fan-completion, and Loewy-two junction packets from the archived
rank-four attempt, including all direct-sum generation among them.

## 3. The first simple-anchored hammock sector

Let `U` be a uniserial module of length three.  Write

```text
Q_3(U)={U, U/soc U, top U},
S_3(U)={U, rad U, soc U}.                                (3.1)
```

The rank-three theorem says that these are respectively Q- and S-closed.
For completeness, I rechecked its direct-sum point.  In the Q case, the top
image of any map `U/soc U -> Y` is already the top image of the composite
`U -> U/soc U -> Y`; the simple source is inert by Lemma 1.1.  Thus a new
target would have to be generated by copies of the single serial source
`U`.  If it needed two independent top lines, the two repeated length-two
arms give the standard affine/Kronecker layer family, contradicting
representation-finiteness; with one top line, one summand already maps
epimorphically by Nakayama, and the target is one of the three uniserial
quotients in (3.1).  This is precisely the multiplicity-free type-A line
argument in the independently audited rank-three proof.  The S argument is
dual.

By Lemma 1.1, for every simple `T` not isomorphic to `top U`,

```text
Q_3(U) union {T}                                             (3.2)
```

is Q-closed.  There are `v-1` choices.  Dually, for every simple `T` not
isomorphic to `soc U`, `S_3(U) union {T}` is S-closed, again with `v-1`
choices.  Different pairs `(U,T)` give different packets because `U` is the
unique length-three member.  Hence:

> **Theorem 3.1 (uniserial spectator equality).**  The Q and S rank-four
> sectors consisting of a uniserial length-three chain and one additional
> simple both have cardinality `U_3(v-1)`.

This has a literal Iyama-ladder interpretation.  In
Osamu Iyama, *The relationship between homological properties and
representation theoretic realization of artin algebras*, local TeX
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 414--419,
the operators `theta_n^+` resolve `rad^n(-,X)`.  At a simple endpoint `X`,
the packet (3.1) is the first serial depth-two characteristic of this
simple-anchored hammock; the opposite ladder gives the socle chain.  The
Green/additive-function identity is at lines 882--893.  Thus (3.2) is a
genuine first hammock-depth contribution, not merely a path count.

The same source also shows why this does not automatically settle the next
sector.  Scalar Hom lengths are mesh-additive, but a junction asks whether
several Hom-image **subspaces** jointly cover a top.  The staggered hook is
exactly where this subspace state first matters.

## 4. At most two deep members and the exact incidence formula

Let

```text
E={M in ind A : MJ^2 != 0}.
```

### Lemma 4.1 (three-slot forcing)

If `M in E`, then `cl_Q(M)` contains, besides `M`, a shallow nonsimple
indecomposable `N` and a simple `S`.  Dually, `cl_S(M)` contains a shallow
nonsimple indecomposable and a simple.

#### Proof

The module `M/MJ^2` has nonzero radical `MJ/MJ^2`; otherwise
`MJ=MJ^2`, and nilpotence of `J` would force `MJ=0`, contradicting
`MJ^2 != 0`.  Hence some indecomposable summand `N` of `M/MJ^2` is
nonsimple.  Projection onto that summand makes `N` a proper quotient of
`M`, and `NJ^2=0`.  Any simple quotient `S` of `N` is also a quotient of
`M`.  Thus `M,N,S` are three distinct members of `cl_Q(M)`.

Apply this argument to `DM` over `A^op` and dualize to obtain the S
statement.  QED.

It follows immediately that a closed four-set contains at most two members
of `E`: one deep member already forces a distinct shallow nonsimple and a
simple, leaving only one slot.

For `*=Q,S`, let `L_*^(4)` be the closed four-sets and put

```text
D_* = #{C in L_*^(4) : C intersect E != empty},
I_* = #{(M,C) : M in E, C in L_*^(4), M in C},
P_* = #{{M,N} subset E : |cl_*({M,N})|=4}.                    (4.1)
```

Every two-deep closed four-set contributes `2` to `I_*` and `1` to `P_*`;
every one-deep set contributes `1` and `0`.  Conversely, if a pair of deep
objects has closure of size four, that closure is the unique four-set
containing the pair.  Lemma 4.1 shows that no pair can sit in a closed set
of size below four.  Therefore

```text
D_*=I_*-P_*.                                                   (4.2)
```

There is a completely local form.  Put `p_*(M)=cl_*({M})` and

```text
e_*(M)=#{x notin p_*(M) : p_*(M) union {x} is *-closed}.
```

Lemma 4.1 gives `|p_*(M)|>=3`, and hence

```text
I_* = #{M in E: |p_*(M)|=4}
      + sum_{M in E, |p_*(M)|=3} e_*(M),                       (4.3)

D_* = #{deep principal four-packets}
      + #{one-step completions of deep principal triples}
      - #{closed deep pairs}.                                  (4.4)
```

Equations (4.2)--(4.4) use the actual `Fac(add -)` and `Sub(add -)`
closures.  In particular, `e_*(M)` is a trace/joint-kernel test against all
outside indecomposables, not a list of single-object quotients or
submodules.

This is the useful Euler shape of the missing identity:

```text
I_Q-P_Q ?= I_S-P_S.                                            (4.5)
```

But (4.5) is precisely the remaining deep rank-four statement after
Theorems 2.2 and 3.1; asserting it without a characteristic/pushout proof
would be target-strength circularity.

## 5. Six controls and the staggered lollipop residue

The following is a targeted sanity check, not a census.  The shallow column
is the `q^4` coefficient for `A/J^2`; `U_3(v-1)` is Theorem 3.1.  The last
column is what remains on the two sides.

| algebra | `v` | rank four Q/S | shallow | `U_3(v-1)` | residual Q/S |
|---|---:|---:|---:|---:|---:|
| hereditary `A3` fork | 3 | 5 / 5 | 5 | 0 | 0 / 0 |
| outward hereditary `D4` | 4 | 23 / 23 | 23 | 0 | 0 / 0 |
| lollipop `ax=x^3=0` | 2 | 4 / 4 | 2 | 1 | 1 / 1 |
| crossing `ad=bc=0` | 5 | 51 / 51 | 43 | 8 | 0 / 0 |
| loop with two exits | 3 | 13 / 13 | 13 | 0 | 0 / 0 |
| commutative square | 4 | 25 / 25 | 25 | 0 | 0 / 0 |

Here the first, second, and fifth algebras already have radical square zero.
For the lollipop, `A/J^2` has rank-four coefficient `2`; its one uniserial
length-three module is the `x`-string.  For crossing, killing the two live
length-two paths gives shallow coefficient `43`, while the two live paths
give `U_3=2` and hence `2(5-1)=8`.  For the commutative square, the relation
prevents either arm from being a uniserial length-three module; its
radical-square-zero quotient has coefficient `25`.  These values are also
read directly from the already stored exact profiles and minimal-ideal
quotients; no new census scope is used.

The one lollipop residue makes the old staggered/straight issue completely
visible.  With the notation of
`2026-07-11-1925-lollipop-leaf-boundary-rotation.md`, the residual packets
are

```text
Q: {I_2, S_1, P_2^B, S_2},
S: {P_1, P_2, P_2^B, S_2}.                                  (5.1)
```

The Q packet is the staggered hook: `I_2/soc I_2` decomposes into the simple
`S_1` and the two-layer `P_2^B`.  The S packet is the straight length-three
`x`-chain `S_2 subset P_2^B subset P_2` with the second arm `P_1`.

They are the two boundaries of the pushout exact sequence

```text
0 -> S_2 -> P_1 direct-sum P_2 -> I_2 -> 0,                    (5.2)
```

where the first map uses the two socle embeddings.  In the pushout,
quotienting by the `P_2` arm gives `P_1/S_2=S_1`, and quotienting by the
`P_1` arm gives `P_2/S_2=P_2^B`.  Thus (5.2) converts the straight
submodule fork into the decomposable maximal quotient of the staggered
hook.  The exact Horn rules in the cited note confirm closure under direct
sums; inspecting those rules independently, no premise contained in either
set in (5.1) forces an outside module.

This suggests a concrete continuation: organize the tight deep packets as
boundaries of Iyama/Nakayama ladders with decomposable middle terms and prove
that their Euler count `I-P` is preserved along the characteristic.  The
`D4` stem-fork control shows why the Euler correction is essential.  Take

```text
0 -> 1 -> 2,              1 -> 3.
```

There are two length-three uniserials `U_2,U_3`, with common length-two top
quotient `V=(0->1)` and common top `S_0`.  Each quotient chain has the three
other simples as spectators, giving six one-deep packets.  In addition
`{U_2,U_3,V,S_0}` is a closed two-deep packet.  Thus the Q incidence count is
`6+2=8`, the pair correction is `1`, and `D_Q=7`.  On the S side the two
uniserials again give six simple-spectator packets.  The remaining packet is

```text
{P_0, rad P_0, S_2, S_3},
```

the principal submodule fork of the projective `P_0`; it has one deep
member.  Hence `I_S=7,P_S=0`, again giving `D_S=7`.  All assertions here are
read directly from the submodule/quotient lattices of these hereditary
thin representations.  A vertex-by-vertex hammock matching is therefore
false, but an Euler/ladder conservation law remains viable.

## Proposed ledger changes

None without owner instruction.  If recorded later:

- Theorem 2.2, Theorem 3.1, Lemma 4.1, and formulas (4.2)--(4.4) are
  `proved/agent` over an algebraically closed field.
- The rank-four identity remains open.  Record (4.5) as the exact tight-deep
  Euler residue, explicitly target-strength until an independent
  Nakayama-ladder or pushout proof is supplied.
