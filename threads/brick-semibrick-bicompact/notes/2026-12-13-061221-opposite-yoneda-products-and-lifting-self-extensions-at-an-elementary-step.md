# Opposite Yoneda products and lifting self-extensions at an elementary step

Date: 2026-12-13T06:12:21+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Work over algebraically closed k in the minimum model with the
[simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
F. Write D for k-duality and use left modules. Use the
[elementary steps](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md)
of Claim 92 in F. The cocenter of an algebra A is A/[A,A], taking
the linear span of commutators.

## Statement

At all sufficiently late steps S↪W↠S' the following holds. Write
δ:W→Homₖ(U,T) for the surjective derivation with kernel S. Let
Δ∈Ext¹_W(U,T) be the extension with off-diagonal action δ. Then
composition with Δ gives isomorphisms

    Ext¹_W(T,U) → ker( Ext²_W(T,T) → Ext²_S(T,T) ),     ξ ↦ Δ ξ,
    Ext¹_W(T,U) → ker( Ext²_W(U,U) → Ext²_S(U,U) ),     ξ ↦ ξ Δ.

Moreover restriction from W to S is bijective on Ext¹ for the
three ordered pairs

    (T,U),      (T,T),      (U,U).

Thus a nonzero opposite extension forces both self-Ext² spaces
over W to be nonzero. If some S-linear map U→T is not W-linear
then Ext¹_S(T,U)=0. The conclusions concern W before its radical
quotient. In particular the self-extension statements are not
automatic statements for S'.

One can use the whole m-dimensional space Hom_S(τ_S T,U) of a
minimizing pair in one step. The two isomorphisms then use
Ext¹_W(T,U)^m on the left and sums of products with the m coordinate
classes Δ_j. The three restriction assertions are unchanged.

## Cocenters and the coefficient algebra

The map of the cocenter of S into that of F is injective for all
sufficiently late stages of an elementary exhaustion. Indeed the maps
along the exhaustion are surjective, by Claim 92, and cocenters
commute with directed unions. We need only this injectivity at S.
For any further elementary step there, every trace on S extends to
a trace on W by way of F. Here a trace means just a k-linear form
vanishing on commutators.

For the multiple version take a basis of the bimodule maps from
K=T⊗ₖD U to F/S, using the isomorphism with Hom_S(τ_S T,U).
Form S' by taking the preimage of the sum of their images, and W
by the pullback along K^m→S'/S. This is the
[pullback algebra construction](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-bimodule-extension-is-an-algebra)
with the same inputs repeated. To recall the checks, S'/S has
the two required signs by quotient closure. In the tests for the
units D U→D U⊗_S W and T→W⊗_S T, the connecting maps vanish on each
separate copy of K by the brick and nonisomorphism argument there.
Thus the units are isomorphisms, and K^m⊗_S K^m=0. This gives
the same two-copy construction of multiplication, the actions on
T,U and the universal derivation δ=(δ_j) with kernel S and
surjective onto K^m for the outer W-actions. The endomorphism
surjection in the rank argument is also unchanged, since the
vanishing for the tensor with K holds on finite sums. Hence W
has rank n and the kernel of W→S' is radical. This kernel actually
has square zero. Its elements kill T,U by the label lifting
argument using long faithful modules, so δ kills the product of
any two such elements. The kernel meets S trivially.

Restriction Ext¹_W(T,U)→Ext¹_S(T,U) is injective. A splitting
over S is W-linear by the source test since (W/S)⊗_S T=0.
It is onto by the
[extension comparison](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#other-coefficient-modules)
of Claim 97 applied to the stages S⊂S'. Indeed T,U are respectively
positive and negative labels with S'-actions, so one can first lift
to S' and then restrict to W. The same argument covers m=1 with
any one nonzero tensor map.

## A trace calculation

Let X,Y be arbitrary finite W-modules. For an S-linear map a:X→Y
the derivation

    w ↦ a w_X − w_Y a

factors through δ as a W-bimodule map, by universality. Write it as

    a w_X − w_Y a = Σ_{j,r} p_{jr} δ_j(w) i_{jr},

where p_{jr}:T→Y and i_{jr}:X→U are W-linear. This uses the ordinary
tensor description of maps between external products. For every
ξ∈Ext¹_W(Y,X) one has

    Σ_r (i_{jr})_* (p_{jr})* ξ = 0 in Ext¹_W(T,U)      for every j,     (1)

where lower star denotes pushout and upper star pullback.

Indeed represent ξ by a derivation d:W→Homₖ(Y,X). Put
L(w)=tr(a d(w)). On S this is a trace by S-linearity of a, so
choose a trace λ on W extending its restriction. Then

    (L−λ)(w)= Σ_j tr(δ_j(w) h_j)

for k-linear h_j:T→U since δ is onto with kernel S. For s∈S,
expand L(ws−sw) by the product rule and cyclicity. This gives

    Σ_{j,r} tr(δ_j(w) i_{jr} d(s) p_{jr})
        = Σ_j tr(δ_j(w) (s_U h_j − h_j s_T)).

By the perfect matrix trace pairing and simultaneous surjectivity
of the δ_j the sum of the cocycles in (1) is inner on S. Injectivity
of restriction proves (1).

## Products in degree two

Let Z be the extension of U^m by T with row of cocycles δ_j.
If Σ_j Δ_j ξ_j=0, for ξ_j∈Ext¹_W(T,U), then the tuple lifts to
an extension of T by Z by the long exact sequence. Use (1) with
X=Z, Y=T and a the S-linear projection onto T from the displayed
block construction of Z. In the derivation of a the j-th term
has p_j the identity and i_j the j-th projection to U. Thus
ξ_j=0 for every j. This proves injectivity on one side. Apply the
opposite argument, or take the extension of U by T^m with column
of cocycles δ_j and use its S-linear inclusion of U in (1), for
the other side. Every product vanishes over S since Δ_j does.

For completeness the dimension bound giving equality of kernels
also proves the assertions on self-extensions. Take an S-projective
resolution of T and induce to W. The complex of W-projectives has
zeroth homology T by the unit calculation and first homology H
restricting over S to

    H ≅ Tor₁^S(K^m,T) = T ⊗ₖ (D Ext¹_S(T,U))^m.

Indeed the sequence S→W→K^m gives the isomorphism, again by the
unit. Consequently dim Hom_W(H,T)≤m dim Ext¹_S(T,U), since T is
an S-brick. The low-degree exact sequence is

    0 → Ext¹_W(T,T) → Ext¹_S(T,T) → Hom_W(H,T)
      → Ext²_W(T,T) → Ext²_S(T,T).

To see it, take the triangle from the positive-homology truncation
of the induced complex to that complex and then to T. Apply derived
Hom into T and use adjunction. The first arrow for the induced
complex into T is the resolution augmentation, giving the ordinary
restriction maps. The injective sum of products already accounts
for the full bound on Hom_W(H,T), by the comparison in degree one.
This proves both assertions on T and one uses D U on the opposite
side.

Finally the bimodule endomorphisms of K are scalar since
T,U are bricks. A non-W-linear S-map U→T thus makes a nonzero linear combination of the δ_j inner, by
the factorization used in (1). Then the Δ_j are dependent so the first isomorphism
forces the indicated vanishing.

## Canonical implications

The extension adjoining a full tensor has two injective opposite
Yoneda products on the cocenter-stable tail. This does not force
the opposite extension space to be nonzero or rule out the steps
where both inputs are nonsimple.
