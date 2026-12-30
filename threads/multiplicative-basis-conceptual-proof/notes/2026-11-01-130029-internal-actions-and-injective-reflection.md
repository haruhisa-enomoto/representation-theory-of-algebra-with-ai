# Internal actions and reflection of injectivity

Date: 2026-11-01T13:00:29+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited
or owner-checked. No novelty claim.

## 1. An all-characteristic homological test

Let k be algebraically closed, A finite-dimensional, and C=mod A. Choose
representatives S_i of the simples, projective covers P_i, and corresponding
indecomposable injectives I_i. Suppose C has a k-bilinear biexact symmetric
semigroupal product ⊙, with no unit required, satisfying

    S_i⊙S_j≅δ_ij S_i,       S_i⊙M is semisimple.            (1.1)

The [Frobenius note](2026-11-01-123016-frobenius-projectives-and-normed-retracts.md),
§2, constructs coherent strong symmetric structures on U_i=Hom_C(P_i,−)
from these conditions. Dual representation gives a canonical commutative
associative multiplication

    μ_j:I_j⊙I_j→I_j.                                      (1.2)

Here canonical means up to algebra-object isomorphism; §2 recalls the
construction and its choices. It does not assert a unit for I_j.

Let D_j be the category of nonunital left I_j-module objects in C. An
object is (X,ρ) with ρ:I_j⊙X→X satisfying

    ρ(μ_j⊙1)=ρ(1⊙ρ),

with associators understood. There is no unit axiom, and zero actions are
allowed. Morphisms commute with these actions. Let F_j:D_j→C forget the
action. The category D_j is a finite abelian module category and F_j is
exact and faithful, as proved in §3.

**Theorem 1.1.** The following are equivalent for every finite-dimensional
algebra over an algebraically closed field, in every characteristic.

1. A has a normed multiplicative basis.
2. C admits a product satisfying (1.1) for which every F_j reflects
   injectivity: if F_j(X,ρ) is injective in C, then (X,ρ) is injective in D_j.
3. C admits such a product for which every associative action of I_j on
   each indecomposable injective I_i makes (I_i,ρ) injective in D_j.
4. C admits such a product for which every F_j preserves injective envelopes.
5. C admits such a product for which every F_j preserves essential
   monomorphisms.

Condition (3) is equivalently

    Ext¹_D_j(Y,(I_i,ρ))=0

for all i,j, all associative actions ρ, and all Y∈D_j. One can restrict Y
to the simples of D_j. The test uses ordinary injectivity or essential
extensions in finite abelian categories, without mentioning coefficient
algebras or a decomposition into group-like lines in its statement.

This supplies an all-characteristic homological version of the auxiliary-
product criterion. Its converse still proceeds through reconstruction,
and existence of the auxiliary product remains part of the condition.
Section 9 distinguishes this result from completion of the stronger
recognition target beyond that reconstruction route.

## 2. The multiplication on an injective

For completeness, the strong structure on U_j comes from the functor

    M ↦ Hom_C(S_j,S_j⊙M).

The subcategory add S_j is equivalent to vector spaces. Any isomorphism
S_j⊙S_j→S_j is associative and commutative: under that equivalence the
associator and symmetry are scalars, and the pentagon and hexagon force
both to be 1. Multiplication of the two S_j factors makes the displayed
functor strong symmetric semigroupal. It is naturally isomorphic to U_j,
as proved in the Frobenius note.

Choose representing identifications Hom_C(M,I_j)≅D U_j(M). Dualizing the
strong product isomorphisms gives

    Hom_C(M⊙N,I_j)
      ≅ Hom_C(M,I_j)⊗Hom_C(N,I_j).

Define μ_j as the element corresponding to 1_{I_j}⊗1_{I_j}. Coherence
makes it associative and commutative. Changing a representing identification
transports μ_j by the resulting automorphism of I_j. Changing the scalar
in S_j⊙S_j→S_j gives a monoidally isomorphic functor by scalar rescaling;
changing its identification with U_j also transports the structure.
Consequently D_j and its forgetful functor are well-defined up to an
equivalence over C for these construction choices.

All conditions in Theorem 1.1 are invariant under such equivalences and
under k-linear equivalences of module categories. The proof may therefore
replace A by its basic representative. This does not restrict the theorem:
normed-basis existence is Morita invariant by the tensor-reconstruction note.

## 3. The internal module category and its free functor

More generally let R be any associative nonunital algebra object in C.
Exactness of R⊙− gives kernels and cokernels of action-compatible maps
their induced actions, making the category D of R-module objects abelian.
It has an exact free functor

    L(M)=M⊕(R⊙M).

The action maps R⊙M into the second summand, and acts on R⊙(R⊙M) by
μ_R⊙1. An action-compatible map L(M)→X is uniquely determined by its
restriction M→F X, so L is left adjoint to the forgetful functor F.

If P is a finite projective generator of C, L(P) is projective in D
because F is exact. It is a generator: an epimorphism P^n→F X extends
to an epimorphism L(P)^n→X, already surjective on the first summand.
All Hom spaces are finite-dimensional, and kernels remain finite objects,
so D is equivalent to modules over the finite-dimensional endomorphism
algebra of L(P). In particular it has finite-length objects and enough
injectives. Finally, F preserves injective objects because its left adjoint
L is exact.

This preservation is automatic and is not the theorem's additional test.
Reflection of injectivity is the extra condition.

## 4. Necessity: the module category associated to a normed basis

Let B be a normed basis, use its diagonal product, and fix j. The vertex
space R_i=I_j e_i is the function algebra k^{B_ij}, where
B_ij=B∩e_iAe_j. It is allowed to be zero. A nonunital representation of
this function algebra on X_i gives a direct-sum decomposition

    X_i=X_{i,*} ⊕ ⊕_{q∈B_ij} X_{i,q},                   (4.1)

where * denotes the zero character of R_i, not a basis vector of A.
For a basis element b∈e_iAe_l, define b*=* and set bq=* if bq=0.
Otherwise bq is the resulting basis element in B_ij. Compatibility of
the internal action with the A action says exactly that the component of
X(b) landing in X_{l,q} comes from X_{i,bq}. This follows by applying the
coordinate idempotents of R_i to the identity

    X(b)(r x)=(r b)X(b)x,

since (r b)(q)=r(bq), with r(*)=0.

Equivalently D_j is the module category of an explicitly described finite
algebra Γ_j. Its vertices are (i,q), q∈B_ij∪{*}. For each b∈B∩e_iAe_l
and q∈B_lj∪{*}, it has a basis vector

    (b,q):(i,bq)→(l,q).

Composition is (b,q)(c,r)=(bc,r) when q=cr and bc≠0, and is zero
otherwise. The identity basis vectors are (e_i,q). Associativity follows
from that of B, including zero products. The nonidentity basis vectors are
nilpotent as an ideal, and the quotient consists of the vertex copies of k;
thus this ideal is rad Γ_j. It is spanned by the (b,q) with b∈rad A.

The restriction homomorphism A→Γ_j sends

    b ↦ Σ_{q∈B_lj∪{*}} (b,q),       b∈e_iAe_l.           (4.2)

It is unital and multiplicative, and restriction is exactly F_j.
The grade * is essential in both statements; omitting zero-action modules
would omit some terms in (4.2).

Fix a vertex (l,q). The left ideal Γ_j e_(l,q) has basis (b,q), with
b running through the entire basis of Ae_l. Its restricted left A action
is ordinary left multiplication on b: in (4.2) exactly the term indexed
by bq composes with (b,q). Hence

    Γ_j e_(l,q)|_A ≅ Ae_l,
    F_j(I^Γ_(l,q)) ≅ I_l.                               (4.3)

We also have equality of socles as subobjects after forgetting:

    F_j(soc_Γ X)=soc_A(F_j X).                           (4.4)

To see this, fix b∈B∩rad A. Under X(b), distinct source grades in (4.1)
have disjoint target-grade supports, since each target grade q has the
unique possible source bq. Thus ker X(b) splits over the source grades.
Intersect these kernels over radical basis elements. A homogeneous vector
is killed by all X(b) exactly when it is killed by all lifted radical
vectors (b,q). This proves (4.4).

Now let X→E_Γ(X) be an injective envelope. Its socle is the same as that
of X. Equations (4.3)–(4.4) show that F_jE_Γ(X) is injective and has
socle contained in F_jX. In a finite-length module, a submodule is
essential exactly when it contains the whole socle. Therefore

    F_jX → F_jE_Γ(X)

is an injective envelope in C. If F_jX was injective, this embedding is
an isomorphism; exact faithfulness implies that X was injective in D_j.
The same socle argument shows that F_j preserves every essential
monomorphism. This proves necessity for (2)–(5), including (3).

## 5. Coinducing a coefficient module into an underlying injective

For the converse, retain only (1.1) and reconstruct the corner diagonals

    Δ:e_lAe_i→e_lAe_i⊗e_lAe_i,
    Δ(ab)=Δ(a)Δ(b),       Δ(e_i)=e_i⊗e_i.

They are coassociative and cocommutative, with
Δ(e_lJe_i)⊆e_lJe_i⊗e_lJe_i. No injectivity or reducedness is assumed.
For R=I_j, let K_i=R e_i with the multiplication obtained by evaluating
μ_j. It is the coefficient algebra dual to the corresponding projective
Hom coalgebra. Write K_i^+=k⊕K_i for its unitization, even when K_i already
has its own unit. Nonunital K_i-modules are unital K_i^+-modules.

For a finite K_i^+-module W define an object G_i(W) of D_j whose underlying
A-module is

    Hom_k(Ae_i,W) ≅ I_i⊗_k W.                            (5.1)

On a vertex l, for r∈R e_l and f:e_lAe_i→W, put

    (r⋅f)(a)=Σ (r a_(1))⋅f(a_(2)),
       Δ(a)=Σ a_(1)⊗a_(2).                              (5.2)

The dot on the right is the given K_i action on W. The A action on these
functions is (f b)(a)=f(ba).

Here are the compatibility checks. Associativity of (5.2) follows from
coassociativity and the identity
(rs)a=Σ(r a_(1))(s a_(2)), which is A-linearity of μ_j. Specifically,
both iterated actions evaluate to
Σ(r a_(1))(s a_(2))f(a_(3)). Compatibility with the A action follows
by expanding Δ(ba)=Δ(b)Δ(a); the two sides both give
Σ(r b_(1)a_(1))f(b_(2)a_(2)). Thus G_i(W) is an internal module.
Module maps W→W' act pointwise, and G_i is exact because its underlying
functor is I_i⊗_k−. Every F_jG_i(W) is injective in C.

Let E_i:D_j→mod K_i^+ evaluate at vertex i. Evaluation on e_i gives a
natural K_i^+-linear surjection

    v_W:E_iG_i(W)→W,       f↦f(e_i).

It has a natural K_i^+-linear section

    s_W(w)(a)=ε_i(a)w,

where ε_i:e_iAe_i→k is the local radical quotient. To check linearity,
write a=ce_i+a' with a' radical. The radical condition on Δ makes every
term involving a' vanish after ε_i is applied to its second factor.
Thus (r⋅s_W(w))(a)=c r w=s_W(rw)(a). The e_i formula gives v_Ws_W=1.
This natural retract is the step that transfers a nonsplit coefficient
extension back from the internal module category.

## 6. Sufficiency and equivalent tests

Assume condition (3). Every simple K_i^+-module W is one-dimensional,
because K_i^+ is finite-dimensional commutative over algebraically closed k.
By (5.1), G_i(W) has underlying module I_i, so it is injective in D_j.

Take any short exact sequence of K_i^+-modules

    0→W→V→Z→0.

Exactness of G_i gives a sequence split in D_j, since G_i(W) is injective.
If t:G_i(Z)→G_i(V) is a section, then

    Z → E_iG_i(Z) → E_iG_i(V) → V,
       s_Z             E_i(t)          v_V

is a section of V→Z, by naturality and v_Zs_Z=1. Thus every simple
K_i^+-module is injective. Induction on length makes every finite
K_i^+-module semisimple, and K_i^+ itself is a product of copies of k.
Its ideal K_i is therefore reduced.

This applies for every i,j. The reduced-coefficient reconstruction theorem
now gives a normed basis for A. No characteristic restriction has entered
the argument. This proves (3)⇒(1), while (2)⇒(3) is immediate.

If (4) holds, apply it to the injective envelope of an object whose image
under F_j is already injective. The resulting envelope is an isomorphism,
and F_j reflects isomorphisms, so the object is injective. Thus (4)⇒(2).
If (5) holds, an injective envelope remains essential after F_j; its
target remains injective by §3, proving (4). Necessity proved all the
remaining implications in §4, completing Theorem 1.1. □

The theorem also proves, for any fixed product satisfying (1.1), equivalence
of its reduced coefficient algebras, reflection of injectivity by all F_j,
preservation of injective envelopes, and preservation of essential
monomorphisms. It provides explicit witnesses to failure: a noninjective
simple K_i^+-module W yields an action on the underlying injective I_i
that fails to be injective internally.

For an explicit witness, take the 16-dimensional family in
[the tensor-finiteness note](2026-11-01-124423-tensor-finiteness-and-numerical-ext-obstruction.md).
Use its primitive product and set R=I_1, i=0. Then
K_0=R e_0 is the local algebra k⊕k^4 with square-zero radical, dual to
the x corner. Its residue character gives an internal R-action on
I_0=S_0. The full subcategory of internal modules supported at vertex 0
is mod K_0^+, and any extension of two such objects is again supported
there. The usual residue-module calculation therefore gives

    dim Ext¹_D_1((I_0,ρ),(I_0,ρ))=4.

Thus this object has injective underlying A-module and is not internally
injective, in every characteristic. This diagnoses the chosen primitive
product also at λ=0, where the underlying algebra is normed and a different,
diagonal product satisfies the theorem. The assertion is existential in
the product, not a condition on every product that A admits.

## 7. The dual formulation

Apply the theorem to C^op, which is equivalent to mod A^op by vector-space
duality. The opposite of a normed algebra is normed, and (1.1) survives
passage to the opposite category. The canonical injective algebra objects
there are the canonical projective coalgebra objects here,

    d_i:P_i→P_i⊙P_i.

Consequently Theorem 1.1 has the following dual statement: A is normed
exactly when C admits a product as in (1.1) for which the forgetful functors
from noncounital P_i-comodule objects to C reflect projectivity. A coaction
is a map X→P_i⊙X satisfying coassociativity, with no counit axiom.
It is enough to test all such coactions on the indecomposable projectives.
Equivalently these forgetful functors preserve projective covers or
superfluous epimorphisms. These dual conditions concern comodule categories,
not the module categories D_j used above.

## 8. Why separability and projectivity reflection would be too strong

Take A=k[t]/(t²) with Δ(t)=t⊗t and its usual normed basis. Let R=DA
with the pointwise multiplication dual to that basis. In (4.1), call the
three grades *, 1, t. The algebra Γ for nonunital R-module objects has
three vertices and three radical arrows:

    a:*→*,       b:*→t,       c:t→1,

with every length-two path zero. The embedding A→Γ sends t to a+b+c.

The right projective e_*Γ has basis u=e_*, v=a, w=b. Its underlying
A action is

    u t=v+w,       v t=w t=0.

Let X=e_*Γ/kv. Then X has one-dimensional components at * and t, with
b the identity and a zero. Its underlying A-module is the regular module
A. The sequence

    0→L_*→e_*Γ→X→0                                       (8.1)

is nonsplit in mod Γ: it is a projective cover with nonzero radical
kernel, or directly a section would have to send the *-graded generator
of X to u modulo kv, whose a-action is the nonzero vector v. In mod A
it splits: span{u,v+w} is a complement to kv and maps isomorphically to
F X. Thus F does not reflect split exact sequences, and in particular is
not a separable functor. Moreover F X is projective but X is not, so F
does not reflect projectivity.

There is no conflict with Theorem 1.1. The module X is the Γ-injective at
vertex t, and F does reflect injectivity. This example explains both the
direction of the criterion and the need to distinguish it from Maschke
or separability conditions. The same algebra works in every characteristic.

## 9. Literature comparison and assessment

The surrounding categorical language is classical. S. Caenepeel and
G. Militaru, *Maschke functors, semisimple functors and separable functors
of the second kind. Applications*,
[arXiv:math/0112226v1](https://arxiv.org/abs/math/0112226v1), §3,
Definition 3.1, define relative injectivity and Maschke functors in terms
of morphisms becoming split monomorphisms. The checked local source is
`references/items/arxiv/math-0112226v1/source/arxiv-source.tex`,
lines 588–618; title and authors are at 131–143. Their condition concerns
all relative lifting problems and must not be identified with merely
reflecting injective objects.

Alessandro Ardizzoni and Claudia Menini, *Heavily Separable Functors*,
[arXiv:1812.07272v1](https://arxiv.org/abs/1812.07272v1), §1, recall
separability as a natural retraction on Hom maps and its consequence that
split morphisms are reflected. The checked source is
`references/items/arxiv/1812.07272v1/source/arxiv-source.tex`,
lines 132–145 and 183–198. Example (8.1) explicitly separates our criterion
from this standard stronger condition. Neither cited result proves the
normed-basis recognition theorem above.

Free nonunital modules, exact-adjoint preservation of injectives, and
coinduction are standard mechanisms. The proof supplies their precise
nonunitful implementation and the socle argument needed here. Focused
searches combining multiplicative bases with injective reflection, internal
tensor structures, and Maschke functors did not establish an exact matching
source. This is not an exhaustive priority audit or a novelty claim.

The mathematical advance is an all-characteristic test using familiar
homological properties of canonical internal module categories. It replaces
the explicit reducedness condition, and differs from the characteristic-p
Frobenius test. Nevertheless the proof shows that it detects exactly the
same coefficient obstruction after reconstruction, and the product remains
auxiliary. This note does not by itself establish that the stronger goal of
recognition beyond reconstruction has been completed. It gives a full-scope
homological formulation whose relation to that stronger target must remain
explicit, rather than silently reclassifying another equivalent criterion
as completion. In particular no claim is made that ordinary Ext data of
mod A alone suffice, or that existence of the product has an independent
intrinsic test.

## Canonical implications

- Strengthen Claim 77 with the all-characteristic injectivity-reflection,
  injective-envelope, essential-extension, and dual projectivity tests.
- Preserve the construction and the explicit nonseparability boundary;
  reflection of all split sequences or of projectivity in the same internal
  module category is not a necessary replacement.
- Retain the stronger program goal as unresolved beyond the auxiliary
  reconstruction approach; no manuscript edit or completion claim follows.
