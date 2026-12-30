# A repeatable negative word alone can be contractible

Date: 2026-08-09T11:53:41+09:00
Agent: codex
Type: exact countermodel to a proposed survival mechanism

## Statement

Let `k` be any field and fix `m>=2`. Define the augmented cochain dg
algebra

```text
D_m=T_k(V),
V=kw direct-sum kz,
|w|=-m,                 |z|=1-m,
d(w)=z,                 d(z)=0,
```

where the differential is extended as a derivation. Then:

1. `D_m^0=k`, and every chain group `D_m^i` is finite-dimensional;
2. if `J=ker(D_m->k)`, then `J` is nilpotent in each fixed degree;
3. `w^q!=0` strictly for every `q>=1`;
4. the augmentation `D_m->k` is a quasi-isomorphism, so the residue field
   is a perfect `D_m`-module and `H^i(D_m)=0` for every `i<0`.

Thus a homogeneous negative element of infinite strict multiplicative
order does not, even together with chainwise finite dimensionality,
degreewise augmentation nilpotence, and a perfect residue, force any
negative cohomology to survive.

## Proof

The dg vector space `V` is contractible. A degree `-1` contraction is

```text
h(z)=w,                 h(w)=0,
```

for which `dh+hd=id_V`. Word length splits the underlying complex as

```text
D_m=k direct-sum direct-sum_(q>=1) V^(tensor q).               (1)
```

For every `q>=1`, the complex `V^(tensor q)` is contractible. Indeed,
view it as `V tensor V^(tensor(q-1))` and use `h tensor id`; the two
cross terms cancel with the cochain signs. Hence all positive-word-length
summands in (1) are acyclic, and

```text
H^*(D_m)=k.                                                    (2)
```

The augmentation is therefore a quasi-isomorphism. Since the free rank-one
right module `D_m` maps quasi-isomorphically to `k`, the residue is perfect
over `D_m`.

Both generators have strictly negative degree. Give `w` weight `m` and
`z` weight `m-1`; a word has cohomological degree minus its total weight.
There are only finitely many words of any fixed weight, proving chainwise
finite dimensionality. Every word in `J^r` has length at least `r`, hence
weight at least `r(m-1)`. Consequently

```text
(J^r)^(-n)=0                         whenever r(m-1)>n.          (3)
```

This is the required degreewise nilpotence. Finally, `D_m` is a free tensor
algebra, so the word `w^q` is nonzero for every `q`, even though already
`d(w)=z!=0` and (2) says that no negative class survives.

## Consequence for the Extension route

Claim 34's repeatable element cannot be promoted to cohomology by an
abstract filtration, compactness, or fixed-word argument using only the
properties above. The countermodel lacks precisely the loop datum of an
Extension counterexample: its `H^0` is the semisimple algebra `k`, whereas
the idempotent derived quotient has a nonzero nilpotent loop class in its
local nonsemisimple `H^0`.

The remaining viable dg statement must therefore couple the repeatable
negative bar word to that surviving degree-zero loop and to its strict
finite-dimensional idempotent realization. It cannot concern the negative
word in isolation.

## Canonical implications

- The direct chain-level survival route from claim 34 is closed.
- Any universal closing theorem must use the nonsemisimple local `H^0`, not
  merely strict power nonvanishing and degreewise augmentation nilpotence.
