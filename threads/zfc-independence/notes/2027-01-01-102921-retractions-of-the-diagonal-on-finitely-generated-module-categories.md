# Retractions of the diagonal on finitely generated module categories

Date: 2027-01-01T10:29:21+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be a field and A,B nonzero finite-dimensional k-algebras. Write
C=mod A, D=mod B for finitely generated modules. For any set I use
the **product of categories** C^I. Its objects are I-tuples of
finite modules, with no common length bound. No module of infinite
dimension occurs as an entry. Let Δ:C→C^I be the constant-family
functor.

## 1. A question about exact functors

Suppose A is connected. Is every k-linear additive F:C^I→C with
FΔ naturally isomorphic to the identity a coordinate projection,
up to natural isomorphism?

* Every such F is automatically exact.
* For a particular I the answer is yes iff there is no uncountable
  measurable cardinal μ with |k|<μ≤|I|.
* For k finite, countable or ℂ, the answer for **all sets I** is
  yes iff there is no uncountable measurable cardinal.
* The same statements hold if exactness is required from the start,
  or if instead of asking for a projection one asks for the existence
  of either adjoint.

Already A=k=𝔽₂ suffices. These are independence results relative
to consistency of ZFC with a measurable cardinal. The large-cardinal
strength and the product of finite categories here differ from the
[reduced powers in Mod A](../../lpac-implications/notes/2026-11-21-105542-reduced-powers-and-extension-tests-over-the-kronecker-algebra.md).
The finite-support argument below is related to the Łoś–Eda argument
for maps out of products cited there.

## 2. Classification, with no exactness hypothesis

Set λ=max(ℵ₀,|k|). Use ultrafilters U on I closed under intersections
of at most λ members. Equivalently every partition into at most λ
parts has a part in U, by partitioning according to the first failed
membership. Work on matrix skeletons of the finite module categories.
Each has at most λ objects and morphisms. Thus a tuple of objects,
or a tuple of maps, equals a single constant on a set in U. Taking
this constant gives a k-linear exact functor

    L_U : C^I → C.

Finite simultaneous choices use the intersection property. This
also verifies independence of skeleton up to natural isomorphism.

**Theorem.** Every k-linear additive F:C^I→D is naturally isomorphic
to a finite sum

    ⊕_U F_U L_U,                     F_U:C→D k-linear additive.        (1)

The nonzero summands are indexed by uniquely determined distinct U
and the F_U are unique up to natural isomorphism. Natural transformations
between such functors are exactly the componentwise transformations
between F_U with the same U. Exactness is equivalent to exactness of
every F_U.

**Proof.** For J⊆I write p_J for the natural idempotent of the
identity on C^I selecting J and zeroing out its complement. On F(X)
its images are commuting idempotents. This finite-dimensional space
decomposes into finitely many nonzero simultaneous eigenspaces.
Indeed refine the decompositions as long as a further idempotent
splits a nonzero space. Each character takes values 0,1 and selects
an ultrafilter by p_J p_K=p_{J∩K} and p_J+p_{I∖J}=1.
The eigenspaces are B-submodules and are natural in X. Denote the
component functor of a character U by G_U.

Fix any occurring U, say G_U(X)≠0. It must be countably complete.
Otherwise there is a function h:I→ℕ unbounded modulo U, meaning
{h≥n} belongs to U for every n. Take the tuple Y_i=X_i^{h(i)}.
For each n the n-fold sum of X restricted to {h≥n}, zero elsewhere,
is a direct summand of Y. Applying G_U yields at least n copies of
G_U(X) inside the fixed finite module G_U(Y), impossible.

There is also a scalar obstruction. Componentwise multiplication on
X induces a unital k-algebra homomorphism

    k^I/U → End_B(G_U(X)).

Indeed a sequence zero on a set in U acts by zero. The source is a
field, hence embeds in a finite-dimensional k-space. But k is
relatively algebraically closed in this ultrapower. A polynomial
over k has only finitely many roots in k, so any root represented
by a tuple belongs to the diagonal by the ultrafilter property.
Consequently every tuple of scalars is constant modulo U. This
gives the required partition property for |k| as well.

Only finitely many distinct U can occur **across all objects**.
Otherwise choose distinct U_n for n≥1, occurring on X(n).
Choose disjoint J_n in U_n by separating each pair of ultrafilters
by complementary subsets and intersecting at each n over all other
indices. This uses countable completeness. Paste the tuples X(n)
on J_n and put zero elsewhere to form one X. Its G_{U_n}(X)
contains the corresponding nonzero component for every n,
contradicting finite-dimensionality.

On U the tuple X agrees with ΔL_U X. Restricting both tuples to
this large set gives a canonical identification after applying
G_U, since the corresponding projection becomes the identity.
Intersecting with any other such set shows independence of choices,
and also naturality for a tuple of maps. Thus G_U≅(G_U Δ)L_U.
The character decomposition proves (1). Natural transformations
commute with every p_J, hence preserve the characters. The same
restriction argument recovers each transformation from its value
on the diagonal. Finally exactness passes to summands and to
restriction along Δ, which proves the assertion on exactness.

## 3. Retractions, adjoints and cardinal strength

If FΔ is the identity, the summands of FΔ correspond to central
idempotents of A. Indeed natural endomorphisms of the identity are
given by Z(A), by evaluation on the regular module and naturality
for the maps out of it. Connectedness therefore leaves exactly
one U in (1), with F_U the identity up to isomorphism. Without
connectedness one can make a separate choice for each block.

For a principal U the projection has both adjoints by insertion
with zeros elsewhere. For a nonprincipal U the functor L_U kills
every single-coordinate insertion. Either adjoint would therefore
have every coordinate zero by adjunction. This is impossible since
L_U Δ is the identity. More generally, (1) has a right or left
adjoint exactly when all occurring U are principal and the component
functors have the corresponding adjoints. To see necessity, apply
adjunction to insertions. All coordinates away from the finite set
of principal summands vanish in the adjoint, whereas a tuple supported
away from that set can still have nonzero image under a nonprincipal
summand. Sufficiency follows by taking the finite tuple of adjoints.

If a nonprincipal U as above exists, take the least cardinal μ of
a partition into U-small sets. Then λ<μ≤|I|. Pushing forward to the
parts gives a nonprincipal μ-complete ultrafilter on μ, since every
partition into fewer than μ parts has a large part. Thus μ is
measurable. Conversely embed any measurable μ with λ<μ≤|I| into I
and use the induced ultrafilter. This proves the stated threshold.

For clarity every uncountable measurable μ is regular by partitioning
a hypothetical cofinal union into small sets. It is also strong
limit. An injection μ→𝒫(ν) with ν<μ would be constant on a large
set by intersecting the large answers to the ν membership questions.
In particular μ>𝔠. If there is a measurable cardinal, the rank
segment at the least one satisfies ZFC and has no measurable
cardinal, since all the subsets and ultrafilters relevant to
smaller cardinals are already there. Here the model assertion
uses inaccessibility, with replacement following from regularity
and the size bound on each lower rank. This gives both relative
consistency directions for §1.

There is also a version with the base field allowed to vary. The
assertion that **for every field k** a non-coordinate retraction
exists for some product of mod k is equivalent to unboundedly many
measurable cardinals. Fields occur in every infinite cardinality,
so this is immediate from the same classification.
