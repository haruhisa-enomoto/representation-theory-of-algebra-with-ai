# The center of the simple corner and two sources of pure submodules

Date: 2026-12-22T14:59:32+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Fix a maximal interval I=[u,s] avoiding functorially finite
classes, for a finite-dimensional E-finite algebra A over any
field k. Write ℳ=𝓜_I, the [least definable category](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md),
and δ for its least nonzero k-dimension. By the
[dimension dichotomy](2026-12-22-144504-the-least-dimension-and-universal-pure-embeddings-at-an-infinite-label.md) this is ℵ₀ or
max(ℵ₀,|k|). Let L be the [center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
of this infinite semibrick. It is a finite extension of k.

## The center

Let F be the [operator algebra](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
at u, K its least nonzero ideal, R=eFe the [simple corner](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md)
for 0≠e=e²∈K, J its intermediate extension to A-modules.
Then

    Z(R)=L.

Indeed choose a simple left F-module G giving the minimum
endomorphism field L at u. It is faithful, so view F inside
Endₖ G. Restriction to eG embeds Z(R) in End_R(eG)=L.
Conversely take a nonzero finite L-stable A-submodule X⊆G
for which every map X→G is L-linear as in formula (4)
of the center field proof. Choose an A-embedding j:X→F
using a negative label. For x∈X, g∈G, a∈L the composite of j with
evaluation at g is thus L-linear. In formulas this gives

    j(ax) g = a(j(x)g).

Thus a j(x)∈F. Since a commutes with F, the set of y∈F
with ay∈F is a nonzero two-sided ideal and contains K.
In particular ae∈Z(R), giving the reverse inclusion.

All endomorphism algebras of nonzero objects of ℳ therefore
have a central embedding of L. Indeed the
[injective envelope theorem](2026-12-22-092325-the-canonical-superdecomposable-as-an-ordinary-injective-envelope.md)
identifies ℳ with J(Def U) for U=E({}_R R), by a fully
faithful k-linear functor. It also supplies a natural
L-action. We identify L with the field acting by this
identification.

## The functor on subspaces

For a countable list of L-subspaces V_i of V one has a
fully faithful k-linear functor

    (V,(V_i)) ↦ Y(V,(V_i)) ∈ ℳ

on maps preserving the subspaces. It preserves direct sums
and filtered colimits and takes pointwise short exact
sequences to pure exact sequences of A-modules. For V≠0,

    dimₖ Y(V,(V_i)) = max(δ,dim_L V).                            (1)

There are fixed nonzero left A-modules B,B_i with commuting
L-actions, and natural pure exact sequences

    0 → B⊗_L V → Y(V,(V_i)) → ⊕_i B_i⊗_L V_i → 0.              (2)

The pure-injective envelope depends up to isomorphism only
on dim_L V and is superdecomposable. For fixed V, enlarging
each V_i yields a pure inclusion with quotient the direct
sum of the B_i tensored with the corresponding increments.
These conclusions apply to the zero object with the evident
qualification on the envelope.

### Using the simple corner

First take the [subspace construction](2026-12-22-145648-coding-subspaces-by-pure-essential-submodules-of-injective-modules.md)
over R. Its hypotheses on U follow from the injective envelope
theorem. Apply J. It preserves purity, coproducts and filtered
colimits. Its finite matrix description and eJ(X)=X imply
that infinite dimensions are preserved. This proves everything
including the asserted dimension when δ=max(ℵ₀,|k|). For now
one may use the upper bound with max(ℵ₀,|k|) instead of δ
in general.

Here and below an additive functor preserving sums carries
tensoring a fixed object by L-vector spaces to the same
construction on its image, with the induced scalar action.
This follows by bases and matrices. It gives (2). The
inclusions are pure by the ambient inclusions in the subspace
construction, and the quotient formula follows from (2).
To check the envelope, write E for the injective envelope
over R of R⊗_L V. It belongs to Def U since it embeds as
a summand of a product of copies of U. Then J(E) is pure-
injective by the finite matrix description, as in the
injective envelope theorem. An endomorphism fixing the
embedded object is the identity by full faithfulness and
essentiality over R. So J(E) is the pure-injective envelope.

Moreover E has no indecomposable summand. Each nonzero
summand meets R⊗_L V. A nonzero cyclic module so obtained
has nonzero image under a coordinate projection to R. This
image contains a nonzero idempotent left ideal, which lifts
by projectivity. Its injective envelope is a copy of U by
the summand property, and embeds as a summand. This proves
the claim about E, and that about J(E) by full faithfulness
and splitting idempotents. When using this first construction
one can take the envelope to be

    J(E({}_R R^{(dim_L V)})).

### Using a countable object in ℳ

If δ=ℵ₀ we can attain the lower dimension even for
uncountable k. Use the auxiliary L-algebra

    T = colim M_{2^n}(L)      via a ↦ a⊗1₂.

This is simple, regular, has center L, and is locally
finite-dimensional of countably infinite k-dimension,
by taking any finite set to one stage. Its left injective
envelope has the required properties as follows.

Given a nonzero idempotent e′ in T, let ε>0 be its normalized
matrix rank. Choose integers m_j increasing so fast that
Σ_{j≥1} 2^{j−m_j}<ε and m_j>j. Index the matrix coordinates
at stage m by words of length m in two letters 0,1. At
stage m_j take the diagonal projection p_j onto words ending
in m_j−j zeros. Let D be the sum of the Tp_j. It is essential
in T. For any nonzero matrix a at stage j there is a nonzero
row combination of a⊗1 at stage m_j supported on columns with
the fixed zero suffix. Taking the multiplier with only one
nonzero row gives a nonzero member of Ta∩Tp_j.

The partial sums are generated by diagonal idempotents,
by taking unions of the corresponding coordinate sets at a
common stage. Thus D is the direct sum of left ideals of
the disjoint increments and the sum of their normalized
ranks is <ε. Embed D into Te′ by embedding its increments
successively in disjoint summands, possible by comparing
matrix ranks at a common stage each time. Hence every
nonzero summand of E({}_T T) contains a summand isomorphic
to the whole envelope, since it meets T and contains an
idempotent ideal. It is isomorphic to that envelope. Indeed
if U₀ is injective with U₀≅M⊕N and M≅U₀⊕P, then
U₀≅U₀⊕P⊕N. Iterate to include a direct sum of countably
many copies of P⊕N with injective envelope H as a summand
of U₀. Now H⊕P≅H by shifting the P copies. Thus U₀⊕P≅U₀.
There is a nontrivial decomposition already from a matrix
idempotent, so no indecomposable summand is possible.

Use the subspace construction over T with the countable
dimension choice, and then the [universally pure embedding](2026-12-22-144504-the-least-dimension-and-universal-pure-embeddings-at-an-infinite-label.md)
Ψ:T-Mod→ℳ. Its dimension formula gives (1). Equations (2)
and the inclusion assertions follow as before. The
[trace and envelope proof](2026-12-22-080635-recovering-injective-envelopes-inside-ordinary-pure-injective-envelopes.md)
uses only universal purity, available here by the dimension
dichotomy. It gives the pure-injective envelope in the form

    PE(Ψ(E({}_T T^{(dim_L V)}))).

It is superdecomposable. Indeed a nonzero summand must have
nonzero trace of the form Ψ(H) for an injective summand H
of the displayed T-envelope. A summand with zero trace
would admit projection off it fixing the entire enveloped
submodule. Since H decomposes by the same coordinate argument
as for R, one proper nonzero summand of its trace has pure-
injective envelope splitting off, with the other summand
remaining nonzero in the complement. Equivalently extend
the projection on the trace to the whole pure-injective
summand. Neither it nor its complement can be invertible,
which precludes indecomposability by locality of the
endomorphism ring of an indecomposable pure-injective.
This proves the assertion in all cases.
