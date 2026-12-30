# Four-term recognition and the intrinsic minimum

Date: 2026-09-13T20:02:38+09:00
Agent: /root
Status: proved/agent

The owner authorized proceeding with the categorical completeness problem.
This note supplies a finite-diagram recognition theorem and uses the
existing extension and minimum theorems to characterize the minimum object
intrinsically. These are agent proofs, not yet owner-checked. No claim of
prior-literature novelty or of an optimal axiomatization is made.

Throughout, categories are essentially small, Hom-finite, idempotent
complete, k-linear and additive. Algebras and modules are finite-dimensional;
modules are right modules and endomorphisms multiply by composition.

## Four projectives detect precisely reflexive images

Consider a complex of finite projective A-modules

    P₁ --a→ P₀ --b→ Q₀ --c→ Q₁.                         (1)

Require exactness at P₀ and Q₀, and exactness of its A-dual

    Q₁* --c*→ Q₀* --b*→ P₀* --a*→ P₁*                  (2)

at Q₀* and P₀*. There are no exactness requirements at the endpoints.

**Lemma.** The image X=im b of any such complex is reflexive. Conversely
every finite reflexive A-module occurs as this image for some such complex.

**Proof.** Factor b as P₀ --π→ X --ι→ Q₀. Right exactness gives

    P₁ → P₀ → X → 0,       0 → X → Q₀ → Q₁.

The first sequence identifies π*:X*→P₀* with ker a*. Exactness of
(2) at P₀* therefore makes ι*:Q₀*→X* surjective. Since π* is
injective, ker ι*=ker b*=im c*. Thus

    Q₁* → Q₀* → X* → 0

is a projective presentation. Dualizing gives 0→X**→Q₀**→Q₁**.
Under the projective evaluation isomorphisms, its kernel identifies
X** with ker c=X. Naturality shows that the resulting isomorphism
X→X** is precisely evaluation. Hence X is reflexive.

Conversely, choose a projective presentation P₁→P₀→X→0 and a left
projective presentation Q₁*→Q₀*→X*→0. Dualize the latter using
X≅X** and splice the resulting copresentation onto the former.
This produces (1), exact at both middle terms. The surjection
Q₀*→X* and the dual of the first presentation show that (2) is
also exact at both middle terms. ∎

Only a four-term window is involved. The lemma asserts neither existence
of a totally acyclic complex nor higher self-Ext vanishing.

## The categorical image axiom

Fix G in C and put P=add G. For this note, call a complex

    P₁ --a→ P₀ --b→ Q₀ --c→ Q₁,        all terms in P,     (3)

balanced if both

    C(G,P₁) → C(G,P₀) → C(G,Q₀) → C(G,Q₁),
    C(Q₁,G) → C(Q₀,G) → C(P₀,G) → C(P₁,G)

are exact at their two middle terms. This terminology is local to the
note, and is not the faithfully balanced module condition.

Equivalently, inside P, a is a weak kernel of b, b a weak kernel of c,
b a weak cokernel of a, and c a weak cokernel of b. A weak kernel
has the factorization property of a kernel without uniqueness, and a
weak cokernel is defined dually. These assertions are relative to P,
not to all of C. Testing on G is equivalent to testing on every object
of P by sums and summands.

Consider the following image axiom:

(F) Every balanced complex (3) has a factorization b=ιπ through an
object X in C, where π:P₀→X is a categorical cokernel of a and
ι:X→Q₀ is a categorical kernel of c.

This axiom is formulated entirely in the additive category. It requires
specific image factorizations, not general existence of images or kernels.

Recall the earlier two presentation conditions:

(P) Every X has a categorical cokernel diagram P₁→P₀→X with
Pᵢ∈add G such that C(G,P₁)→C(G,P₀)→C(G,X)→0 is exact.

(I) Every X has a categorical kernel diagram X→Q₀→Q₁ with
Qᵢ∈add G such that C(Q₁,G)→C(Q₀,G)→C(X,G)→0 is exact.

**Recognition theorem.** For A=End_C(G), the functor C(G,−) gives
an equivalence C≃ref A if and only if (P), (I), and (F) hold.
Consequently C is the reflexive category of some finite-dimensional
k-algebra if and only if it has an object G satisfying these axioms.

**Proof.** By the
[two-sided presentation proposition](2026-09-13-195521-additive-recognition-and-the-completeness-gap.md#two-sided-finite-presentations),
(P) and (I) identify C fully with an intermediate category
proj A⊆C⊆ref A, carrying G to A. They also identify the displayed
two Hom sequences of a complex in add G with the projective complex
and its algebra dual.

Given any X∈ref A, the lemma realizes X as the image of a complex
of projectives exact in both directions at the two middle positions.
Lift that complex to add G and apply (F). If its categorical middle
object is Y, preservation of the kernel ι=ker c by C(G,−) gives
C(G,Y)=ker c in modules, which is precisely X. This proves essential
surjectivity.

Conversely, in ref A each balanced complex has a reflexive image X by
the lemma. Its ordinary image factorization is a cokernel of a and a
kernel of c already in mod A, hence also in the full category ref A.
Thus (F) holds, and (P),(I) hold by the earlier proposition. ∎

Under (P) and (I), axiom (F) can equivalently require only that c have
a categorical kernel for each balanced complex. Applying C(G,−)
identifies that kernel with the ordinary reflexive image, after which
fullness supplies the asserted cokernel factorization as well.

There is a symmetric reformulation of the whole theorem. Require that
every object X occur as a middle factorization of some balanced complex,
and that every balanced complex admit a middle factorization. Indeed
(P),(I) splice to give the former condition. Conversely, in such a
factorization, the kernel property identifies C(G,X) with ker C(G,c),
and balance makes C(G,P₀)→C(G,X) surjective with the required relations.
The dual argument uses the cokernel property. Thus this version recovers
(P),(I) as well as (F).

## Two tests of the axiom

For R=k[ε]/(ε²), the complex

    R --ε→ R --ε→ R --ε→ R

is exact at the two middle terms, as is its dual. Its middle image is
kε≅k. Hence proj R fails (F), while ref R contains the required object.
This pinpoints the failure in the previous one-indecomposable obstruction.

The condition does not silently force all kernels. For
B=k[x,y]/(x,y)² the established local-algebra calculation gives
ref B=proj B; see the
[intrinsic-structure note](2026-09-13-172352-intrinsic-exact-structure.md#the-general-category-need-not-have-kernels).
This category satisfies (F) by the theorem, but multiplication by x
on B has no categorical kernel in it, since its ordinary kernel is
J=(x,y), which is not projective.

One can check directly why this map is not forced by (F). If a balanced
complex ended with c=x:B→B, right exactness at its Q₀=B would force
im b=J. In the commutative algebra B, ker b* is then ann_B(J)=J,
whereas im c*=kx. Dual exactness at Q₀* is impossible because these
spaces have dimensions two and one. Thus the axiom distinguishes this
missing nonreflexive kernel from the missing reflexive kernel over R.

## Presentation objects recover all realizations and the minimum

For this section, call G a two-sided presentation object if it satisfies
(P) and (I). This is an intrinsic property expressed by the diagrams above.

**Theorem.** Suppose C is equivalent to ref A for some finite-dimensional
A. Then every two-sided presentation object G already gives an equivalence

    C(G,−): C ≃ ref End_C(G).                              (4)

If D is the basic minimal algebra in this reflexive equivalence class
and C is identified with ref D, then

    G is a two-sided presentation object ⇔ D∈add G.         (5)

Consequently C has a unique basic least two-sided presentation object
G_min, ordered by inclusion of additive closures; End_C(G_min) is the
canonical minimal basic algebra. These assertions use the existing
canonical-minimum theorem at its proved/agent status.

**Proof.** Write Γ=End_C(G). The presentation proposition gives an
equivalence from C onto a full category E with proj Γ⊆E⊆ref Γ.
Compose it with an equivalence ref A≃C. The
[extension theorem](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref)
extends this equivalence ref A→E to ref A→ref Γ, up to natural
isomorphism on its domain. Here the original domain is already all
of ref A, so the original functor is itself essentially surjective
onto ref Γ. This proves (4). In particular (F) is automatic for
every such G once C is known to be a reflexive category.

Now identify C with ref D. Under (4) the object G maps to Γ. The
minimum theorem says that the inverse image of the regular module
under any equivalence from ref D contains D as a direct summand.
Hence D∈add G. Conversely, for basic D the condition D∈add G
implies that G contains D as a summand, so the unrestricted enlargement
theorem gives (4); transporting ordinary and dual projective
presentations proves (P),(I). Formula (5) follows.

Every two-sided presentation object thus contains the same finite set
of indecomposable summands of D. Their basic sum itself satisfies
the conditions and is the unique least basic choice. Transporting
this description to C gives G_min and its endomorphism algebra. ∎

For a fixed known C=ref A, this is also an unrestricted Morita statement:
its algebra realizations are exactly End_C(G) for two-sided presentation
objects G. It does not require an exact structure or the (2,2) condition.
The least-object characterization quantifies over diagram-defined
objects of C, not over external algebra realizations.

## Scope and canonical implications

The earlier completeness gap has a finite-diagram solution: existence of
the particular middle image factorizations in (F) is necessary and
sufficient. The proof is elementary presentation-duality algebra; this
should not be presented as an independently surprising homological
classification of finite-dimensional algebras. Its additional content is
an intrinsic categorical axiom and the resulting recognition theorem.

The new intrinsic description of G_min uses the established minimum and
extension theorems. It answers the earlier question about recognizing
that object without quantifying over algebra realizations, but it still
quantifies over presentations of all objects of C. Whether this admits
a simpler projective/injective or other familiar description remains open.

No chosen ambient exact structure was introduced. No claim is made that
the resulting partial image calculus is itself a new exact-category
structure, or that it has the stability axioms of quasi-abelian categories.
Determining a useful structural package beyond this criterion remains a
possible next step rather than an established result.
