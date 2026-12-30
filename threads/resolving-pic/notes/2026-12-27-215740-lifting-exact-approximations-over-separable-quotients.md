# Lifting exact approximations when the semisimple quotient is separable

Date: 2026-12-27T21:57:40+09:00
Agent: Codex /root
Status: proved/agent. This extension has no independent audit or owner check.

We use finite right modules, so that radical submodules are PJ. The
[split lifting theorem](2026-12-27-122537-lifting-by-the-radicals-of-projectives.md)
has two uses of splitness. In the semisimple category one needs to
lift the endomorphisms of each simple. At the induction step, maps on
projectives include coefficients from division rings. Both issues
admit a treatment by separability.

## Lifting criterion

Let q from A to B be a full exact k-linear functor of k-linear exact
categories. Suppose A is idempotent complete and q induces isomorphisms
on Ext¹ for all pairs. Let Γ be finite dimensional over k with Γ/J
separable over k, where J = rad Γ. Let Ψ from mod Γ to B be exact and
k-linear.

An exact k-linear lift Φ with qΦ ≅ Ψ exists if and only if for each
simple representative S we can lift ΨS together with its action of
D = End_Γ(S). More precisely, we require U in A, an isomorphism
qU ≅ ΨS and a unital k-algebra map D → End_A(U) inducing the action
under that isomorphism. These data can be prescribed up to compatible
isomorphism. If A is Hom-finite, existence of object lifts alone
suffices, allowing the removal of redundant summands.

Here are the elementary separability arguments used below. Each D is
separable, since the simple factors of Γ/J are matrix algebras over
these division algebras. Equivalently each D splits into matrix
algebras after scalar extension to an algebraic closure, by taking a
corner. We use a separability element ∑ xᵢ ⊗ yᵢ in D ⊗ₖ D, so

    ∑ xᵢ yᵢ = 1,       ∑ d xᵢ ⊗ yᵢ = ∑ xᵢ ⊗ yᵢ d.

The equations are linear and solvable after that extension by matrix
units, hence over k. Averaging a map h between objects with D-actions
by ∑ xᵢ h yᵢ makes it D-linear and fixes already D-linear maps.

Every algebra surjection onto D with nilpotent kernel splits, even
without a dimension hypothesis on the kernel. For a square-zero
kernel take a unital linear section s. The error
c(a,b) = s(a)s(b) − s(ab) belongs to the kernel, a D-bimodule.
Associativity gives a c(b,d) − c(ab,d) + c(a,bd) − c(a,b)d = 0.
Putting h(b) = ∑ xᵢ c(yᵢ,b) gives
c(a,b) = a h(b) − h(ab) + h(a)b, so s − h is multiplicative.
For a nilpotent kernel lift successively through its powers by
pullback along the preceding section.

If A is Hom-finite, remove from any lift U all summands sent to zero.
The kernel of End(U) → End(qU) lies in the radical. Indeed, for u in
the kernel and any v, the invertible Fitting summand of vu maps to
zero, so vu is nilpotent. Fullness gives surjectivity. Pull back this
algebra surjection along D → End(qU) and apply the splitting argument.
This proves the assertion about object lifts.

## Induction

Necessity follows by restricting Φ. For sufficiency the given actions
define the functor on semisimple modules by matrices on finite sums
of the S. Induct on the Loewy length m as in the split proof. Put
I = J^{m−1} for m ≥ 2. Denote the lift on mod(Γ/I) by Φ₀.

For each indecomposable projective representative P take a section
D → End(P) of reduction to its top S, possible by the nilpotent
kernel argument. All the natural subquotients below inherit D-actions.
As in the split proof take a diagram

    Φ₀(PJ)       ↪ LP          ↠ Φ₀(S)
       ↓            ↓ δ_P           ‖
    Φ₀(PJ/PI)    ↪ Φ₀(P/PI)   ↠ Φ₀(S)

over Ψ applied to the quotient diagram. For clarity, surjectivity
on Ext¹ lifts the upper row. Injectivity compares its pushout with
the bottom row. The difference of the induced middle map downstairs
from the desired map factors from ΨS to Ψ(PJ/PI), so fullness allows
a correction fixing the end maps.

The upper row admits a compatible D-action inducing the prescribed
action on ΨP. To prove this, form the algebra of pairs (d,t) in
D × End(LP) where t induces d on the two ends and qt = Ψ(d acting
on P), using the fixed identifications. Its projection to D is
surjective. Indeed pushout and pullback of the upper row by the
end actions agree after q and therefore before q. This gives a
middle map t. Correct it by a map through Φ₀(S) → Φ₀(PJ) using
fullness as above. The kernel of the projection has square zero
since all its maps factor through the top projection followed by
a map into the radical subobject. A section gives the action.
Average δ_P to make it D-linear. Its end maps and its prescribed
image under q remain fixed, and the square is still a pushout
since the row comparison is the identity at the right end.

For a radical map f from P to Q, define L(f) as the composite

    LP ↠ Φ₀(P/PI) → Φ₀(QJ) ↪ LQ.

The middle arrow comes from f since f(PI) ⊆ QJI = 0. Compositions
of two radical maps agree by the same calculation as over a split
algebra. Mixed compositions with the chosen division algebras now
agree by equivariance of the inclusion and quotient. This suffices
since all maps between distinct representatives are radical and
each endomorphism is a sum of a chosen coefficient and a radical
map. The extension by projective presentations and the proof of
exactness in the linked lifting theorem apply unchanged. In
particular a projective cover of X with kernel K ⊆ PJ gives
ΦX as the cokernel of Φ₀(K) ↪ LP. This agrees with Φ₀ on modules
annihilated by I, hence respects the prescribed simple actions.

## Special approximations

Let Λ be any finite-dimensional k-algebra and X,Y full additive
summand- and extension-closed subcategories of mod Λ. Suppose

    Ext¹_Λ(X,Y) = Ext²_Λ(X,Y) = 0.

Take the category of epimorphisms U ↠ M with U in X and kernel in Y,
with componentwise exact sequences. It is idempotent complete and
Hom-finite. Projection q to M is full and induces isomorphisms on
Ext¹. Indeed each U ↠ M is a right X-approximation, and for another
such arrow V ↠ N the map Ext¹(U,V) → Ext¹(U,N) is an isomorphism.
Pull back the lower row of a prospective extension along U ↠ M
and use this isomorphism to construct the upper row. A splitting of
the lower row gives a splitting of the upper row by injectivity.
The discrepancy of the sections factors through N and can be
corrected by a map U → V. Extension closure and exactness of kernels
follow from the snake lemma. This is the argument of Proposition 3.2
of the paper draft, without assuming essential surjectivity.

Thus for Ψ from mod Γ to mod Λ exact k-linear and Γ/J separable,
there is a natural short exact sequence of exact k-linear functors

    0 → Z → C → Ψ → 0,          C(M) in X, Z(M) in Y,

if and only if each Ψ(S) for S simple has one such sequence of
modules. For Ψ = Id the separability hypothesis is on Λ/rad Λ.
Contravariantly finite resolving X satisfies the conditions with
Y = X^{⊥>0} by Wakamatsu's lemma and dimension shifting. In particular,
the approximation theorem works over any perfect field, including
finite fields and ℝ. The later split trace argument has additional
hypotheses.

Over an arbitrary field there is also a bimodule criterion for this
sequence with Ψ = Id. It is equivalent to a bimodule epimorphism
B ↠ Λ with B projective as a left module, such that for every simple
right S the map S ⊗_Λ B → S has source in X and kernel in Y.
Necessity follows by evaluating C at Λ and using free presentations.
Conversely the bimodule sequence splits as a sequence of left modules,
so tensoring gives exact functors and exact rows. Composition series
and extension closure suffice to check both classes on simples.
This criterion does not decide automatic existence over imperfect
fields with inseparable semisimple quotient.

## Limits of the criterion

When Ψ = Id and special sequences exist for every module, the
orthogonality assumptions imply that X is resolving. Indeed
X = {M : Ext¹(M,Y) = 0} by splitting the sequence of each such M.
Closure under kernels of epimorphisms now follows from Ext²(X,Y) = 0.
The generality of the criterion lies in testing only simples and in
allowing an arbitrary exact input functor Ψ.

For ordinary right approximations there is a separate obstruction to
exact functoriality. Suppose C is an exact endofunctor with a natural
right X-approximation C → Id. If S is a simple quotient of an object
of X, then CS → S is surjective. For its projective cover P ↠ S,
the composite CP → CS → S is surjective and factors through CP → P.
Thus CP → P is surjective by the cover property. It splits, so P
belongs to X. In particular X contains the projective covers of
all its members.

Take Λ to be the path algebra of 1 → 2 and S the nonprojective
simple. Then X = add S is extension-closed and functorially finite.
Evaluation Hom(S,−) ⊗ₖ S → Id gives ordinary functorial right
approximations. The projective cover of S is outside X, so there is
no such approximation with C exact.

Finally, the [category of presentations](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
is Hom-finite over a field, being a category of pairs of maps with a
compatibility. Apply the criterion to its projection and the identity
to obtain the exact section as soon as End(P)/rad End(P) is separable.
