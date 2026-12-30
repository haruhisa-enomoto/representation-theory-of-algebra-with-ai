# Universal extensions from the one-sided tops of the first Ext bimodule

Date: 2026-12-04T13:36:30+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be a finite-dimensional algebra over a field k and n=id(_A A)<∞. Let Z_n be the n-th minimal right regular cosyzygy. Write X=⊕_a X_a for one representative of each noninjective indecomposable summand of Z_n, E=End_A(X), J=rad E and M=Ext¹_A(X,X). We use multiplication by composition, so e_i M e_j=Ext¹(X_j,X_i). Suppose Extʲ_A(Z_n,Z_n)=0 for j≥2. This holds for n=2.

Draw a graph on the X_a with an edge i→j whenever e_i(M/MJ)e_j≠0. If this graph is acyclic, then id(A_A)=n. The same conclusion holds if the graph from M/JM is acyclic. Reversing all arrows makes no difference to either test. They use the one-sided quotients separately.

## Building the approximations

The following argument applies to any finite direct sum X of pairwise distinct indecomposable modules with Extʲ(X,X)=0 for j≥2. Let W be a finite module filtered by summands of X. The group Ext¹(X,W) is a finite right E-module by pullback. Choose its projective cover Hom_A(X,P)→Ext¹(X,W), with P in add X. This is possible because Hom_A(X,−) identifies add X with finite projective right E-modules. The transformation on the cover is represented by an extension

    0 → W → W′ → P → 0.

Indeed for P=X this is evaluation at the identity and the identification passes to finite sums and summands. In the long exact sequence its boundary at Hom_A(X,P) is just the given cover. The higher Ext vanishing between filtered objects follows by induction on the lengths of their filtrations. Thus the next extension module satisfies

    Ext¹(X,W′) ≅ Ext¹(X,P).

For P=X_i the top of this right E-module is precisely e_i(M/MJ). Projective covers use only the summands X_j that occur at the nonzero components e_i(M/MJ)e_j of that top. This holds over a nonsplit field as well, with projective multiplicities over the appropriate division algebras.

Begin with W=X_i. The labels in its first projective cover are the successors of i in the displayed graph. By the isomorphism just proved, each subsequent cover uses only successors of the preceding labels. In a finite acyclic graph there is a final module Y_i, filtered by X with initial submodule X_i, for which Ext¹(X,Y_i)=0. Every additional factor of Y_i is a strict successor of i along a path.

Put Y=⊕_i Y_i. By devissage Extʲ(Y,Y)=0 for all j>0. Also thick(Y)=thick(X). One inclusion follows from the filtrations. For the reverse inclusion start at the sinks, where Y_i=X_i, then take the other vertices in reverse topological order. All factors of Y_i/X_i then lie in thick(Y), so its triangle with Y_i puts X_i there as well. Applying the vector-space dual construction to modules over Aᵒᵖ exchanges M/MJ and M/JM, giving a module with the same two properties under the second acyclicity hypothesis.

## Application to regular injective dimension

Set T=DA as a right A-module. Its projective dimension is n. The initial injective resolution of A shows that Z_n has finite projective dimension. For j>0 we have Extʲ(T,Z_n)=Extⁿ⁺ʲ(T,A)=0, and Extʲ(Z_n,T)=0 by injectivity. These vanishings extend to Y by its filtrations. Thus T⊕Y is a perfect, self-orthogonal right module. It generates per(A): the omitted injective summands of Z_n belong to add T, the other summands lie in thick(Y), and the initial injective resolution then puts A in thick(T⊕Y). Consequently T⊕Y is a classical tilting complex. The Grothendieck group of its perfect category has rank equal to its number of nonisomorphic indecomposable summands, by equivalence with the perfect category of its endomorphism algebra. Already T has as many nonisomorphic summands as A has simples. Hence every summand of Y is injective, A belongs to thick(T), and id(A_A) is finite. The two finite regular dimensions agree.

The argument with the full extension graph is in the [earlier universal coextension proof](../../homological-implications/notes/2026-09-09-234817-acyclic-cosyzygy-extensions-and-gorenstein-symmetry.md). The projective covers here allow an edge of that graph to disappear when its classes all factor on one side through radical maps.

## The two possible cycles have disjoint vertex sets

The bimodule M factors through the quotient Ē by maps through injectives. On the target side the intermediate Ext into an injective is zero. On the source side Ext¹(T,X)=0 by the dimension shift above. An endomorphism of the basic noninjective sum X factoring through an injective is in J, as all its diagonal indecomposable components are nonunits. Thus the radical of Ē gives the same one-sided quotients of M.

Let Q=Ext¹(Z_n,Z_n). If there is a failure under the higher vanishing assumption, Q is the highest cohomology of the canonical localization, and Q⊗_A Q=0 by its homological epimorphism identity. The natural map to the tensor product over the stable endomorphism algebra is surjective. On passing to basic representatives by the full idempotent, this gives M⊗_(Ē) M=0, hence M⊗_E M=0. The [earlier tensor argument](../../homological-implications/notes/2026-09-09-231446-semisimple-cosyzygy-endomorphisms-and-gorenstein-symmetry.md) establishes this step before imposing semisimplicity.

It follows that (M/MJ)⊗_(E/J)(M/JM)=0. A tensor product of a nonzero right vector space and a nonzero left vector space over a division algebra is nonzero. The set of labels on which the **right** top M/MJ is nonzero is therefore disjoint from the set on which the **left** top M/JM is nonzero. Every cycle in the first graph consists solely of vertices in the first set, and every cycle in the second graph solely of vertices in the second set. A failure consequently requires a directed cycle in each of two disjoint sets. In the two-type case each cycle must be a loop, at different types. The simpler [seven-dimensional localization](2026-12-04-133117-gorenstein-symmetry-for-a-semisimple-cosyzygy-endomorphism-algebra.md#a-radical-map-can-remove-a-positive-cycle) has a full Ext loop that disappears already in the left top.

These two one-sided tests need not give an acyclic graph for an arbitrary square-zero tensor bimodule over a nonsemisimple algebra. For example take the Kronecker path algebra and right thin modules R_λ and R_μ with arrows (1,λ) and (1,μ), where λ≠μ. Put M=(D R_μ)⊗_k R_λ. Then R_λ⊗_E D R_μ=0 by Hom(R_λ,R_μ)=0, so M⊗_E M=0. Its right top is supported at the source and its left top at the sink. The other tensor factor has nonzero fibre at each vertex, producing a loop at the source in the first graph and at the sink in the second. This example concerns the tensor restriction and does not supply canonical cosyzygies.
