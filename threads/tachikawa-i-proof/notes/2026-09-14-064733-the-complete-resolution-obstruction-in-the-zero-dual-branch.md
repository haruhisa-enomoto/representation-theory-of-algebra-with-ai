# The complete-resolution obstruction in the zero-dual branch

Date: 2026-09-14T06:47:33+09:00
Agent: /root
Status: proved/agent for the conditional construction; source statements as identified below

Let A be a nonzero finite-dimensional algebra over any field k and
W=DA with its canonical bimodule actions. Assume the stronger,
still hypothetical vanishing

    Ext_A^i(W,A)=0 for every i>=0, including Hom.             (1)

This is the possible residual factor in Claim 15, not a reduction
of every Tachikawa candidate to that factor. Finite duality gives

    W tensor_A^L W=0,                                      (2)

and the opposite-side version of (1). In particular the ordinary
tensor square is zero. No algebra satisfying (1) is constructed here.

## 1. Statement

Put T=A semidirect W, the trivial extension with multiplication

    (a,w)(b,z)=(ab,az+wb).

Under (1), this is also the tensor algebra T_A(W), since W tensor_A W=0.
The algebra T is symmetric. The bimodule W is nilpotent and admissible
on both sides in the sense of Chen--Lu.

Nevertheless there is a totally acyclic cochain complex Q of finite
projective left T-modules, with Z^0(Q) the inflated left module A,
such that the ordinary tensor complex satisfies

    W tensor_A Q ~= W[1] direct_sum A in D(A).              (3)

Equivalently, its cohomology is W in degree -1, A in degree zero,
and zero in all other degrees. Every term Q^n satisfies

    Tor_i^A(W,Q^n)=0 for all i>0.                          (4)

Thus the complete-resolution preservation condition required by the
tensor-ring comparison theorem fails in this hypothetical branch,
despite (2), admissibility, and (4). This is a conditional obstruction,
not an actual counterexample to a proposed unconditional theorem.

## 2. Symmetry and admissibility

The linear form t:T->k given by t(a,w)=w(1) satisfies t(xy)=t(yx).
Its associative pairing is nondegenerate: the A component is paired
with W and the W component with A. Hence T~=DT as bimodules, over
any field, and finite projective T-modules are injective as well.

For a finite Gorenstein-projective left A-module G, one has

    Ext_A^{>0}(G,A)=0,
    Tor_{>0}^A(W,G)=D Ext_A^{>0}(G,A)=0.

Moreover Ext_A^1(G,W)=0 because W is injective. The Tor vanishing
identifies W tensor_A^L G with W tensor_A G. Associativity and (2)
then give

    W tensor_A^L (W tensor_A G)=0.

These statements verify Ext_A^1(G,W^j)=0 and
Tor_1^A(W,W^j tensor_A G)=0 for j=0,1. For j>=2 they are
automatic because W^j=0. These are exactly left admissibility.
Apply the same proof to A^op for right admissibility.

## 3. A complete resolution with specified middle term

Choose projective resolutions in finite modules on the two sides:

    ... -> P_1 -> P_0 -> W -> 0       over A,
    ... -> R_1 -> R_0 -> W -> 0       over A^op.

The direct sum decomposition T=A direct_sum W over A, together
with (2), makes induction exact on these resolutions. Moreover
T tensor_A W~=W and W tensor_A T~=W, with W inflated from A.
Consequently

    ... -> T tensor_A P_1 -> T tensor_A P_0 -> W -> 0

is a projective left T-resolution, and

    ... -> R_1 tensor_A T -> R_0 tensor_A T -> W -> 0

is a projective right T-resolution. Dualizing the second one gives

    0 -> A -> D(R_0 tensor_A T) -> D(R_1 tensor_A T) -> ...,

a coresolution by projective-injective left T-modules. Splice these
two sequences using the canonical extension

    0 -> W -> T -> A -> 0.

More precisely, set

    Q^(-n-2)=T tensor_A P_n   for n>=0,
    Q^(-1)=T,
    Q^n=D(R_n tensor_A T)     for n>=0.

The map into Q^(-1) is the induced augmentation followed by W->T.
The map out of Q^(-1) is T->A followed by the displayed coresolution
embedding. The resulting complex is exact, and Z^0(Q)~=A.
All its terms are finite projective T-modules. Since T is
self-injective, Hom_T(Q,T) is exact too: Q is totally acyclic.

## 4. Ordinary tensor homology

For n>=0, the negative terms become

    W tensor_A Q^(-n-2) ~= W tensor_A P_n,

since W tensor_A T~=W. This negative tail is acyclic even at its
last term: it computes the zero object W tensor_A^L W, including
its zeroth Tor. Its map into W tensor_A Q^(-1)=W is zero,
because the original map factors through the ideal W and W^2=0.

For the positive terms, restriction to A gives a natural decomposition

    Q^n = D R_n direct_sum D(R_n tensor_A W)
        ~= D R_n direct_sum R_n*,

where R_n*=Hom_(Aop)(R_n,A) is a projective left A-module.
The first summand belongs to add(W) and is killed by W tensor_A -.
On the second summand the usual finite-projective evaluation isomorphism is

    W tensor_A R_n* ~= D R_n,
    w tensor phi |-> [r |-> w(phi(r))].

It is natural in the right projective R_n. Thus tensoring the
nonnegative part of Q gives exactly

    D R_0 -> D R_1 -> D R_2 -> ... .

This has cohomology A=DW in degree zero and no other cohomology.

The map from degree -1 into this complex is zero. Indeed the right
augmentation R_0 tensor_A T->W vanishes on R_0 tensor_A W, since
the ideal W acts by zero on the inflated target. Its dual therefore
embeds A into the D R_0 summand of Q^0, which tensoring with W kills.

The two maps adjacent to the degree -1 stalk W are now zero.
The complex is the direct sum of the acyclic negative tail, that
stalk, and the displayed nonnegative coresolution. This proves (3),
including the direct-sum assertion in D(A), not only its cohomology.

Each Q^n, restricted to A, is a direct sum of a projective module
and a module in add(W). Equation (2) proves (4). On the other hand

    W tensor_A^L Q=0,

because Q is acyclic. The discrepancy from (3) is precisely why
termwise Tor vanishing is insufficient for an unbounded complex.
In particular Q is not K-flat over A.

## 5. Exact scope of the tensor-ring sources

Xiao-Wu Chen and Ming Lu, *Gorenstein homological properties of tensor
rings*, Nagoya Mathematical Journal 237 (2020), 188--208,
[arXiv:1711.06105v1](https://arxiv.org/abs/1711.06105v1).
Source: references/items/arxiv/1711.06105v1/source/arxiv-source.tex.
The checked source statements have proved/literature scope:

- Lines 355--359 define admissibility as used in Section 2.
- Lines 391--420, proposition `prop:incl`, characterize the two
  Gorenstein-projective inclusions by preservation of complete
  acyclic complexes under the two indicated tensor operations.
- Lines 426--443, theorem `thm:2`, retain this preservation condition
  in addition to nilpotence and admissibility. Formula (3) violates
  one of its required conditions when applied to (1).
- Lines 500--532 define perfectness using finite projective
  dimensions on both sides, and retain it in the Gorenstein
  equivalence for the base and tensor rings.

A second possible descent uses Panagiotis Kostas and Chrysostomos
Psaroudakis, *Injective generation for graded rings*,
[arXiv:2407.19574v2](https://arxiv.org/abs/2407.19574v2).
Source: references/items/arxiv/2407.19574v2/source/arxiv-source.tex.
Lines 1511--1526 define left perfectness using finite left pd and
the positive Tor conditions. Lines 2114--2122, corollary `mainthm3`,
retain left perfectness and nilpotence in the injective-generation
equivalence for a theta-extension. These exact hypotheses have
proved/literature status; they are not supplied by (2).

In fact (1) forces both projective dimensions of W to be infinite.
For any nonzero finite module of finite projective dimension d,
the last term of a minimal resolution gives a nonzero regular
Ext in degree d, with Hom used when d=0. For d>0, vanishing would
make the dual last differential surjective onto a projective
module and hence split; dualizing back contradicts minimality.
Apply this on each side to W. Therefore the finite-pd hypotheses
in either source cannot hold for a nonzero algebra satisfying (1).

For context, (1) would violate the instance X=A of the Nunke
condition stated in Jeremy Rickard, *Unbounded derived categories
and the finitistic dimension conjecture*,
[arXiv:1804.09801v1](https://arxiv.org/abs/1804.09801v1),
source references/items/arxiv/1804.09801v1/source/injgen.tex,
lines 80--94. That condition quantifies over every nonzero finite X;
it must not be identified with this one instance. The construction
above does not establish that condition or exclude (1).

## Canonical implications

The zero-dual factor left possible by Claim 15 has an explicit
complete-resolution obstruction to descent from its symmetric
trivial extension. All-degree canonical Tor vanishing verifies
admissibility but does not verify the additional preservation
condition; conditionally, that condition fails with homology (3).
Thus these tensor-ring and injective-generation theorems do not
close the residual branch. No proof of universal Tachikawa I,
actual counterexample, or novelty certification is claimed.
