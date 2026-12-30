# Locally finite reflexivity without finite injective support

Date: 2026-09-13T21:16:53+09:00
Agent: /root
Status: proved/agent

The owner asks what happens to the completion picture if all Hom-finite,
idempotent-complete categories are allowed, without the finite
injective-support condition. The answer depends essentially on retaining
pointwise finite-dimensionality in the definition of reflexive functors.
One application can leave Hom-finite categories. Two applications return
to a canonical Hom-finite representative, and double application is
idempotent up to equivalence.

## Conventions and size

C is essentially small, additive, idempotent complete and k-linear, and
initially Hom-finite. Set Φ(C)=ref_lf C: its objects are contravariant
k-linear functors F such that F and F∨ are pointwise finite-dimensional
and the canonical evaluation F→F∨∨ is invertible. As before,

    F∨(c)=Nat(F,C(−,c)),

with the corresponding covariant formula. Use all k-linear functors to
Vect_k when forming conjugates and natural transformation spaces.

This formula also defines Φ on essentially small categories that are
not Hom-finite; we use that extension for intermediate iterations. On
such a category the representables need not belong to Φ.

Φ(C) is essentially small: choose a small skeleton of C, choose standard
finite-dimensional vector spaces for functor values, and note that the
dimension functions and compatible linear actions form sets. It is
additive and idempotent complete. Its natural transformation spaces are
sets and vector spaces, but need not be finite-dimensional.

For Hom-finite C the Yoneda functor j:C→E=Φ(C) is fully faithful.
For X∈E there are natural identifications

    E(jc,X)=X(c),       E(X,jc)=X∨(c).                  (1)

Both spaces are finite-dimensional.

## An explicit obstruction: infinitely many orthogonal simples

Let C be the category of finitely supported families (V_n)_{n≥1} of
finite-dimensional k-vector spaces, with componentwise morphisms.
Its indecomposables e_n are pairwise orthogonal and End(e_n)=k. This
is a Hom-finite idempotent-complete semisimple category and a dualizing
k-variety.

A contravariant functor on C is specified by vector spaces V_n=F(e_n).
Its conjugate at e_n is D V_n, since C(−,e_n) is supported at e_n.
Consequently

    Φ(C) ≃ E = ∏_{n≥1} mod k,                          (2)

the category of arbitrary families of finite-dimensional vector spaces.
The individual dimensions are finite, but support need not be finite.
For U=(k,k,k,...) in E,

    End_E(U)=∏_{n≥1} k,

which is infinite-dimensional. Thus Φ does not preserve Hom-finiteness,
even on dualizing semisimple varieties. Local finiteness of a functor
controls its values at individual objects of C, not the dimension of
the space of all its natural endomorphisms.

## Restriction and the second application

The following proof is independent of (FI). We use the notation
[C^op,Vect] for natural transformation spaces when convenient.

Restriction j* from functors on E to functors on C is exact. Its right
adjoint on contravariant functors is

    R(F)(X)=Nat_C(X,F),       X∈E.

The counit j*R(F)→F is an isomorphism, so R is fully faithful.
In particular the representable E(−,X) equals R(X).

On the covariant side, the right adjoint to restriction is

    L(G)(X)=Nat_{C^op}(X∨,G).

Conjugacy restricts to a duality between reflexive functors on the two
sides. Hence

    E(X,Y)=Nat_C(X,Y)≅Nat_{C^op}(Y∨,X∨),

so the covariant representable E(X,−) equals L(X∨).

Now let H be any contravariant functor on E, and put F=j*H. The two
adjunctions give

    H∨(X) ≅ Nat_C(F,X),
    j*(H∨) ≅ F∨,
    H∨∨(X) ≅ Nat_{C^op}(F∨,X∨)
             ≅ Nat_C(X,F∨∨)=R(F∨∨)(X).               (3)

The last isomorphism is the Isbell conjugacy adjunction. Under (3),
evaluation H→H∨∨ is the restriction-adjunction unit H→R(F)
followed by R applied to F→F∨∨. This follows directly by evaluating
the two natural transformations against maps to representables; in
particular its restriction along j is precisely δ_F.

If H∈Φ(E), then F and F∨ are locally finite by restriction, and
δ_F is invertible by (3). Thus F∈E, and (3) identifies H with the
representable E(−,F). Conversely every representable on E is reflexive,
but belongs to Φ(E) exactly when it and its conjugate are locally finite.

Define B to be the full subcategory of E on the objects F satisfying

    dim_k E(X,F)<∞ and dim_k E(F,X)<∞ for every X∈E.   (4)

We have proved a natural equivalence

    Φ²(C)=Φ(E) ≃ B,                                   (5)

implemented by representing objects. In particular B is Hom-finite,
additive and summand-closed, and (1) gives j(C)⊆B⊆E.

This also proves that if Φ(C) is Hom-finite, the Yoneda embedding
E→Φ(E) is an equivalence. Hom-finiteness of Φ(C) is therefore a
sufficient condition for the original idempotence picture, without (FI).

## Intermediate categories and third application

The calculation above works with any full additive summand-closed
intermediate category j(C)⊆A⊆E in place of E. Representables on A
are still the coinductions of its objects, on both sides. It follows that

    Φ(A) ≃ {F∈E : E(a,F) and E(F,a) are finite-dimensional
                       for every a∈A}.                (6)

For completeness, one direction of (6) follows by restricting H∈Φ(A)
to C and applying (3). Conversely, if F∈E satisfies the displayed
condition, H=E(−,F)|A is locally finite and
H∨=E(F,−)|A is locally finite. The right-adjoint full faithfulness and
the conjugacy adjunction identify H∨∨ with H compatibly with evaluation.

Taking A=B in (6), condition (4) gives

    Φ(B)≃E.

Together with (5), this proves

    Φ³(C)≃Φ(C),
    T(C):=Φ²(C) is Hom-finite,
    T²(C)≃T(C).                                       (7)

There is a canonical fully faithful map C→T(C), sending c to the
representable E(−,jc), whose locally finite property follows from (1).
The assignment T is an idempotent enlargement up to equivalence. No
functoriality on arbitrary k-linear functors, reflector, monad, or
unrestricted universal property is asserted here.

For the semisimple example, B is exactly the finite-support families.
Finite support plainly implies (4). Conversely E(U,F)=∏_n F_n for
U=(k)_n is infinite-dimensional if infinitely many F_n are nonzero.
Thus (2), (5), and (7) give the strict alternating pattern

    C --Φ→ E --Φ→ C --Φ→ E.

The failure of idempotence is therefore not merely a missing proof.
The formula with local finiteness genuinely has a two-cycle in this
example. The large Yoneda representable E(−,U) is not locally finite,
which explains why U disappears on the second application.

## The canonical largest Hom-finite representative

Declare two Hom-finite categories equivalent for this discussion when
their Φ-categories are k-linearly equivalent. Fix E=Φ(C).
Then B, defined intrinsically by (4), belongs to the same class because
Φ(B)≃E.

If C' is another Hom-finite category with an equivalence Φ(C')≃E,
its Yoneda image in Φ(C') has finite-dimensional Hom spaces in both
directions against every object, by (1) applied to C'. The equivalence
therefore embeds C' as a full subcategory of B. Thus B is the canonical
largest Hom-finite representative, in the sense of full subcategories
obtained by compatible embeddings into the common completion.

The completion E itself is the largest representative inside this
Hom-finite domain precisely when E is Hom-finite. Under (FI), E≃ref A
is Hom-finite, so B=E and T(C)≃Φ(C), recovering the earlier theory.

Without (FI), a finite algebra representative need not exist: the E
in (2) is not Hom-finite, whereas Φ(proj A)≃ref A is Hom-finite for
every finite-dimensional A. This rules out every finite-additive-type
member in that equivalence class. No theorem asserting or refuting a
canonical least possibly infinite category in every general class is
proved here.

## Literature scope and canonical implications

Tom Avery and Tom Leinster, *Isbell conjugacy and the reflexive
completion*, arXiv:2102.08290v2, TAC 36 (2021), 306–347, provides the
background adjunction. Local source
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines
300–375, treats enriched conjugacy and its adjunction; lines 954–1016
treat the reflexive fixed objects. Its later idempotence corollary at
lines 2333–2360 is in the Set-valued scope stipulated at lines 1423–1428.
It must not be applied without modification to our pointwise
finite-dimensional restriction. The proof of (3)–(7) here is direct
and k-linear. No literature novelty claim is made.

The all-Hom-finite domain is not preserved by one locally finite
reflexive completion, even for a dualizing semisimple input. Double
application nevertheless supplies a canonical largest Hom-finite
representative and is idempotent. The finite minimum theorem remains
specific to the earlier finite-algebra domain; the existence and nature
of general infinite minima remain unresolved.
