Date: 2026-08-07T16:35:01+09:00
Agent: codex

# Rank-two representation-finite self-injective obstruction

## Classification reduction

For a representation-finite self-injective algebra of tree type `Q` and
frequency `f`, the number of simple modules is `|Q_0| f`.  The standard types
and the nonstandard exception are listed in Chan--Koenig--Liu,
arXiv:1305.2576, source lines 969--1008, quoting the Riedtmann--Asashiba
classification.

Solving `|Q_0| f=2` in that list leaves exactly:

1. types `(A_n,2/n,1)`, namely the two-simple self-injective Nakayama
   algebras;
2. the standard exceptional type `(D_6,1/3,1)`;
3. in characteristic two, its nonstandard counterpart.

The standard and nonstandard presentations are those in Asashiba, *On a lift
of an individual stable equivalence to a standard derived equivalence for
representation-finite self-injective algebras*, Appendix 2.  The locally
prepared page-delimited text is
`references/derived/text/asashiba-lift-rfs.txt`: page 18 / text lines
559--694 for the standard relations and page 20 / text lines 886--901 for the
nonstandard relations.

## Uniform Nakayama obstruction

Let `A` be a two-simple self-injective Nakayama algebra of Loewy length `L`,
and let `M(i,l)` be an indecomposable nonprojective module with top `S_i` and
length `l`.  With indices modulo two,

```text
Omega M(i,l)   = M(i+l,L-l),
Omega^2 M(i,l) = M(i+L,l).
```

If `L` is even, `Omega^2 M` is isomorphic to `M`.  Hence

```text
Ext_A^2(M,M) = stable-Hom_A(Omega^2 M,M)
             = stable-End_A(M) != 0.
```

The stable identity is nonzero because `M` is not projective.

If `L` is odd, then `Omega^4 M` is isomorphic to `M`, and the algebra is
symmetric (`L=1 mod 2`).  The Serre functor of its stable category is
`Omega`.  Therefore

```text
Ext_A^3(M,M)
  = stable-Hom_A(Omega^3 M,M)
  = stable-Hom_A(M,Omega M)
  = D stable-End_A(Omega M)
  != 0.
```

Thus no two-simple self-injective Nakayama algebra can contain the desired
module, over any field.

## Exceptional type computation

The focused verifier and full result are

- `experiments/yamdom-counterexample/rfs-rank2-python-qpa/verify_rank2_rfs_obstruction.py`;
- `results/yamdom-counterexample/rank2-rfs-obstruction.md`;
- ignored certificate
  `data/yamdom-counterexample/rank2-rfs-obstruction.json`.

For the standard representative over `GF(3)` and the nonstandard
representative over `GF(2)`, QPA verifies dimension 10, self-injectivity, and
the complete catalog of 20 indecomposables.  In each catalog, 12
nonprojectives have `phi=1`, six have `phi=2`, and the remaining two are
projective.  In particular no exceptional-type module reaches even
`phi=3`.

## Conclusion

The complete split representation-finite rank-two terrain contains no module
with `Ext^1=Ext^2=Ext^3=0`.  A target witness must therefore come from a
representation-infinite self-injective algebra (or a genuinely nonsplit form
outside the split classification).  The higher-representation-finite route is
not thereby closed: a self-injective algebra admitting a higher
cluster-tilting module need not be representation-finite in the ordinary
sense.

## Canonical implications

- Remove ordinary representation-finite self-injective algebras from the
  active discovery queue.
- Retain higher-cluster-tilting and structured representation-infinite
  two-simple algebras as the main routes.
