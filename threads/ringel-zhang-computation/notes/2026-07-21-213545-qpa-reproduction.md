# QPA reproduction of the Ringel--Zhang template

Date: 2026-07-21T21:35:45+09:00
Agent: codex

## Purpose

The owner requested a durable computational reconstruction of the
Ringel--Zhang semi-Gorenstein-projective/non-Gorenstein-projective example, so
that later conjecture threads can treat it as a checked standard construction
rather than repeatedly transcribing it from the paper.

## Source audit

Ringel--Zhang define the six-dimensional local algebra `Lambda(q)` and the
three-dimensional family `M(alpha)` in arXiv:1808.01809v2, source lines
1162--1229. Their main example theorem is in lines 210--223. The load-bearing
mechanism is the exact parameter shift

```text
0 -> M(q*alpha) -> Lambda(q) -> M(alpha) -> 0,
```

recorded in lines 1332--1347. For `q` of infinite multiplicative order, these
sequences concatenate indefinitely and prove the left semi-Gorenstein
statement (lines 1349--1360). Lines 1415--1421 identify
`M(q*alpha)*=(x-alpha*y)Lambda`, and lines 1462--1474 give the corresponding
right-module semi-Gorenstein proof.

Thus the all-degree theorem is genuinely in the literature. A bounded
computation can check the transcription and a long exact prefix, but it is not
the evidence for the unrestricted quantifier.

## QPA translation

QPA's matrix-module interface is right-handed. A left `Lambda(q)`-module is
therefore encoded as a right `Lambda(q)^op`-module. Reversing the paper's
relations gives

```text
x^2, y^2, z^2, zy, yx+q*xy, xz-zx, yz-zx.
```

The row action matrices are the transposes of the paper's left actions. This
translation is centralized in `lib/ringel_zhang_qpa.py`, whose checked module
constructor makes QPA verify the quotient relations. Algebra duality uses
QPA's `star()` functor; using `dual()` here would compute the wrong object.

## Certified run

Over the exact field `Q`, choose `q=2`, which has infinite multiplicative
order. The verifier constructs the algebra, regular module, `M(2)`, its
algebra dual and double dual, all syzygies needed through Ext degree `12`, and
the expected closed-form modules at each parameter. QPA performs every
quotient, projective-cover, syzygy, Ext, Hom, duality, and isomorphism
calculation.

The computed one-dimensional kernel of `M(2)->M(2)**` agrees with the paper's
non-torsionless witness. Because the rational backend's general decomposition
routine is finite-field-only, decomposability of `M(2)**` is certified more
directly: QPA checks an explicit isomorphism

```text
M(2)** = image(M(2)->M(2)**) direct-sum S,
```

with summand dimensions `2` and `1`, and separately checks
`M(2)** = Omega M(1)` up to isomorphism.

The complete finite scope and command are recorded in
[`ringel-zhang-q2-depth12-qpa.md`](../../../results/ringel-zhang-computation/ringel-zhang-q2-depth12-qpa.md).

## Reuse boundary

Consumer threads may import `build_ringel_zhang_template(q)` and then call
`.module(alpha)` and `.regular_module()`. The constructor currently uses exact
rational coefficients, which includes convenient infinite-order parameters
such as `2` and `3/2`.

The library is a checked construction, not a symbolic proof engine. Claims
about all positive Ext degrees must continue to cite claim 1 and its source
argument. A consumer may select a larger finite depth for a new invariant, but
must record that depth rather than infer an infinite conclusion.

## Canonical implications

- Create the primary thread claims separating the literature theorem from the
  finite QPA reproduction.
- Maintain the rational QPA constructor in `lib/` with regression tests.
- Make the construction discoverable in `threads/INDEX.md`; no project-wide
  foundation promotion is warranted until multiple threads actually depend on
  it.
