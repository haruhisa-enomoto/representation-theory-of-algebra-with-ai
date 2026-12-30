# Cocenters of exact abelian images and a finite test over every field

Date: 2026-12-22T04:29:16+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A≠0 be a finite-dimensional k-algebra. All full exact
embeddings are k-linear. Put

    c(A) = dimₖ HH₀(A) − n(A),      HH₀(A) = A/[A,A],

where the denominator is the vector space of commutators
and n counts simple types. Put h(A) equal to the largest
nilpotency index of an element of rad(A⊗ₖk̄), counting the
zero element with index 1. Thus h(A) is at most the geometric
Loewy length. Write

    N = 1 + min{c(A)+1, h(A)}.

## Results

* If A is E-finite and mod T embeds fully and exactly into
  mod A for a finite-dimensional k-algebra T, then the
  associated projective trace HH₀(A)→HH₀(T) is onto and
  c(T)≤c(A). Extension closure of the image is unnecessary.
  In particular one may sum c(T_i) for several such images
  with pairwise Hom-orthogonal simples, by taking a product.
* **A is E-infinite iff there is even one such T which is
  Azumaya over a commutative local Artin k-algebra S with
  principal maximal ideal and length N.** The length is over
  S itself. Equivalently there is a finite A-module M, free
  over its local endomorphism ring, such that this ring is
  Azumaya over such an S.
* One may also use length c(A)+2 alone, or replace h(A) in
  the cutoff by the geometric Loewy length. In E-infinite
  type every length occurs, simultaneously at infinitely many
  orthogonal bricks. Over algebraically closed fields the test
  is simply mod k[t]/(tᴺ). The lengths through N−1 are possible
  in E-finite type already for k[t]/(tᵐ), where N=m+1.

This extends the [truncated polynomial and deformation test](2026-11-28-014029-finite-truncated-polynomial-embeddings-and-deformations-of-bricks.md)
to arbitrary fields. In particular the test allows a
noncommutative residue division algebra. No section of S→S/rad S
as **k-algebras** is assumed.

## Trace of a full exact embedding

We use left modules. An exact embedding is P⊗_T− for P the
image of the regular module, projective on the right. This
follows from finite presentations and flatness. Sending a∈A
to the projective trace of its action on P gives the asserted
map. Use the sum of diagonal entries after adding a projective
complement and extending by zero. Cyclicity for rectangular
matrices proves invariance and passage to the cocenter.
These maps compose under tensor products by the same formula
(applied first on free modules, then on summands). They
commute with field extension and induce isomorphisms under
Morita equivalences.

Assume E-finiteness. The simple images form a semibrick.
By [Claim 68](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md)
the embedding, up to equivalence on the source, is the inclusion
of the modules over a quotient of the algebra of its wide
closure. By [Claim 9](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
and the left finite semibrick correspondence, those simples
are positive simples in a two-term silting heart. Their wide
closure is the Serre subcategory there on the chosen simples,
since ordinary and heart extensions agree on them. Thus we
may take T to be a quotient of the basic heart algebra H
retaining the chosen simple types.

For clarity, recall the [alternating trace argument](2026-11-27-155232-frobenius-on-cocenters-of-wide-subcategories.md#the-trace-map-for-an-exact-embedding)
in this generality. Write C for the silting complex and
H=End(C)ᵒᵖ. For our bimodule P the bounded complex Hom_A(C,P)
has projective right T-terms and cohomology only in degree
zero, the right regular T with left H-action by the quotient.
Every element of T lifts to a chain endomorphism of C.
Its precomposition has alternating projective trace the given
cocenter class in T by splitting off contractible terms.
On decomposing the terms of C as summands of finite free
modules that alternating trace is the projective trace on P
of the alternating sum of the diagonal entries of the chain
map. This proves surjectivity over any field.

Moreover dim HH₀(H)=dim HH₀(A) by the [silting cocenter calculation](2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md).
For this equality the argument works unchanged over k.
Indeed the connective dg endomorphism algebra of C is dg
Morita equivalent to A up to opposites, and in its Hochschild
complex the only boundaries into total degree zero are the
internal boundaries and degree-zero commutators. Also
n(H)=n(A). In the kernel of HH₀(H)→HH₀(T) we get at least one
independent class per deleted simple type. For each take an
element supported on its primitive idempotent and nonzero
in the corresponding division ring cocenter after reduction.
Such elements exist since a division algebra finite over its
center has cocenter of dimension one over that center, by
extension to a splitting field and matrix trace. Here one
must allow elements other than the idempotents themselves.
This gives c(T)≤c(A).

## The length bound including inseparable residue

Suppose T Azumaya over S as in the statement, of length m
on the base. Write F for the residue field and π for a
generator of the maximal ideal. After scalar extension to
k̄ the algebra S splits as a product of commutative local
Artin rings S_j with residue k̄, and on each factor T becomes
a matrix algebra. For the latter assertion lift a primitive
idempotent as in the [curve proof](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md). Its
corner is free of rank one over S_j and the idempotent is
full. Thus dimₖ HH₀(T)=dimₖ S=m[F:k] by matrix trace after
extension. In particular m[F:k]≤1+c(A).

Use the surjectivity just proved after base change to k̄,
project to one factor and take ordinary matrix trace there.
The resulting linear surjection

    A⊗ₖk̄ → S_j

is the trace on a free S_j-module, by applying the tensor
functor to the column module. It takes primitive idempotents
to constants. Modulo commutators the geometric algebra is
spanned by idempotents and its radical. The radical has
traces in rad S_j since its matrices are nilpotent.
Consequently **every** element of rad S_j is a trace of
a single element of the geometric radical. At no point
do we assume E-finiteness after geometric base change.

To see the length constraint, suppose m>1. As an abstract
ring S≅F[t]/(tᵐ), taking π to t. Indeed F is formally smooth
over the prime field, so the residue map has a ring section,
and successive powers of π give the indicated presentation.
The resulting map k→F[t]/(tᵐ) can be lifted successively
to k→F[[t]], again by [formal smoothness over the prime
field](https://stacks.math.columbia.edu/tag/031U) (Proposition
10.158.9). Extend the t-adic valuation to an algebraic closure
of F((t)), using a [dominating valuation ring](https://stacks.math.columbia.edu/tag/00IA)
V, and normalize v(t)=1. Inside this closure the algebraic
closure of the lifted k has trivial valuation. Thus we have
a homomorphism

    k̄⊗ₖ S → V/tᵐV

taking π to t. It factors through one S_j since the target
is local.

Use that j and represent the image of π in S_j by a trace
as above. Its matrix U satisfies Uʰ=0 for h=h(A). Lift the
matrix over V/tᵐV to a matrix X over V. Then Xʰ/tᵐ is integral,
so every eigenvalue of X has valuation ≥m/h. Its trace is
t modulo tᵐ, hence has valuation 1. This proves m≤h(A).
The lift through V allows nonconstant images of the ground
field in any choice of coefficient coordinates on S.

## Witnesses and the single-module formulation

In E-infinite type take T=Γ/pᵐΓ on the [curve](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md).
Restriction gives all the required embeddings, with
S=R/pᵐ. For the single-module version take the image M of
an indecomposable projective generator there. Its endomorphism
ring is the opposite local corner, Azumaya over S. The
corresponding tensor description gives freeness of M over
that local ring.

Conversely let T=End_A(M)ᵒᵖ be local of this form and let
M_T be free. The exact tensor functor is fully faithful on
free modules. Every finite T-module embeds into a finite free
one. Indeed as in the curve proof each nonzero element of T
is a power of π times a unit. Diagonalizing finite presentations
reduces to T/πⁱT, which embeds by πᵐ⁻ⁱ. Now use a finite free
copresentation of Y to get fullness and faithfulness on
Hom(T,Y) by left exactness, and a finite free presentation
of X to get it on Hom(X,Y). This proves the stated equivalence.
