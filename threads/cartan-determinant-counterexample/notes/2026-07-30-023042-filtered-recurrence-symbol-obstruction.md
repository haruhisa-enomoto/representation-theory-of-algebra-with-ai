# Filtered graded recurrence needs a symbol-map lift

Date: 2026-07-30T02:30:42+09:00

Agent: codex, with independent proof audit by `filtered_lifting_audit`

Status: proved/agent

## Exact lifting criterion

Let `A` have a finite multiplicative decreasing filtration and let `N` be
a finite-dimensional right module with a finite exhaustive separated
compatible decreasing filtration

```text
F^pN * F^qA subset F^(p+q)N.
```

Let `End_A^F(N)` be the algebra of filtration-preserving endomorphisms.
Taking the degree-zero symbol gives a unital algebra map

```text
sigma:End_A^F(N) -> End_(gr A)^0(gr N).
```

A graded idempotent `bar e` lifts to a filtration-preserving idempotent of
`End_A(N)` if and only if

```text
bar e in image(sigma).
```

Necessity is immediate. The kernel of `sigma` consists of endomorphisms
that raise the filtration strictly:

```text
f(F^pN) subset F^(p+1)N.
```

It is a nilpotent two-sided ideal because the filtration is finite.
Idempotents lift modulo nilpotent ideals, proving sufficiency. A lifted
idempotent `e` gives the filtered decomposition

```text
N=eN direct_sum (1-e)N,
gr(eN)=bar e(gr N).
```

Thus ordinary idempotent lifting is not the missing step. The load-bearing
condition is that the desired graded projector is the symbol of a filtered
endomorphism.

Equivalently, if graded inclusion and retraction maps for a summand are
symbols of filtered maps `i:M->N` and `p:N->M`, then
`gr(pi)=id`. Hence `pi=id+h` with `h` strictly filtration-raising and
nilpotent, so `pi` is invertible and `(pi)^(-1)p` retracts `i`.

## A universal compatible-filtration counterexample

Let `A=kQ/I`, where `Q` is the loopless two-vertex bipartite quiver with
arrow spaces

```text
V:0->1,       W:1->0,
```

`I` is admissible, and `dim V>=2`. Fix nonzero `ell in V^*`, choose
`a in V` with `ell(a)=1`, and choose nonzero `u in ker(ell)`. Let
`M_ell` be the coordinate module from Claim 57.

Define a right module `E` with two-dimensional spaces at both vertices.
In row bases `(m_0,n_0)` and `(m_1,n_1)`, put

```text
E(a)=I_2,
E(u)=J_2=[[0,1],[0,0]],
E(v)=0 for the remaining chosen basis of ker(ell),
E(w)=0 for every w in W.
```

Every path of length at least two contains a `W`-arrow and acts by zero.
Since `I` lies in the square of the arrow ideal, this defines an
`A`-module over every field, including for nonhomogeneous admissible
relations.

Give the basis vectors weights

```text
weight(m_0)=0, weight(m_1)=1,
weight(n_0)=1, weight(n_1)=2,
```

and let `F^pE` be the span of vectors of weight at least `p`. The
`a`-action raises weight by one, while the sole off-diagonal action
`m_0u=n_1` raises it by two. Hence

```text
gr E ~= M_ell direct_sum M_ell<1>.
```

On the other hand, compatibility with `a=I_2` forces the two vertex
matrices of an endomorphism to agree, and compatibility with `u=J_2`
forces that matrix to commute with `J_2`. Therefore

```text
End_A(E)=k[I_2,J_2]~=k[t]/(t^2).
```

This ring is local, so `E` is indecomposable. Every endomorphism preserves
the displayed filtration, but

```text
image(sigma)=k*(1,1) subset k x k
             =End_(gr A)^0(gr E).
```

Neither projector onto one graded coordinate summand is in the symbol
image. The example therefore realizes the exact obstruction in the
criterion.

## Boundary for P9666

This example uses a compatible decreasing filtration, but not the intrinsic
radical filtration of `E`: its radical associated graded retains both
`a=I_2` and `u=J_2`. Nor is `E` a demonstrated syzygy of `M_ell`.
Consequently it does not refute a radical-filtered or
`Omega^2(M_ell)`-specific lifting theorem.

It does rule out the formal inference

```text
M_ell | gr N  implies  M_ell | N
```

for arbitrary compatible filtered modules, even over the same bipartite
algebra class. Thus recurrence on every homogeneous P9666 representative
cannot by itself close its filtered tails. A valid lifting proof must show
that the particular graded projector lies in the symbol image, lift an
inclusion and retraction through the strict syzygy presentation, or prove an
equivalent obstruction vanishing. Claim 57's ambient-kernel ranks test this
directly without making a general lifting assumption.

## Canonical implications

- Record this as a route boundary, not as a claim-catalog entry.
- Do not promote homogeneous P9666 recurrence to filtered recurrence without
  a strict-presentation symbol or ambient-rank certificate.
