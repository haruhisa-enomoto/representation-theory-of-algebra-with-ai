# Derived delooping level is bounded by sub-derived delooping level

Date: 2026-08-13T04:20:03+09:00
Agent: Codex (GPT-5)
Status: proved/agent

## Target and scope

Guo--Igusa, *Derived Delooping Levels and Finitistic Dimension*,
arXiv:2311.00661v2, asks in Question 5.1(1) whether

```text
ddell Lambda <= sub-ddell Lambda
```

for every Artin algebra `Lambda`, and then asks for a comparison of the
general `k`-derived and `k`-sub-derived invariants. The exact question is in
`references/items/arxiv/2311.00661v2/source/GIrevise3.tex`, lines 1144--1153.
The definitions of `r-dell`, `sub-ddell`, and `ddell` are at lines 266--310,
567--610, and 731--748, respectively.

This note proves the displayed ordinary (`k=1`) inequality, in the stronger
modulewise form. It does not settle the paper's general-`k` comparison.

Throughout, modules are finitely generated modules over an Artin algebra,
`Omega` is the syzygy functor defined using projective covers, and projective
summands are harmless in all delooping-level calculations, as in the source.

## Two lemmas

### Syzygy shift

If `r-dell X <= a` and `a>=1`, then

```text
(r+1)-dell Omega X <= a-1.
```

Indeed, for some module `Y`, the module `Omega^a X` is a direct summand of
`Omega^(a+r) Y` up to projectives. But

```text
Omega^(a-1)(Omega X) = Omega^a X,
Omega^((a-1)+(r+1)) Y = Omega^(a+r) Y
```

up to projectives. This is precisely the required `(r+1)`-delooping
certificate at stage `a-1`.

### Double rotation

Given a short exact sequence

```text
0 -> M -> N -> Q -> 0,
```

there are projectives `P` and `P'` and a short exact sequence

```text
0 -> Omega N direct-sum P -> Omega Q direct-sum P' -> M -> 0.       (1)
```

To see this with actual modules rather than only stably, apply the rotation
lemma of Guo--Igusa (source lines 517--562) once to obtain

```text
0 -> Omega Q -> M direct-sum P_Q -> N -> 0,
```

and again to obtain

```text
0 -> Omega N -> Omega Q direct-sum P_N -> M direct-sum P_Q -> 0.    (2)
```

Compose the epimorphism in (2) with the projection onto `M`, and call its
kernel `K`. Restriction of (2) gives

```text
0 -> Omega N -> K -> P_Q -> 0.
```

This sequence splits because `P_Q` is projective. Thus
`K` is isomorphic to `Omega N direct-sum P_Q`, proving (1).

We will also use the following zero case. If `M` embeds into `N` and
`dell N=0`, then `dell M=0`. In fact, `dell N=0` says that `N`, after harmless
projective stabilization, is a direct summand of a first syzygy. Hence `N` is
torsionless, and so is its submodule `M`. Choose an embedding `M -> P` with
`P` projective and put `Y=P/M`. Schanuel's lemma, applied also to a projective
cover of `Y`, shows that `M` is stably a first syzygy. Therefore `dell M=0`.

## The comparison theorem

**Theorem.** For every finitely generated module `M` over an Artin algebra,

```text
ddell M <= sub-ddell M.
```

Consequently, for every Artin algebra `Lambda`,

```text
Findim Lambda^op <= ddell Lambda <= sub-ddell Lambda <= dell Lambda.
```

**Proof.** There is nothing to prove if `sub-ddell M` is infinite. Otherwise,
write `sub-ddell M=m`. Since delooping levels take values in the nonnegative
integers together with infinity, the defining infimum is attained: there is a
monomorphism `M -> N` with `dell N=m`.

If `m=0`, the zero-case observation above gives `dell M=0`. Taking the
length-zero certificate in the definition of `ddell` gives `ddell M=0`.

Suppose `m>=1`, and put `Q=N/M`. Apply the double-rotation lemma to get (1),
and set

```text
C_1 = Omega N direct-sum P,
C_0 = Omega Q direct-sum P'.
```

The module `C_0` is a first syzygy up to a projective summand, so
`1-dell C_0=0<=m`. The syzygy-shift lemma, applied with `r=1` and `a=m`, gives

```text
2-dell C_1 <= m-1.
```

Thus (1) is a derived-delooping certificate for `M` with value `m` and length
`n=1<=m`: its two terms satisfy exactly

```text
(i+1)-dell C_i <= m-i,    i=0,1.
```

Hence `ddell M<=m=sub-ddell M`. Taking suprema over the simple modules gives
`ddell Lambda<=sub-ddell Lambda`. The other two inequalities in the displayed
chain are Guo--Igusa's Theorems 3.3 and 3.5. QED

## Why the argument stops at ordinary `k`

For `k=1`, the middle term `Omega Q direct-sum P'` in (1) automatically has
`1-dell` equal to zero. A `k`-derived certificate would instead require a
bound on its `k-dell`, which a first-syzygy presentation alone does not
provide when `k>1`. Thus the proof does not silently establish

```text
k-ddell Lambda <= k-sub-ddell Lambda
```

for general `k`; that part of Question 5.1(1) remains open here.

## Current-literature audit

The repository source catalog was searched by the exact invariant names and
the local TeX was checked directly. The current arXiv source is v2, revised in
April 2025 and identical in the relevant statement to the published paper,
*Advances in Mathematics* 464 (2025), 110152. The published page still prints
the inequality as Question 5.1(1).

Targeted current searches for the two invariant names, the exact inequality,
and citations of the Guo--Igusa paper found no later proof. Two especially
relevant later sources were checked locally:

- Guo, arXiv:2506.02307v2 (current source dated August 2026), recalls and uses
  both invariants but does not establish their general comparison.
- Chen, arXiv:2603.12974v1, studies delooping and sub-derived delooping under
  derived equivalences but does not resolve the comparison with derived
  delooping.

This is a targeted current-literature audit, not a claim of exhaustive
bibliographic priority. The mathematical evidence status is `proved/agent`.

## Canonical implications

- The ordinary inequality in Guo--Igusa Question 5.1(1) has an affirmative
  answer for every Artin algebra.
- The stronger modulewise inequality `ddell M<=sub-ddell M` is reusable.
- At ordinary level, the two previously parallel upper bounds are ordered:
  `Findim Lambda^op<=ddell Lambda<=sub-ddell Lambda<=dell Lambda`.
- The general-`k` comparison remains unproved and unrefuted in this
  repository.
