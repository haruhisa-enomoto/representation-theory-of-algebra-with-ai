# Top-exact cuts are terminal-ideal projective-dimension incidence

Date: 2026-08-19T05:22:52+09:00

Agent: codex, with the projective-dimension reformulation supplied by
internal agent `top_exact_existence`, the obstruction-space refinement by
internal agent `terminal_ideal_pd`, and the `Gamma=0` saturation argument by
internal agent `gamma_zero_incidence`

## Status

The projective-dimension criterion and the equality-case anti-incidence
theorem are proved/agent.  They sharpen the exact target in the canonical
rank-two global-dimension-four campaign; they do not prove existence of a
top-exact cut and do not prove the Cartan determinant conjecture.

## 1. Top exactness is an ordinary right-ideal condition

Use the canonical reconstruction model and notation of Claim 49.  Let the
right cut rooted at `d` be

```text
0 -> F -> I_d=D(e_dA) -> Q -> 0
```

and dualize it.  Then

```text
0 -> H=DQ -> e_dA -> DF -> 0.                         (1)
```

For an optimized terminal cut, `H` is an `a`-headed Loewy-two right ideal:

```text
0 -> T_d^r -> H -> T_a -> 0.                          (2)
```

Here `T_a,T_d` are the right simples.  Since `I_d` is injective, the long
exact sequence of the cut gives

```text
Ext_A^3(S_d,Q) ~= Ext_A^4(S_d,F).                     (3)
```

The unique degree-four source in the rank-two negative branch makes the
right side vanish exactly when `id_A F<=3`.  Finite-dimensional duality and
(1) then give

```text
the cut is one-sided top-exact
iff id_A F<=3
iff pd_(A^op) DF<=3
iff pd_(A^op) H<=2.                                   (4)
```

The final equivalence follows by dimension shifting across the projective
middle term `e_dA` in (1).

There is a useful quotient form.  Put

```text
M=rad(e_dA),             R_H=M/H.
```

After transposing the unique top corner, the right simple `T_d` has
projective dimension three in this branch, so `pd M=2`.  Dimension shifting
in

```text
0 -> H -> M -> R_H -> 0                               (5)
```

gives

```text
H is top-exact iff pd H<=2 iff pd R_H<=3.              (6)
```

More precisely, the unique possible obstruction is

```text
O(H)=Ext_(A^op)^3(H,T_d)
    ~=Ext_(A^op)^4(R_H,T_d).                           (7)
```

Thus the open existence assertion is no longer a flag statement: among the
finitely many inclusion-maximal terminal ideals (2), one must prove
`O(H)=0`.  The resolving subcategory of modules of projective dimension at
most three is not quotient-closed, so `pd M=2` does not formally imply this.

Two exact sufficient cases are worth retaining.  A terminal direct summand
of `M` is good.  Also, if `R_H` has no `T_a` composition factor, then it is
filtered by copies of `T_d`, hence has projective dimension at most three;
in particular `[M:T_a]=1` forces every terminal ideal to be good.  These
criteria are much weaker than the general rank-two negative branch.

As a bounded warning, the existing exact `GF(2)` quadratic census contains a
13-dimensional global-dimension-four algebra with Cartan matrix
`[[2,3],[3,5]]` and three pairwise incomparable terminal ideals.  Their
projective dimensions are `2,3,3`.  Thus not every maximal terminal ideal is
good, although one good ideal remains; this is not a counterexample to the
existence assertion.  The disposable exact QPA certificate and its full
presentation and engine scope are in
`.research-scratch/cartan-determinant-proof/terminal-ideal-pd/`.

## 2. Equality in the quadratic gate is anti-incidence

Retain Claim 57's notation and put

```text
w=C+q,
z_bar =r w-D-1,
z_bar'=s w-A-1.
```

For a one-sided top-exact cut, that claim proves

```text
z<=z_bar,        z'<=z_bar',
z>=pq-h_a,       z'>=pq-h_d,       h_a+h_d<=pq,       (8)

Gamma=z_bar+z_bar'-pq.                                (9)
```

If `Gamma=0`, summing (8) gives

```text
pq<=z+z'<=z_bar+z_bar'=pq.
```

All five inequalities therefore saturate:

```text
z=z_bar=pq-h_a,       z'=z_bar'=pq-h_d,
h_a+h_d=pq.                                             (10)
```

The terminal argument already makes the primary map

```text
lambda_2:(e_dE^2e_a)^(rs) -> (e_aE^3e_a)^s
```

an isomorphism and the other primary map

```text
rho_2:(e_dE^2e_a)^(rs) -> (e_dE^3e_d)^r
```

surjective.  Equation (10) makes the source and target of `rho_2` have the
same dimension, so it too is an isomorphism.  Under Claim 49 these are,
up to the fixed differential signs,

```text
u |-> alpha u,                 u |-> u beta.           (11)
```

Consequently

```text
alpha u=0 or u beta=0  implies  u=0                    (12)
```

for every central degree-two array.  Equality therefore has the opposite
of the hoped-for effect: it forbids either primary vanishing.  A proof on
this wall must use reconstruction to rule out the simultaneous
isomorphisms; it cannot obtain the delayed lift of Claim 49 from the
equality ranks themselves.

There is a finite proper strictly associative formal Yoneda shell realizing
the ranks, exact quadratic transversality, terminal exactness, and both
isomorphisms.  It is not reconstructible: the dual of its putative delayed
degree-two quotient is a closed non-boundary degree-minus-one cobar
generator.  This confirms that reconstruction is the missing hypothesis,
not another consequence of the terminal rectangle.  In the displayed
one-arrow realization the failure is also covered by the existing
one-arrow quadratic-transversality obstruction from the counterexample
thread, so the shell is evidence for the local logical boundary rather than
a new candidate algebra.

## 3. A discarded shortcut and the exact next target

A proposed monomial shortcut claimed that two nonzero primary products with
the same arrow automatically concatenate to a periodic Anick sandwich.  It
is false.  In the finite-global-dimension-nine cyclic Nakayama algebra with
Kupisch series

```text
(5,5,6,6,6,7,6),
```

the delayed relation from Claim 50 has both primary products nonzero.  They
use different marked Anick states of the middle relation, so the combined
sandwich is zero.  The inherited greedy marker cannot be discarded.

If a compatible monomial sandwich is separately known to be an actual
repeating Anick chain, its repetitions do force infinite global dimension.
For a nonhomogeneous relation system even the associated-monomial cycle can
be removed by scalar cancellations between equal-degree order-resolution
cells.  Neither observation supplies the missing universal strictness.

The live rank-two proof target now has two exact parts:

1. prove that determinant negativity forces at least one inclusion-maximal
   terminal ideal `H` with `O(H)=0`; and
2. for that same cut, use reconstruction of the delayed relation to obtain
   the two primary vanishings required by Claim 49.

At `Gamma=0`, part 2 must instead exclude the wall, because (12) shows that
the desired vanishings are impossible there.

## Evidence and audits

- The module-cut and Toda framework is Claim 49 and
  [`2026-08-18-173446-canonical-prefixes-are-module-cuts-and-the-d4-lift-is-a-toda-class.md`](2026-08-18-173446-canonical-prefixes-are-module-cuts-and-the-d4-lift-is-a-toda-class.md).
- The Euler and quadratic gates are Claims 51 and 57.
- The exact equality-case derivation and an independently executable formal
  shell audit are in the ignored campaign scratch directory
  `.research-scratch/cartan-determinant-proof/gamma-zero-anti-incidence/`.
- The cyclic Nakayama marked-state counterexample is the actual algebra in
  Claim 50; its durable verifier is
  `experiments/cartan-determinant-proof/verify-loewy-primary-countermodel.py`.

## Canonical implications

- Add the criterion (4)--(7) and the `Gamma=0` anti-incidence theorem as the
  next claim.
- Replace the vague request for a good flag by the terminal-ideal obstruction
  `O(H)`.
- Do not use the refuted implication from two monomial primary products to a
  compatible periodic sandwich.
