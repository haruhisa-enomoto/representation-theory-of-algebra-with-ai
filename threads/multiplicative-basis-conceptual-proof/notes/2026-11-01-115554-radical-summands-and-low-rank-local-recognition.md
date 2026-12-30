# Removing radical summands and recognizing local multiplication of low rank

Date: 2026-11-01T11:55:54+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. No novelty claim.

The full categorical-recognition target remains unchanged. This note supplies
a reduction valid at every radical length, then uses it to eliminate basis
choices for a class of local algebras of unbounded dimension. It also tests
whether the classical regularization of bilinear forms supplies a stronger
reduction. That proposed extension is false.

Throughout k is algebraically closed. The reduction is first stated for a
basic finite-dimensional algebra A; the final categorical formulation uses
the basic algebra of a projective generator. Write J=rad A and choose
primitive orthogonal idempotents e_i, with S=⊕_i k e_i.

## 1. A basis-preserving reduction at arbitrary radical length

**Theorem 1.1.** Let I be an ideal such that

    I⊆J,       JI=IJ=0,       I∩J²=0.                 (1.1)

Then A has a normed multiplicative basis if and only if A/I does.

Equivalently, one may remove any semisimple direct summand of J as an
A-bimodule without changing normed-basis existence.

**Proof of the equivalence of hypotheses.** Under (1.1), choose an
S-bimodule complement K to I in J that contains J². This is possible
corner by corner because I∩J²=0. Since JK+KJ⊆J²⊆K, the complement
K is an A-bimodule. Also I is annihilated by J on both sides, so is a
semisimple A-bimodule. Conversely, if J=I⊕K as bimodules with I
semisimple, then JI=IJ=0 and J²=JK⊆K, giving I∩J²=0.

**Proof of Theorem 1.1.** First suppose A is normed. Align the primitive
idempotents of a normed basis with the fixed e_i by conjugacy. This does
not change I, since a two-sided ideal is invariant under inner automorphisms.
The basis is then homogeneous for the corners e_iAe_j.

In each corner choose a subset of the radical basis elements outside J²
whose images give a basis of J/(I+J²) in that corner. Retain all the
original basis elements in J², and retain the primitive idempotents. Let
B be the span of the retained elements. Products of retained radical
elements belong to J² and are zero or original basis elements, all of
which were retained. Thus B is a subalgebra with a multiplicative basis.
Its radical is K=B∩J, and

    A=B⊕I as vector spaces,      J=K⊕I,      K²=J².

Consequently the quotient map identifies B with A/I. The retained basis
is normed: the nonidentity vectors span K, and all its powers are spanned
by products of those vectors. This proves the forward implication without
requiring I itself to be spanned by a subset of the original basis.

For the converse, choose an S-bimodule complement K as in the preceding
paragraph about the hypotheses. Then B=S⊕K is a subalgebra isomorphic to
A/I, and multiplication involving I factors through S. Take a normed
basis of B and align its primitive idempotents with those of S. Adjoin
arbitrary bases of the spaces e_i I e_j. The new radical products involving
I vanish, and multiplication by a primitive idempotent is zero or the
same vector. The combined basis is multiplicative. It is normed because
J=K⊕I and J^r=K^r for r≥2. □

This applies to all representation types and all radical lengths. It is
more restrictive than passage to an arbitrary algebra retract, which does
not preserve normed bases by Claim 87.

## 2. The maximal reduction and its categorical meaning

Define the intrinsic subspace

    C={x∈J : Jx=xJ=0}.

Choose an S-bimodule complement I to C∩J² in C. Then (1.1) holds, so
Theorem 1.1 applies. The isomorphism type of A/I is independent of this
choice. To prove this, fix one complement I₀ and an S-bimodule splitting
J=I₀⊕K with J²⊆K. Any other complement I₁ is the graph of an
S-bimodule map f:I₀→C∩J². The map

    Φ(s+i+x)=s+i+f(i)+x,     s∈S, i∈I₀, x∈K,

is an algebra automorphism. It preserves products with S by bimodule
linearity, fixes J² pointwise, and changes radical elements only by
elements annihilating J. Its inverse subtracts f(i). It takes I₀ to I₁
and therefore induces an isomorphism A/I₀≅A/I₁.

Changing the chosen complete primitive idempotents also causes no ambiguity:
such systems are conjugate, and C and J² are invariant ideals. Call this
isomorphism type the reduced algebra of this construction. This is local
terminology for the construction, not a claim of a standard named invariant.

No further reduction of the same kind is possible. Indeed, if x+I in
rad(A/I) annihilates the quotient radical on both sides, then xJ and Jx
lie in I∩J²=0. Thus its radical annihilator is C/I, which lies in
(J²+I)/I=(rad(A/I))².

The portion removed has an intrinsic description using the radical as a
bimodule:

    I ≅ im(soc_(A^e) J → top_(A^e) J),
    top_(A^e) J=J/J².                                 (2.1)

Here A^e=A⊗_k A^op and soc denotes the sum of simple bimodule submodules.
Because A/J is split semisimple, soc_(A^e)J=C. Formula (2.1) is therefore
just C/(C∩J²), not a choice of a basis or a decomposition into product
lines.

For an intrinsic categorical formulation, let P be the sum of one
representative of each indecomposable projective in mod A. Use the radical
ideal of the category of these projectives and its composition product.
The maps annihilating every radical map on both sides form C; the image
of C in the first radical layer is (2.1). Quotienting by any lift of this
image gives the same category up to equivalence and preserves normed-basis
existence. Standard Morita transport of normed bases, recorded in Claim 77,
then applies to every finite-dimensional A, not only basic ones. The use
of Claim 77 here is solely its Morita-transport argument.

Thus the full recognition problem reduces, without changing its answer,
to algebras satisfying

    {x∈J : Jx=xJ=0} ⊆ J².                            (2.2)

This is a genuine reduction, not a sufficient criterion for those remaining
algebras. Many previously recorded obstructions already satisfy (2.2).

## 3. Reduction of local scalar-valued multiplication

Suppose now that A is local, J³=0 and dim_k J²=1. Put V=J/J² and
choose z≠0 in J². Multiplication induces the nonzero bilinear form

    vw=β(v,w)z.

Changing z rescales β. Set

    L={v∈V : β(v,V)=0},
    R={v∈V : β(V,v)=0},
    N=L∩R.

Every lift to J of a vector in N annihilates J on both sides, because
J³=0. In fact C/J²=N. Removing a complement to J² in C therefore
replaces V by V/N and β by its induced form, with no change to the answer
about normed bases.

If r=rank β, then dim(V/N)≤2r, since L and R each have codimension r.
Thus this reduction leaves an algebra of dimension at most 2r+2, however
large dim A was initially. The remaining form has zero common radical.
This dimension bound is a consequence of the reduction, not a bounded
verification being substituted for an unrestricted theorem.

## 4. Exact intrinsic recognition when rank β≤2

**Theorem 4.1.** Under the hypotheses of §3, assume rank β≤2. Then A
has a normed basis unless rank β=2 and L=R and the nondegenerate form
β̄ on V/L fails both of the following conditions:

    β̄ is symmetric;
    β̄ is nonalternating and tr T=1,
        where β̄(v,w)=β̄(w,Tv).                       (4.1)

All the tests are intrinsic and hold in every characteristic. Alternating
means β̄(v,v)=0 for every v, including in characteristic two. In a matrix
description T=B^(-1)B^t; it is unchanged by rescaling β̄ and is conjugated
by a change of coordinates.

**Proof.** Apply §3 and assume the common radical is zero. If rank β=1,
the dimension is at most two and β is a tensor of two linear functionals.
If these are proportional its nonzero part has matrix [1] after scaling;
if independent its matrix is the nilpotent Jordan block J₂. Both give
normed bases.

Suppose rank β=2. The remaining dimension d is two, three or four.
When d=2 the form is nondegenerate, and the exact criterion (4.1) is
proved in Claim 82's original evidence, §4. For completeness: a nonsingular
nonsymmetric two-by-two zero-one matrix must, after exchanging its two
coordinates, be [[1,1],[0,1]]. Its asymmetry has trace one. Conversely,
for a nonsymmetric nonalternating form choose coordinates with matrix
[[1,b],[0,d]], b,d≠0. The trace is 2−b²/d, so trace one gives d=b² and
a rescaling gives that zero-one matrix. Symmetric forms have diagonal or,
in the alternating characteristic-two case, hyperbolic zero-one matrices.

If d=4, then L and R are complementary two-dimensional subspaces.
The only possibly nonzero pairing is R×L, and it is perfect. Choose dual
bases of these two spaces. The matrix is J₂⊕J₂, hence is zero-one.

If d=3, write L=kℓ, R=kr and complete ℓ,r to a basis using w. The
only potentially nonzero entries are

    a=β(r,ℓ),  b=β(r,w),  c=β(w,ℓ),  d₀=β(w,w),

and the matrix [[a,b],[c,d₀]] is nonsingular. If a≠0, replace

    w by w' = w−(c/a)r−(b/a)ℓ.

Then β(w',ℓ)=β(r,w')=0 and β(w',w')=d₀−bc/a≠0. The form is the
orthogonal sum of J₂ and a one-dimensional nonsingular form, each of
which can be normalized. Square roots exist over the algebraically closed
field, also in characteristic two.

If a=0, then b,c≠0. Replacing w by w−(d₀/b)r makes its square zero
and leaves β(r,w)=b and β(w,ℓ)=c unchanged. Rescale r and ℓ to get
the matrix J₃ in the ordered basis r,w,ℓ. This too is zero-one.

In every displayed zero-one form, adjoining 1 and z gives a normed basis
of the local algebra. Finally, before the common radical was removed,
L=R holds exactly when the reduced form has d=2 in the rank-two case.
Theorem 1.1 restores the removed directions and proves the statement. □

This strengthens the four-dimensional local criterion to arbitrary
embedding dimension at multiplication rank at most two. Every four-dimensional
local algebra is still covered: radical square zero and embedding dimension
one are automatic normed cases, and the remaining case is §4.

For example one may adjoin arbitrarily many radical-annihilated generators
to k⟨x,y⟩/(x²,y²,yx−qxy). Normed-basis existence is unchanged: the exact
condition remains q=0 or q=1, or q²−q+1=0 in characteristic different
from three. Adding these generators cannot remove the scalar obstruction.

## 5. Why the full singular regularization is not an equivalent reduction

For a bilinear form with matrix B, write A(B) for the local algebra
k·1⊕V⊕kz with product vv'=β(v,v')z and z annihilating V⊕kz. If B≠0
then its radical square is kz. A zero-one matrix B supplies a normed
basis immediately.

Assume char k≠2 and put

    D = [1 −1].
        [1  1]

It is nonsingular, nonsymmetric and nonalternating. Direct multiplication
gives D^(-1)D^t=[[0,1],[-1,0]], whose trace is zero. Theorem 4.1 shows
that A(D), of dimension four, has no normed basis.

Nevertheless A(D⊕J₂) is normed. Let u,v be the coordinates of D and
let r,ℓ be the coordinates of J₂, so β(r,ℓ)=1 is the only nonzero
pairing on the latter block. In the new basis

    u+r, v+ℓ, r, ℓ

the matrix is

    [1 0 0 1]
    [1 1 0 0]
    [0 1 0 1]
    [0 0 0 0].                                       (5.1)

It has only zero and one entries. This gives a six-dimensional normed
algebra with multiplication rank three whose regular nonsingular block
defines a non-normed algebra. The change of basis is invertible over every
field; the restriction on characteristic is needed for the non-normed
regular block, not for the positive construction.

The regular part of a bilinear form under congruence is a classical
intrinsic invariant. Thus (5.1) excludes the proposed criterion “regularize
the form, discard the singular blocks, and test only its regular part.”
The safe reduction in §1 removes the zero blocks J₁, not all singular
Jordan blocks. For a singular form with zero common radical and rank at
most two, the regular part has dimension at most one; (5.1) displays the
failure of that simple extension at rank three.

## 6. A general construction explaining the failure

The preceding change of basis works for every square matrix D whose
entries are 0, 1 or negative integers, interpreted in k. For each occurrence
of −n, n>0, in position (i,j), adjoin n orthogonal J₂ blocks, with
coordinates r_e,ℓ_e satisfying β(r_e,ℓ_e)=1. Replace each original
coordinate u_i by

    u'_i=u_i+Σ_(e with row i) r_e+Σ_(e with column i) ℓ_e.

Keep all the r_e,ℓ_e as the other basis vectors. This is an invertible
triangular change of basis. In the new matrix, each negative entry −n
has acquired n contributions of 1 and becomes zero; the original entries
0 and 1 are unchanged. The additional nonzero pairings are exactly

    β(u'_i,ℓ_e)=1 when e has row i,
    β(r_e,u'_j)=1 when e has column j,
    β(r_e,ℓ_e)=1.

All other additional entries vanish. This remains true for a diagonal
negative entry, where both r_e and ℓ_e are added to the same coordinate.
Thus D⊕J₂^(N), with N the total number of adjoined blocks, is congruent
to a zero-one matrix over every field. No cancellation or characteristic
assumption was suppressed: −n+n=0 in each field.

This is a sufficient construction, not a characterization of all forms
that become normed after adding singular blocks. It shows explicitly why
normed bases may mix the canonical regular and singular pieces. This is
not the retract construction of Claim 87: killing the adjoined coordinates
while retaining z cannot be an algebra retraction, since r_eℓ_e=z.

## 7. Literature and remaining scope

Horn and Sergeichuk, *A regularization algorithm for matrices of bilinear
and sesquilinear forms*, Linear Algebra Appl. 412 (2006), 380–395,
[arXiv:0710.0852v1](https://arxiv.org/abs/0710.0852v1), prove that every
square form is congruent to a nonsingular part plus nilpotent Jordan blocks,
with those data unique. The checked source uses arbitrary fields or skew
fields with involution; ordinary bilinear congruence is the identity
involution, so there is no characteristic restriction on this regularization.
Local source `references/items/arxiv/0710.0852v1/source/arxiv-source.tex`,
lines 86–109 for scope, 386–399 for the main statement, and 1053–1057
for the explicit uniqueness clause. The source was fetched and inspected,
not inferred from the abstract. Its low-rank instances are the J₂, J₃
and nonsingular pieces found directly in §4.

The normed-basis interpretation uses the classical zero-or-basis convention
of Bautista–Gabriel–Roiter–Salmerón, §1.1, printed p. 220,
[DOI 10.1007/BF01389052](https://doi.org/10.1007/BF01389052). The exact
two-dimensional form criterion and its prior literature comparison remain
in [the earlier local note](2026-11-01-095019-radical-extension-obstructions-and-intrinsic-local-test.md),
§§4–5 and 8.

The bimodule splitting in §§1–2 uses elementary semisimple complements;
no new splitting theorem is being claimed. A focused local and public
search for multiplicative bases with semisimple radical summands, socle
quotients and bilinear forms did not establish an exact prior source for
the normed-basis reduction or its strengthened recognition corollary. This
does not establish novelty. The proofs and counterexamples here are symbolic;
no finite-field census or numerical matrix calculation is used as evidence.

## Canonical implications

- Record the all-length reduction by semisimple bimodule summands of J,
  its choice-independent maximal quotient, and its categorical description.
- Strengthen Claim 82 to the rank-at-most-two local criterion with no
  bound on dimension, retaining its complete four-dimensional consequence.
- Do not extend the reduction by discarding all singular Jordan blocks.
  Their interaction with the regular part can enable a normed basis.
- The full characterization is unresolved. The remaining local problem
  includes forms of rank at least three after common-radical removal,
  higher-dimensional radical square, and higher radical layers. The
  general categorical program also retains the nonlocal composition cases.
