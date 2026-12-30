# Liu--Schulz Omega-squared-stable subsets are Auslander--Gorenstein

Date: 2026-07-21T19:53:27+09:00
Agent: codex

## Statement

Let `k` be a field, let `r in k^*`, and set

```text
A_r = k<x,y,z>/(x^2,y^2,z^2,yx+rxy,zy+ryz,xz+rzx),
M_c = A_r/(x+c*y)A_r.
```

For a finite nonempty subset `S subset k^*`, put

```text
T_S = A_r direct-sum (direct-sum_{c in S} M_c),
B_S = End_{A_r}(T_S).
```

If `S r^2=S`, then `B_S` has dominant dimension two and left and
right injective dimension two. In particular, `B_S` is
Auslander--Gorenstein and cannot be a counterexample to the Auslander--Reiten
map conjecture.

## Proof

The Liu--Schulz algebra is symmetric, and

```text
Omega(M_c) isomorphic to M_{cr}.
```

Thus `tau(M_c) isomorphic to Omega^2(M_c) isomorphic to M_{cr^2}`.
The same identities with inverse syzygies give
`tau^{-1}(M_c) isomorphic to M_{cr^{-2}}`.

The module `T_S` is a nonprojective generator-cogenerator. Moreover,
`Ext^1(M_c,M_c)` is nonzero for every `c`: in the explicit Liu--Schulz
calculation its dimension contains the nonzero Kronecker-delta contribution
`delta_{c,c}`. Mueller's formula therefore gives

```text
domdim(B_S)=2.
```

Chen--Koenig's injective-dimension formula, in right-module notation, now
specializes to

```text
idim((B_S)_{B_S})
    = 2 + T_S-resdim(tau(T_S) direct-sum D(A_r)),

idim(_{B_S}B_S)
    = 2 + T_S-coresdim(tau^{-1}(T_S) direct-sum A_r).
```

Because `A_r` is symmetric, `D(A_r)` belongs to `add(T_S)`. Since
`S` is finite, `Sr^2=S` also implies `Sr^{-2}=S`. Hence both modules
inside the relative (co)resolution dimensions belong to `add(T_S)`, so
both relative dimensions are zero. The two injective dimensions of `B_S`
are therefore two.

Finally, dominant dimension two makes the first two terms in the minimal
injective resolution of the regular module projective. Two-Gorensteinness
bounds the projective dimension of every injective by two. Thus the
Auslander bounds hold in every degree, and `B_S` is
Auslander--Gorenstein.

## Source verification

- Chen--Koenig, *Ortho-symmetric modules, Gorenstein algebras and derived
  equivalences*, arXiv:1506.03337v1, TeX lines 1182--1212: Proposition 3.11
  identifies the two regular injective dimensions with the corresponding
  `add(T)`-(co)resolution dimensions. The paper uses left modules; the
  displayed right-module formulation follows by passing to opposite
  algebras.
- Marczinzik, *Gendo-symmetric algebras, dominant dimensions and Gorenstein
  homological algebra*, arXiv:1608.04212v2, TeX lines 308--329: the same
  formula is stated in right-module notation, and `tau isomorphic to
  Omega^2` is recorded for symmetric algebras.
- Marczinzik, arXiv:1608.04212v2, TeX lines 971--1005: `A_r` is
  symmetric, `Omega(M_c) isomorphic to M_{cr}`, and the explicit Hom/Ext
  calculation gives nonzero `Ext^1(M_c,M_c)`.

The Chen--Koenig source was fetched and catalogued during this checkpoint as
the versioned local item `references/items/arxiv/1506.03337v1`.

## Canonical implications

- Every nonempty `Omega^2`-stable Liu--Schulz subset is excluded over every
  field, not merely in the recorded finite computations.
- A Liu--Schulz counterexample must use a nonstable subset for which the
  shifted module nevertheless has finite positive `add(T)`-(co)resolution
  dimension.
- The theorem does not prove that nonstable subsets have infinite relative
  dimension. That is the remaining family-specific issue.
