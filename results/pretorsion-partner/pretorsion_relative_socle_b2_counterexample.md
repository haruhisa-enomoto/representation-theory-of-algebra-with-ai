# Nonsplit `B₂` relative-socle counterexample

Status: `verified-computationally` over `F₂`; the accompanying mathematical
classification and proof are recorded in the permanent pretorsion-partner
note.

## Object

Let `k=F₂`, `K=F₄`, and let

```text
    [ K  K ]
A = [ 0  k ]
```

with the natural `(K,k)`-bimodule structure on the upper-right copy of `K`.
For finite-dimensional right modules, use the equivalent triples

```text
(X_K,Y_k,f:X→Y),
```

where `f` is `k`-linear.  The four indecomposable types are

```text
S₁=(K,0,0),
S₂=(0,k,0),
Q =(K,k,ℓ),
P =(K,K,id),
```

with `ℓ:K→k` nonzero.

## Command and certificate

Run from the repository root:

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.py
```

The exact output is
`data/pretorsion-partner/pretorsion_relative_socle_b2_counterexample.json`.
The verifier enumerates all component matrices over `F₂`, retains exactly the
morphisms whose vertex-1 map is `F₄`-linear and whose square commutes, and then
computes Hom sets, endomorphism rings, rejects, singleton Cogen closures, and
all closed sets.

## Verified facts

- Every nonzero endomorphism of each of `S₁,S₂,Q,P` is invertible.
- Their socles have `(S₁,S₂)` multiplicities

  ```text
  S₁:(1,0),  S₂:(0,1),  Q:(0,1),  P:(0,2).
  ```

- The singleton Cogen closures are

  ```text
  cl(S₁)={S₁},
  cl(S₂)={S₂},
  cl(P) ={S₂,P},
  cl(Q) ={S₂,P,Q}.
  ```

- There are exactly eight Cogen-closed sets, namely the order ideals of

  ```text
  S₂<P<Q
  ```

  together with the independently optional point `S₁`.  Closure preserves
  every binary union.
- There are exactly three epimorphisms `P→Q`, with the three distinct
  `F₂`-lines in `soc P=S₂²` as kernels.  Every pair of distinct such
  epimorphisms is jointly monic.  Consequently `P↪Q²`.

## Consequence

Take `T=mod A`.  Its Gen-minimal generator is the sum of the indecomposable
projectives, so `τM=W=0` and the natural fixed-`T` partner lattice is
`L_S(A)`.  The verified closure gives

```text
L_S(A)≅Idl(chain₃ disjoint-union point),
```

which is distributive, although

```text
soc r_W(P)=soc P=S₂²
```

is not simple.  Repeated quotient coordinates of the same indecomposable type
form the cone `{Q}`; they do not form a two-seed junction.
