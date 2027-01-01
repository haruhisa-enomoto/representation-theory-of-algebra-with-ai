# Cluster tilting under algebraic scalar extension and a test for failure

Date: 2027-01-01T05:29:02+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let F be a field, A a finite-dimensional F-algebra, and use finite
right modules. Write M_E for scalar extension to E/F and C_E
for the closure of the extended objects of a subcategory C under
finite sums, isomorphism and direct summands.

**Theorem.** Suppose C is 2-cluster tilting over A. For any
algebraic extension K/F the following are equivalent.

1. The algebra A_K has a 2-cluster tilting subcategory.
2. C_K is 2-cluster tilting.
3. For each finite intermediate extension E, every A_E-module Y
   with Res Y∈C has Ext¹(Y,Y)=0 over A_E.
4. The same modules Y are summands of (Res Y)_E.

Thus if one 2-cluster tilting subcategory fails to extend, **no**
2-cluster tilting subcategory exists after that extension, or
after any further field extension, even transcendental. The
criterion is automatic for separable algebraic K/F. It also holds
for arbitrary algebraic K/F when every indecomposable in C has
endomorphism division algebra separable over F.

The obstruction needed in this theorem does not require C.

## Restriction kills all extensions

Let E/F be finite. Suppose there is a module Y over A_E with

    Ext¹(Y,Y) ≠ 0,               Ext¹(Res Y,Res Y) = 0.             (1)

For any field L/E the module Y_L is not even a summand of
the last term of an exact sequence

    0 → R₁ → R₀ → Z → 0

with R₀ and R₁ individually rigid over A_L. Consequently A_L
has no 2-cluster tilting subcategory. A right approximation in
such a subcategory is surjective since it contains projectives
and its kernel belongs to the subcategory by the Ext test.

To prove this we can extend to an algebraic closure Ω of L.
First consider arbitrary finite A-modules V. Any extension of
Y by itself splits after restriction to A. Thus pullback along
any V_E→Y kills its class, by the induction adjunction.
Likewise
the map

    Ext¹_{A_E}(Y,V_E) → Ext¹_{A_E}(Y,Y)

induced by any V_E→Y is zero. Indeed the module map factors by
adjunction through (Res Y)_E, and

    Ext¹_{A_E}(Y,(Res Y)_E) ≅ Ext¹_A(Res Y,Res Y) = 0.

Here extension by E is also coinduction. A nonzero F-linear
functional E→F gives a nondegenerate pairing by multiplication
and identifies E with its F-dual, with no separability assumption.

Both zero assertions concern bilinear compositions and extend
to Ω by flat base change. They apply to all rigid A_Ω-modules
because each is a summand of V_Ω for some finite A-module V.
Indeed rigid modules descend to an algebraic closure of F in Ω
by the [open-orbit argument](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md).
A model uses some finite extension F′/F. Restrict that model to
F and extend to Ω. The Artinian algebra F′⊗_F Ω has a local
factor for the chosen embedding. Filtering the factor by simple
modules exhibits its contribution as successive extensions of
the given rigid module by itself, which split. This proves the
summand assertion.

If Z as above contains Y_Ω after extension, pull back a nonzero
class from Y_Ω along the projection. Its restriction to R₀ is
zero by the first assertion. Thus the class factors through
R₁[1] after precomposing with the inclusion of Y_Ω. The second
assertion says every such composition is zero, a contradiction.

## Proof of the equivalence

The implication 1⇒3 follows from (1). For 3⇒4 use the same
filtration of E⊗_F Ω at the chosen embedding. Since Y is rigid,
over Ω it splits off the extension of its restriction. The
identity of Y therefore factors over E through a finite sum of
copies of (Res Y)_E, by base change on the image of composition.

In fact the canonical counit (Res Y)_E→Y splits. Over Ω the
projection to the residue field on the indicated local factor
is this counit on that component. Its kernel there is filtered by
copies of Y_Ω, hence the projection splits by rigidity. Descent
of a section is a linear system. This gives a single copy as
claimed.

Both approximation properties for C_K follow by the
[algebraic extension argument](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md).
Rigidity follows by base change. For 4⇒2 let a module belong
to either first Ext-perpendicular. Descend its matrices to a
finite E over F. The vanishing against extended objects descends
by flatness. By induction or coinduction adjunction its restriction
to F belongs to C. Condition 4 therefore puts the given module
in C_K. This proves 2, and 2⇒1 needs no argument.

For separable E/F the separability idempotent splits the counit
without further hypotheses. Here is the less immediate sufficient
condition in the theorem.

Put T=Res Y and S=End_A(T), with its homomorphism E→S.
If T is zero there is nothing to show. Under the separability
hypothesis on endomorphism division algebras, B=S/rad S is
separable over F. Thus B⊗_F Bᵒᵖ is semisimple. Each radical
layer of S, including B, is projective over this tensor product
and hence projective over E⊗_F E, since the two copies of B
are free on their respective E-sides. So S is projective over
E⊗_F E by extensions. This last algebra is Frobenius by tensoring
the field multiplication pairings, so S is also injective there.

A self-extension of Y is split after restriction to A by rigidity
of T. In such a splitting its E-action has equal diagonal
blocks and an off-diagonal F-derivation E→S. This derivation
is inner. Indeed it gives an E-bimodule map from the kernel of
multiplication E⊗_F E→E to S by sending 1⊗x−x⊗1 to the
derivation on x. Extend the map to E⊗_F E by injectivity and
evaluate at 1⊗1. Thus changing the splitting eliminates the
off-diagonal block. This proves 3 and finishes the proof.
