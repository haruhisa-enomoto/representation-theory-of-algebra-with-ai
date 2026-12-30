Date: 2026-07-15T07:07:46+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: universal-op-algebraically-closed
Related strands: factor-tau-ladders, cumulative-refinement, op-induction

# Cumulative marked walls have delta Möbius transforms, and OP is the balance of the nonempty mandatory marks

## 0. Outcome

The cumulative marked-factor package has a stronger internal structure than
the arbitrary shell-transversal description initially suggests.  For a fixed
final killed packet `B`, let a prefix `R subset B` expose the old projective
wall together with the shells labelled by `R`, all measured in the common
final factor

```text
C_B = (mod A)/[B].
```

The resulting Boolean prefix function is never a genuinely signed or
multi-supported Möbius object.  It is either identically zero or the principal
upset of one canonical packet.  That packet is exactly the new-shell part of
Iyama's intrinsic boundary-defect set `S+(C_B)`.  Dually, the minus packet is
the new-shell part of `S-(C_B)`.  An intrinsic cut lying in `S+` or `S-` but
outside the full extriangulated wall is precisely the obstruction to the
existence of any accepted prefix.

Consequently every Boolean Möbius transform is either zero or a single `+1`.
This yields bivariate marked polynomials

```text
M_Q(A;q,t),  M_S(A;q,t)
```

whose `t=0` specializations are `R_Q` and `R_S`, while their `t=1`
specializations agree for every algebra, packet by packet.  Thus OP is
equivalent to equality of the rank profiles of the *nonempty* mandatory
plus/minus marks.  This is target-equivalent, not a proof of OP, but it adds a
canonical `S+` or `S-` boundary object to every residual term and therefore
opens the Nakayama-characteristic/essential-ladder machinery in a way the
unmarked statement does not.

The stronger refinement

```text
M_Q(A;q,t) = M_S(A;q,t)
```

holds on the complete control battery through the 19-object uncrossed double
fork.  It is not pointwise in `B`, and a bare simultaneous shell slide fails
widely.  The remaining transport must therefore use a whole Nakayama
characteristic (and eventually a confluence argument for several marks), not
only the local translation of a shell label.

## 1. Cumulative prefix functions in the common final factor

Let `A` be basic and representation-finite over an algebraically closed
field, and identify additive summand-closed packets with subsets of `ind A`.
Fix a final killed packet `B`, write `pi_B: mod A -> C_B`, and put

```text
O_B^+ = ind add pi_B A,       O_B^- = ind add pi_B DA.
```

For `Y in B`, the genuine plus shell labelled by `Y`, when it exists, is

```text
s_B^+(Y) = pi_B(tau^- Y),
```

namely `Y` is noninjective and `tau^-Y` is not in `B`.  Dually,

```text
s_B^-(Y) = pi_B(tau Y)
```

when `Y` is nonprojective and `tau Y` survives.  The local-endomorphism
ideal-factor lemma from the arbitrary-packet package shows that these are
genuine pairwise distinct isoclasses and are disjoint from the old wall.  The
full canonical extriangulated walls are

```text
E_B^+ = O_B^+ disjoint-union {s_B^+(Y): Y in B},
E_B^- = O_B^- disjoint-union {s_B^-(Y): Y in B}.
```

They are contained in the intrinsic tau walls; the complementary intrinsic
vertices are the killed-middle cuts from row 64.

For every prefix `R subset B`, define the cumulative marked walls

```text
W_B^+(R) = O_B^+ union {s_B^+(Y): Y in R},
W_B^-(R) = O_B^- union {s_B^-(Y): Y in R}.
```

Define `h_B^+(R)=1` when `W_B^+(R)` weakly detects every object of `C_B`,
and define `h_B^-(R)=1` by the dual covisibility condition.  These definitions
are direct-sum safe: they use all old projectives/injectives, not a chosen
indecomposable root.

This is exactly the cumulative-refinement interpretation of the static wall
dictionary.  If

```text
U_R = E_R/[R]
```

is the canonical extriangulated prefix factor, then

```text
h_B^+(R)=1 iff B/R is extriangulated-deflation-closed in U_R,
h_B^-(R)=1 iff B/R is extriangulated-inflation-closed in U_R.
```

Indeed the further additive factor is canonically `C_B`, while the prefix
E-projective/injective walls descend to `W_B^+(R)` and `W_B^-(R)`.  This uses
the valid fixed-final-packet cumulative structure, not an invalid native
Markov iteration.

## 2. The unique minimal weak tau-wall lemma

The load-bearing categorical fact is the following.

> **Lemma (unique minimal weak tau-wall).**  Let `C` be a nonzero finite
> artinian tau-category and let `W` be a subset of its intrinsic
> tau-projective wall.  Then
>
> ```text
> W weakly generates C
> iff C is strict and S+(C) is contained in W.                 (2.1)
> ```
>
> Thus `S+(C)` is the unique minimal weak tau-projective generator whenever
> one exists.  Dually, `S-(C)` is the unique minimal weak tau-injective
> cogenerator.  The zero category satisfies the same statement vacuously
> with empty boundary sets.

### Proof

Suppose first that `W` weakly generates `C`.  Then the whole intrinsic
tau-projective wall weakly generates.  Apply the opposite-side version of
Iyama, *tau-Categories I*, 7.4(2): in an artinian tau-category, nonvanishing
from the projective wall at every object forces strictness.  The exact local
OCR statement and proof are

```text
references/derived/text/iyama-tau-categories-i.txt:1454--1496.
```

This is the appropriate strictness input; merely observing inequalities for
Hom dimensions would not by itself establish a right additive function.

Now assume `C` is strict.  Since `C` is finite, choose an additive generator
and identify it with `pr Gamma`.  Iyama's realization theorem XBA realizes
`C` as a faithful torsionfree class

```text
F subset mod Lambda;
```

see

```text
references/items/arxiv/math0307392v1/source/TAU4new.tex:451--467,
546--559.
```

The realization dictionary XCB(2) identifies the intrinsic tau-projectives
with the indecomposable projective `Lambda`-modules
(`TAU4new.tex:641--671`).  Write `P(S)` for the projective cover of a simple
`Lambda`-module `S`.  Since `F` is submodule-closed and contains `Lambda`,
`rad P(S)` lies in `F`, and the positive boundary map at `P(S)` is the radical
inclusion

```text
rad P(S) -> P(S).
```

This map is not an epimorphism in `F` exactly when `S` belongs to `F`.
If `S in F`, the quotient `P(S)->S` witnesses non-epimorphy.  Conversely, a
pair of maps out of `P(S)` agreeing on the radical differs by a map from `S`;
any nonzero map `S->X` with `X in F` embeds the simple `S` into `X`, hence
puts `S` in the submodule-closed class `F`.  Therefore

```text
S+(C) = {P(S): S is simple and S in F}.                 (2.2)
```

Every nonzero `X in F` contains a simple submodule `S`.  Submodule closure
gives `S in F`, and the composite

```text
P(S) -> S -> X
```

is nonzero.  Hence `S+(C)` weakly generates.  On the other hand, the object
`S` receives a nonzero map from an indecomposable projective `P(T)` only when
`T` is isomorphic to `S`.  Thus every weak tau-projective generator must
contain `P(S)`.  This proves (2.1).  Passing to `C^op` proves the minus
statement.  QED.

## 3. Mandatory shell packets and the delta Möbius theorem

Call `B` **plus-admissible** when `C_B` is strict and

```text
S+(C_B) subset E_B^+.
```

Equivalently, `h_B^+(B)=1`.  If `B` is plus-admissible, define its mandatory
plus label packet by

```text
sigma_B^+
  = {Y in B: s_B^+(Y) belongs to S+(C_B) minus O_B^+}.       (3.1)
```

The shell isoclass lemma makes the label in (3.1) unique.  Define
minus-admissibility and `sigma_B^-` dually.

The wall lemma immediately gives the exact prefix functions:

```text
h_B^+(R) = 1_(sigma_B^+ subset R)   if B is plus-admissible,
           0                        otherwise;                (3.2)

h_B^-(R) = 1_(sigma_B^- subset R)   if B is minus-admissible,
           0                        otherwise.                (3.3)
```

In particular, if an intrinsic cut vertex belongs to `S+(C_B)` but not to
`E_B^+`, no plus prefix works.  Subject to this cut-admissibility gate, the
only missing mark is the new-shell part of `S+`.  The analogous statement
holds on the minus side.

Let the Boolean Möbius transforms be

```text
mu_B^+(T) = sum_(R subset T) (-1)^(|T|-|R|) h_B^+(R),
mu_B^-(T) = sum_(R subset T) (-1)^(|T|-|R|) h_B^-(R).
```

Möbius inversion of (3.2)--(3.3) proves

```text
mu_B^+(T) = 1  if B is plus-admissible and T=sigma_B^+,
              0  otherwise;                                  (3.4)

mu_B^-(T) = 1  if B is minus-admissible and T=sigma_B^-,
              0  otherwise.                                  (3.5)
```

Thus cumulative inclusion-exclusion has no cancellation left after the
correct mark is installed: every surviving coefficient is exactly `+1`.

This does not contradict the cooperative shell hypergraphs in row 60.  There
the factor subcategory `D` was fixed separately and the eligible labels were
only a restricted auxiliary shell packet.  Here `D` has been absorbed into
the complete final packet `B`, every member of `B` is eligible as a prefix
label, and the common final factor is held fixed.  Under precisely this full
cumulative label universe, the intrinsic `S+` wall supplies the singleton
constraints which principalize the transversal family.

## 4. Marked polynomials and the exact OP-equivalent remainder

Define

```text
M_Q(A;q,t)
  = sum_B q^|B| sum_(T subset B) mu_B^+(T)t^|T|
  = sum_(B plus-admissible) q^|B| t^|sigma_B^+|,

M_S(A;q,t)
  = sum_B q^|B| sum_(T subset B) mu_B^-(T)t^|T|
  = sum_(B minus-admissible) q^|B| t^|sigma_B^-|.             (4.1)
```

There are two exact endpoint identities.

First, `h_B^+(empty)=1` says that the old wall `pi_B A` weakly detects the
final factor.  The module-generator/trace identity identifies this with `B`
being quotient-closed.  Dually, `h_B^-(empty)=1` identifies submodule closure.
Using (3.4)--(3.5),

```text
M_Q(A;q,0) = R_Q(A;q),
M_S(A;q,0) = R_S(A;q).                                      (4.2)
```

Second, plus- and minus-admissibility agree for each individual `B`.  At the
full prefix, the static extriangulated dictionary says

```text
h_B^+(B)=1 iff 0 is deflation-closed in U_B,
h_B^-(B)=1 iff 0 is inflation-closed in U_B.
```

Failure of the first condition is an extriangle `X -> 0 -> Y` with `Y`
nonzero; failure of the second is the same extriangle with `X` nonzero.  In
an extriangle with zero middle, `X=0` if and only if `Y=0`: if one endpoint
were zero, the extension class would vanish and the split extriangle could
have zero middle only if the other endpoint also vanished.  Therefore the
two failures, and hence the two admissibility conditions, coincide.  It
follows that

```text
M_Q(A;q,1) = M_S(A;q,1)                                    (4.3)
```

coefficientwise, without using OP.

Let `Acal(A)` be this common admissible packet locus and put

```text
T_A(q) = sum_(B in Acal(A)) q^|B|.
```

Equations (4.1)--(4.3) give

```text
R_Q(A;q)
  = T_A(q) - sum_(B in Acal(A), sigma_B^+ nonempty) q^|B|,

R_S(A;q)
  = T_A(q) - sum_(B in Acal(A), sigma_B^- nonempty) q^|B|.  (4.4)
```

Hence OP is equivalent to the marked residual balance

```text
sum_(B in Acal(A), sigma_B^+ nonempty) q^|B|
 =
sum_(B in Acal(A), sigma_B^- nonempty) q^|B|.                (4.5)
```

Formula (4.5) has OP-equivalent strength, but it is not merely a relabelling:
every term now carries a canonical nonempty subset of `S+` or `S-`, so one
can select a boundary defect and follow its Nakayama pair or essential
ladder.  The stronger, currently conjectural refinement is

```text
M_Q(A;q,t) = M_S(A;q,t).                                    (4.6)
```

It would prove OP at `t=0` and preserve the cardinality of the canonical
mandatory packet in aggregate.

## 5. Exact control battery

The permanent verifier is

```text
experiments/op-invariance/cumulative_marked_mobius_probe.py
```

with paired artifacts

```text
data/op-invariance/cumulative_marked_mobius_probe.json
results/op-invariance/cumulative_marked_mobius_probe.md.
```

It was run by

```text
uv run python experiments/op-invariance/cumulative_marked_mobius_probe.py
```

and returned all checks true.  The conventions are right modules, killed-set
grading `q^|B|`, and mark grading `t^|sigma_B|`.  Factor translation uses
Iyama ideal deletion, including the killed-middle cut rule, and Hom support
uses the finite positive-part radical-layer recurrence.

For `n<=13`, the script enumerates every one of the `3^n` packet-prefix pairs
and explicitly computes each Boolean Möbius transform.  For the 19-object
double fork it checks, for every one of the `2^19` final packets, the
equivalent principal-hypergraph criterion: the singleton edges determine the
mandatory set and that set meets every edge.  The double-fork mesh is freshly
extracted from its stored bound-quiver presentation, and its `t=0` row is
compared with the independent closure profile already on disk.

```text
case                    n     admissible packets    same-B mark mismatch
A2                      3               7                       2
inward A3               6              42                      23
D4 star                12            1390                     917
lollipop                7              54                      29
crossing                13            2983                    1828
uncrossed double fork   19           99879                   69708
```

On every row:

1. the plus and minus admissible loci agree packet by packet;
2. every principal-failure count is zero on both sides;
3. every explicitly enumerated nonzero Möbius coefficient is `+1`;
4. the aggregate marked polynomials in (4.6) agree coefficientwise.

For the double fork the `t=0` profile is

```text
[1,6,20,49,99,172,262,355,432,475,473,427,349,257,169,98,49,20,6,1],
```

exactly its independently stored OP profile.

The fourth check is evidence for (4.6), not a proof.  The large same-packet
mismatch column proves that it is not a static pointwise identity
`|sigma_B^+|=|sigma_B^-|`.

## 6. The precise remaining transport obstruction

The first tempting transport also fails.  For a nonempty plus-marked packet,
set

```text
B' = (B minus sigma_B^+) union tau^-(sigma_B^+)
```

and ask whether `B'` is minus-admissible with mandatory mark
`tau^-(sigma_B^+)`.  The exact failure counts are

```text
case                    failures / nonempty plus-marked packets
A2                               0 / 1
inward A3                        8 / 18
D4 star                        882 / 1198
lollipop                        15 / 34
crossing                       1766 / 2479
uncrossed double fork         84897 / 96159.
```

Thus neither the identity on final packets nor a simultaneous local
`tau^-` shell swap supplies the global matching.  The mandatory mark is the
new-shell part of `S+`, but its minus transport depends on the entire
characteristic from that boundary projective to its Nakayama partner.  With
several mandatory vertices, those characteristics may overlap; a proof of
(4.5), or of the stronger (4.6), needs either

1. a rank-preserving matching of nonempty plus/minus marked packets using a
   chosen Nakayama characteristic, together with independence/confluence for
   multiple choices; or
2. a signed chain map on the marked Boolean complexes whose boundary terms
   are the essential-ladder/cut events.

Aggregate rank preservation is enough for OP via (4.5).  Preservation of
the number of mandatory marks would prove the stronger (4.6).  This is the
precise next lemma exposed by the equivalent reformulation.

## 7. Status and adversarial audit

- The unique minimal weak tau-wall lemma and the delta Möbius theorem are
  `proved/agent`; their strictness and realization inputs were checked in the
  cited Iyama sources.
- The six marked-polynomial identities are `verified-computationally` on the
  exact scopes stated above.
- Equation (4.5) is an exact OP-equivalent reduction, not a resolution of its
  remaining marked balance.
- Equation (4.6) is open despite the complete control battery.
- Old, full extriangulated, intrinsic tau, and cut walls remain distinct.  A
  cut in `S+` or `S-` is an admissibility obstruction, not a shell label.
- No native intermediate Markov property is used: every prefix is evaluated
  in the same final additive factor and interpreted through the cumulative
  relative structure.
- The zero final factor is included separately and contributes the expected
  empty mandatory mark.

## Proposed ledger changes

- Add `proved/agent`: for every final packet, each cumulative plus/minus
  prefix function is either zero or the principal upset of the new-shell
  part of `S+(C_B)`/`S-(C_B)`; equivalently, its Boolean Möbius transform is
  zero or one delta coefficient `+1`.  Intrinsic `S+`/`S-` cuts outside the
  E-wall are exactly the no-prefix obstruction.
- Add `proved/agent`: the marked Möbius polynomials specialize at `t=0` to
  `R_Q/R_S` and agree automatically at `t=1`; OP is equivalently the rank
  balance of nonempty mandatory plus/minus marks in the common admissible
  packet locus.
- Add `verified-computationally`: the stronger bivariate equality holds on
  A2, inward A3, D4, lollipop, crossing, and all `2^19` packets of the
  uncrossed double fork, with explicit Möbius enumeration through `n=13`.
- Record as the next obstruction: same-packet mark sizes differ and the bare
  simultaneous `tau^-` shell slide fails; global transport must use full
  Nakayama characteristics/essential ladders and control overlaps of several
  mandatory marks.
