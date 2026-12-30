# An enlargement killing extensions from every module of a late stage

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the minimum model B⊂F over an algebraically closed field with a strict separating weight θ, p=|θ| on the two sides t,f, and genuine finite stages S⊆F. Use the sign tests, the escape of the ordinary dimensions of the stage simples, and the one-sided tests of 2026-12-12-213539. In particular every fixed positive label receives a nonzero map from every sufficiently long label of either sign. All modules here are finite left modules unless otherwise indicated.

## Statement

Fix **any** N∈f. Take S with Hom_B(S,N)=0. Every sufficiently late S works. Set

    E_S=Ext¹_B(S,N),        D_S=t E_S.

Use the S-action on E_S by precomposition with right multiplication. There is a canonical extension, up to equivalence,

    0 → N → L_S → D_S → 0,               L_S∈f.                   (1)

Pullback gives a natural isomorphism

    Hom_B(Y,D_S) → Ext¹_B(Y,N)                                     (2)

for every S-module Y∈t, and for **every** module Y over any sufficiently late genuine stage. There is no brick, rigidity or filtration-length hypothesis. In the latter assertion one threshold works for all multiplicities. For N≠0 one has p(D_S)<p(N).

For X∈f and any B-map a:N→X, the following are equivalent.

* a extends over L_S.
* a kills the class of (1) by pushout.
* a_* Ext¹_B(Y,N)=0 for every S-module Y∈t.

The extension of a, when it exists, is unique.

In particular for every negative label N there exists a proper embedding into a negative label which kills extensions from **all** modules over every sufficiently late genuine stage. This strengthens the assertion for bricks of either sign and for rigid modules in 2026-12-29-184821. Apply all statements also on the opposite side.

## Degree one coinduction

For every S-module Y there is a natural isomorphism

    Ext¹_B(Y,N)=Hom_S(Y,E_S).                                      (3)

Indeed let I⁰→I¹→… be an injective resolution of N and write Jⁱ=Hom_B(S,Iⁱ). The terms Jⁱ are injective over S by adjunction. The first arrow J⁰→J¹ is monic since Hom_B(S,N)=0, so it splits. Splitting off that contractible pair, the kernel in degree one of the remaining complex is E_S. Thus (3) follows by applying Hom_S(Y,−) and adjunction. This argument works for an arbitrary finite ring map with Hom_B(S,N)=0.

Take (1) corresponding under (3) at Y=D_S to its inclusion in E_S. The torsion radical is S-stable by the stage sign tests. For an S-module Y∈t, any B-map Y→D_S is S-linear and all S-maps Y→E_S land in D_S. Hence (3) gives (2) by naturality.

For the full late-stage assertion, recall that Hom_B(Y,Z)=0 for any fixed Z∈f and **all** modules Y over sufficiently late stages. For a negative label Z this follows first on stage simples, since nonzero maps between negative labels are monic, positive labels have no maps to f and simple lengths escape. Pass to extensions on both sides, using a finite filtration of Z by negative labels. This also proves the claim about Hom_B(S,N)=0 by taking the regular module of a late stage.

Use the last vanishing with Z=E_S/D_S and with Z=Dₖ(S/B), the k-dual on the right. These are in f by definition and the stage sign. Thus Hom_S(Y,E_S) consists of maps to D_S, and (S/B)⊗_B Y=0 makes all B-maps from Y to D_S automatically S-linear. This proves (2) for all modules of sufficiently late stages.

## The middle term and factorization

By (2) and Hom_B(Y,N)=0, one has Hom_B(Y,L_S)=0 for every sufficiently long positive label Y. If tL_S were nonzero, it would contain a positive label, which receives a nonzero map from every sufficiently long positive label. This proves L_S∈f. The weight assertion follows at once. The equivalences are the long exact sequence and (2), since D_S itself is an S-module in t. Uniqueness follows from Hom_B(D_S,X)=0.

For a negative label N take a negative label quotient Z of L_S using a filtration in f. The composite N→Z is nonzero because D_S∈t. Thus it is monic. It kills all the stated extension groups and cannot be invertible since Ext¹_B(Y,N)≠0 for sufficiently long positive labels Y by [the heart simple theorem](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md) applied to DₖN on the opposite side. This gives the asserted proper enlargement.

## Change of stage

For S⊆S' with the displayed initial vanishing at S, one has E_{S'}=Hom_S(S',E_S) by (3). Evaluation at 1 induces a canonical B-map D_{S'}→D_S with kernel in f and cokernel in t. Indeed the kernel is a submodule of Hom_S(S'/S,E_S), which embeds on restriction into a sum of copies of Dₖ(S'/S)∈f. The evaluation lands in D_S by its source. The cokernel is a quotient of D_S. Thus p(D_{S'})≤p(D_S), with equality exactly for an isomorphism. Naturality in (3) identifies (1) for S' with the pullback of (1) for S by this map. Equivalently the corresponding inclusions into the Ext groups are related under the natural adjunction. Hence L_{S'}→L_S has the same kernel and cokernel and restricts to the identity on N.
