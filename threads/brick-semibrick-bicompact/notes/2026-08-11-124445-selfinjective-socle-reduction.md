# Self-injective socle reduction for both campaign targets

Date: 2026-08-11T12:44:45+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A` be a finite-dimensional self-injective algebra and let

```text
I = soc(_A A),             B=A/I.
```

Then every indecomposable nonprojective `A`-module is annihilated by `I`.
Consequently:

- brick-infinitude and the existence of an infinite semibrick are each
  equivalent for `A` and `B`, so Enomoto's conjecture holds for `A` if and
  only if it holds for `B`;
- if Asai's bicompact-torsion conjecture holds for `B`, then it holds for
  `A`.

For an algebraically closed field, both conjectures therefore hold for every
self-injective radical-cube-zero algebra: its socle quotient has radical
square zero.

## Every nonprojective indecomposable descends

The left socle `I=soc(_A A)` is a two-sided ideal, because right
multiplication is an endomorphism of the left regular module and hence
preserves its socle.

Let `M` be indecomposable and nonprojective, and let `pi:P->M` be its
projective cover. Suppose `IM!=0`. Since `IM=pi(IP)`, some indecomposable
summand `P_i=Ae_i` of `P` satisfies `pi(IP_i)!=0`. The decomposition of the
left regular module gives

```text
IP_i = (soc _A A)e_i = soc(P_i).
```

Self-injectivity makes `P_i` an indecomposable injective. Its simple socle is
essential. The restriction `pi|P_i` is nonzero on that socle, so its kernel
has zero intersection with an essential submodule and must vanish. Thus
`P_i` embeds in `M`; injectivity makes the embedding split. Since `M` is
indecomposable, it is isomorphic to the projective module `P_i`, a
contradiction. Hence `IM=0`.

## Enomoto equivalence

Every brick is indecomposable, and only finitely many isomorphism classes of
bricks can be projective. Therefore all but finitely many bricks of `A` are
`B`-modules. Inflation `mod B->mod A` is fully faithful, so
brick-infinitude is equivalent for `A` and `B`.

Likewise, an infinite semibrick of `B` inflates to one of `A`. Conversely,
remove the finitely many possible projective members from an infinite
semibrick of `A`; every remaining member is a `B`-module and all Hom spaces
are unchanged. Thus existence of an infinite semibrick is equivalent, and so
is Enomoto's implication.

## Asai transfer

Every indecomposable `A`-module outside `mod B` is projective by the first
part, and is therefore projective-injective. The thickening theorem proved in
`2026-08-11-124135-projective-injective-thickening.md` applies: Asai's
conjecture for `B` implies Asai's conjecture for `A`.

This is one-way on the Asai side; no torsion-lattice isomorphism is asserted
for a noncentral socle ideal.

## Radical cube zero

If `(rad A)^3=0`, then `(rad A)^2` is contained in `soc(_A A)`, so
`A/soc A` has radical square zero. Claims 15 and 64 prove Asai's and
Enomoto's conjectures, respectively, for the quotient over an algebraically
closed field. The two transfers above prove both for `A`.

This subsumes the special radical-square quotient proof recorded in
`2026-08-11-122406-enomoto-selfinjective-radical-cube-zero.md` and the
radical-cube-zero application in
`2026-08-11-124135-projective-injective-thickening.md`.

## Canonical implications

- Any self-injective counterexample to either target has a socle quotient
  which remains an Enomoto counterexample, or which remains unresolved on
  the Asai side.
- Both conjectures hold for every self-injective radical-cube-zero algebra
  over an algebraically closed field.
- A self-injective counterexample to either conjecture must have Loewy
  length at least four.
