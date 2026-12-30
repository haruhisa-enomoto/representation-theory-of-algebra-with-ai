# Existing refutation of fractional Calabi--Yau acyclicity

Date: 2026-09-10T23:41:43+09:00
Agent: /root; independent source audit by /root/last_layer_audit
Status: refuted conjecture; proved/literature counterexample.

## Exact source match

Ryu Tomonaga, *On silting mutations preserving global dimension*,
[arXiv:2510.26206v2](https://arxiv.org/abs/2510.26206v2), revised
10 August 2026, contains a 3-homogeneous 2-representation-finite algebra
whose Gabriel quiver has an oriented cycle. The version history explicitly
says that the representation-finite example was added in v2. The local
versioned source is
`references/items/arxiv/2510.26206v2/source/On_silting_mutations_preserving_global_dimension.tex`.
The example labelled `counterHIOfin` is at lines 1018--1140;
the finite-dimensional mutation theorem is at lines 963--1004.

This refutes both assertions of Chan--Iyama--Marczinzik, *Fractionally
Calabi--Yau algebras and cluster tilting*, arXiv:2604.19582v1,
`source/Mainnew.tex`, lines 987--1003: a d-representation-finite algebra
need not have an acyclic Ext-quiver, and a twisted fractionally Calabi--Yau
algebra of finite global dimension need not have one. The latter follows
because every d-representation-finite algebra is twisted fractionally
Calabi--Yau, as the conjecture's source itself records. The example may
be taken over C, so no field restriction in the earlier construction
theorems obstructs this match.

## The concrete witness

Tomonaga starts with the selfinjective Jacobian algebra of a symmetric
5-by-5 square-shaped quiver. A half-turn-invariant cut gives a
3-homogeneous 2-representation-finite algebra A. Write P_ij=e_ij A for
its right projectives. Simultaneous left silting mutation at

    P_43 + P_34 + P_23 + P_32

gives a tilting object M and B=End(M), again 3-homogeneous
2-representation-finite. Here plus denotes direct sum. The mutation
hypotheses are checked through the projective dimensions of the four
simple tops (zero or one) and invariance of the selected summands under
the twisting automorphism. The resulting B has 25 simple modules.

The proof exhibits nonzero morphisms between distinct indecomposable
summands of M around the cycle

    P'_32 -> P_21 -> P_11 -> P_12 -> P'_34
          -> P_45 -> P_55 -> P_54 -> P'_32.

The primed objects are the mutated two-term complexes. A commutative-square
relation produces the map from P'_32; a direct-summand inclusion produces
the map to P'_34. Both are nonzero modulo homotopy, and the half-turn gives
the other half. Their composite need not be nonzero. Each nonzero
off-diagonal component in a basic finite-dimensional algebra requires a
path in its Gabriel quiver; concatenating these paths establishes an
oriented cycle. Reversing conventions does not change cyclicity.

/root read the full example and checked the two non-null-homotopy
arguments and the implication from nonzero morphisms to a quiver cycle.
/root/last_layer_audit independently checked the same example and the
homogeneity hypotheses. The cited square-shaped theorem specifies a
Nakayama permutation; one must not infer the literal arrow automorphism
from that statement alone. The cut preserves the permutation and arrow
degrees, which is the relevant graded compatibility. Our counterexample
record relies on Tomonaga's stated and proved example, not a new
independent computation of the entire Jacobian algebra.

## Canonical implications

The earlier August 20 investigation and the September 10
[cut investigation](2026-09-10-232555-fractional-calabi-yau-acyclicity-and-the-cut-obstruction.md)
missed this existing source. Their open-status conclusions are corrected;
their bounded computations and cut exclusions retain their stated scope.
The target is ineligible for a new-resolution campaign. This is a
literature discovery, not a resolution produced by the present campaign,
whose goal remains active. No computation or data/ output was produced.
