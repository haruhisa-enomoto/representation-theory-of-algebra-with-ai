# The marked periodic object is not an Injectives Generate witness

Date: 2026-08-05T08:03:11+09:00
Agent: codex (proof developed with internal proposer and hostile-referee agents)

## Status and correction

The theorem below is `proved/agent`.  It resolves the exact candidate left
open in P26, but it does not decide Injectives Generate for the marked
algebra.

An earlier argument used

```text
DA tensor_A^L W ~= D RHom_A(W,A).                       (0)
```

That identity is invalid here: the periodic dg algebra `W` is bi-infinite
and is not a perfect, hence not a dualizable, `A`-module.  Degreewise finite
cohomology does not justify tensor--evaluation.  Formula (0), including
P26's displayed formula (9), is retracted.  The replacement uses an honest
transpose of a finite-projective resolution, followed by coinduction.

## 1. Setup and theorem

Let `F` be one of Mattoo's projected exceptional line bundles and let `X` be
its KLS fold.  Retain the marked-enlargement notation

```text
A = End_Lambda(M_0 direct-sum X),
f = the idempotent of X,              e=1-f,
B = eAe = End_Lambda(M_0),
Q = A /^L AeA,
E = RHom_P(F,F),
W = E tensor_C C[t,t^(-1)],           |t|=1,
eta=t^(-1).
```

The pointed Booth--KLS comparison identifies `Q` with the connective cover
`tau_(<=0)W`, and `Q[eta^(-1)]~=W`.  All duals below are degreewise
`C`-duals.  We use right `A`-modules in the Injectives Generate test, and
write left-module derived Homs explicitly when the proof changes sides.

### Theorem

For the canonical periodic object `W`, restricted along `A -> Q -> W`,

```text
Theta := RHom_(mod-A)(DA,W) != 0.                       (1)
```

Consequently `W` is not an object of `(DA)^perp` and is not an Injectives
Generate counterexample witness for `A`.  This says nothing about whether
some other object belongs to `(DA)^perp`, or equivalently whether injectives
generate for the marked algebra.

## 2. The marked ambient costalk

Put

```text
U = RHom_(_A)(Q,A),                 L=eAf,
H = RHom_(_A)(W,A).
```

Here `L` is a left `B`-module, equivalently a right `B^op`-module.  The
standard derived-quotient triangle gives

```text
U ~= Fib(A -> RHom_(_B)(eA,eA)).                       (2)
```

Since `eA=B direct-sum L`, taking the target `f`-component cancels the
identity block `L -> L` and yields

```text
Uf ~= Fib(fAf -> RHom_(_B)(L,L)).                      (3)
```

Thus, for `n>=1`,

```text
H^(n+1)(Uf) ~= Ext_B^n(L,L).                           (4)
```

Booth constructs the comparison from a derived quotient to the dg singular
endomorphism algebra by an explicit relative bar model, and its action is
concatenation; see arXiv:1810.10060v3, `dqdefm.tex` lines 1095--1128.

## 3. The canonical period, not an arbitrary tail isomorphism

Dualize KLS's canonical fold sequence and apply the opposite partial-
resolution functor.  This gives an exact sequence of left `B`-modules

```text
0 -> L -> P -> L -> S -> 0,                            (5)
```

where `P` is projective and `S` is supported on the directed old quotient,
so `pd_B(S)<infinity`.  The fold sequence itself, including its canonical
maps and sign identification of the end terms, is in
arXiv:2608.00177v1, `draft6.tex` lines 647--678; the opposite form of Chen's
partial-resolution theorem is recorded there at lines 683--729.  The
application of the fold sequence to the old endomorphism algebra, and the
proof that its stable quotient is directed of finite global dimension, are
at lines 973--1055.  The same argument after dualizing gives (5).

Let `K=im(P->L)`.  The two short exact sequences cut from (5) define a roof

```text
delta_L: qL <- qK -> qL[1]                             (6)
```

in `D_sg(B)`.  Both arrows are invertible there, because `P` and `S` are
perfect.  Hence `delta_L:qL~->qL[1]` is the stable fold period.

Opposite Chen sends `qL` to the dual fold `qX^vee`.  The pointed periodic
compression preserves this marked object, and the signed KLS
orbit--Laurent formula sends the inverse period to `+/-t^(-1)`; see
arXiv:2608.00177v1, `draft6.tex` lines 1654--1729 and 1733--1801.  Booth's
comparison sends multiplication by `eta` to composition with that inverse
period.  In particular, for all sufficiently large `n`, the diagram

```text
H^(n+2)(Uf)  --eta-->  H^(n+1)(Uf)
     |                       |
     v                       v
Ext_B^(n+1)(L,L) ----> Ext_B^n(L,L)
     |                       |
     v                       v
Hom_Dsg(B)(qL,qL[n+1]) -> Hom_Dsg(B)(qL,qL[n])          (7)
```

commutes, where the middle and bottom maps are composition with
`delta_L^(-1)`.  This compatibility is load-bearing: eventual vector-space
periodicity alone would not identify the localized module structure.

## 4. Periodic-costalk lemma

Localization and adjunction give

```text
Hf = RHom_(_A)(W,Af)
   ~= RHom_Q(W,Uf)
   ~= holim_eta(... -> Uf[2] -> Uf[1] -> Uf).           (8)
```

Every fixed-degree inverse system in (8) is eventually a system of
isomorphisms by (5)--(7), so its `lim^1` vanishes.  Stabilization identifies
its limit with

```text
Hom_Dsg(B)(qL,qL[*-1]).                                 (9)
```

For completeness, this also has a chain-level model.  Choose a termwise
finite projective resolution `P_L -> L` and lift `delta_L^(-1)` to an
eventual-period map `sigma_L` whose cone is perfect.  Then

```text
Hf ~= Hom_B(hocolim_j(P_L[-j],sigma_L),L)[-1].          (10)
```

A singular roof is represented by an ordinary Ext class after sufficiently
many positive period shifts, while a class factoring through a perfect
complex dies after sufficiently many shifts.  Under opposite Chen, the
telescope in (10) is the alternating complete resolution of `X^vee`.
KLS's marked orbit--Laurent model identifies its Hom complex with the stable
endomorphism algebra.  Dual endomorphisms reverse multiplication once and
precomposition reverses it again.  Therefore (10), including all higher
module operations, is the left regular module:

```text
Hf ~= _W W[-1].                                        (11)
```

This is the periodic-costalk statement which was missing from the earlier
one-line eta-completion argument.

## 5. Transpose duality and coinduction

Choose a bounded-above resolution `P -> DA` by finitely generated
projective right `A`-modules and use the degreewise finite KLS model of `W`.
Termwise transpose gives an actual isomorphism of product-totalized
complexes

```text
Hom_A(P,W) ~= Hom_(A^op)(DW,DP).                        (12)
```

No dual of an infinite product occurs: the same product appears on both
sides of (12).  Moreover `A=DDA -> DP` is a bounded-below injective
resolution of the left `A`-module `A`.  Hence

```text
Theta ~= RHom_(_A)(DW,A).                              (13)
```

The left `A`-action on `DW` extends to the left `W`-action dual to right
multiplication on `W`.  Derived restriction--coinduction, which needs no
compactness of `W`, now gives

```text
Theta ~= RHom_(_W)(DW,H),
H     = RHom_(_A)(W,A).                                (14)
```

The finite target-idempotent decomposition

```text
H = direct-sum_y H e_y
```

is a decomposition by left `W`-submodules.  By (11), (14) therefore contains

```text
RHom_(_W)(DW,W[-1])                                    (15)
```

as a direct summand.

## 6. The summand in (15) is nonzero

Use the minimal positive `A_infinity` model

```text
W = E tensor C[t,t^(-1)],
dim E^(0,1,2,3)=(1,254,1735,1482),
E^n=0 outside 0,...,3.
```

Choose `0!=z in E^3`.  Positivity and strict unitality make
`z C[t,t^(-1)]` both a left and a right `W`-submodule: any higher operation
involving `z` and nonunits would land above degree three.  Dualizing the
right top-socle inclusion and composing with the shifted left inclusion
gives a left `W`-module map

```text
DW -> D(C[t,t^(-1)][-3])
   ~= C[t,t^(-1)][3] -> W[6].                          (16)
```

Its first Taylor component is nonzero.  Source and target are minimal
modules, so a null-homotopic `A_infinity` map would have zero first
component.  Thus

```text
RHom_(_W)(DW,W) != 0.                                  (17)
```

Equations (15)--(17) prove (1).

## Canonical implications

- Retract the nondualizable tensor--evaluation formula P26(9).
- The canonical periodic `W` is not an ordinary Injectives Generate witness
  for the first marked KLS enlargement.
- Do not strengthen this to injective generation for the marked algebra:
  another object could still lie in `(DA)^perp`, and generation by the
  localized relative dualizing module remains undecided.
- The proof uses the canonical fold period and its pointed eta action.  It
  transfers to another marked fold only after those compatibilities have
  been established for that fold.
