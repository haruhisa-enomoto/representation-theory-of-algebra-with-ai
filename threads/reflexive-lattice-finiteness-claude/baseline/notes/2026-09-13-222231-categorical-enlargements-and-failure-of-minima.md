# Categorical reflexive enlargements and an equivalence class without a minimum

Date: 2026-09-13T22:22:31+09:00
Agent: /root
Status: proved/agent

Let k be any field. All categories below are essentially small, k-linear,
Hom-finite, additive and idempotent complete. Write

    Ψ(C)=ref_fp C
        ={F∈mod₁ C : F*=Hom_C(F,C)∈mod₁(Cᵒᵖ), δ_F:F→F** invertible}.

Here P_X=C(−,X), P^X=C(X,−), and F*(X)=Hom_C(F,P_X).
Finite presentation always means a presentation by two finitely generated
projectives. Full subcategories are closed under isomorphisms, finite sums
and summands. Equivalence C∼D means Ψ(C)≃ₖΨ(D).

The existing completion theorem gives Hom-finiteness, Yoneda idempotence,
and Ψ(proj A)≃ref A for finite-dimensional A. This note extends the
enlargement theorem to categories and refutes existence of a minimum in
every categorical equivalence class.

## Restriction to an intermediate category

Put E=Ψ(C) and identify C with its Yoneda image. Let

    C⊆U⊆E.

For Y∈E, form the right and left U-modules

    H_Y=E(−,Y)|U,       K_Y=E(Y,−)|U.

**Theorem.** Restriction induces a fully faithful functor Ψ(U)→E whose
essential image consists precisely of the Y for which H_Y and K_Y are
finitely presented U- and Uᵒᵖ-modules. In particular this functor is an
equivalence if and only if these two finite-presentation conditions hold
for every Y∈E.

This is an interaction criterion inside E: equivalently, for every Y
there are diagrams

    U₁→U₀→Y,       Y→V₀→V₁,       U_i,V_i∈U,

such that, for every T∈U, the sequences

    E(T,U₁)→E(T,U₀)→E(T,Y)→0,
    E(V₁,T)→E(V₀,T)→E(Y,T)→0

are exact. No ambient exact structure on E is used.

**Proof.** Let j:C→U. The right adjoint to restriction of right modules
is R(F)(X)=Hom_C(X,F), X∈U. On left modules it is
L(G)(X)=Hom_{Cᵒᵖ}(X*,G). These statements follow from the usual
restriction adjunction: the right and left representables of U restrict
to X and X*, respectively. In particular R(Y)=H_Y and L(Y*)=K_Y.

For an arbitrary right U-module H and F=j*H, the adjunctions give

    H*(X)=Hom_C(F,X),
    j*(H*)=F*,
    H**(X)=Hom_{Cᵒᵖ}(F*,X*)=Hom_C(X,F**).

The last equality is the conjugacy adjunction. These identifications
respect evaluation; in particular j*(δ_H)=δ_F. Hence for H reflexive,
F is reflexive and H≅R(F). If H and H* are finitely presented, their
presentations restrict to cokernel presentations by objects X and X*
which are finitely presented over C and Cᵒᵖ. Thus F,F* are finitely
presented, and F∈E. The counit j*R(F)≅F shows full faithfulness.

Conversely, for Y∈E, the same formulas applied to H_Y=R(Y) identify
H_Y*=K_Y and its evaluation with an isomorphism H_Y→H_Y**. Therefore
H_Y lies in Ψ(U) exactly when H_Y and K_Y are finitely presented.
Yoneda turns these two presentations into the displayed diagrams. ∎

## Adjoining finitely many reflexive objects

For any X₁,...,X_r∈E, let

    U=add(C∪{X₁,...,X_r}).

**Corollary.** Restriction gives Ψ(U)≃Ψ(C).

We use the following elementary finite-presentation observation. Suppose
H is a pointwise finite-dimensional U-module, H|C is finitely presented,
and each U-representable restricts to a finitely presented C-module.
Then H is finitely presented over U. Choose finitely many generators
over C and, for each X_i, a basis of H(X_i). They give an epimorphism
P_{U₀}→H. Its kernel L restricts to a finitely generated C-module:
the kernel of an epimorphism between finitely presented modules is
finitely generated. Also L(X_i) is finite-dimensional. Repeating the
generator argument makes L finitely generated over U, proving the
observation. The kernel fact follows, for example, by comparing finite
projective presentations in the abelian category Mod C.

Apply this observation to H_Y and its left counterpart K_Y. Their
restrictions are Y and Y*, and the restrictions of representables are
objects of E and their duals. Hom-finiteness supplies the finite values.
The preceding theorem now applies. ∎

For C=proj A and one added object X∈ref A, the category U is
equivalent to proj End_A(A⊕X). Thus this is the category-as-algebra
extension of the original elementary operation.

This corollary does not assert that a finite sequence of adjoining
individual objects connects every equivalent pair of infinite categories.
The general restriction theorem gives the criterion for a larger
enlargement.

## Common enlargements

Suppose Ψ(C)≃Ψ(D), identify both completions with E, and embed C,D in E
through their respective Yoneda embeddings. Set

    U=add(C∪D)⊆E.

**Theorem.** Both restrictions Ψ(U)→Ψ(C) and Ψ(U)→Ψ(D) are
equivalences. Thus every reflexive equivalence admits a common enlargement
C⊆U⊇D, satisfying the interaction criterion above on both sides.

**Proof.** For Y∈E, the restrictions of H_Y to C and D are finitely
presented, as are those of K_Y. Choose finite generators over each
subcategory. Together they give an epimorphism P_{U₀}→H_Y on U.
Its kernel restricts to a finitely generated module on each subcategory:
P_{U₀} and H_Y restrict to finitely presented modules. Choosing finite
generators for the kernel over C and D together makes it finitely
generated over U. Hence H_Y is finitely presented, and the opposite-side
argument proves the same for K_Y. Apply the restriction theorem. ∎

Conversely, a common enlargement inducing these equivalences plainly
gives C∼D. The theorem specifies the concrete choice add(C∪D) inside
the common completion, rather than merely taking the entire completion.

## Nilpotent modules: all unbounded length sets have the same completion

Let E be the abelian category of finite-dimensional nilpotent k[t]-modules.
Its indecomposables are

    M_n=k[t]/(t^n),       n≥1.

For a subset S⊆{1,2,...}, put C_S=add{M_s:s∈S}⊆E.

**Theorem.** If S is unbounded, restricted Yoneda gives an equivalence

    E ≃ Ψ(C_S),       Z↦H_Z=Hom_{k[t]}(−,Z)|C_S.

We prove the statement directly, including essential surjectivity.

**Step 1: restricted Yoneda is fully faithful on both sides.**
For Z,W annihilated by t^N, choose l∈S with l≥N. Evaluation at M_l
identifies Hom(M_l,Z) and Hom(M_l,W) with Z and W. A module morphism
H_Z→H_W therefore gives a k[t]-linear map f:Z→W at M_l, by naturality
for End(M_l). Choices of larger l give the same f, by naturality for
the quotient maps M_l'→M_l. For any s∈S, choose such an l also ≥s
and use the surjection M_l→M_s. Naturality determines the component at
M_s to be composition with f. This proves full faithfulness. The
vector-space duality D preserves E and each C_S, with D M_n≅M_n,
so the covariant restricted Yoneda embedding is fully faithful too.

**Step 2: C_S is functorially finite in E.**
For Z=M_m, let l be the least element of S at least m. Use the
quotient M_l→M_m, together with a basis of maps M_s→M_m for the
finitely many s∈S with s<m. Their direct sum is a right C_S-approximation.
Indeed for s≥l every map M_s→M_m lifts through M_l→M_m; there is no
s∈S with m≤s<l. Direct sums give approximations for every Z∈E.
The dual argument gives left approximations.

A right approximation U₀→Z is surjective because its summand M_l→M_m
is surjective in the indecomposable construction. Its kernel lies in E;
take a right approximation U₁→ker(U₀→Z). This gives a finite presentation
P_{U₁}→P_{U₀}→H_Z→0. Dually K_Z=Hom(Z,−)|C_S is finitely presented.
Step 1 identifies H_Z*=K_Z and H_Z**=H_Z, with the identification
given by evaluation. Thus restricted Yoneda lands in Ψ(C_S).

**Step 3: every object of Ψ(C_S) is obtained.**
Let F∈Ψ(C_S). Splice a finite presentation of F with the dual of a
finite presentation of F*, using F=F**. The resulting complex of
representables comes from a four-term complex in C_S,

    A --a→ B --b→ C --c→ D,

whose Hom sequences, in both directions and tested on every object
of C_S, are exact at the middle two terms. In the contravariant
sequence F is coker(P_A→P_B), identified with ker(P_C→P_D).
To justify the covariant exactness, splice the original presentation
of F* with the left-exact dual of the presentation of F; the two
middle maps are dual to b by compatibility with evaluation.

Choose l∈S annihilating all four finite modules. Since
Hom(M_l,−) on these modules identifies with their underlying modules,
the complex is exact at B and C in E. Put Z=im b=ker c. For every
T∈C_S, left exactness gives Hom(T,Z)=ker Hom(T,c), while the
Hom-exactness of the four-term complex identifies the latter kernel
with coker Hom(T,a). Therefore F≅H_Z. ∎

## Classification of representatives and failure of a minimum

Every category B with Ψ(B)≃E embeds through Yoneda into E. Its image is
some C_S, since E is Krull–Schmidt with exactly the indecomposables M_n.

S must be unbounded. If S is nonempty and bounded, let N=max S and
T=⊕_{s∈S}M_s. The category C_S is proj End_{R_N}(T), where
R_N=k[t]/(t^N), and T contains R_N=M_N. This algebra is a reflexive
enlargement of the self-injective algebra R_N. Hence

    Ψ(C_S)≃ref R_N=mod R_N,

which has precisely N indecomposables and cannot be equivalent to E.
The empty S gives the zero category and also cannot occur.

Consequently the representatives of the class with completion E are
exactly the C_S for unbounded S, up to k-linear category equivalence.
Moreover C_S≃C_T implies S=T: the dimension of the endomorphism algebra
of M_s is s, so equivalence preserves each indecomposable length label.

Every unbounded S remains unbounded after removing one element.
Thus every representative has a proper full additive summand-closed
subcategory with the same completion. The equivalences in the theorem
are given by restriction, so these are natural reductions compatible
with the common completion, not just abstract coincidences.

In particular there is no minimal representative at all in this class,
and therefore no least one. The explicit chain

    E=C_{≥1} ⊋ C_{≥2} ⊋ C_{≥3} ⊋ ⋯

has Ψ(C_{≥n})≃E for every n, while its intersection is zero. Arbitrary
intersections of subcategories giving the same completion therefore
need not give the same completion.

## Canonical implications

The categorical theory has a general enlargement criterion, finite-object
enlargements, common enlargements and a canonical largest representative.
The minimum theorem for finite-dimensional algebras does not extend to
all Hom-finite categories: the nilpotent-module class has no minimal
representative. A characterization of those classes that do have a least
representative remains open. No functoriality on arbitrary k-linear
functors, general reflector property, or category-level simple Ext
criterion is asserted here.
