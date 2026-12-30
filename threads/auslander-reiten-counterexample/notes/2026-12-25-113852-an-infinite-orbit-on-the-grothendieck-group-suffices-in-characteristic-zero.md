# An infinite orbit on the Grothendieck group is enough in characteristic zero

Date: 2026-12-25T11:38:52+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let H be a finite-dimensional split directed algebra
over a field k of characteristic zero. Thus its vertices can be
ordered so that e_i H e_i=k and nonidentity paths only go forward.
Relations are allowed. Suppose tensor with an invertible derived
bimodule F acts with infinite order on K₀. Then a power of F and
a vertex simple give a construction of an ordinary finite-dimensional
algebra with a one-dimensional injective simple of infinite grade.
One may in particular use the derived Nakayama functor whenever its
integer matrix has infinite order.

The generalization is useful for finding input. No quiver calculation
of infinitely many iterates or search for a generic scalar is required.
The hypothesis on an integer matrix is decidable by a single power.

## 1. Making one entry stay nonzero

Use the matrix A of F⁻¹ with columns in the simple basis. Let d be
the order of A modulo 3 and put B=A^d. For every column p with a
nonzero off-diagonal entry of B, choose j≠p minimizing the exponent
b of 3 in such an entry in that column. Then

    v₃((B^m)_{jp}) = b + v₃(m)       for all m≥1.                        (1)

Indeed C=B−1 has all entries divisible by 3. Any contribution to
(C^l)_{jp} must leave p, and the first off-diagonal step from p
contributes at least b. Thus the valuation is at least b+l−1.
In (1+C)^m the term with l=1 has exactly the asserted valuation.
For l≥2 the binomial coefficient has valuation at least v₃(m)−v₃(l)
by l·binom(m,l)=m·binom(m−1,l−1). Since l−1>v₃(l), those terms
cannot cancel the first.

If there is no such column, B is diagonal integral unimodular, hence
has diagonal entries ±1. Since B is 1 modulo 3 they are all 1.
Conversely if there is such a column then (1) excludes finite order.
This proves the matrix test. Use λ=e_jᵗ. In particular λ e_p=0
while λ A^{dm} e_p≠0 in k for every m>0. The prime 3 serves only
to compare ordinary integers.

## 2. Why the trace proof applies

Use the [two-block proof](2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#2-the-trace-parameters)
with V=ν=DH⊗_H− and F^d in place of the power of the Coxeter functor.
Here are the points to check for H.

* Both H and Hᵉ have finite global dimension by directedness.
  For a simple the successive projective kernels are supported
  strictly farther along the ordering. On the enveloping algebra
  use the product ordering with one order reversed. In particular
  H has a finite projective bimodule resolution, ν and its inverse
  are given by perfect bimodules, and each vertex simple is exceptional.
* The space of maps H→DH in the derived bimodule category is the
  space of traces on H. These are arbitrary functionals on the
  constant paths extended by zero, by the vertex idempotents and
  directedness. For such a functional b and any perfect X, the
  trace of the corresponding η_X:X→νX against 1_X is the linear
  functional on [X] taking [H e_i] to b(e_i). Indeed on a bounded
  complex of projectives the Hom-duality pairing takes the
  alternating sum of the diagonal entries. Thus the values z_i
  at the simples are coordinates, since the Cartan matrix is
  unitriangular.
* Conjugating by F^d acts on these coordinates by z↦z A^d, using
  the Serre comparison that preserves the pairing. Here is also
  a way to check that this comparison works at the level of
  bimodules. As in the two-block proof the conjugated DH has
  cohomology only in degree zero. Choose the isomorphism on this
  bimodule to be the Serre comparison at H, right linear by
  naturality. Its values agree with the pairing comparison on all
  direct summands of H. Thus the two computations of the trace
  of each conjugated η agree on the projective basis, which is
  enough. The formula follows by evaluating before conjugation
  on the inverse images of that basis.

Use the projective space of rows spanned by λ A^{dm}. The only
generation check in [§5](2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#5-the-only-generation-check)
uses the exceptional simple at p and the triangular order. For the
map e_p H→D S_p its kernel now need only have a finite projective
resolution away from p, which it does by that order. Hence all
conclusions follow exactly as there. For n vertices and row span
of dimension r the intermediate adjunction uses 6nr vertices.

This criterion makes no converse assertion about a given algebra H
with a finite-order matrix. Finite order only excludes (1) for
that action. The ordinary counterexample obtained by the construction
is a different algebra from H.
