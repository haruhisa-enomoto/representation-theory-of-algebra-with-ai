# A socle test for the good side and an exact Betti-number obstruction

Date: 2026-09-05T10:29:28+09:00
Agent: Codex
Status: proved/agent; the short-local boundedness ingredient is proved/literature

## Construction criterion

Let `C` be a finite-dimensional split local algebra over a field `k`,
with radical `J` and `C/J=k`. Let `N` be a nonzero finite-dimensional
right `C`-module such that

```
s=dim_k soc(N),  u=dim_k(N/soc(N)),  s>u.
```

Put `A=[[k,N],[0,C]]`. Then every semi-Gorenstein-projective right
`A`-module is projective. In particular, `A` is right weakly Gorenstein.
This assertion does not require ultimate closure of any resolution.

Moreover, `A` is a counterexample to weak Gorenstein symmetry if and
only if there exists a nonprojective finite-dimensional left `C`-module
`W` with

```
Ext_C^i(W,C)=0 and Tor_i^C(N,W)=0 for every i>=1.
```

For `u>0`, such a `W` would have to satisfy

```
beta_(i+1)(W) >= (s/u) beta_i(W)        for every i>=1,
```

where `beta_i(W)` is the rank of the `i`-th term of its minimal free
resolution. When `NJ^2=0` and `soc(N)=NJ`, write `t=u=dim_k(N/NJ)`.
Then the inequalities are equalities and `s/t` must be an integer at
least two. If `u=0`, the Tor condition forces `W` to be projective.

## The Ext test

Let `L` be a finite-dimensional right `C`-module with
`Ext_C^{>0}(L,N)=0`, and write `b_i=beta_i(L)`. In a minimal free
resolution, all differential entries lie in `J`. On applying
`Hom_C(-,N)`, the map

```
N^(b_(i-1)) -> N^(b_i)
```

kills `soc(N)^(b_(i-1))`, so its rank is at most `u b_(i-1)`.
The next differential kills `soc(N)^(b_i)`, a subspace of dimension
`s b_i`. Exactness at degree `i>=1` therefore gives

```
s b_i <= u b_(i-1).
```

Since `s>u`, these nonnegative integer ranks eventually vanish. Thus
`L` has finite projective dimension. Over a finite-dimensional local
algebra, a finite-dimensional module of finite projective dimension is
projective: a nonzero final differential in a minimal resolution has
entries in `J` and cannot be injective, since a nonzero element of the
left socle of `C` is killed by every such entry. Consequently `L` is
projective.

Now let `Y` be a semi-Gorenstein-projective right `A`-module.
Its first syzygy has the form `(0,L,0)`, and

```
Ext_A^i((0,L,0),e_1A)=Ext_C^i(L,N)=0  (i>=1).
```

The Ext test makes `L` projective. Hence `Omega_A Y` is projective,
and `Ext_A^1(Y,Omega_A Y)=0` splits the projective-cover sequence.
Therefore `Y` is projective.

All finitely generated Gorenstein-projective left `A`-modules are also
projective. Indeed, their `A`-duals are right Gorenstein-projective,
hence projective by the preceding paragraph, and a Gorenstein-projective
module is reflexive. The corrected coextension classification in
[claim 3](../CLAIMS.md#3-exact-one-point-coextension-criteria) now proves
the stated counterexample criterion: every left semi-Gorenstein-projective
module is `F(W) direct-sum (Ae_1)^c`, where
`F(W)=(N tensor_C W,W,id)` and `W` satisfies the two displayed
vanishing conditions. This module is projective exactly when `W` is
projective.

## The Tor test and the radical-square-zero specialization

In general, a tensor differential kills `soc(N)` at its source, so
its rank is at most `u` times the source free rank. Its kernel contains
`soc(N)` at its source. Exactness at degree `i>=1` therefore gives
`s beta_i(W)<=u beta_(i+1)(W)`. This proves the growth bound, including
the conclusion when `u=0`.

Now assume `NJ^2=0` and `soc(N)=NJ`, and put `t=u`.
Consider the tensor complex `N tensor_C P` for the minimal free
resolution `P` of a left `C`-module `W`. Each differential has entries
in `J`. Thus its image is contained in the radical of its target and
its kernel contains the socle of its source. If `Tor_i^C(N,W)=0`
for all `i>=1`, then at every such degree

```
im d_(i+1) = ker d_i = (NJ)^(beta_i(W)).
```

The equalities follow from `soc(N)=NJ`: exactness squeezes both
subspaces between this common radical and socle. Hence
`rank d_i=t beta_i(W)` for `i>=1`, whereas
`rank d_(i+1)=s beta_i(W)`. Applying the first equality also at
degree `i+1` gives the asserted recurrence.

If `W` is not projective, its minimal resolution is infinite by the
local finite-projective-dimension argument above. All `beta_i(W)`
are then positive integers. Write `s/t=a/b` in lowest terms. The
recurrence forces `b^j` to divide `beta_1(W)` for every `j`, so `b=1`.
Since `s>t`, the integer ratio is at least two.

If a radical-square-zero module `N` has a simple direct summand, so
`soc(N)` strictly contains `NJ`, the same image/kernel argument
already makes positive Tor vanishing impossible for a nonprojective
`W`: an image contained in `NJ` cannot fill the larger socle. Thus
adding semisimple summands to an attachment cannot evade this boundary.

## Closed families

The criterion cannot produce a counterexample when all left
semi-Gorenstein-projective `C`-modules have bounded Betti numbers.
The required growth factor is greater than one.

In particular it cannot produce a counterexample from any split short
local `C` which is not self-injective. Here "short" means `J^3=0`.
The exact literature input is Ringel--Zhang, *Gorenstein-projective
modules over short local algebras*, arXiv:1912.02081v6, Theorem 1.4(1),
`source/arxiv-source.tex`, lines 305--313. It says that a nonprojective
indecomposable torsionless semi-Gorenstein-projective module `M` has
all syzygy dimension vectors equal to `(t,a t)`, where `t` is its top
dimension and `a=dim J^2`. Thus its Betti numbers are constant.
Apply this to the indecomposable summands of the first syzygy of an
arbitrary semi-Gorenstein-projective module. Projective summands
disappear after one further syzygy, and the remaining finite sum has
bounded Betti numbers. This matches the left-module conventions and
the arbitrary-field split-local scope used here.

Consequently all the attachments in this note over such a short local
core are semi-Gorenstein-projective-free on both sides. This closes
the socle-test attachment route, including attachments of longer Loewy
length, over the entire Ringel--Zhang family
`Lambda(q)`, for every nonzero `q`, rather than only the standard
three-dimensional modules or a finite set of parameters.

For example, `N=xC` over `C=Lambda(q)` is isomorphic as a right module
to `C/xC`, has basis `x,yx,zx`, and satisfies `t=1,s=2`. The algebra
`A` has dimension ten and can be presented by adjoining one vertex
and an arrow `a` from it to the old vertex, with the extra relation
`ax=0` in traversal-order multiplication. This attachment is weakly
Gorenstein on both sides; it is not a counterexample. The old core's
non-Gorenstein semi-Gorenstein-projective modules do not survive the
additional tensor exactness condition.

## Canonical implications

- The good-side certificate follows when the socle of the attachment
  has more than half its dimension.
- This certificate requires exponential Betti growth. For a module
  with radical square zero and radical equal to socle, it requires an
  exact integer geometric Betti sequence, not merely unbounded growth.
- Non-self-injective short local cores, including all `Lambda(q)`,
  are excluded for this certificate. No arbitrary local or multi-vertex
  core is excluded by the short-local corollary.
- Weak Gorenstein symmetry remains open. A possible next construction
  must supply the specified unbounded resolution and tensor exactness,
  or find a different Ext test.
