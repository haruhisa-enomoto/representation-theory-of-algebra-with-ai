# Finite type from finitely many modules at each rank in the non-Gorenstein case

Date: 2026-12-23T15:22:21+09:00
Agent: Codex
Status: proved/agent

## Statement

Let S be a commutative complete Cohen–Macaulay local ring with
algebraically closed residue field, regular on the punctured spectrum,
of dimension d≥3, and non-Gorenstein. Suppose there are only finitely
many indecomposable maximal Cohen–Macaulay modules of each rank.
Then S has finite CM type. In particular, the non-Gorenstein conclusion
of [hexagon:2612.01446v1](https://hexagonmath.org/2612.01446v1) holds
under this weaker hypothesis, also in mixed characteristic.

This is an application of the proof in that preprint. See the
[scope and attribution](2026-12-23-152221-the-icm-classification-of-finite-cohen-macaulay-type.md) and its source.
The additional argument is uniform boundedness of the ranks needed
for the simultaneous rank test, **before** the section is chosen.
Throughout, S is a normal local domain by the isolatedness and depth
assumptions. Every nonzero MCM module has positive rank. Consequently
the assumption gives finiteness of all MCM modules up to any fixed
rank, allowing decomposable ones.

## 1. Which finiteness hypotheses enter

Use L for the canonical module, I=L* for its S-dual and m for the
maximal ideal. The notation † means Hom into L. In the preprint's
necessity proof, lines 230–991, the use of isolatedness in line 233
is separately assumed here. The column argument at lines 283–301 uses
only the cokernels of maps S^q→H for fixed H and q. They are MCM by
surjectivity after † and have fixed rank. The lift of an isomorphism
and the inverse uses Ext¹(H,S)=0 and the condition that the composite
of every map H→S with the columns is radical. The orbit conclusion
therefore holds verbatim. In particular each application of that lemma,
including to an auxiliary direct sum, is valid. In lines 453–507 the
cokernels compared up to isomorphism have rank two. The comparison
therefore still bounds the indicated cokernel of the pencil map by
one dimension.

The point requiring a modification is lines 310–350. Fix the nonfree
rank-one reflexive M with D=M* MCM, and an integer h. For a general
primitive s in M put

    B = S/sD,       n = mB,       N = M/Ss.

Then, for every MCM B-module Z with μ(Z)≤h, every λ:Z→n and u∈N,

    λu ∈ n Hom_B(Z,N).                                           (1)

Here “general” is a nonempty open condition on M/mM, and all lifts
of a point of that open set work. Indeed the kernel X of a minimal
S-free cover of Z is MCM over S and has rank μ(Z), since Z is torsion
over S. Choose the open set where all the matrices

    Hom_S(X,D) / m Hom_S(X,D) → Hom_S(X,S) / m Hom_S(X,S)

induced by s have maximum rank for the finitely many X of rank ≤h.
The matrix induced by any t∈M then sends the kernel of the s-matrix
into its image, by the first-order minors of the pencil. Lift λ to
a row v in m on the covering free module P. On X write v=sf. Thus
tf=sg modulo m Hom_S(X,S) for some g:X→D. The map sending a form a
on X to

    z ↦ (b ↦ a((sb)p)) mod Ss ∈ D*/Ss,      b∈D, p lifting z,

kills sg because End(D)=S and sends tf to λ times the class of t.
This proves (1), following the source. We may choose a new open set
for each fixed M. We do not take an infinite intersection of opens.

## 2. The required test modules are uniformly bounded

Call a family bounded here if, for every fixed j, the Betti numbers
βⱼ **over S** have a common finite bound in that family. The bound
may depend on j. Two bounded terms of short exact sequences imply
boundedness of the third, by Tor with the residue field. Modules with
a uniform bound on length form a bounded family by composition series.
Quotients B=S/sD are bounded by the presentation with fixed D. If
the current rings C and modules Y are bounded then so are Ω_C Y,
by 0→Ω_C Y→C^μ(Y)→Y→0. Passing to summands preserves these bounds.
In particular the zeroth Betti numbers, the numbers used to choose
h, are bounded.

* For two-generated M the test in line 348 only needs summands of
  Ω_B^(d−1) k. These are bounded. In that case N≅B. A nonfree
  indecomposable summand has a nonzero dual consisting of maps to n,
  so (1) contradicts Nakayama if B is singular.
* For M=I and D=L, write b for s. In dimension three the only tests
  over B in lines 893–925 have Z=Ω_B N or Z=Ω_B² k. Both are bounded
  since 0→S→I→N→0 has fixed first two terms.
* In dimension at least four start with these same B and N. By the
  setup at lines 825–833, N=Hom_S(L,B) has depth at least two and
  is locally free of rank one on the punctured spectrum of B. The
  only test at the end of the successive regular sections is a first
  syzygy of the last module over a three-dimensional ring. At a
  section A→A'=A/xA, the proof at lines 839–857 needs (1) upstairs
  only for Ω_A Z' to prove it downstairs for Z'. This is the kernel
  of a minimal A-free cover of the chosen test over A'. There are
  exactly d−4 sections. The rings stay bounded by regularity, so it
  suffices to bound the successively corrected modules.

Here are details for the last assertion. Uniformly in b, the lengths
of the local cohomology H^j_m(N) for j<d−1 are bounded. In fact they
equal the lengths for I by the sequence with first term S. The latter
are finite by local duality because I is locally free on the punctured
spectrum and S is complete CM with canonical module. Suppose the
current module V over A is bounded and has uniformly bounded lengths
of local cohomology below dim A. For the chosen regular x, V is
x-regular by reflexivity. Put Y=V/xV. Then Y is bounded, of depth
at least one, and in degrees j<dim A' the length for Y is bounded by
the sum of the lengths in degrees j and j+1 for V. Take the double
dual V'=Y** over A'. It has depth at least two and Y→V' is an
isomorphism off the closed point, hence injective. Its cokernel is
H¹_m(Y), so has bounded length. Thus V' is bounded over S, and from
degree two on its local cohomology agrees with that of Y. This proves
the induction, including the uniformity for all choices of sections.

Take h larger than the bounds so obtained for μ(Z) at the initial
ring B. All estimates concern the fixed input modules, dimensions
and finite numbers of exact sequences. They are independent of the
general element for which (1) is to be applied. In the hyperplane
argument only one element u needs to be tracked, as in lines 859–877.

## 3. Applying the preprint

For clarity the remaining implications used from the proof are as
follows. The steps after (1) use its conclusions just described.

* In lines 351–600 the two-generator pencil on tops has moving
  Plücker degree δ. For the canonical factorization in the scroll
  proposition the Koszul upper bound gives δ≤p+1, with p one more
  than the number of chosen isomorphic factors. The rank-two
  cokernel comparison gives p(d−1)−δ≤1. This forces p=2, d=3 and
  δ=3, leading to the scroll presentation by minors. The corollary
  for μ(I) uses the same argument.
* In lines 602–733 the universal extension by a free module and
  the column argument force vanishing of Ext¹(M,S) for the
  rank-one MCM module in the theorem there. The isotypy, top
  submodule and rank-one steps apply to fixed direct sums. In
  lines 734–819 a maximal splitting of the general section of L
  yields the two-generator case when it has multiple factors.
  Otherwise the vanishing for L and the column argument give
  embedding dimension at most one for S/LI.
* In lines 820–877 the restricted test from Section 2 forces d=3
  and I is MCM. Indeed in dimension at least four the coordinate
  products with a primitive u on the last syzygy would give at
  least two independent vectors in one line. In lines 878–991
  the two surface tests above give μ(N)=2 and self-duality, then
  Ω_B² k≅N⊕N and LI=m. The square of the canonical class is
  trivial, by the lifting and determinant argument there. The
  resulting parity cover is regular. The source's sufficiency
  proof at lines 1060–1164 applies to both outcomes, under exactly
  its original complete local and residue field hypotheses.

This proves the stated implication, using no infinite intersection
even when the algebraically closed residue field is countable.

In [AUS-059](../status/AUS-059.md), a commutative order splits into
complete local factors. On each factor, freeness over the regular base
is equivalent to being MCM, by the parameter criterion and regularity
of the base. Its rank over the base is a fixed positive multiple of
intrinsic rank in the domain case. The rational relation condition
passes to factors. Thus [Claim 88](2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md)
applies here, and the Gorenstein case is already known by Enomoto.
