Date: 2026-07-11 22:02 JST
Agent: codex
Type: proof

# Legal rooted equality for every Nakayama algebra

## 0. Outcome

The Nakayama row of the OP ledger previously had only a briefing-level
cutoff-chain sketch.  The cutoff argument has a marked strengthening which
fully closes the deeper-Loewy legal-pair branch in this class.

> **Nakayama legal-pair theorem.**  Let `B` be a finite-dimensional basic
> Nakayama algebra over an arbitrary field.  For every projective/injective
> pair
>
> ```text
> P_i=e_iB,             I_j=D(Be_j)
> ```
>
> satisfying
>
> ```text
> rad P_i isomorphic to I_j/soc I_j,                  (0.1)
> ```
>
> one has the coefficientwise rooted identity
>
> ```text
> Phi_Q(B,P_i;q)=Phi_S(B,I_j;q).                      (0.2)
> ```

In particular every legal singleton projective-injective insertion over a
Nakayama quotient preserves OP, over any field and at arbitrary Loewy depth.
The proof also supplies a standalone proof of ordinary OP for every Nakayama
algebra:

```text
R_Q(B;q)=R_S(B;q).                                    (0.3)
```

The key point is not merely that quotient and submodule classes are products
of chains.  One must prove that the top-chain lengths (the Kupisch series)
and socle-chain lengths (the co-Kupisch series) are the same **multiset**.
Section 2 gives an elementary threshold bijection which works uniformly for
linear and cyclic Nakayama algebras.

## 1. Direct sums do not couple the uniserial chains

Work first in one connected component.  Index the simple modules along the
line or oriented cycle.  Put

```text
c_i=length(P_i).
```

Every indecomposable is uniquely

```text
M(i,l)=P_i/rad^l P_i,             1<=l<=c_i.          (1.1)
```

It has top `S_i`.  Its indecomposable quotients are exactly

```text
M(i,1), M(i,2), ..., M(i,l).                         (1.2)
```

There is no hidden direct-sum generation.  If an indecomposable uniserial
module `N` is a quotient of `direct-sum_t X_t`, then some component map
`X_t -> N` is nonzero on `top N`: otherwise the sum of the images lies in
`rad N`.  A submodule of a uniserial module which is not contained in its
radical is the whole module, so that component map is already epic.

Consequently a quotient-closed class is specified by independent cutoffs

```text
0<=a_i<=c_i,
```

and contains exactly `M(i,l)` with `l<=a_i`.  Hence

```text
R_Q(B;q)=product_i [c_i+1]_q.                         (1.3)
```

Dually, put

```text
d_j=length(I_j).
```

The indecomposables with socle `S_j` form a chain of lengths `1,...,d_j`.
Direct sums again do not couple the chains.  Indeed, if an indecomposable
uniserial `N` embeds into `direct-sum_t X_t`, the kernels of the coordinate
maps `N -> X_t` are linearly ordered.  Their intersection is zero, so the
smallest kernel is zero and one coordinate map is already monic.  Therefore

```text
R_S(B;q)=product_j [d_j+1]_q.                         (1.4)
```

These arguments use factors and submodules of arbitrary finite direct sums,
not only a single selected indecomposable.

## 2. Kupisch and co-Kupisch lengths have the same multiset

Write

```text
e_i=i+c_i-1.                                         (2.1)
```

For a linear Nakayama algebra use the ordinary integer indices
`1,...,n`.  For a cyclic Nakayama algebra lift the indices to `Z` and impose

```text
c_(i+n)=c_i,           e_(i+n)=e_i+n.                (2.2)
```

The Kupisch admissibility inequality

```text
c_(i+1)>=c_i-1                                         (2.3)
```

is exactly

```text
e_(i+1)>=e_i.                                        (2.4)
```

Represent `M(i,l)` by the cell at the endpoint

```text
i<=t=i+l-1<=e_i.                                     (2.5)
```

Its socle is the simple indexed by `t` (modulo `n` in the cyclic case).
Thus `d_j` is the number of intervals

```text
[i,e_i]
```

covering a fixed lift of `j`.  By monotonicity (2.4), the starting indices
of the intervals covering `j` form one terminal block ending at `j`.
Therefore, for every `r>=1`,

```text
d_j>=r
<=> the interval starting at j-r+1 covers j
<=> e_(j-r+1)>=j
<=> c_(j-r+1)>=r.                                    (2.6)
```

For fixed `r`, translation

```text
i |-> j=i+r-1                                        (2.7)
```

is consequently a bijection

```text
{i:c_i>=r}  <->  {j:d_j>=r}.                         (2.8)
```

In the linear case, `c_i>=r` automatically keeps `j=i+r-1` inside the
line; conversely `d_j>=r` forces `j-r+1>=1`.  In the cyclic case (2.7) is a
bijection of residue classes, and the periodic lift (2.2) makes the covering
count finite and independent of the chosen lift.

Equality of all threshold counts (2.8) proves

```text
multiset{c_i}=multiset{d_j}.                          (2.9)
```

Combining (1.3), (1.4), and (2.9) proves ordinary Nakayama OP (0.3).

## 3. Removing the marked equal chain lengths

The rooted quotient filter containing the full projective `P_i=M(i,c_i)`
has its `i`-th cutoff forced to its maximum.  Thus

```text
Phi_Q(B,P_i;q)
 =q^(c_i) product_(r!=i) [c_r+1]_q.                  (3.1)
```

Similarly,

```text
Phi_S(B,I_j;q)
 =q^(d_j) product_(s!=j) [d_s+1]_q.                  (3.2)
```

Legality (0.1) implies equality of lengths

```text
c_i-1=d_j-1,
```

hence

```text
c_i=d_j.                                             (3.3)
```

Delete these equal entries from the equal multisets in (2.9).  The remaining
multisets are still equal, so the right-hand sides of (3.1) and (3.2) agree
coefficientwise.  This proves (0.2).

For a disconnected Nakayama algebra, apply the argument in the component
containing the marked pair and multiply by the common unmarked factors from
the other components.

## 4. Consequence for inverse rejection

By the inverse singleton-rejection theorem, every legal pair (0.1) gives a
representation-finite square-zero extension `A` with one new
projective-injective indecomposable and

```text
R_Q(A;q)-R_S(A;q)
 =q(Phi_Q(B,P_i;q)-Phi_S(B,I_j;q)).                   (4.1)
```

Equation (0.2) kills the boundary term.  Therefore neither OP nor weak OP can
fail through a singleton projective-injective insertion whose rejection
quotient is Nakayama.  This conclusion is structural and field-independent;
it is not an extrapolation from the closed Nakayama census.

## 5. Adversarial audit

1. **Direct sums.**  Section 1 explicitly proves that a quotient from a
   direct sum has one epic component and that an embedding into a direct sum
   has one monic coordinate.  The cutoff products therefore use the campaign
   definition of `Fac` and `Sub`.
2. **Linear and cyclic cases.**  Boundary indices are checked separately in
   Section 2; cyclic modules of length greater than the number of simples are
   handled by the periodic lift, not by a zero-one incidence matrix.
3. **Marked versus unmarked.**  Ordinary equality of the two products does
   not by itself prove a rooted equality.  The legal condition supplies the
   equal entries (3.3), which are removed from the multiset identity.
4. **Field scope.**  The proof uses only uniseriality, length, projective
   covers, and injective envelopes.  No algebraic-closure or finite-field
   counting is used.
5. **Scope.**  This closes all legal pairs over Nakayama quotients, not all
   legal pairs over arbitrary representation-finite algebras.

## Proposed ledger changes

1. Upgrade the Nakayama OP row from its briefing-level sketch to this
   standalone arbitrary-field proof, with the threshold bijection (2.6)--
   (2.9) as the missing justification that the top/socle chain-length
   multisets coincide.
2. Add the marked strengthening as `proved/agent`: every legal pair over a
   Nakayama algebra has equal rooted polynomials, so every inverse singleton
   PI insertion over a Nakayama quotient preserves OP coefficientwise.
