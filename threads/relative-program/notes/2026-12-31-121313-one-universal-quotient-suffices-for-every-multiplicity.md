# One universal quotient suffices for every multiplicity

Date: 2026-12-31T12:13:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A simple object X in an exact category can admit a nonsplit
conflation with middle term a sum of copies of X. The [first failure can
occur at any power](2026-12-27-165731-closed-singletons-and-simple-objects.md).
Here is a way to address all powers at once by Yoneda. It gives
a finite identity expressing the **relations** in a quotient,
which is stronger than just splitting at closed points of
the parameter space.

## 1. Relations that lift

Let A be a finite-dimensional k-algebra. Fix a finite list of
finite right A-modules Y. Allow a left module M if it has a
projective presentation d such that each Y ⊗ d is invertible.
Allow infinite multiplicities of the finitely many types of
finite indecomposable projectives. Use the functor

    E = U ⊗_A −

for a fixed finite right module U. Extend all the data on changing
fields. For an allowed finite N and any surjection

    π : N ⊗ₖ D → M,          M allowed,                            (1)

consider the identity

    ker E(π) = Σ_{πh=0} im E(h),      h : N → N ⊗ₖ D.              (2)

Here D is a vector space of arbitrary dimension. The assertion
is that each relation after evaluation by E is a sum of evaluations
of actual relations. The inclusion from right to left is automatic.

**Theorem.** Let N vary algebraically over an integral affine
variety, on an open set with bases and regular matrices. Suppose
(2) holds over the function field for all (1), including infinite
D and M. Then, on one nonempty open, (2) holds at every point
over every extension field, for all D and M. There is one finite
formula for the lifts on this open, using choices of vector space
splittings.

We can shrink to have bases for E(N) as well, by ordinary matrix
reduction. The multiplicity spaces and the target of (1) have no
fixed sizes. This is why a direct argument by taking minors for
each individual quotient would not give the assertion.

## 2. A universal relation

Let R be the coordinate domain after shrinking, K its fraction
field. Encode the following data in an R-linear category C
given by finitely many vertices, arrows and relations. Its
representations here take values in vector spaces of unrestricted
dimension. A matrix of paths is a map between finite sums of
vertices. Fixed finite coefficient spaces just mean repeated
vertices. We may assume the presentation terms free. Indeed add
an identity on a free module of sufficiently large infinite
rank to both terms. This absorbs both projectives by repeating
a free module in which both are summands.

* Use vertices for D, M and the multiplicity spaces of the two
  projective terms of d. Use arrows for the action of a basis of
  A on M, with its multiplication and unit relations. Write d in
  a fixed basis of endomorphisms of the free module of rank one. Its
  coefficients are arrows of multiplicity spaces. Specify an
  A-linear map from its target P₀ to M.
* Require P₁ → P₀ → M → 0 to be exact, each Y ⊗ d invertible,
  and (1) an A-linear surjection. These are matrix relations.
  In particular exactness of X → Z → B → 0 with maps a,b
  amounts to ba=0 and the existence of vector space maps s,t
  with bs=1 and at + sb=1. Add arrows for witnesses and for
  inverse matrices. No splitting is required to be A-linear.
* Add a vertex L and a map e from L to E(N) ⊗ D killed by
  E(π). This too is a finite diagram. For example represent
  U ⊗ M by the cokernel of the ordinary balancing map from
  U ⊗ₖ A ⊗ₖ M to U ⊗ₖ M with witnesses as above. E(π) is
  induced from π, using a fixed lift of a basis of E(N).

Conversely every instance of (1) over a field at a point of
the base, with any chosen relation, occurs in a representation.
Take L one-dimensional and send its basis vector to the relation.
Existence of all extra witnesses is just splitting of vector
spaces. We make no finiteness assertion about the spaces of
paths modulo relations.

Apply the generic hypothesis to the single representation

    C_K(L,−).

Its distinguished relation is e evaluated on 1_L. Fix a basis
w₁,…,w_b of E(N). By (2) choose maps hⱼ killed by π with

    e(1_L) = Σⱼ E(hⱼ) wⱼ.                                         (3)

The maps can be grouped into one per basis vector by linearity.
The entries of hⱼ are finite lists of elements in C_K(L,D)
since the source module N has finite dimension. Thus they are
finite linear combinations of paths. Their A-linearity, the
identities πhⱼ=0 and (3) are finitely many equalities of paths
modulo relations. All hold after inverting one nonzero element
of R, since C_K is the scalar localization of C. In particular
no flatness assumption on the path spaces is needed.

Now take any representation on this open, and any vector at L.
Evaluate the paths there. By Yoneda, (3) expresses its relation
by the desired maps, proving (2). This proves the theorem.

## 3. Why the relations give splitting

Assume E detects isomorphisms on the allowed modules and carries
a natural operator z there. Assume both assertions also for
arbitrary multiplicities and the relevant scalar extensions.
Let N be the sum of finitely many rational families Nᵢ of allowed
modules, with z given by rational matrices on a common open
compatibly with specialization. Suppose

* generically each E(Nᵢ) is simple over K[z],
* z on E(N) has separable characteristic polynomial generically,
  with no repeated root.

Then on one nonempty open all surjections (1) with D finite
split. Here are the two uses of simplicity.

**Over K.** Choose a basis of D. After E, source and target of
(1) are semisimple K[z]-modules by right exactness. Choose a
maximal independent collection of nonzero images of the simple
coordinates. Their sum is everything. The corresponding subsum
of the original source maps isomorphically to M after E, hence
before E. Thus π splits. Applying the complementary projection
to the coordinate inclusions gives (2), since every coordinate
is a summand of N.

**On the open given by §2.** Keep the spectrum simple. Write
the source as B ⊕ C with B a maximal summand killed by π.
Let e be the projection onto C as an endomorphism of the source.
For πh=0 every coordinate of eh in End(N) is nilpotent. Indeed
an invertible Fitting part of a coordinate would embed as a
summand in C killed by π. On E these nilpotents commute with a
simple-spectrum operator, so vanish. Equation (2) gives

    ker E(π) = E(B).

Thus π restricted to C becomes an isomorphism under E, so
already is one. Here finite summands are allowed since removing
identity and redundant relation summands gives the minimal
projective presentation, which respects direct sums.

## Canonical implications

The [specialization step in the finite-count problem](2026-12-29-143329-splitting-all-powers-by-localization-at-the-generic-point.md)
can be replaced by one representable functor. The open set in
the theorem is independent of the number of repetitions. It
works after arbitrary scalar extension even though generic
simplicity over K need not survive that extension.
