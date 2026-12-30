# The two-bridge package does not detect syzygy ancestry

Date: 2026-08-08T09:35:46+09:00
Agent: codex
Type: proof and diagnostic obstruction

## Purpose

Claims 6--7 constrain a hypothetical last marked return by a
Morita-context package. This note gives a finite-dimensional split algebra
in which the entire package, including tensor-stability of the final
embedding, is realized by a module with a marked top and a permanently
marked-free infinite projective tail. Nevertheless the marked simple of the
algebra has self-extensions in every degree.

Thus the package does not characterize actual syzygies of the marked simple.
Any proof must retain the ancestry condition

```text
L=Omega_A^N(S),
```

not merely the projective resolution of `L` from degree `N` onward.

## The Morita-context algebra

Let `k` be any field and put

```text
R=k[x]/(x^2),             Gamma=k[epsilon]/(epsilon^2).
```

Take the `R`--`Gamma` bimodule `N=Gamma`, with its usual right
`Gamma`-action and left `R`-action through `R -> k`. Take the
`Gamma`--`R` bimodule `M=k`, with both actions through the residue fields.
Set both Morita-context pairings equal to zero:

```text
N tensor_Gamma M -> R,          M tensor_R N -> Gamma.
```

The resulting matrix algebra

```text
A = [ R   N ]
    [ M Gamma ]
```

is a seven-dimensional split basic algebra. Let `p` and `f=1-p` be its two
diagonal primitive idempotents, with `pAp=R` and `fAf=Gamma`. Then

```text
pAf=N,          fAp=M.
```

The element `x in p rad(A) p` is nonzero modulo `p rad(A)^2 p` and satisfies
`x^2=0`. Claim 3 therefore gives

```text
Ext_A^n(S_p,S_p)!=0                         for every n>=1.       (1)
```

## An exact infinite tail inside the defective bridge

Let

```text
X=Gamma/(epsilon).
```

As a left `Gamma`-module, `X` has the infinite minimal resolution

```text
... -> Gamma --epsilon--> Gamma --epsilon--> Gamma -> X -> 0.
```

Since `N=Gamma` is projective as a right `Gamma`-module,

```text
pd_Gamma(X)=infinity,
Tor_i^Gamma(N,X)=0                            for every i>0.      (2)
```

Put `F=Gamma` and define a `Gamma`-linear embedding

```text
j:X -> M direct-sum F,          j(a)=(a,a epsilon).               (3)
```

Although the pairing `N tensor_Gamma M -> R` is zero, the composite

```text
N tensor_Gamma X
  -> N tensor_Gamma (M direct-sum F)
  -> R direct-sum (N tensor_Gamma F)
```

sends `1 tensor 1` to `(0,epsilon)` and is injective. Thus (3) has exactly
the tensor-stability inherited by the final-syzygy embedding in claim 6.

Induction gives

```text
K=Af tensor_Gamma X.
```

By adjunction, (3) defines an `A`-linear map

```text
iota:K -> Ap direct-sum Af.
```

Its `f`-component is (3), and its `p`-component is the displayed injective
map. Hence `iota` is injective. Its image lies in the radical: the first
component of (3) lies in the off-diagonal bridge `M`, and the second lies in
`epsilon Gamma`.

Let

```text
L=coker(iota).
```

Splicing the induced resolution of `K` with this short exact sequence gives
the minimal projective resolution

```text
... -> Af -> Af -> Ap direct-sum Af -> L -> 0.                    (4)
```

Consequently `S_p` occurs in the top of `L`, but

```text
Ext_A^i(L,S_p)=0                              for every i>=1.     (5)
```

The full incoming bridge has the same derived defect that claim 7 forces in
a hypothetical bounded pattern:

```text
N tensor_Gamma M ~= k -> R
```

is the zero multiplication map and has nonzero kernel. Its submodule `X=M`
nevertheless becomes derived-exact after the projective correction in (3).

## Consequence for the proof route

The data `(A,p,L)` realize every forward-tail feature currently known for a
hypothetical last return:

- the projective cover of `L` contains `Ap`;
- every later projective is supported on `f`;
- the restricted tail has infinite `Gamma`-projective dimension;
- induction recovers the ambient tail with no higher Tor;
- the tail embeds in `fAp` plus a projective, and the embedding remains
  injective after applying the outgoing bridge;
- the full incoming bridge has a nonzero multiplication defect.

But (1) and (5) show that `L` cannot be a syzygy of `S_p`: otherwise
dimension shifting would contradict the nonzero self-extensions in (1).

Therefore claims 6--7 cannot be completed by a theorem about abstract
Morita-context modules. The next argument must use the finite prefix

```text
L=Omega_A^N(S_p) -> P_(N-1) -> ... -> P_0 -> S_p,
```

for example through Yoneda multiplication, an `A_infinity` operation, or a
trace invariant that couples the prefix to the tail.

## Canonical implications

- The exact-tail/defective-bridge contrast is not by itself contradictory,
  even for a finite-dimensional split algebra with a strict square-zero
  loop.
- Tensor-stability of the final embedding does not repair this loss of
  information.
- Syzygy ancestry, rather than the complementary-corner tail alone, is the
  load-bearing datum now missing from the Extension attack.
