# Second self-Ext for square-zero extensions of a generalized Kronecker algebra

Date: 2026-09-05T13:02:46+09:00
Agent: Codex
Status: proved/agent

## Statement

Let `B_m=k(0 => 1)` be the path algebra with `m>=2` parallel arrows,
over any field. Choose two arrows `a,b` in an arrow basis, and let `I`
be a finite-dimensional `B_m`-bimodule such that

```text
b:e_1 I e_j -> e_0 I e_j,
a:e_i I e_0 -> e_i I e_1
```

are isomorphisms for all `i,j`, where the first map is left multiplication
and the second is right multiplication. Put `A=B_m semidirect I`, with
`I^2=0`. Products are in traversal order and modules are right modules.

**Theorem.** Every finite-dimensional `A`-module of projective dimension
exactly two has nonzero second self-Ext. The assertion holds also for left
modules. Consequently, every self-orthogonal module of projective dimension
at most two has projective dimension at most one, has a classical tilting
completion, and has at most two nonisomorphic indecomposable summands.

This strengthens the earlier
[completion theorem](2026-09-05-114637-pd2-completion-for-kronecker-square-zero-extensions.md)
from two to arbitrarily many forward arrows and strengthens its conclusion
to second-Ext nonvanishing. It applies to every matrix form in that note,
not just the zero-matrix subfamily. No assumption on the global dimension
of `A` is made.

## The resolution and its multiplicities

The case `I=0` is hereditary. Suppose `I!=0`. Put `V=e_1 I e_0` and
`r=dim_k V>0`. The four corner spaces are the copies

```text
V,        bV,        Va,        bVa,
```

each of dimension `r`. With `P_i=e_iA`,

```text
dim P_0=(r+1,m+r),          LL(P_0)=4,
dim P_1=(r,r+1),            LL(P_1)=3.
```

These Loewy lengths follow directly from `I^2=0`, the absence of
composable arrows in `B_m`, and the nonzero space `bVa`. In particular
`rad^2 P_1=Va` and `rad^3 P_0=bVa`. Both projective endomorphism
radicals consist of elements of `I`.

Let `N` have projective dimension two. Its last nonzero projective in
a minimal resolution embeds in a projective radical of Loewy length at
most three, and therefore has the form `P_1^s`, `s>0`.

If `Ext^2(N,N)=0`, the map
`Hom(P_middle,N) -> Hom(P_1^s,N)` is onto. Every map in its image
lands in `rad N`. A simple `S_1` in `top N` would give a map
`P_1 -> N` with nonradical image, by projective lifting. Hence
`top N=S_0^t`, and the resolution is

```text
0 -> P_1^s --d_2--> P_0^u direct-sum P_1^v --d_1--> P_0^t
  -> N -> 0.                                               (1)
```

The entries of `d_1` on `P_0^u` lie in `e_0 I e_0=bV`, and
annihilate `(bV)^u`. Since `(P_1^s)e_0` has dimension `rs`,
exactness gives `s>=u`.

On the other hand, restrict the injective map `d_2` to
`(rad^2 P_1)^s=(Va)^s`. Its component into `P_1^v` is zero, because
the relevant radical endomorphisms belong to `I` and `I^2=0`. Its
component into `P_0^u` has image in `(bVa)^u`. Thus `s<=u`, so

```text
s=u>0.                                                     (2)
```

At vertex zero, (1)--(2) give `dim(Omega N)e_0=u+rv`. Since
`Omega N` embeds in `rad(P_0^t)`, whose vertex-zero dimension is
`rt`,

```text
u+rv<=rt,              v<t.                                (3)
```

Up to this point the calculation generalizes the multiplicity argument
in the previous note. It uses only the two bijective actions, regardless
of the remaining `m-2` arrows.

## Reduction modulo the square-zero ideal

Write `bar N=N/NI`. Tensoring the presentation in (1) with `B_m`
is right exact. The `P_0^u -> P_0^t` component becomes zero, because
its entries lie in `I`. Thus `bar N` has a presentation

```text
(e_1B_m)^v -> (e_0B_m)^t -> bar N -> 0,
dim(bar N)e_0=t,       q:=dim(bar N)e_1 >= mt-v.             (4)
```

No preservation of Ext under tensoring is being asserted here.

Now consider the differential

```text
delta: Hom_A(P_0^u direct-sum P_1^v,N) -> Hom_A(P_1^u,N)
```

which computes `Ext_A^2(N,N)` as its cokernel. Compose `delta`
with the surjection

```text
Hom_A(P_1^u,N) -> Hom_A(P_1^u,bar N) = (bar N e_1)^u.
```

The `Hom_A(P_1^v,N)` part contributes zero after this quotient:
the corresponding component of `d_2` consists of radical endomorphisms
of `P_1`, all belonging to `I`. The remaining contribution factors
through `Hom_A(P_0^u,bar N)`, which has dimension `ut` by (4).
The target has dimension `uq`. Therefore

```text
dim Ext_A^2(N,N) >= u(q-t)
                 >= u((m-1)t-v)
                 > 0,                                    (5)
```

where the strict inequality uses `m>=2` and (3). This contradicts
the assumed vanishing and proves the theorem. In fact (5) holds for
every projective-dimension-two module with top supported at vertex zero;
a top containing `S_1` already forces nonvanishing by the earlier
projective-lifting argument.

Passage to the opposite algebra, followed by swapping the two vertices,
interchanges the roles of the bijective left and right actions. The same
proof therefore applies to left modules. The completion assertion is
the classical universal-extension construction for self-orthogonal modules
of projective dimension at most one, recalled in the
[rank-two global-dimension-two note](2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md).

## Finite verification

The [verification record](../../../results/boundedness-counterexample/equal-corner-square-zero-pd2.md)
constructs seven modules of projective dimension two over `GF(2)`:
the inflated hereditary projective at vertex zero over all five old
normal forms, and loop quotients over two examples with three and four
forward arrows. QPA checks the algebra dimensions, projective Loewy
lengths, minimal-resolution multiplicities, and (5). The lower bound is
an equality in each of these seven examples.

The finite computation supports only those displayed examples. The
unrestricted statement follows from the proof above.

## Canonical implications

- Replace claim 63 by this stronger statement. In particular all sixteen
  hosts identified in Section 4 of the previous note have no
  self-orthogonal module of projective dimension exactly two.
- Additional forward arrows do not escape the obstruction while the two
  bijective actions persist. A new square-zero-extension construction
  needs different bimodule structure.
- The full Boundedness goal remains open. The proof does not exclude
  self-orthogonal modules of higher or infinite projective dimension,
  nor genuinely derived presilting objects.
