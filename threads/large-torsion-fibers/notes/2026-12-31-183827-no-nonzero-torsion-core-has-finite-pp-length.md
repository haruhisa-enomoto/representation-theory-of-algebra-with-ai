# No nonzero torsion core has finite pp length

Date: 2026-12-31T18:38:27+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. For a torsion pair (t,f) in finite left modules put
C=D(t)={X:Hom(t,X)=0=Hom(X,f)} and U=Gen t. A module belongs to U exactly when it is a directed union of finite submodules in t. Use D for k-duality and t*=Df for the dual torsion class.

**Theorem.** The following are equivalent over every field.

1. The torsion class t is functorially finite.
2. C=0.
3. The lattice of pp subgroups in one variable on C has finite length.
4. Both C and D(t*) are pure-semisimple.
5. C is generated under direct sums and direct summands by a finite list of endofinite modules.

In particular the proposed nonzero core Add(G₁⊕⋯⊕G_r) with finitely many endofinite generators cannot occur. This answers the finite endofinite list part of the finite fiber question.

We use [Claims 1 and 2](../CLAIMS.md) for the equivalences already known, including 3⇔4⇔5. We prove 5⇒2. The obstruction below only requires pure-semisimplicity on the one side once the stated module X is given.

## A module whose nonzero maps out are injective

Suppose 5 holds and C≠0. The objects of C are direct sums of copies of finitely many indecomposable endofinite modules. Choose a nonzero indecomposable X with the property that every nonzero map from X to an object of C is monic. To see that one exists, suppose each indecomposable type has a nonzero nonmonic map to a core object. Its ordinary image belongs to C since the two Hom tests are respectively preserved under submodules and quotients. Projecting onto a nonzero indecomposable summand of the image gives a proper epimorphism to an indecomposable. Iteration on the finite list gives a cycle and hence a surjective noninvertible endomorphism of an indecomposable endofinite module. This is impossible. Its endomorphism ring is local and its radical acts nilpotently by a finite endolength filtration, as in Claim 3.

Every nonzero submodule L of X satisfies X/L∈U. Indeed X/L belongs to V={}^⊥f, so dividing by its U-radical gives an object of C. If this object were nonzero it would contradict the property of X. The same observation on the radical of End_A X shows that every nonzero endomorphism, being monic, is invertible. Write Δ=End_A X. Then X has finite left Δ-dimension.

## Finite submodules satisfying additional tests

For every nonzero finite submodule E⊆X and every finite F∈f there is a finite Q⊆X with

    E⊆Q,          Q/E∈t,          Hom_A(Q,F)=0.                (1)

Indeed the finite Q containing E with Q/E∈t form a directed family with union X. Each restriction Hom(Q,F)→Hom(E,F) is injective. Their images have intersection zero, since a common restriction extends uniquely over each Q, hence defines a map X→F. By finite dimension and directedness one image is zero. This proves (1). All these Q already satisfy Hom(t,Q)=0 as submodules of X.

We will also use the following compactness fact. If a pp implication holds on C, there are T∈t, F∈f such that it holds on every module passing Hom(T,−)=0=Hom(−,F). Indeed the defining tests of C are first-order sentences. The incoming tests use finite presentations and the outgoing ones say that (DF)⊗_A− vanishes, also expressible by finite linear systems. First-order compactness and finite direct sums give the assertion. In particular (1) gives a finite Q containing any specified finite submodule on which the given implication holds.

## Descent of extension conditions

Fix a nonzero finite E₀⊆X. Among the finite E⊆X with E₀⊆E and E/E₀∈t consider the functors on C

    p_E(Z) = im[Hom_A(E,Z) → Hom_A(E₀,Z)].

These are pp subgroups in a fixed finite tuple of variables, by taking images of a generating tuple of E₀ and existentially quantifying the rest of a presentation of E. The family is downward directed. Pure-semisimplicity of C gives the descending chain condition in any finite arity. Indeed take the sum of representatives of the indecomposable types here. It is Σ-pure-injective, so has the descending chain condition in one variable by the criterion of Claim 2(4). The same follows in any finite number of variables by taking first-coordinate projections and kernels and inducting. Equality on the sum gives equality throughout C.

Choose E attaining the minimum. For every finite M with E⊆M⊆X and M/E∈t one has M/E₀∈t and p_M=p_E on C. Since Hom(t,C)=0, the restrictions to E₀ are injective. In particular

    Hom_A(M,Z) → Hom_A(E,Z) is bijective for every Z∈C.      (2)

The surjectivity in (2) is a pp implication, so the compactness fact applies even though the finite submodules Q from (1) lie outside the core.

## A finite invariant subspace

The division algebra Δ is finitely generated as a division algebra over k. To see this choose a left Δ-basis of X and use row coordinates. The matrices giving the action of a k-basis of A act on the right. Their entries generate a division subalgebra Δ₀. If Δ₀ were proper, a nontrivial right Δ₀-linear projection of Δ onto Δ₀ acting on each coordinate would commute with A and contradict the brick property. This is also the argument used at [maximal torsion classes](../../brick-semibrick-bicompact/notes/2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md).

Let S be a finite division generating set. Take a finite M containing E and all sE for s∈S such that M/E∈t, possible since X/E∈U. Apply compactness to surjectivity in (2) and choose Q as in (1) containing E for the resulting F. Then every map E→Q extends over M. Consider

    B = {a∈Δ : aE⊆Q}.

This is a k-linear subspace containing 1. It is finite-dimensional over k by restriction to E since no nonzero endomorphism kills E. For any a∈B extend a|E to a map M→Q. Composing with Q⊆X gives exactly a|M since the difference factors through M/E∈t. Hence aM⊆Q, giving

    Bs⊆B      for every s∈S.

The elements d of Δ with Bd⊆B form a division subalgebra. For d≠0 injectivity of right multiplication on the finite-dimensional B implies Bd=B, so the inverse works as well. Thus B contains all of Δ, since 1∈B. This makes Δ finite-dimensional over k. As X is finite-dimensional over Δ, it is now a nonzero finite member of C, impossible.

This completes the proof. In particular a nonzero endofinite X∈C all of whose nonzero maps into C are monic precludes pure-semisimplicity of C already on its own side. For this last statement the property implies indecomposability, and the descending chain argument uses a sum of representatives of the indecomposable pure-injectives as in Claim 2(4).

## Canonical implications

The finite pp length alternatives of Claim 2(4) occur exactly at singleton fibers. A nontrivial finite fiber, if it exists, cannot have both its core and the elementary dual core pure-semisimple.
