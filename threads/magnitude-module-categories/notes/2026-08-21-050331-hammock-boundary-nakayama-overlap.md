# Hammock boundary injections and the Nakayama-overlap obstruction

Date: 2026-08-21T05:03:31+09:00
Agent: Codex (GPT-5)

## Scope

Retain the hypotheses and notation of Claim 3. Thus `A` is a basic
representation-finite, representation-directed algebra over an algebraically
closed field, `E` is simple, `B=A/AeA`, and `H=H_E` is the finite simple
composition hammock. Let `h=dim_E`, and write `p` for the common number of
projective and injective vertices of `H`. Its unique source is `P(E)` and its
unique sink is `Q(E)`.

Split the crossing arrows as

```text
X_in  = { M -> Y | M in B, Y in H },
X_out = { Y -> M | Y in H, M in B },
x_in=|X_in|,  x_out=|X_out|.
```

This note proves that the two boundary sets inject into the two finite-hammock
boundaries. Iyama's Nakayama bijection then puts both into one set of `p-1`
slots and reduces the missing boundary inequality to one exact overlap rank.

## Entering arrows mark non-source hammock projectives

Take an entering arrow `M -> Y`. The module `M` is not injective. Indeed, if
it were injective, its minimal left almost-split map would be the canonical map
from `M` to the indecomposable summands of `M/soc M`. Since `h(M)=0`, all
those summands have `h=0`, contrary to `h(Y)>0`.

The almost-split sequence starting at `M` is therefore

```text
0 -> M -> theta^-(M) -> tau^-(M) -> 0.
```

Since `Y` is a middle summand and `h(M)=0`, additivity gives

```text
h(tau^-(M)) = sum_(Z | theta^-(M)) h(Z) >= h(Y)>0.
```

Thus `p(M):=tau^-(M)` belongs to `H`. Its translate is the outside vertex
`M`, so `p(M)` is projective in the induced hammock. It is not the source,
because it is not projective as an `A`-module.

This assignment is injective on entering arrows. If two arrows had the same
marker `p`, their outside source would be the same module `tau p`. But a
projective vertex of a finite hammock is thin, so `h(p)=1`; applying `h` to the
almost-split sequence ending at `p` shows that its middle term has precisely
one `H`-summand, with multiplicity one. Hence there is precisely one entering
arrow with marker `p`.

Consequently there is a canonical injection

```text
i_in : X_in -> Proj(H) - {P(E)},
i_in(M -> Y)=tau^-(M).                              (1)
```

## Leaving arrows mark non-sink hammock injectives

The dual argument applies to a leaving arrow `Y -> M`. The outside target
`M` cannot be projective: otherwise `Y` would be a summand of `rad M`, while
`h(M)=h(rad M)=0`. The almost-split sequence ending at `M` then gives
`h(tau M)>0`. Put `q(M)=tau M`. Since `tau^-(q(M))=M` is outside `H`, this
is an injective vertex of `H`; it is not the sink because it is not injective as
an `A`-module. Thinness at the injective boundary again proves uniqueness.

Thus

```text
i_out : X_out -> Inj(H) - {Q(E)},
i_out(Y -> M)=tau(M)                                (2)
```

is also injective.

## Iyama's common slot set

Ringel--Vossieck realize `k(H)` as the category of indecomposable objects in a
finite category of modules with projective socle. Iyama IV, Theorem `XCD`,
therefore supplies the bijective Nakayama map

```text
nak^-_H : Inj(H)-{Q(E)} -> Proj(H)-{P(E)}.           (3)
```

In Iyama's notation the omitted points are `ind^-_0` and `ind^+_0`; for a
finite hammock these are exactly its unique sink and source. Equivalently,
`nak^-_H(q)` is the terminal singleton in the eta ladder

```text
eta_0^+(q)=theta^-(q),
eta_1^+(q)=theta^+theta^-(q)-q,
eta_i^+(q)=theta^+eta_(i-1)^+(q)-tau^+eta_(i-2)^+(q).
```

Define the two subsets of the common slot set

```text
I = image(i_in),
O = nak^-_H(image(i_out)),
m_E = |I intersect O|.
```

Both `I` and `O` lie in a set of cardinality `p-1`. Therefore

```text
x_in+x_out
 = |I|+|O|
 = |I union O|+|I intersect O|
 <= p-1+m_E.                                        (4)
```

Combining (4) with Claim 3 shows that the directed primitive-deletion boundary
lemma is reduced to

```text
m_E <= c_E,                                         (5)
```

where `c_E` is the number of new irreducible arrows in `B-mod`. In
particular,

```text
delta_E=p-1+c_E-x_in-x_out >= c_E-m_E.
```

This is strictly sharper than treating the entering and leaving boundaries
separately. It also identifies the role of Iyama's eta ladders: they do not
pair individual crossing arrows directly, but identify which two boundary
arrows compete for the same hammock slot.

## Exact diagnostic

The eta recurrence above was implemented intrinsically from each simple
hammock and checked on all 373 directed primitive-idempotent deletions in the
existing 75-algebra `GF(2)` corpus. In every case, (1)--(3) gave injections
and a bijection of the asserted boundary sets, and (5) held. The command was

```text
uv run python \
  .research-scratch/magnitude-module-categories/boundary-nakayama-overlap.py
```

The run used QPA right modules and AR knitting through the repository Python
binding to the source-faithful Rust QPA engine; no length-bounded module census
or knitting cap was used. This remains finite diagnostic evidence for (5),
not its proof.

The stronger arrow-by-arrow guess is false. In `D5_quot_0` with the second
primitive idempotent deleted, the eta overlap has size five and the quotient
has seven new irreducibles, but the five naively spliced endpoint pairs are not
the new arrows. Iyama rejection must first minimize the restricted source
maps. Hence (5) is a rank/noncancellation statement, not a literal endpoint
matching.

## Current obstruction

It remains to prove (5). The most precise route is Iyama's finite-rejection
source-map formula: apply the left `B`-adjoint to the `A`-source maps and
minimalize. Each eta overlap should contribute an independent surviving
summand. Directedness should make the resulting overlap matrix triangular,
while the Nakayama-pair nondegeneracy supplies its nonzero diagonal. What is
not yet written down is the exact radical-layer map whose rank is bounded by
`c_E`.

## Canonical implications

- Add the two boundary injections and inequality (4) as a proved claim.
- Replace the former two-part adjoint/slot obstruction by the single
  Nakayama-overlap inequality (5).
- Keep the full conjecture open; (5), the directed equality characterization,
  and the nondirected case remain unresolved.
