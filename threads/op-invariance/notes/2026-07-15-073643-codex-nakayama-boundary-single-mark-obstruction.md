Date: 2026-07-15T07:36:43+09:00
Agent: codex
Type: counterexample
Strand: marked-ideal-factors
Campaign: universal-op-algebraically-closed
Related strands: factor-tau-ladders, cumulative-refinement, op-induction

# Strict Nakayama pairs do not transport the mandatory boundary marks

## Verdict

Strictness of a finite tau-category does **not** imply that Nakayama pairs
give a bijection

```text
S+(C_B)  <-->  S-(C_B).
```

The obstruction already occurs in the hereditary inward-A3 control, after
killing all three ambient projectives.  The resulting factor is strict, but

```text
S+(C_B)={4},             S-(C_B)={3,5},
```

and in fact it has no genuine Nakayama pairs at all.  Relative to the marked
old/shell walls, this same packet has

```text
sigma_B^+={1},           sigma_B^-=empty.
```

Thus even a single mandatory plus mark cannot be transported packetwise by
Nakayama pairing.  This does not refute the aggregate marked-polynomial
identity, nor does it make the OP-equivalent marked formulation useless: it
rules out one particular mechanism and forces any successful use of that
formulation to allow cross-packet compensation or a more global incidence
argument.

## 1. What Iyama's results actually supply

Iyama defines a Nakayama pair by an invertible ladder, and its two rail
supports are paired away from the endpoints by translation
(`references/derived/text/iyama-tau-categories-ii.txt:500--538`).  This does
not say that every strict boundary defect is an endpoint of such a pair.

The distinction is explicit in the source:

- `S+` and `S-` are the objects where the positive boundary is not epic and
  the negative boundary is not monic; strictness says only
  `S+ subset ind_1^+` and `S- subset ind_1^-`
  (`iyama-tau-categories-ii.txt:1426--1436`).
- The existence of a Nakayama-pair bijection on the **entire** intrinsic
  minus and plus walls is an extra part of the definition of *orderlike*,
  together with a rail-cover condition
  (`iyama-tau-categories-ii.txt:721--733`).  Orderlike implies strict, not
  conversely (`iyama-tau-categories-ii.txt:734--748`).
- Numerically, a positive terminal recurrence is not enough.  Iyama 8.1
  additionally requires every preterminal `Y_i` to be supported outside the
  intrinsic plus wall (`iyama-tau-categories-ii.txt:2126--2161`).

The last condition matters essentially in the example below.

## 2. Structural A3 factor

Use the stored hereditary inward-A3 mesh with

```text
tau(3)=2,  tau(4)=1,  tau(5)=0
```

and arrows

```text
1->0, 1->2, 4->3, 0->4, 2->4, 4->5.
```

Kill the packet

```text
B={0,1,2}.
```

The additive ideal factor has indecomposables `{3,4,5}` and is the path
category of the fork

```text
3 <- 4 -> 5.
```

There are no nonzero paths of length two.  Directly from the minimal positive
and negative boundary complexes, all three objects have `tau^+=0=tau^-`.
Consequently every vertex lies on both intrinsic walls `ind_1^+` and
`ind_1^-`.

The positive boundaries are

```text
mu_3^+ : 4 -> 3,       mu_4^+ : 0 -> 4,
mu_5^+ : 4 -> 5.
```

The first and third maps are categorical epimorphisms: the sink vertices
`3` and `5` have no nonidentity maps out, so precomposition is injective on
every Hom space.  The zero map into `4` is not epic.  Hence

```text
S+(C_B)={4}.
```

Dually, the negative boundaries are

```text
mu_3^- : 3 -> 0,       mu_4^- : 4 -> 3+5,
mu_5^- : 5 -> 0.
```

The two zero maps are not monic.  The fork map from `4` is monic, because the
only nonzero map from an indecomposable into `4` is a scalar multiple of its
identity.  Thus

```text
S-(C_B)={3,5}.
```

These inclusions in the intrinsic walls certify strictness by Iyama's
definition.  They also show the stronger wall lemma concretely: `{4}` is the
unique minimal weak generator, while `{3,5}` is the unique minimal weak
cogenerator.  In particular, cardinality alone already forbids an
`S+`--`S-` bijection.

## 3. There is not even a hidden Nakayama pair

For completeness, apply the numerical criterion of Iyama 8.1.  Since factor
translation is zero, the recurrence from `A=4` is

```text
Y_0=theta^-(4)=3+5,
Y_1=theta^+(3+5)-4=4,
Y_2=theta^+(4)=0.
```

It is tempting to read this as a distance-one pair `(4,4)`.  That is
incorrect: for distance one, 8.1 requires `Y_0` to lie in
`N(ind C_B - ind_1^+ C_B)`.  Here `Y_0=3+5` is entirely on the intrinsic plus
wall, so the recurrence fails the wall-avoidance condition.  Starting from
`3` or `5` gives `Y_0=0` and then a negative coefficient, so neither start
produces a pair.  These are all indecomposables; therefore

```text
C_B has no Nakayama pairs.
```

This factor is strict but not orderlike.  It is therefore a direct
source-compatible obstruction, rather than merely a failure of a guessed
formula for pairing the endpoints.

## 4. Old-versus-shell marking

All ambient projectives are killed, so the surviving old plus wall is empty.
The three plus shells are

```text
label 0 -> tau^-1(0)=5,
label 1 -> tau^-1(1)=4,
label 2 -> tau^-1(2)=3.
```

Only the shell at label `1` contains the mandatory positive boundary object
`4`, giving

```text
sigma_B^+={1}.
```

On the minus side, all surviving objects `{3,4,5}` are ambient injectives and
hence old-wall objects.  The killed packet contains only ambient projectives,
so it supplies no minus shells.  Both members of `S-` are already old, giving

```text
sigma_B^-=empty.
```

Both full marked walls are admissible.  Nevertheless this rank-three packet
contributes `q^3 t` on the plus side and `q^3` on the minus side.  Notice also
that the plus-mandatory object `4` becomes an old minus-wall object but is not
minus-mandatory; the two minus-mandatory objects are different old-wall
vertices.  Nakayama pairing therefore cannot preserve either the boundary
set or its old/shell status.

The existing cumulative A3 computation finds equality only after aggregating
over all packets, so this witness locates where compensation must occur: not
inside a fixed factor, but between distinct packets (or through an equivalent
global signed-incidence mechanism).

## 5. Permanent certificate

The structural assertions are rechecked in

```text
experiments/op-invariance/nakayama_boundary_bijection_a3_obstruction.py
```

with paired artifacts

```text
data/op-invariance/nakayama_boundary_bijection_a3_obstruction.json
results/op-invariance/nakayama_boundary_bijection_a3_obstruction.md
```

using

```text
uv run python experiments/op-invariance/nakayama_boundary_bijection_a3_obstruction.py
```

The verifier computes categorical epicity and monicity on every Hom space,
minimal weak generators and cogenerators, the numerical `Y_i` recurrence with
Iyama's wall-avoidance test, and the old/shell mark sets.

## Proposed ledger changes

- Record as `refuted` the proposed implication that strict finite
  tau-categories admit a Nakayama-pair bijection `S+ <--> S-`; strictness is
  weaker than orderlikeness.
- Record the hereditary inward-A3 packet `B={0,1,2}` as a certified
  single-mandatory-mark obstruction: `S+={4}`, `S-={3,5}`,
  `sigma_B^+={1}`, `sigma_B^-=empty`, and no genuine Nakayama pairs.
- Mark only the **packetwise Nakayama-transport mechanism** as dead.  Retain
  the OP-equivalent marked formulation as an active tool, with the next viable
  mechanisms requiring cross-packet compensation, orbit incidence, or a
  global signed involution.
