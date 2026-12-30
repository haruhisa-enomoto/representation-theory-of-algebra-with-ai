# Two-sided tau-rigidity forces Proj=Inj rank equality

Date: 2026-07-21T08:08:17+09:00
Agent: codex

## Statement

Let `T_A` be a basic Wakamatsu tilting module, put
`Gamma=End_A(T)`, and regard the Wakamatsu dual `_Gamma T` as a right
`B=Gamma^op`-module. Then:

1. `T_A` is tau-rigid if and only if `pd_A(T)<=1`.
2. `T_B` is tau-rigid if and only if `pd_B(T)<=1`.
3. If both modules are tau-rigid, then

   ```text
   |T_A|=|A|.
   ```

Equivalently, two-sided projective dimension at most one is an unconditional
positive class for PIC. More sharply, if `d_A(T)=|T_A|-|A|` is positive, then
`T_A` is not tau-rigid and `pd_A(T)>1`; if `d_A(T)` is negative, then the
dual `T_B` is not tau-rigid and `pd_B(T)>1`.

Here `pd>1` includes infinite projective dimension.

## Proof

A Wakamatsu tilting module is faithful and self-orthogonal. For a faithful
module over an Artin algebra, tau-rigidity implies that the module is partial
`1`-tilting, hence has projective dimension at most one. Conversely, a
self-orthogonal module of projective dimension at most one is partial
`1`-tilting, and every partial `1`-tilting module is tau-rigid. This proves
the first assertion. Wakamatsu duality makes `T_B` Wakamatsu tilting, so the
same argument proves the second.

The standard numerical bound for a tau-rigid module gives

```text
|T_A| <= |A|.
```

On the dual side, `proj-inj:1` gives

```text
|T_B|=|A|,    |B|=|T_A|.
```

Tau-rigidity of `T_B` therefore gives

```text
|A|=|T_B| <= |B|=|T_A|.
```

The two inequalities force equality. If `d_A(T)>0`, the first tau-rigid
bound fails, so `T_A` cannot be tau-rigid. If `d_A(T)<0`, then the dual
defect is positive by `proj-inj:1`, and the same argument applies to `T_B`.

## Sources and boundary

Chen--Li--Zhang--Zhao, *Comparing tau-tilting modules and 1-tilting
modules*, arXiv:2501.02466v1, defines tau-rigidity and records that every
partial `1`-tilting module is tau-rigid (TeX lines 150--177), that a faithful
tau-rigid module is partial `1`-tilting (lines 185--199), and the numerical
bound `|T|<=|A/Ann(T)|` (lines 202--225). The same paper notes that a
Wakamatsu tilting module is faithful (lines 395--401).

This argument does **not** show that tau-rigidity on one side transfers to
the Wakamatsu dual. Such a transfer would amount here to transferring
projective dimension at most one across the semidualizing bimodule, and no
such unconditional step is established. In particular, one-sided
tau-rigidity only supplies one inequality and does not resolve PIC.

## Canonical implications

- Add the two-sided tau-rigidity criterion as `proj-inj:5`, status
  `proved/agent`.
- In a counterexample search, reject a positive-defect side that appears
  tau-rigid; equivalently, verify projective dimension greater than one on
  that side.
- Keep one-sided and two-sided tau-rigidity separate. The missing transfer is
  part of the finite-projective-dimension boundary, not a formal consequence
  of Wakamatsu duality.
