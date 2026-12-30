# String simples under image and kernel or cokernel closure

Date: 2026-10-02T23:39:47+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Intrinsic simples in torsion and torsion-free classes of representation-finite
string algebras admit a direct substring test, including strings with repeated
arrows. More generally, this holds for extension-closed subcategories closed
under images and either kernels or cokernels of their own morphisms. In these
cases the arrow-cut criterion is necessary and sufficient, and recursive cuts
give a complete elementary test for Jordan–Hölder.

## 1. Occurrences and the graph-map input

Let A be a finite-dimensional string algebra over an arbitrary field. A
contiguous occurrence in a string w includes its positions, not just the
isomorphism class of its word p. The occurrence is a *factor occurrence* if
the coordinate projection M(w)→M(p) is a module epimorphism. It is a
*submodule occurrence* if the coordinate inclusion M(p)→M(w) is a module
monomorphism. These conditions are checked at the two boundary arrows in
the coefficient path. A proper nonzero occurrence uses at least one and
strictly fewer than all coefficient vertices of w.

A graph map M(u)→M(v) projects onto a factor occurrence of u and identifies
it, possibly after reversal, with a submodule occurrence of v. The graph
maps form a basis of Hom(M(u),M(v)). In particular, a nonzero Hom space
contains a nonzero graph map whose image is one string module. The kernel
of a graph map is the direct sum of the at most two coordinate tails outside
its factor occurrence; its cokernel is the direct sum of the at most two
coordinate tails outside its submodule occurrence. Zero tails are omitted.

The basis theorem is Crawley-Boevey's, in the formulation reproduced in
[arXiv:1707.07665v2](https://arxiv.org/abs/1707.07665v2), local source
`references/items/arxiv/1707.07665v2/source/arxiv-source.tex`, definitions
and theorem at lines 545–632. The source defines the maps by exactly the
projection–identification–inclusion construction used here. No assertion
that an arbitrary morphism is itself a graph map is needed.

## 2. Simples with image and kernel closure

**Theorem 1.** Let C⊆mod A be full additive, summand- and extension-closed,
and assume every object of C is a direct sum of string modules. Suppose C
is closed under images and kernels of morphisms between its objects. For
E=M(w)∈C, the following are equivalent:

1. E is simple for the inherited exact structure on C.
2. No proper nonzero factor occurrence p of w has M(p)∈C.
3. No arrow cut of w has both resulting nonzero string modules in C.

**Proof.** If a proper factor occurrence p is selected, its canonical
epimorphism E→M(p) is a morphism in C. Kernel closure puts its nonzero
kernel in C. It therefore exhibits a nontrivial exact decomposition of E.

Conversely, suppose 0→U→E→V→0 is exact in C with U,V nonzero. Choose an
indecomposable summand V_j of V. The composite E→V→V_j is nonzero, so
there is a nonzero graph map g:E→V_j. Its image M(p) belongs to C by
image closure and is represented by a factor occurrence of w. Moreover,

    0 < length M(p) ≤ length V_j ≤ length V < length E.

Thus p is proper. This proves the equivalence of 1 and 2.

For any selected proper factor occurrence, kernel closure and summand
closure put its nonempty coordinate tails in C. These tails together
with p partition the coefficient vertices of w into two or three
consecutive nonempty pieces, all selected. Consecutive pieces can be
joined using their intervening arrow; the resulting word is a subword of
w, and its arrow-extension sequence puts it in C. If there are three
pieces, join two adjacent ones. The remaining boundary gives an arrow
cut with both pieces in C. Conversely, any such cut gives a nontrivial
short exact sequence in C, irrespective of the direction of its arrow.
This proves 3. ∎

## 3. Simples with image and cokernel closure

**Theorem 2.** Under the same assumptions on A and the string-only
subcategory C, replace kernel closure by cokernel closure, retaining
image closure. For E=M(w)∈C, the equivalent conditions are:

1. E is intrinsically simple.
2. No proper nonzero submodule occurrence p of w has M(p)∈C.
3. No arrow cut of w has both pieces in C.

**Proof.** A selected proper submodule occurrence gives a morphism
M(p)→E whose nonzero cokernel lies in C, and hence a nontrivial exact
decomposition. Conversely, for a nontrivial sequence 0→U→E→V→0, choose
an indecomposable summand U_j of U. The nonzero Hom space Hom(U_j,E)
contains a graph map g with nonzero image M(p). Image closure gives
M(p)∈C, and

    length M(p) ≤ length U_j ≤ length U < length E.

The image is thus a proper submodule occurrence of w. Its canonical
inclusion has cokernel in C, whose summands are the complementary
coordinate tails. Join consecutive pieces as in Theorem 1 to obtain
the required cut. The converse follows from the cut sequence. ∎

Both theorems allow repeated vertices and repeated underlying arrows.
The closure assumptions concern only morphisms between objects of C;
closure under all ambient submodules or quotients is unnecessary.

## 4. Torsion classes and Jordan–Hölder

For a representation-finite string algebra every indecomposable module
is a string. Torsion-free classes are closed under images and kernels
of their own morphisms, and torsion classes under images and cokernels.
Consequently:

- A selected string in a torsion-free class is intrinsically simple
  exactly when it has no proper selected factor occurrence.
- A selected string in a torsion class is intrinsically simple exactly
  when it has no proper selected submodule occurrence.
- In either case, intrinsic simples are exactly the strings with no
  cut into two selected strings.

The same conclusions apply to the respective image/kernel/extension
and image/cokernel/extension closed subcategories in finite type.

**Corollary 3.** Let A be representation-finite and C satisfy either
Theorem 1 or Theorem 2. Recursively choose one permitted arrow cut for
each cuttable string. Let f(X) record the multiplicities of the uncut
strings reached. Then C has the Jordan–Hölder property if and only if
every admissible elementary arrow or overlap extension in C, with
endpoints U,V and middle ⊕E_i, satisfies

    f(U)+f(V)=Σ_i f(E_i).

**Proof.** Theorems 1 and 2 identify the uncut strings with the intrinsic
simples. Every chosen cut is a short exact sequence; repeated cutting
terminates by ambient length, and gives actual composition filtrations.
Thus JHP implies the displayed equalities. Conversely, the equalities
make f descend to K₀(C), by the integral elementary presentation proved
in [the elementary-relations note](2026-10-02-224214-elementary-grothendieck-relations.md#5-the-integral-grothendieck-group-presentation).
It is therefore additive on every exact sequence. On each intrinsic
simple it is its coordinate basis vector, so every composition
filtration of X has multiplicity vector f(X). ∎

A failed equality supplies two different composition-factor multisets
for its actual middle: concatenate the chosen filtrations of U,V along
the elementary sequence, and compare with those of its middle summands.
Thus the test produces a witness when JHP fails.

## 5. Scope of the remaining problem

The arbitrary extension- and summand-closed case lacks image closure:
a graph-map image need not be selected, even when the endpoints of an
actual nontrivial exact sequence are selected. Neither theorem removes
that obstruction. Together with the no-repeated-arrow theorem, these
results leave repeated-arrow strings in subcategories without the
additional closure assumptions as the unresolved case of the campaign.

## Canonical implications

- Add the image/kernel and image/cokernel simplicity criteria and their
  finite-type JHP consequence, with torsion and torsion-free applications.
- Retain the full arbitrary extension-closed cut conjecture as open.
