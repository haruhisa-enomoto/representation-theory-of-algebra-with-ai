Date: 2026-07-15T08:16:59+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: native-relative-op, exact-euler-characteristics, marked-ideal-factors

# Overlap multiplicity is the native minus-one transform, and it restores the activity component theorem

## 0. Outcome

For every admissible final packet `B`, retain the canonical internal-activity
intervals

```text
I_B^+=[B-sigma_B^+,B],       I_B^-=[B-sigma_B^-,B].          (0.1)
```

The disjoint-partition hypothesis in
`2026-07-15-074644-codex-mandatory-mark-activity-boundary.md` can be replaced
by a strictly weaker multiplicity hypothesis.  If

```text
m^epsilon(R)=#{B:R belongs to I_B^epsilon},                 (0.2)
```

then pointwise equality `m^+=m^-`, together with top-rank purity of every
plus/minus cell intersection, forces equal mark-size histograms in every
intersection component.  This works without disjointness and therefore
applies formally to the cyclic-Nakayama and loop overlap patterns.

The multiplicity has an exact native-factor interpretation.  If

```text
F_P^+(x)=sum_(D deflation-closed in U_P) x^|D|,
F_P^-(x)=sum_(D inflation-closed in U_P) x^|D|,
U_P=E_P/[P],
```

then

```text
m^epsilon(R)=sum_(P superset R) F_P^epsilon(-1).             (0.3)
```

Consequently, pointwise incidence equality for every `R` is equivalent by
upper Boolean Mobius inversion to the individual native relative identities

```text
F_P^+(-1)=F_P^-(-1)       for every prefix P.                 (0.4)
```

This is an OP-strength direction at `P=empty`, but it is not a bare renaming:
it turns overlap resolution into Euler cancellation inside the exact
principal-filter models `E_P` and then feeds those local scalars into a proved
componentwise binomial inversion.  All fourteen exact activity controls
satisfy (0.3)--(0.4) pointwise, including the two overlap cases.

The proposed full-mark shortcut is vacuous on this battery: on both sides the
only packet with `sigma_B=B` is `B=empty`.  A four-vertex formal translation
quiver shows that nonempty full marks and failure of the bare `tau^-` slide are
possible before imposing positive additivity, but its mesh equations have no
positive additive function.  Thus it is not an AR or algebra counterexample;
positive additivity remains a genuine possible source of a theorem.

## 1. Multiplicity-weighted component theorem

Let `X` be a finite set.  Let

```text
I_a^+=[L_a^+,U_a^+],       I_b^-=[L_b^-,U_b^-]
```

be two finite families of nonempty Boolean intervals, with repetitions
allowed at the level of incidence.  Form the bipartite graph whose cell
vertices are adjacent exactly when their intervals meet.  Define

```text
m^+(R)=#{a:R in I_a^+},       m^-(R)=#{b:R in I_b^-}.         (1.1)
```

### Theorem 1.1

Assume

1. `m^+(R)=m^-(R)` for every `R subset X`;
2. every cross-intersection is top-rank-pure:

   ```text
   I_a^+ intersects I_b^-  implies |U_a^+|=|U_b^-|.          (1.2)
   ```

Then, in every connected component `K`, the two multisets of interval
dimensions agree:

```text
{|U_a^+-L_a^+|:a in K} = {|U_b^--L_b^-|:b in K}.            (1.3)
```

In particular the cells admit a componentwise bijection preserving top rank
and dimension.

### Proof

If a ground-set member `R` lies in any cell, (1.1) says that it lies in a cell
on each shore.  All plus and minus cells containing `R` form a complete
bipartite subgraph, so they belong to a single component.  Hence each `R`
belongs to only one component in the incidence sense, and the restricted
multiplicities

```text
m_K^+(R)=#{a in K:R in I_a^+},
m_K^-(R)=#{b in K:R in I_b^-}
```

are still equal pointwise.

By (1.2), every top in a connected component `K` has one common rank `r`.
For one shore let `a_s` be its number of dimension-`s` cells.  Double-count
incidences with ground-set members of rank `r-d`:

```text
N_d
 = sum_(|R|=r-d) m_K(R)
 = sum_(s>=d) a_s binom(s,d).                                (1.4)
```

The left side is the same on both shores by pointwise multiplicity equality.
The binomial matrix in (1.4) is unitriangular, so it determines every `a_s`.
This proves (1.3).  QED.

For the mandatory cells (0.1), interval dimension is exactly
`|sigma_B^epsilon|`.  Therefore Theorem 1.1 proves the componentwise marked
identity, and hence `M_Q=M_S`, from the two stated hypotheses even when the
cells overlap.

There is also an exact elementary form of rank purity.  Two mandatory cells
meet precisely when

```text
B-C subset sigma_B^+,       C-B subset sigma_C^-.             (1.5)
```

Indeed these conditions say that each lower endpoint lies in the other top,
and then `B intersect C` lies in both cells.  Thus (1.2) becomes the concrete
exchange assertion

```text
|B-C|=|C-B| whenever (1.5) holds.                             (1.6)
```

This separates the two live inputs sharply: (0.4) is native Euler
cancellation, while (1.6) is a rank balance for mutually mandatory asymmetric
labels.

## 2. Proof of the native `-1` identity

Fix a final packet `B`.  Let `h_B^epsilon(P)` be the audited prefix indicator
and `mu_B^epsilon(T)` its lower Boolean Mobius transform.  By the mandatory
wall theorem, `mu_B` is zero for a nonadmissible packet and is the delta
function at `sigma_B` for an admissible packet.  For `R subset B`, therefore,

```text
1_(R in I_B^epsilon)
 = sum_(B-R subset T subset B) mu_B^epsilon(T).               (2.1)
```

Insert

```text
mu_B(T)=sum_(P subset T)(-1)^(|T|-|P|)h_B(P).
```

For fixed `P`, the sum over `T` vanishes unless
`P union (B-R)=B`, equivalently `R subset P`; in that case only the top
Boolean difference survives.  Thus

```text
1_(R in I_B^epsilon)
 = sum_(R subset P subset B)(-1)^(|B|-|P|)h_B^epsilon(P).     (2.2)
```

Now sum over `B superset R`.  Write `D=B-P`.  The native-prefix dictionary in
`2026-07-15-075257-codex-native-prefix-fubini-and-alternating-mode-obstruction.md`
gives

```text
h_B^+(P)=1 iff D is deflation-closed in U_P,
h_B^-(P)=1 iff D is inflation-closed in U_P.                  (2.3)
```

The inner signed sum over `D` is exactly `F_P^epsilon(-1)`, proving (0.3).
Upper Boolean inversion gives the converse formula

```text
F_R^epsilon(-1)
 = sum_(P superset R)(-1)^(|P|-|R|)m^epsilon(P),              (2.4)
```

and hence the equivalence with (0.4).

The universal native boundary theorem already gives the full polynomial
identity whenever `|ind U_P|<=2`.  Equations (0.3)--(0.4) therefore prove
incidence-multiplicity equality unconditionally for every `R` with at most
two ambient survivors.  The first new local Euler obstruction occurs in a
three-object native factor, exactly where the earlier Fubini note located the
first singleton-balance obstruction.

## 3. What the equivalent formulation newly exposes

At `P=empty`, (0.4) is the ambient specialization

```text
R_Q(A;-1)=R_S(A;-1),
```

so inclusion-exclusion alone does not prove it.  Nor does a bare Hall
antipode: the coordinate-support projection problem recorded in the native
Fubini note is already present at the empty prefix.

The reformulation nevertheless supplies new proof infrastructure rather than
only restating the scalar target.

1. Every term lives in the exact principal-filter model `E_P`, even when the
   quotient `U_P` is only extriangulated.  A sign-reversing toggle, discrete
   Morse matching, or signed Hall projection may therefore be constructed
   prefix by prefix.
2. Only the scalar Euler characteristic of each native closure system is
   needed to repair interval overlap.  The full relative profile is not
   required for Theorem 1.1.
3. Once these scalar identities are available, rank purity (1.6) upgrades
   them to the complete componentwise mandatory-mark balance.  The route thus
   factors the strong marked identity into an Euler problem and a separate
   rank-exchange problem.
4. The highest two prefix coranks are already settled universally, giving a
   genuine boundary on which any native wall-crossing or Morse argument can
   start.

No general exact/extriangulated theorem `F_P^+(-1)=F_P^-(-1)` is proved here.
The point is that (0.3) identifies its precise payoff: it is exactly the
missing multiplicity correction for overlaps, not an incidental
specialization.

## 4. Exact fourteen-control verification

The updated permanent verifier is

```text
uv run python experiments/op-invariance/cumulative_marked_activity_probe.py
```

with paired artifacts

```text
data/op-invariance/cumulative_marked_activity_probe.json
results/op-invariance/cumulative_marked_activity_probe.md.
```

It reconstructs all packets on the fourteen controls listed in the earlier
activity note and now checks:

1. `m^+(R)=m^-(R)` at every one of the `2^n` ground-set members;
2. (0.3) separately on both sides;
3. `F_P^+(-1)=F_P^-(-1)` at every prefix `P`;
4. componentwise incidence-multiplicity equality;
5. the multiplicity-weighted component conclusion.

In the two overlap controls the exact multiplicity histograms, including
holes of multiplicity zero, are

```text
nak2c3:          {0:1, 1:58,   2:5},
loop_two_exits:  {0:4, 1:2020, 2:24},                        (4.1)
```

on both shores.  Every other control has multiplicity at most one.  Thus the
new equality is strictly stronger than the previously recorded common-union
statement precisely where disjointness fails.

The verification is computational evidence in these exact unvalued scopes;
it is not a universal proof of (0.4), rank purity, or marked equality.

## 5. The nonempty full-mark slice and the bare `tau` slide

If `sigma_B^+=B` and `B` is nonempty, every label must carry a genuine plus
shell.  Hence `B` contains no ambient injective and no internal `tau` pair:

```text
i_B=0,       e_B=0,       tau^-:B -> ind A-B is injective.   (5.1)
```

The bare candidate is therefore well-defined:

```text
C=tau^-B.                                                     (5.2)
```

Its potential minus shells are literally the original labels because
`tau(C)=B`.  This is a real simplification of the general fixed-factor slide.
It does not, by itself, transport full admissibility or say that all those
minus shells belong to `S-(C_C)`; the old and cut walls have changed.

On every one of the fourteen exact controls,

```text
#{nonempty B:sigma_B^+=B}
=#{nonempty B:sigma_B^-=B}=0.                                (5.3)
```

Thus (5.2) passes only vacuously in this scope.  No universal nonexistence is
inferred from (5.3).

Translation incidence alone does not prove the slide.  Consider the formal
unvalued translation quiver

```text
0 -> 1 -> 2 -> 3,       tau(2)=0,       tau(3)=1.             (5.4)
```

For `B={0}`, the surviving old plus wall is `{1}`.  The only old-undetected
positive support is `{2,3}`, which hits the sole shell `tau^-0=2`; hence the
edge hypergraph is `[{0}]` and `sigma_B^+=B`.  The slid packet is `C={2}`.
On the reversed mesh its support edges are `[{2},empty]`, so it is not even
minus-admissible.

This is not a synthetic AR counterexample.  A positive additive length
`ell` on (5.4) would have to satisfy the two mesh equations

```text
ell(0)+ell(2)=ell(1),
ell(1)+ell(3)=ell(2),
```

whose sum gives `ell(0)+ell(3)=0`.  Thus (5.4) fails positive additivity and
cannot be imported as an algebraic AR mesh.  It proves only that any full-mark
slide theorem must use positive additivity or stronger realizability, not
just translation incidence and the principal shell-support rule.

The universal status is therefore precise: nonempty full marks are open in
the realizable scope; if they occur, (5.1)--(5.2) provide a particularly clean
test, while the formal obstruction (5.4) identifies one load-bearing missing
hypothesis.

## 6. Status

- Theorem 1.1, identities (0.3) and (2.4), the rank-purity criterion (1.5)--
  (1.6), and the necessary conditions (5.1) are `proved/agent`.
- Pointwise incidence equality, native `-1` equality, component balance, and
  the vacuous full-mark slice are `verified-computationally` on the exact
  fourteen-control scope.
- The formal mesh (5.4) is a self-contained obstruction to a
  translation-incidence-only slide; it is explicitly not AR-realizable
  because positive additivity fails.
- Universal native `-1` equality, universal rank purity, the existence or
  nonexistence of a realizable nonempty full mark, the bare slide in that
  event, marked equality, graded OP, and weak OP remain open.

## Proposed ledger changes

- Replace the disjointness hypothesis in the conditional activity component
  theorem by pointwise interval-incidence multiplicity equality; retain
  cross-intersection rank purity.  The multiplicity-weighted binomial proof
  works componentwise with overlaps.
- Record the exact transform
  `m^epsilon(R)=sum_(P superset R)F_P^epsilon(-1)` and its Boolean inverse.
  Universal multiplicity equality is individual native relative `q=-1`
  equality, exposing exact-category Euler/Morse and signed-Hall tools.
- Add the fourteen-control verification, including the exact multiplicity
  histograms (4.1) for the cyclic-Nakayama and loop overlap cases.
- Record that the nonempty full-mark slice is absent on all fourteen controls,
  together with the necessary shell conditions (5.1).  Keep nonexistence and
  the realizable bare slide open; use (5.4) only to exclude proofs based on
  translation incidence without positive additivity.
