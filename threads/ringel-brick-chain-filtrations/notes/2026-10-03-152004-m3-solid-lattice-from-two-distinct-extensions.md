# The five-element diamond from two distinct extensions

Date: 2026-10-03T15:20:04+09:00
Agent: Codex
Status: proved/agent for the general elementary lemma and explicit
translation to Sol(M); the basic realization is already a direct consequence
of Ringel's published-on-arXiv filtration description. No novelty claim.
No independent audit, computation, or finite-poset census.

## 1. Answer and attribution

YES: the five-element nondistributive diamond M3 occurs as the ENTIRE
poset Sol(M), not just as a sublattice or interval.

The basic example is already covered by Ringel, *The brick chain complexity
of an artin algebra*, [arXiv:2606.27879v1](https://arxiv.org/abs/2606.27879v1),
Section 5.2. For a direct sum X direct-sum Y of two distinct simple regular
Kronecker modules, he lists precisely the two summand-order filtrations
and the socle filtration. Translating their terms to solid parts gives M3.
This test is therefore settled by known elementary representation theory,
not a new construction.

There is a short explanation that does not assume the algebra hereditary:
two nonisomorphic nonsplit extensions of the SAME two distinct simples
already produce the diamond. That is the useful general mechanism below.
The familiar Kronecker realization is only a concrete instance; no
hereditary programme is resumed.

## 2. General two-extension lemma

Let A be any finite-dimensional algebra over any field. Let S,T be
nonisomorphic simple right A-modules. Suppose X,Y are nonisomorphic
middle terms of nonsplit exact sequences

    0 -> T -> X -> S -> 0,
    0 -> T -> Y -> S -> 0.

Write T_X<=X and T_Y<=Y for their socles and M=X direct-sum Y.
Then exactly

    Sol(M)={0, X direct-sum 0, 0 direct-sum Y,
            T_X direct-sum T_Y, M}.

The three displayed proper nonzero terms are pairwise incomparable.
Thus Sol(M) is M3.

There is no assumption on Ext^2, projective dimension, rigidity, the
characteristic, or the rest of mod A. The existence of two nonisomorphic
middle terms is essential: distinct extension classes with isomorphic
middle terms would not meet the hypothesis.

### Proof: eliminate diagonal and mixed possibilities

A nonsplit extension of S by T has precisely three submodules:
0, its unique simple socle T, and itself. Any other nonzero proper
submodule would have to be simple; if it were S, the sequence would split.

Any nonzero map X->Y must be an isomorphism. Indeed a proper nonzero
image would be the socle T of Y, but X has only the simple quotient S,
and S is not isomorphic to T. As X and Y are nonisomorphic,

    Hom_A(X,Y)=Hom_A(Y,X)=0.

The same argument shows that X and Y are bricks.

Every solid submodule U<=M is invariant under all endomorphisms of M:
the composite U->M->M/U is zero. In particular the two summand projections
give U=U_X direct-sum U_Y, with U_X<=X and U_Y<=Y.
Consequently it suffices to consider the nine pairs from

    U_X in {0,T_X,X},   U_Y in {0,T_Y,Y}.

Five are solid:

- 0 and M are immediate.
- X direct-sum 0 and 0 direct-sum Y are solid by the two Hom vanishings.
- T_X direct-sum T_Y has quotient S direct-sum S, so its Hom into that
  quotient vanishes because S and T are distinct.

The other four fail:

- T_X direct-sum 0 maps nontrivially to the T socle of the remaining Y.
- 0 direct-sum T_Y maps nontrivially to the T socle of the remaining X.
- X direct-sum T_Y maps onto the remaining quotient S of Y.
- T_X direct-sum Y maps onto the remaining quotient S of X.

This proves completeness for ALL actual submodules: full invariance
excluded non-coordinate submodules before the nine pairs were checked.
There is no assumption that the ordinary submodule variety is finite.

Finally, the two summands meet trivially. The socle term has a nonzero
component in both summands and omits the top of each. Hence all three
proper nonzero solids are incomparable, proving the exact M3 order.

## 3. Explicit realization and the source comparison

Over any field k take the two-arrow representation

    Q: 1 --a,b--> 2,
    X: X_1=X_2=k, a=1, b=0,
    Y: Y_1=Y_2=k, a=1, b=1.

Then S=S1, T=S2, and X,Y are nonisomorphic nonsplit length-two extensions.
The scalars 0 and 1 are distinct over every field, including GF(2).
The preceding proof supplies a complete symbolic verification.

Equivalently M has dimension (2,2), with arrow matrices

    a=identity_2, b=diag(0,1).

The three atoms are the two coordinate representations X,Y and the
whole vertex-2 space soc M of dimension (0,2). The top is M.

Primary source checked:
references/items/arxiv/2606.27879v1/source/complexity.tex,
lines 524--559. Lines 533--534 recall Hom orthogonality of distinct
simple regular modules. Section 5.2, lines 546--559, describes all
brick chain filtrations of a regular module with t distinct regular
simple types; for t=2 these are exactly

    0 < X < M,    0 < Y < M,    0 < soc M < M.

The atom labels are respectively X,Y,T. Their quotients have homogeneous
types Y,X,S. This agrees with the homogeneous-atom description; it does
not contradict it.

For the translation from solid cuts to filtration terms, the existing
[compatible-cut note](2026-09-05-101536-compatible-cuts-and-extension-refinements.md),
Section 1, proves that every solid cut appears in a brick chain filtration,
using Ringel [2411.18427v4](https://arxiv.org/abs/2411.18427v4),
Sections 11.1(2)--11.2, source/bricks5.tex lines 1607--1655.
The direct nine-pair proof above avoids relying on that translation for
correctness of this specific realization.

Pavon [2312.04384v1](https://arxiv.org/abs/2312.04384v1),
source/torsion-simple.tex lines 434--461 and 562--585, supplies the
fixed-object Hom criterion and endomorphism invariance. The exact
M3 wording is not claimed to occur in these sources; the realization
is an immediate translation of Ringel Section 5.2 and an elementary
instance of those facts. A bounded source check is not novelty certification.

## 4. What this says about intrinsic solid lattices

The diamond cannot be forbidden by homogeneous atoms or brick filtrations:
it has both. In particular, even a modular Sol(M) need not be distributive,
and five elements already suffice for failure of either semidistributive law.
This is a direct realization result, not an inference from the earlier
seven-element nonmodular example.

There is a useful direct-sum lesson. Each of Sol(X),Sol(Y) is a three-element
chain. Although X and Y are Hom-orthogonal in both directions,
Sol(X direct-sum Y) is NOT their product. The shared socle and top types
couple their possible torsion parts:

- Keeping just one socle creates a map into the other summand, forcing
  the two socles to occur together.
- Keeping one full summand and just the other socle creates a map onto
  the remaining top, excluding that mixed choice.
- The two full-summand cuts survive because X and Y are Hom-orthogonal.

Thus one module simultaneously remembers the decomposition into different
extension types and the common socle/top filtration. Their three cuts
form the diamond. This explains the flexibility using familiar module
operations, without imposing artificial vanishing conditions.

The result does NOT show that every finite lattice is realizable, nor
does it classify intrinsic solid lattices or justify another poset census.
The requested sharp test is answered and already has a known source.
Stop at that conclusion.

## Canonical implications

Record M3 realizability and its general two-extension mechanism, with
Ringel Section 5.2 credited. Do not promote it as a new theorem or reopen
hereditary/type-A development. The main problem remains the structural
possibilities for Sol(M) over general finite-dimensional algebras.
