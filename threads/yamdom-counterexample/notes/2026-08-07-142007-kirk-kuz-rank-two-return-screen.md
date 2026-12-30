Date: 2026-08-07T14:20:07+09:00
Agent: codex
Type: computational checkpoint

# Kirkman--Kuzmanovich rank-two return screen

## Outcome

The first growing two-simple finite-global-dimension route did not produce a
module rigid through degrees one, two, and three.  It did, however, yield a
new verified rank-two `phi=3` example over `GF(2)`:

```text
Gamma = FiniteGlobalDimKirkKuz(GF(2),3),
A = T(Gamma),
M = inflation of RandomModule_Gamma(1,2; seed=460),
dim Ext_A^1..Ext_A^4(M,M) = 0,0,9,16.
```

Here `dim Gamma=23`, `gldim Gamma=7`, and `A` is connected self-injective of
dimension `46` with two simples.  The module `M` has dimension vector
`(6,13)` and is indecomposable nonprojective.  The durable computation is
[`results/yamdom-counterexample/kirk-kuz-rank2-phi3.md`](../../../results/yamdom-counterexample/kirk-kuz-rank2-phi3.md).

## Derived-return reduction used in discovery

For a base projective `P_i`, the first inflated return is

```text
Ext^1_{T(Gamma)}(P_i,P_i) = Hom_Gamma(I_i,P_i),
```

with the appropriate indecomposable injective.  This avoids constructing the
trivial extension.  It reproduced the direct small-parameter values:

```text
Green n=2:       9,4
Kirk--Kuz n=2:   1,1.
```

For Kirk--Kuz parameters `3..10`, both projective Hom spaces vanish.  Direct
certification at parameter three shows that this only shifts the return one
step: the first projective has profile `[0,36,4,496]`.

QPA 1.36's `DescriptionOfFiniteProjComplex` returns a multiplicity vector,
while `ProjectiveToInjectiveFiniteComplex` reads it as a vertex list.  A
temporary wrapper expanded multiplicities before invoking the exposed QPA
star, dual-map, direct-sum, and complex operations.  Its `H^0(nu^2P_i)`
values matched the direct `Ext^1` values above.  Repeated orbit construction
still scales poorly, so the successful discovery screen used ordinary base
Ext and Nakayama computations and reserved the generic trivial-extension
conversion for concrete candidates.

## Exact and sampled search cells

- At Kirk--Kuz parameter three, all `413` indecomposables through length four
  were screened.  Twelve passed the exact inflated-`Ext^1` necessary test;
  every one already had nonzero `Ext^2_Gamma(M,M)`.
- A reproducible sample with one projective source, one to three projective
  range summands, and seeds `0..499` produced `1,349` nonzero modules, `868`
  indecomposables, and `238` projectives.  Among the nonprojectives, `103`
  passed the inflated-`Ext^1` screen and `15` passed the easy degree-two
  obstructions.  Seed `460` was the only one for which the additional
  ordinary Nakayama `Ext^1` term also vanished; it is certified above and
  returns in degree three.
- The complementary parameter-three base-rigid module from
  `RandomModule(1,3; seed=45)` has base self-Ext profile `[0,0,0,0]`, but its
  inflation has profile `[0,75,25,1012]`.  This confirms that base rigidity
  alone misses an earlier Nakayama-orbit return.
- At parameter four, the exact `RandomModule(1,2; seed=0..499)` cell produced
  `500` nonzero modules, `462` indecomposables, and `214` projectives; none of
  the remaining modules had base `Ext^1=0`.  The width-three cell through seed
  `99` produced `100` nonzero modules and `26` indecomposables; one module had
  base profile beginning `[0,0,29]`, and none reached a third zero.
- At parameter five, the exact `RandomModule(1,2; seed=0..499)` cell produced
  `500` nonzero modules, `465` indecomposables, and `213` projectives; again no
  remaining module had base `Ext^1=0`.

The longer attempted mixed-width samples were stopped before completion and
are not included in these exact scopes.

## Interpretation

This closes the most direct Kirkman--Kuzmanovich random-cokernel escalation:
larger parameters did not lengthen the gap, and wider random presentations
quickly became dominated by expensive decomposability and Ext calculations.
The family is not classified, so this is not a universal negative theorem.

The useful structural lesson is that a future trivial-extension search should
screen both parts from the beginning: base self-Ext vanishing and the derived
Nakayama-orbit returns.  Merely increasing base global dimension does not by
itself delay the self-Ext return.

## Canonical implications

- The rank-two target remains open and the record remains `phi=3`.
- The Green/Kirk generic-conversion obstruction is bypassed at the discovery
  stage, but the resulting Kirk candidate still hits the degree-three wall.
- Further uninformed Kirk random-width escalation is deprioritized; a new
  family or a structural method for controlling the full Nakayama orbit has
  higher expected value.
