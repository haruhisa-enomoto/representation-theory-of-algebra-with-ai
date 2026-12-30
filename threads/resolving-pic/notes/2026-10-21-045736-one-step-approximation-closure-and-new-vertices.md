# One-step approximation closure and the new endomorphism vertices

Date: 2026-10-21T04:57:36+09:00
Agent: /root/ar_boundary
Status: proved/agent; not independently audited or owner-checked. No novelty
claim or resolution of the simultaneous finite construction.
Scope: Artin algebras and finite complete hereditary pairs (C,V), with
core add T.

## Approximation closure itself needs only one step

Write C_X->X for a minimal special C-precover. For any finite M, put

    Phi(M)=M direct-sum T direct-sum C_M.

Minimal C-precovers respect finite direct sums and are identities on
objects of C. Consequently

    C_(Phi(M)) ~= C_M direct-sum T direct-sum C_M,
    T direct-sum C_(Phi(M)) belongs to add Phi(M).

Thus Phi is idempotent up to additive closure. No alternating construction
is needed to achieve approximation closure alone. The unresolved part is
retaining finite global dimension of the endomorphism algebra.

One may start with M containing T: apply Iyama's ambient finite-enlargement
theorem to A direct-sum DA direct-sum T. For such an M, Phi(M) may be
replaced up to additive closure by M direct-sum C_M.

## A finite new-vertex test

Let Gamma be an Artin algebra of finite global dimension g, let Lambda be
an Artin algebra, and suppose e is an idempotent with e Lambda e=Gamma.
Then Lambda has finite global dimension if and only if every simple
Lambda-module annihilated by e has finite projective dimension over
Lambda.

Here is a direct argument for the nontrivial implication. Let d bound the
projective dimensions of those finitely many simple modules. Every finite
module annihilated by e then has projective dimension at most d, by a
composition series. For any finite Lambda-module X, form the derived
evaluation map

    P = Lambda e tensor^L_Gamma eX  ->  X

and its cone Q. A length-g projective Gamma-resolution of eX represents P
by projective Lambda-modules in degrees -g,...,0. Applying the exact
functor e(-) makes the evaluation map a quasi-isomorphism, so each
cohomology module of Q is annihilated by e. Moreover Q has cohomology
only in degrees -g-1,...,0. Finite truncation triangles and the bound d
therefore make Q perfect. The triangle P->X->Q then makes X perfect.
The same argument gives the uniform bound pd_Lambda X<=g+d+1.
Hence gl.dim Lambda is finite. The reverse implication is immediate.

Apply this with

    Gamma=End_A(M)^op,
    Lambda=End_A(Phi(M))^op,

and e the idempotent for the original summand M. Suppose M is an ambient
generator-cogenerator, contains T, and Gamma has finite global dimension.
The only remaining simple modules to test are those at genuinely new
indecomposable summands of C_M. These summands belong to C and are neither
ambient projective nor summands of T, since both were already in M.

If all these new-vertex simples have finite Lambda-projective dimension,
Phi(M) is the desired approximation-closed ambient generator-cogenerator
with finite endomorphism global dimension. Conversely, existence of the
desired object yields such an M with no new vertices. This is a precise
finite-algebra formulation of the simultaneous-construction problem; it
does not establish the required finite projective dimensions.

## Finite-type C always admits a simultaneous object

If C has an additive generator G, apply Iyama's theorem to G direct-sum
DA. Its finite enlargement N contains G, is an ambient
generator-cogenerator, and has End_A(N) of finite global dimension.
Since T and C_N belong to add G, one has

    T direct-sum C_N belongs to add N.

Thus a counterexample to universal existence of the simultaneous object
must have infinite-type C. Finite-type examples can refute an automatic
choice or an automatic preservation statement, but cannot refute this
existence condition.

For the ambient enlargement theorem and exact source locators, use the
established checked input in
[the Iyama source check](2026-10-21-040916-iyama-radical-image-boundary.md):
Iyama, arXiv:math/0308010v2, Theorem 3.4.1 and Corollary 3.4.2, local TeX
lines 650--660. No new literature search or independent audit was made.

## The current canonical example also obstructs the one-step operation

Take as input, without independent audit, the construction by
/root/nakayama_extension in
[the canonical-generator obstruction](2026-10-21-043801-canonical-generator-periodic-obstruction.md).
It supplies M of finite endomorphism global dimension for which
E=T direct-sum C_M has a nonprojective quotient simple of infinite
projective dimension over End(E)^op.

Then End(Phi(M)) cannot have finite global dimension. Indeed, if it did,
the approximation-closed transport theorem in
[the approximation-closed transport note](2026-10-21-043127-approximation-closed-ambient-generators.md)
would give finite proper resolutions by

    add(T direct-sum C_(Phi(M)))=add E,

and hence finite projective dimension for that quotient simple, a
contradiction. By the idempotent argument above, at least one genuinely
new vertex of End(Phi(M))^op has a simple of infinite projective dimension.
This deduction uses the two constructing agents' results as inputs; it is
not a second verification of their examples or proofs.

The example therefore blocks automatic preservation in one step. It does
not block a different starting M or a later finite repair. No termination
argument or universal impossibility theorem is obtained here.

## Canonical implications

Approximation closure requires only one step; finite endomorphism global
dimension is the remaining input. Its loss is confined to the new-vertex
simple test. Simultaneous existence holds for finite-type C, so examples
in that scope distinguish bad choices from a failure of existence.
