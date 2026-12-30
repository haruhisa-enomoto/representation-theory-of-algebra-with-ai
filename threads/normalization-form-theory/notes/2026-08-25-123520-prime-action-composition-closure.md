# Prime action bases are automatically closed under composition

Date: 2026-08-25T12:35:20+09:00
Agent: codex

## Purpose

A multiplicative action basis need not be a multiplicative category basis.
This note proves that the distinction occurs only when rank-two double
morphisms are present.

## Prime closure theorem

Let `M` be a faithful module over a finite aggregate `𝒞`. Suppose bases have
been chosen in every `M(x)` and in every radical morphism space of a spectroid
of `𝒞` such that:

1. every radical basis morphism acts by a matrix unit, with coefficient one;
2. distinct basis morphisms form the given vector-space bases; and
3. identities are adjoined separately.

### Proposition 47

The morphism bases together with the identities form a normed multiplicative
basis of `𝒞`.

**Status:** `proved/agent`.

### Proof

Let `f:x→y` and `g:y→z` be radical basis morphisms. Their action matrices are
matrix units. Therefore

`M(gf)=M(g)M(f)`

is zero or a matrix unit.

If it is zero, faithfulness gives `gf=0`. Suppose it is a matrix unit. Expand
`gf` in the chosen basis of `𝒞(x,z)`. The action matrices of all radical basis
morphisms in this hom space are distinct matrix units: if two were the same,
their difference would be a nonzero morphism annihilated by `M`, contradicting
faithfulness. Distinct matrix units are linearly independent in the ambient
matrix space. Since the matrix unit `M(gf)` lies in their span, it must be one
of them, with coefficient one. Faithfulness then says that `gf` is exactly the
corresponding basis morphism.

Products involving identities are automatic. The selected nonidentity
morphisms already form bases of the radical spaces, so this is a normed basis.

### Corollary 48

If a faithful finitely spaced module admits a multiplicative action basis with
no double morphisms, then its aggregate has a normed multiplicative basis
compatible with that action. In particular this holds when every nonzero
module value has dimension one.

**Status:** `proved/agent`, using Claim 33 only for existence of the action
basis when it is not supplied separately.

## The exact remaining composition defect

With rank-two partial permutation operators, a product can be the sum of two
disjoint matrix units. Both matrix units may already occur as prime basis
morphisms, so faithfulness does not force their sum to be a basis morphism.
This is why Claim 33 by itself does not prove category multiplicativity.

Thus the composition problem has only one local shape:

`(basis morphism)·(basis morphism) = p+q`,

where `p` and `q` are distinct prime morphisms with disjoint action support.
Equivalently, the product acts as a rank-two double operator but is decomposable
in the selected morphism basis. Products of rank zero or one are already
settled by Proposition 47.

For the pointed hammock `K_ξ`, the next theorem need only exclude or absorb
these decomposable double products while preserving the pointing and the
inductive basis of `B`.

## Canonical implications

- Module-action multiplicativity and algebra/category multiplicativity agree
  on the entire prime part.
- The same-basis gate in Claims 35 and 44 is supported only on rank-two ties;
  no further scalar problem exists on rank-one arrows.
- A finite symbolic check should enumerate composable double/prime support
  patterns, not arbitrary products of basis morphisms.
