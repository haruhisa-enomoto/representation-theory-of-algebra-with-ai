# Marked relative dualizing costalk and gluing obstruction

Date: 2026-08-05T05:10:17+09:00
Agent: codex

## Status and conclusion

The reductions below are `proved/agent`.  They sharpen P26's unresolved
ordinary Injectives Generate test without resolving it.  In particular, an
earlier tentative inference that

```text
V=DA tensor_A^L W
```

must be nonzero is invalid: the relevant finite-width spectral sequence is
bi-infinite in its periodic direction and can cancel completely.

There are two independent remaining gates.  First, one must compute an
eta-completed ambient costalk, equivalently the stabilization of the ambient
dualizing module together with its exceptional-block gluing map.  Even if
that computation identifies `V` with a shift or twist of `DW`, one must still
decide whether `DW` generates `D(W)`.  Neither question is determined by the
local phantom endomorphism algebra.

**Later correction.**  The note
[2026-08-05-080311](2026-08-05-080311-marked-periodic-object-is-not-an-injective-generation-witness.md)
uses a different, valid transpose/coinduction calculation to prove
`RHom_A(DA,W)!=0`; hence the canonical `W` is not a witness.  It does not
compute `V` or decide whether `V` generates.  The invalid tensor--evaluation
formula formerly displayed as P26(9) is explicitly retracted there.

## 1. Canonical relative-dualizing comparison

Retain P26's notation and put

```text
F:A -> W,                 C=Cone(F) in D(A^e).
```

The composite quotient-localization is a homological epimorphism, so
`W tensor_A^L W~=W`.  Dualizing `A->W` and tensoring with `W` gives a
canonical triangle of right `W`-modules

```text
DW --beta--> DA tensor_A^L W
   -> DC tensor_A^L W -> .                              (1)
```

Under the locally finite models used in P26, dualizing `beta` gives the map

```text
theta:RHom_A({}_A W,{}_A A)
          -> RHom_A({}_A W,{}_A W) ~= W                 (2)
```

induced by `A->W`.  Thus the canonical comparison identifies `V` with `DW`
exactly when (2) is a quasi-isomorphism.  A bare abstract isomorphism
`V~=DW` would be weaker because one-periodicity identifies shifts of `DW`.

Writing `1=sum_y e_y`, with `f` the marked idempotent, decomposes (2) into
the exact costalk test

```text
RHom_A(W,Ae_y)=0                              (y old),
RHom_A(W,Af) -> W is a quasi-isomorphism.               (3)
```

For

```text
U_y=RHom_A(Q,Ae_y),
```

adjunction and the localization telescope identify each term as an
eta-completion:

```text
RHom_A(W,Ae_y)
  ~= RHom_Q(W,U_y)
  ~= holim_eta(... U_y[2] -> U_y[1] -> U_y).            (4)
```

Pointwise local nilpotence on cohomology does not force (4) to vanish:
compatible classes may persist arbitrarily far up the unbounded tower.
This is ambient complete-resolution information, not data contained in
`Q~=tau_{<=0}W`.

The Auslander algebra of `C[epsilon]/(epsilon^2)` is a finite-global-
dimension guardrail.  Its analogous marked stable-Hom module basechanges to
`W direct-sum W[2]`, rather than one stable representable.  Thus stable
Yoneda or stable Serre duality cannot replace the costalk calculation.

## 2. Separation of stabilization from exceptional gluing

Let

```text
T=RHom_stable(N_E direct-sum X,N_E direct-sum X)
```

be the fully periodized stable dg algebra before deleting the exceptional
block.  For its exceptional and marked idempotents `r,f`, put

```text
C_0=rTr,       M=rTf,       W=fTf.
```

The one-sided semiorthogonality `fTr=RHom(E,X)=0` gives

```text
T = [ C_0  M ].                                        (5)
    [  0   W ]
```

The quotient left `T`-module `W` has triangle

```text
Tr tensor_C0^L M -> Tf -> W -> .                       (6)
```

Set `Z=DA tensor_A^L T`.  Tensoring (6) with `Z` gives the exact smallest
ambient target

```text
Zr tensor_C0^L M -> Zf -> V -> .                       (7)
```

This separates two unknowns: stabilization `DA -> Z` along `A->T`, and the
explicit dual gluing map in (7).  Even conditional on `Z~=DT`, one obtains

```text
V ~= Cone(D(C_0 direct-sum M) tensor_C0^L M -> DW),     (8)
```

not simply `DW`.  The exceptional block can survive through its dual gluing
term despite becoming zero in the marked quotient.

## 3. Why finite-width Tor does not prove nonvanishing

The finite projective dimensions of the ordinary corner in P26 supply only
a finite number of filtration columns.  The other direction is periodic and
unbounded.  Differentials can therefore cancel every repeated class.  A
minimal formal model is an acyclic two-term complex `Cx --1--> Cy` whose
generators are placed two filtration steps apart and then tensored with
`C[t,t^(-1)]`: its repeated nonzero `E_2` columns are killed by periodic
`d_2` isomorphisms.  Hence neither `V!=0` nor its generation property has
been established.

## Canonical implications

- Strengthen P26's remaining test from an unspecified ambient gluing
  calculation to the exact costalk formulas (3)--(4) and triangular formula
  (7).
- Retract any inference of `V!=0` from finite corner projective dimension or
  a periodic hyper-Tor page.
- Do not erase the Krah exceptional block after stable localization; its dual
  gluing term is load-bearing.
- Even a favorable computation of (3) leaves the independent question
  whether `DW` generates `D(W)`.
