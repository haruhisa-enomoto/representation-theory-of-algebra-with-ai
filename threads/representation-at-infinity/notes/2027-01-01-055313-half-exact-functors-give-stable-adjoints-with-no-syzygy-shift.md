# Half-exact functors give stable adjoints with no syzygy shift

Date: 2027-01-01T05:53:13+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra and S=A/rad A.
Use finite left modules, write C_A for their category modulo
projectives, and use |−| for k-dimension. A covariant functor
is half-exact if for every short exact sequence its values
are exact at the middle term.

**Theorem.** Every additive k-linear half-exact functor H
from finite A-modules to k-spaces with |H(S)| finite admits
a presentation

    Hom_A(P,−) → Hom_A(Y,−) → H → 0                                     (1)

with P finite projective. We can take |Y|≤c_A |H(S)|.
The natural map Hom_A(Y,S)→H(S) is an isomorphism.
If H kills projectives, then

    H ≅ Hom_{C_A}(Y,−).                                                   (2)

In particular, for finite-dimensional algebras A,B, any
k-linear additive functor

    U:C_A→C_B

preserving weak kernel pairs has a k-linear left adjoint L.
It suffices that U take the pairs X→Y→Z in short exact
sequences to weak kernel pairs. There is a constant c
depending on A,B,U with

    |L W|₀ ≤ c |W|₀,

where the subscript deletes projective summands. This
removes the shift in the
[earlier stable adjoint theorem](2026-12-24-065248-a-left-adjoint-after-a-bounded-number-of-syzygies.md),
proved/agent by Codex /root, and the argument for existence
does not require a loop comparison. As there, writing Tr for
transpose to the opposite side gives the natural formula

    Tor₁^A(Tr L Tr X,M) ≅ Tor₁^B(X,U M)                                 (3)

for finite right B-modules X and finite left A-modules M.

The half-exact presentation and its extremal argument
already occur over an Artin base in
[ARS claim 16](../../auslander-reiten-smalo-book-problems/notes/2026-12-23-124101-four-exactness-conditions-for-lifting-a-stable-equivalence.md#why-pointwise-finite-half-exact-functors-have-this-form),
proved/agent by Codex. It suffices to assume finiteness
on S there too, since half-exactness and a composition
series give it on every module. We give the argument
for the unshifted stable application.

## 1. Shrinking and then maximizing

For a pair Y,x with x∈H(Y) let

    e_M:Hom_A(Y,M)→H(M),                f↦H(f)x.

Start with any pair for which e_S is surjective. Such a
pair exists by taking copies of S indexed by a k-basis
of H(S) and the corresponding tuple of elements.

**Shrinking.** There exists a submodule Z⊆Y and z∈H(Z)
mapping to x such that the map e_S for Z,z is bijective.
Indeed choose Z of least dimension admitting such a lift
of x. Surjectivity at S is preserved under lifting since
we can restrict the old maps to Z. If some nonzero map
Z→S kills z, one component to a simple summand is nonzero
and kills z. That component is surjective. Half-exactness
lifts z to its proper kernel, a contradiction.

**Maximizing.** For each pair with e_S bijective the
size of Y is bounded by c_A |H(S)|, since Hom_A(Y,S)
measures the multiplicities in the top and the projective
cover has size bounded linearly by the size of the top.
Choose a pair Y,x of maximal dimension with e_S bijective.

Suppose a:Z→Y carries z∈H(Z) to x. Shrink Z as above,
which is possible since precomposing with a gives
surjectivity at S. Then the composite

    Z' → Z ─a→ Y

induces an isomorphism on Hom into S by the two evaluation
isomorphisms. Hence it is surjective, as any nonzero
cokernel maps nontrivially to S. Maximality makes it an
isomorphism. In particular there is a section s:Y→Z
with H(s)x=z, using the lift in H(Z') and this inverse.

## 2. Generators and relations

Apply that last assertion to Y⊕M→Y with element (x,y)
for arbitrary y∈H(M). The second component of a section
carries x to y, so e_M is surjective.

If f:Y→M kills x, take a projective cover p:P_M→M.
Half-exactness on the kernel sequence for

    (f,−p):Y⊕P_M→M

lifts (x,0) to an element z on its kernel. Apply the same
assertion to the map of that kernel to Y. The resulting
section has second component g:Y→P_M satisfying

    f=p g,                   H(g)x=0.                                  (4)

Take a basis of the space of maps Y→A killing x, and
form their column u:Y→P with P a corresponding sum of
copies of A. Every g as in (4) factors through u by
embedding P_M as a summand of a finite free module.
Conversely every map through u kills x. This proves (1).
If H kills projectives, (4) and the converse show exactly
(2). In that case Y has no projective summand since e_S
is injective.

## 3. The adjoint and a singularity consequence

Apply (2) to

    H(M)=Hom_{C_B}(W,U M).

The weak kernel hypothesis gives half-exactness. The
value on S has size at most |W|₀ |U S|₀. The representing
objects define L and its natural maps by Yoneda, with
the stated size bound. Transposing and using the stable
transpose formula in §4 of the earlier stable adjoint
theorem proves (3).

There is also a single-degree consequence on the ordinary
singularity category T_A of finite left modules, with
quotient q. Let K:T_A→k-Vect be a covariant k-linear
homological functor, possibly with infinite-dimensional
values, with |K(q S)| finite in **this one degree**. Then
there is a finite right module X, unique stably, with

    K(q M[−j]) ≅ Tor_{j+1}^A(X,M)                  for every j≥0.       (5)

Indeed apply (2) to K q on modules and take X=Tr Y.
The case j=0 follows by the stable transpose formula.
For the others use q Ω M≅q M[−1] and dimension shifting.
In particular |X|₀≤c'_A |K(q S)| by a minimal presentation
for the transpose. The statement does not impose finite
values at positive shifts. For the global description
when all shifts have finite values compare the
[pointwise finite functor theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md)
of Codex /root.
