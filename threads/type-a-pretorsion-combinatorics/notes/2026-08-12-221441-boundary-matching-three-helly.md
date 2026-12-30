# The boundary-matching 3-Helly theorem

Date: 2026-08-12T22:14:41+09:00
Agent: codex
Type: theorem
Strand: ORI-KERNEL / TOP-MATCH

## Summary

Call a family of intervals in an oriented `A_n` a *boundary matching* if
every member has two internal boundary cuts and no two members share a cut.
Claim 68 identifies boundary-full rank-`r` families on `2r` cuts with the
special case of perfect matchings.

The proposed top-matching 3-Helly property holds in the stronger form:

> **Boundary-matching 3-Helly theorem.** Every non-image-closed boundary
> matching contains a non-image-closed subfamily of size two or three.

Equivalently, the restriction of the image-circuit hypergraph to a boundary
matching has rank at most three.  This holds for every orientation, every
path length, and every field.

The proof uses Claim 60's unique splitting of a rooted circuit into a q-stem
and an s-stem.  If both stems are nonsingleton, their two chord chains force
a bad binary crossing.  If one stem is a singleton, any two consecutive
premises of the other stem combine with it to form a ternary circuit at a
smaller root.

Thus the bipartite perfect-matching numbers in Claim 68 are governed exactly
by a graph-plus-3-uniform-hypergraph avoidance problem.  No rooted circuit of
size at least four is needed on this stratum.  All statements are
`proved/agent` and field-independent.

## 1. Chord chains attached to stems

Let `C` be a boundary matching and suppose it is not image-closed.  Choose a
minimal nonclosed subfamily at a root interval `J=[a,b]`.  By Claim 60 it
splits uniquely as

```text
C=Q disjoint_union S,                              (1)
```

where `Q` is a q-stem and `S` an s-stem at `J`.

Write a premise interval as `[l+1,r]`, so its two boundary cuts are `(l,r)`.
For a q-stem of size `p>=2`, order its premises as in Claim 60 and write

```text
Q_t=(l_t,r_t),       1<=t<=p.                     (2)
```

The alternating-subsequence description gives

```text
l_1<l_2<r_1<l_3<r_2<...<l_p<r_(p-1)<r_p,         (3)

w_(l_(t+1))=R,       w_(r_t)=L,       1<=t<p.     (4)
```

Here `l_1<=a-1`, `r_p>=b`, and all the other displayed cuts lie strictly
inside the root.  Consecutive q-premise chords cross, while nonconsecutive
ones are separated.

For an s-stem of size `q>=2`, write its chord endpoints as

```text
S_u=(m_u,s_u),       1<=u<=q.                     (5)
```

Then the same statements hold with the directions reversed:

```text
m_1<m_2<s_1<m_3<s_2<...<m_q<s_(q-1)<s_q,         (6)

w_(m_(u+1))=L,       w_(s_u)=R,       1<=u<q,     (7)
```

and `m_1<=a-1`, `s_q>=b`.

The closed numerical intervals `[l_t,r_t]` cover `[a-1,b]`: their first
left endpoint is at or before `a-1`, their last right endpoint is at or
after `b`, and consecutive intervals overlap by (3).  The same is true of
the s-chain.  Pairwise boundary disjointness makes every cross-chain endpoint
comparison below strict.

## 2. Two nonsingleton stems force a binary circuit

Assume `p,q>=2`.  The last q-premise opens at the internal cut `l_p`, and
by (4)

```text
w_(l_p)=R.                                         (8)
```

Since the s-chord intervals cover `[a-1,b]`, some `S_u=(m_u,s_u)` contains
`l_p`:

```text
m_u<l_p<s_u.                                       (9)
```

If `u<q`, then `s_u<b<=r_p`, and (7) gives `w_(s_u)=R`.  Hence

```text
m_u<l_p<s_u<r_p,       w_(l_p)=w_(s_u)=R.         (10)
```

The intervals represented by `S_u` and `Q_p` are therefore a crossing pair
with equal inner-arrow directions.  Claim 58 says that they are a nonclosed
binary circuit.

Consequently, if the original circuit contains no nonclosed pair, the only
s-chord which can contain `l_p` is the last one.  Equation (9) then forces

```text
m_q<l_p.                                           (11)
```

Apply the same argument with q and s interchanged.  The last s-premise opens
at `m_q`, whose direction is `L`; if any q-chord other than `Q_p` contains
it, that chord and `S_q` form a crossing pair whose two inner arrows are
both `L`.  Binary safety therefore forces

```text
l_p<m_q.                                           (12)
```

Equations (11)--(12) contradict one another.  Thus whenever both stems are
nonsingleton, the circuit contains a nonclosed pair.

## 3. A singleton stem localizes the other chain

It remains to consider a circuit with, say, a singleton q-stem `{X}` and an
s-stem

```text
S={Y_1,...,Y_q},       q>=2.                       (13)
```

The singleton condition means that `X` contains `J` and maps epimorphically
onto it.  Let `P_u=Y_u intersect J` be the ordered quotient-image intervals
of the s-cover.  Choose any consecutive pair `P_u,P_(u+1)` and put

```text
K=P_u union P_(u+1).                               (14)
```

Claim 60's transition data say that the internal left and right cuts of this
pair have directions `L` and `R`.  Therefore `Y_u,Y_(u+1)` form an s-stem
of size two at `K`.  This remains true at an endpoint of the original cover:
the permitted exterior lift of the first or last premise is exactly the
boundary condition for the corresponding map out of `K`.

Moreover `K subseteq J subseteq X`.  At an internal left endpoint of `K`,
the boundary cut is one of the s-transition `L` cuts; at an internal right
endpoint it is one of the s-transition `R` cuts.  If an endpoint of `K`
coincides with one of `J`, the required condition is inherited from the
nonzero map `X->J`.  Hence

```text
X -> K
```

is nonzero with image all of `K`: `{X}` is a q-stem at `K`.  Also `X!=K`,
because either `K` is a proper subinterval of `J` or `K=J` and `X` was
already a nonroot singleton premise.

It follows that

```text
{X,Y_u,Y_(u+1)}                                    (15)
```

is a ternary rooted circuit at `K`.  The dual argument handles a singleton
s-stem and a nonsingleton q-stem.  If both stems are singletons, the original
circuit is already binary.

Together with Section 2, this proves the boundary-matching 3-Helly theorem.

## 4. Consequences for the top kernel

Under Claim 68's matching bijection, a top-boundary family is image-closed
if and only if its perfect matching avoids:

1. the binary crossing pairs of Claim 58; and
2. the ternary circuits consisting of a singleton stem and two consecutive
   premises of the opposite stem.

This is an all-rank equivalence, not a conclusion extrapolated from the
rank-seven census.  In particular, the zero `>3 correction` column in the
exact data is now explained uniformly.

The theorem does not by itself enumerate the bipartite matching class.  It
does reduce the task from avoidance of Claim 60's unbounded circuit family to
one explicitly local rank-three hypergraph.  Section 5 writes that hypergraph
directly in chord language.  The resulting exact binary-plus-ternary transfer
is constructed in
[`The decorated opener transfer for image-closed matchings`](2026-08-12-222644-decorated-top-matching-transfer.md).

## 5. Explicit forbidden chord patterns

The ternary condition has a particularly simple form after the binary
crossings have been excluded.  Let `w_i` be the direction at cut `i`.  A
boundary matching is image-closed if and only if it avoids both of the
following patterns.

**Binary pattern.** Two chords `(a,c),(b,d)` with

```text
a<b<c<d,       w_b=w_c.                           (16)
```

**Ternary pattern.** Three chords

```text
(e,f), (a,c), (b,d)
```

with

```text
e<a<b<c<d<f,
w_a=w_b != w_c=w_d.                               (17)
```

To prove necessity in (17), start with a binary-safe ternary circuit.  By
Section 3 it consists of a singleton stem and a crossing two-premise stem.
Write the crossing pair as `(a,c),(b,d)`, `a<b<c<d`, and the singleton as
`(e,f)`.  The singleton spans the two inner cuts `b,c`.  If `a<e`, then
`(a,c)` and `(e,f)` are a crossing pair, and the singleton boundary condition
gives `w_e=w_c`, contradicting binary safety.  Hence `e<a`.  Dually, if
`f<d`, then `(e,f)` and `(b,d)` give a bad binary pair; hence `d<f`.
The singleton-versus-pair boundary conditions now reduce to

```text
w_a=w_b,       w_c=w_d,
```

while binary safety of the middle crossing gives `w_b!=w_c`.  This is (17).

Conversely, suppose (17) occurs and put

```text
K=[a+1,d].
```

If `(w_b,w_c)=(L,R)`, the two crossing chords give an s-stem of size two at
`K`; the equalities `w_a=L,w_d=R` make the enclosing chord `(e,f)` a q-stem
singleton at `K`.  If `(w_b,w_c)=(R,L)`, the roles are dual.  Thus (17)
always gives a ternary circuit.  Claim 69 shows that (16)--(17) exhaust every
possible failure.

For an alternating word, directions are cut parities.  The criterion becomes:

```text
binary:   b and c must have opposite parity at every crossing;

ternary:  no enclosing chord may surround crossing chords with
          a,b of one parity and c,d of the other parity.        (18)
```

Equivalently, inside every chord, the chords of each fixed alternating
endpoint type (`L`--`R` or `R`--`L`) must be noncrossing.  This is the exact
finite combinatorial class counted by `1,3,12,56,289,1600,9330,...`; Claim 70
gives its all-rank decorated opener recurrence.

## Canonical implications

- Add the boundary-matching 3-Helly theorem as Claim 69.
- Include the complete binary--ternary forbidden chord characterization
  (16)--(18) in Claim 69.
- Upgrade Claim 68's observed vanishing of the `>3 correction` from a
  rank-seven computation to an all-rank, all-orientation theorem.
- Replace O9's open 3-Helly discriminator by construction of the exact
  binary-plus-ternary transfer or an equivalent determinant, continued
  fraction, or bijection.
