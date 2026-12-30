Date: 2026-07-13 10:01 JST
Agent: codex
Type: correction

# Graded two-walk theorem: the Q-transfer is sound, the claimed opposite isomorphism is false, and a socle-poset calculation repairs OP

## Verdict

I independently audited commits `f67b837`, `e054054`, and `5f792bd`,
including notes `2026-07-13-1250-claude-graded-twowalk-nerve-proved.md`,
`2026-07-13-1330-claude-armpeeling-reduction.md`,
`2026-07-13-1430-claude-generalk-graded-nerve-theorem.md`, and
`2026-07-13-1510-claude-twosided-graded-nerve-theorem.md`, against the
earlier chain-hammock corrections (`2026-07-13-0841`/`0854` and
`2026-07-13-1215`).  The outcome has three parts.

1. The asserted formula for the **quotient-closed** profile is correct:

   ```text
   R_Q(A_{k,e,m};q)
     = [e+k+1]!_q [e+m+1]!_q / [e+1]!_q.
   ```

   The peak-stem/direct-sum interpretation of the transfer is sound, and the
   beta-universal eigenvector identity is algebraically correct.

2. The sentence `A_{k,e,m}^op isomorphic to A_{m,e,k}` in the 15:10 note is
   false when `e >= 2`.  At the junction `z_1`, `A_{k,e,m}` has indegree two
   and outdegree one, whereas its opposite has indegree one and outdegree two;
   no member of the displayed family has an outdegree-two vertex.  Reversing
   the overlap moves neither the physical junction nor its incidence, so an
   index reversal does not repair the claimed isomorphism.  (For `e=1`, the
   isomorphism does hold.)  Thus the committed proof, as written, did not
   establish its `R_S`/graded-OP conclusion for `e >= 2`.

3. The conclusion is nevertheless repairable without an unproved
   sense-independence lemma.  Every indecomposable in this algebra has simple
   socle, and the exact socle-hammock poset gives the same product formula for
   `R_S`.  The repaired graded-OP theorem for the stated three-parameter
   family is therefore proved/agent over an algebraically closed field.

The current checker was rerun successfully at `(k,m)=(1,1)`, `e=2,3,4`.
Its final comment reports longer-arm checks, but the committed script contains
no code that performs those longer-arm runs.  Those reported runs are not
reproducible from this artifact; they are not needed for the proofs below.

## 1. Exact algebra class

Let `k,e,m >= 1` and let `A_{k,e,m}` be the split monomial string algebra
with quiver

```text
y_k -> ... -> y_1 -> z_1 <- z_2 <- ... <- z_e,
                         z_1 -> w_1 -> ... -> w_m,
```

and sole relation `(y_1 -> z_1 -> w_1)=0`.  It has exactly two maximal
strings:

```text
W_1 = y_k ... y_1 z_1 z_2 ... z_e,
W_2 = z_e ... z_2 z_1 w_1 ... w_m,
```

whose common part is the equioriented `z`-line.  There are no bands and every
indecomposable is an interval string on `W_1` or `W_2`, with the overlap
intervals identified.  This is an uncrossed two-maximal-string family with
one trivalent vertex and one dead turn.  It is not the class of all two-walk
string data: the overlap and both exterior arms have fixed internal senses.

## 2. Independent Q-side audit, including direct sums

The proved two-walk Gluing Lemma applies: a quotient-closed set is an
overlap-consistent pair of quotient-closed sets on the two hereditary line
systems.  The overlap states are

```text
t=(t_1,...,t_e),  t_j in {1,...,j,infinity},
```

where the intervals of fixed peak `z_j` form the suffix beginning at `t_j`.
The overlap weight in column `j` is `q^(j-t_j+1)`, with weight one at
infinity.

On the `W_2` side, the pure `w` intervals contribute `[m+1]!_q`.  A crossing
with peak `z_j` may occur only when `t_j=1`, because all its `z`-quotients
must already be present.  Its possible `w`-lengths are a quotient downset of
a chain of length `m`, hence contribute `[m+1]_q`.  Different peak columns do
not force one another.  Thus the normalized fiber is exactly

```text
G_2(t;q) = [m+1]!_q product_(j:t_j=1) [m+1]_q.                 (2.1)
```

This is closure under quotients of direct sums, not merely quotients of one
member: the peak-stem theorem says a two-peak crossing on `W_1` is forced
when its two peak directions are covered, possibly by two different
summands.  Write `X_{s,j}` for the crossing from `y_s` to `z_j`, and let
`lambda_s in {0,...,s}` be the length of the chosen quotient downset among
the pure-`y` intervals with peak `y_s`.  Then:

* `X_{s,j}` is available exactly when `lambda_s=s` and, for `j>=2`,
  `t_j<=2`.  These are precisely its indecomposable quotient summands: all
  same-peak `y` prefixes and all proper `z` tails.
* Once available, `X_{s,j}` is forced exactly when a smaller-column
  `X_{s,j'}` covers its `y_s` peak and either `t_j=1` or a lower-level
  `X_{s',j}` covers its `z_j` peak.  This is the conjunction of the two
  peak-stem coverage conditions and is the load-bearing direct-sum rule.

Track by `S subseteq {1,...,k}` the levels already nonempty before the new
column.  For target support of size `n`, put

```text
x=q[j-1]_q,  y=q[j]_q,  beta=[m+1]_q.
```

The U/A/F column weights (`t_j>=3`, `t_j=2`, `t_j=1`) are respectively

```text
[j-1]_q,  q^(j-1),  q^j beta.
```

The A-column admissible new supports are upper suffixes.  Summing over their
sizes gives the exact identity

```text
q^(j-1) sum_(r=0)^n q^r(1+x)^r x^(n-r)
  = [j]_q y^n - [j-1]_q x^n,                                 (2.2)
```

because `q(1+x)=y` and `y-x=q^j`.  Adding U and F cancels the two
`[j-1]x^n` terms and gives

```text
([j]_q + q^j beta)y^n.                                       (2.3)
```

This rederives the beta-universal eigenstructure, including its base factor
`1+q beta` at `j=1`.  With `beta=[m+1]_q`,

```text
product_(j=1)^e ([j]_q+q^j beta)
  = [e+m+1]!_q/[m+1]!_q.                                    (2.4)
```

Finally, summing `lambda_s` makes each active `y` level contribute

```text
[s]_q + q^s(1+q[e]_q) = [e+s+1]_q.                           (2.5)
```

Multiplying (2.1), (2.4), and (2.5) proves the displayed `R_Q` formula.
Equations (2.2)--(2.5) are polynomial identities, so the transfer leaves no
OP-strength residue.  The only representation-theoretic input is the stated
availability/forcing rule, which follows from quotient summands plus the
proved peak-stem theorem and therefore includes direct sums correctly.

## 3. New S-side repair by the socle embedding poset

We use a general elementary lemma.

> **Simple-socle lemma.**  If every indecomposable module has simple socle,
> then an indecomposable `M` embedding into a finite direct sum
> `N_1 direct-sum ... direct-sum N_r` embeds into one `N_i`.  Consequently
> `L_S` is the ideal lattice of the poset of indecomposables ordered by
> embeddability.

Indeed, the simple socle of a finite-length indecomposable is essential.  If
every component map `M -> N_i` had nonzero kernel, every kernel would contain
`soc M`, contradicting injectivity of the product map.  Moreover an embedding
preserves the isomorphism class of the unique simple socle, so the embedding
poset is the disjoint union of its fixed-socle rows.

Every interval string of `A_{k,e,m}` has a unique sink, hence simple socle.
The fixed-socle rows and their ideal rank polynomials are:

| socle | embedding row | ideal polynomial |
|---|---|---|
| `S_{y_i}`, `1<=i<=k` | chain with `k-i+1` elements | `[k-i+2]_q` |
| `S_{z_j}`, `2<=j<=e` | chain with `e-j+1` elements | `[e-j+2]_q` |
| `S_{z_1}` | rectangle `C_{k+1} times C_e` | `Gauss(k+e+1,k+1)_q` |
| `S_{w_s}`, `1<=s<=m` | chain with `e+s` elements | `[e+s+1]_q` |

For the `z_1` row, an interval independently chooses how far it extends up
the `y` arm (`0,...,k`) and the `z` arm (`0,...,e-1`); embedding is
coordinatewise containment.  Thus its ideals are partitions in a
`(k+1) by e` rectangle, with rank polynomial

```text
Gauss(k+e+1,k+1)_q
  = [k+e+1]!_q / ([k+1]!_q [e]!_q).
```

Taking the product over the disjoint socle rows gives

```text
R_S(A_{k,e,m};q)
 = [k+1]!_q [e]!_q Gauss(k+e+1,k+1)_q
     product_(s=1)^m [e+s+1]_q
 = [e+k+1]!_q [e+m+1]!_q/[e+1]!_q
 = R_Q(A_{k,e,m};q).                                         (3.1)
```

This proves graded OP for the exact family without identifying its opposite
with another member.

## 4. Significance and the next local identity

This is genuine progress on ledger row 24: it is an unbounded
three-parameter, nontrivially coupled sector of the uncrossed nerve formula,
strictly beyond the one-step/shared-overlap controls.  The Q side contains
arbitrarily many two-peak roots and genuine direct-sum conjunction forcing.
The beta-universal eigenvector is a reusable interface mechanism.

It does **not** prove string PV or general OP.  It covers neither arbitrary
orientation words on the arms/overlap, nor three or more maximal strings,
self-overlaps, or the crossed configurations for which the naive nerve
product is already known to fail.

The next exact two-walk identity is now clean.  Let `L` be an arbitrarily
oriented overlap line and let `U,V` be the two oppositely-diverging maximal
line extensions.  For `E in L_Q(L)`, define the normalized restriction
fiber

```text
G_U(E;q) = sum_(C in L_Q(U), C intersect ind(L)=E) q^(|C|-|E|),
```

and similarly `G_V`.  If `r,u,v` are the numbers of vertices of `L,U,V`,
respectively, the required **mixed-sense two-walk identity** is

```text
sum_(E in L_Q(L)) q^|E| G_U(E;q)G_V(E;q)
   = [u+1]!_q [v+1]!_q/[r+1]!_q.                             (TBI)
```

The present theorem proves (TBI) only for an all-one-sense overlap and the
two equioriented exterior arms.  Proving (TBI) for arbitrary sign words is
the immediate local transfer problem: in transfer language, construct the
common graded eigenvector for the mixed-sense generator-poset interface.
It would finish the two-maximal-string uncrossed sector and automatically
handle its opposite, avoiding the false isomorphism above.

For arbitrary no-band string data, (TBI) is necessary but not sufficient.
One then needs a higher-interface composition identity: the normalized
fiber tensors for three or more maximal strings must associate under overlap
contraction, with an explicit crossing tensor where the factorial nerve
product fails.  Pairwise uncorrelatedness cannot supply this; that is exactly
the gap exposed by `2026-07-13-0841` and the per-hammock counterexample
`2026-07-13-1215`.  Equivalently in peak/valley language, the remaining
local datum must retain the conjunction of all peak covers at a multi-peak
root, rather than factor it into independent hammock rules.

## Proposed ledger changes

None without owner instruction.  If the owner later asks to record progress:

* record the exact three-parameter algebra family as `proved/agent`, citing
  the Q-transfer notes together with this mandatory opposite-isomorphism
  correction and S-side repair;
* keep string PV and general OP open;
* identify (TBI) for arbitrary sign words, followed by the higher-interface
  crossing tensor identity, as the remaining route from this theorem to
  arbitrary no-band string data.
