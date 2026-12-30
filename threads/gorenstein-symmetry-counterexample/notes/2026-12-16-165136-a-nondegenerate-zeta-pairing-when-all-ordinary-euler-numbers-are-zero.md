# A nondegenerate zeta pairing when all ordinary Euler numbers are zero

Date: 2026-12-16T16:51:36+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional directed algebra over any
field k. Let C be a finite bimodule projective on the right, with
strictly positive vertex multiplicities. Write

    Q=Hom_{right A}(C,A),          V=T_A(C),          W=T_A(Q),
    𝒟=L_A(Q)=(V *ₐ W)/(q c − q(c),  1 − Σ c_e q_e).

Here the last coproduct is over A. Use the [prefix convention](2026-12-16-132111-where-the-graph-alone-determines-the-modules-and-all-derived-maps.md).
In particular C=⊕ c_e e_j A with summand e indexed by an edge
i←j and c_e∈e_i C e_j. Its right dual basis gives q_e∈e_j Q e_i.
Write I for the vertex subalgebra, and V₀,W₀ for the ordinary free
path algebras of the c-edges and q-edges over I. These are subalgebras
of the respective tensor algebras. We use V,W on 𝒟-modules via
their maps to 𝒟, with no injectivity requirement on those maps.

Consider two categories

    𝒞₊ = left 𝒟-modules finitely generated over V,
    𝒞₋ = right 𝒟-modules finitely generated over W.

**Theorem.**

1. These are Hom-finite Serre subcategories consisting of modules
   of finite length, perfect over 𝒟. They are equivalent to
   finite-dimensional left W-modules and right V-modules respectively,
   modulo the Serre subcategories of modules with nilpotent edge
   action. Every member has class zero in the corresponding K₀
   of perfect 𝒟-modules.
2. Write L X=𝒟⊗_W X, R Y=Y⊗_V 𝒟 for the two quotient functors.
   There is a natural return operator B on the finite complex
   Y⊗ᴸ_A X. The whole pairing is computed by

       R Y ⊗ᴸ_𝒟 L X ≃ cone(1−B : Y⊗ᴸ_A X → Y⊗ᴸ_A X).               (1)

   In particular it has finite total homology with Euler number
   zero. Let B_h be the operator on Tor_h^A(Y,X). Then

       Z(Y,X;z)=∏_{h≥0} det(1−zB_h)^{(−1)^{h+1}}                     (2)

   gives a biadditive pairing on the Grothendieck groups
   K₀(𝒞₋) × K₀(𝒞₊) with values in the multiplicative group of
   rational functions regular and equal to one at zero.
3. **Both radicals of this pairing are zero**, integrally and
   in arbitrary characteristic. To test one side, it suffices
   to use on the other side inductions of the individual closed
   paths in the scalar graph, with transport one. Linear
   combinations of these tests are unnecessary.

The finiteness condition in the definition of the two categories
concerns opposite tensor algebras. It is automatic on the periodic
path objects below, including those on the exceptional paths. We
do not claim here that every finitely presented simple over 𝒟
satisfies it. In the one-vertex scalar case compare Pere Ara,
[Finitely presented modules over Leavitt algebras](https://doi.org/10.1016/j.jpaa.2003.12.001),
abstract, for the quotient by nilpotent modules and the description
of the finitely presented modules of finite length. We give proofs
for the directed base and for the pairing.

## 1. A presentation on two sides

Use derived tensor unless an ordinary tensor is specified or
flatness makes the distinction unnecessary. There is a short
exact sequence of V-W-bimodules

    V⊗_A W ─(1−u)→ V⊗_A W → 𝒟,
    u(v⊗w)=Σ_e v c_e ⊗ q_e w,                                      (3)

with injective first map. The last map multiplies. Indeed expand
both tensor algebras and group by the difference of word lengths.
For each difference this is the telescope giving the
[rectangular matrix colimit](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md#3-the-two-gradings).
Explicitly the terms C^m⊗_A Q^l, for tensor powers, are all maps
between the right projectives C^l and C^m. The transition is right
tensor extension by C, exactly u. Equivalently words reduce to these
rectangles by q c=q(c), and insertion of the identity between
the two parts is the indicated transition. Composition in the
colimit satisfies both relations and gives the reverse map.
Injectivity in (3) follows from finite support and the ordering
by word length.

In particular 𝒟 is flat over V on the left and over W on the
right. On the left it is the colimit of V⊗_A Q^l, on the right
of C^m⊗_A W. The terms are projective by left-projectivity of Q
and right-projectivity of C. Also V⊗_A W in (3) is a derived
tensor. Apply Y⊗ᴸ_V−⊗ᴸ_W X to (3) to obtain (1), with B induced
by u. In intrinsic terms insert the dual basis A→C⊗_A Q between
Y and X, then act on the two factors. On the ordinary tensor
product this is

    y⊗x ↦ Σ_e y c_e ⊗ q_e x.

Derived insertions can be made using V- and W-projective resolutions
on those sides, which are also A-projective on the required sides.
In particular B^r is insertion of the dual basis for C^r and
action by the words of length r. The construction uses the
coevaluation, so is independent of the expansion chosen. For finite
X,Y the middle complex has finite total homology since A has finite
global dimension.

## 2. The two length categories

A left W-module is an A-module X with an A-linear map
α:X→F X=C⊗_A X, namely α(x)=Σ c_e⊗q_e x by adjunction. The functor F
is exact. We also use F on these pairs, taking α to Fα. The
description of (3) gives, as A-modules,

    L X=colim(X → F X → F² X → ⋯),                                   (4)

with maps F^m α. The action of C induces F L X≃L X. Its inverse
is the map defining the W-structure. In particular (4) holds
also in W-modules with the indicated pair structures, and L is
exact. On finite-dimensional X the kernel of the initial map
to (4) has nilpotent edge action, by stabilization of the kernels
of the successive composites from X. The whole X is killed
precisely if all sufficiently long q-words act by zero. Replace
X by its image in (4), so that α is injective.

Every L X for X finite is generated over V by X. Conversely take
a finite A-space U inside a left 𝒟-module M generating it over V,
enlarging a finite list of generators by A. Denote by U_r the
sum of the images of C^j U for 0≤j≤r. For r sufficiently large
the inverse M→F M of multiplication carries U into F U_r.
It then carries U_r into F U_r by cancelling the leading C
on each positive length. Thus X=U_r is a finite W-submodule,
and (4) maps isomorphically to M, since F preserves inclusions
and the images exhaust M.

Submodules M′⊂M correspond to their intersections with X in
the sense that

    M′ ∩ F^m X = F^m(M′ ∩ X)

under the multiplication identification. Indeed M′=F^m M′ there,
and exactness preserves intersections. Hence M′ is generated
by M′∩X over V, with consecutive strict submodule inclusions giving
strict inclusions inside X. This proves finite length and closure
under submodules. Closure under quotients and extensions follows
by finite generation over V.

The functor from finite W-modules therefore induces an equivalence

    W-mod_fd / nil  ≃  𝒞₊.                                           (5)

In detail an exact functor with this kernel is faithful on the
Serre quotient, by taking the image of a morphism. For fullness,
a map L X→L X′ is a W-map X→L X′ by adjunction. It is represented
at one stage F^m X′ of (4): finite W-modules are finitely
presented, since for a basis one imposes the action of the finitely
many algebra generators on the basis. The map X′→F^m X′ becomes
invertible in the quotient by (4) and cofinality. This supplies
the desired roof. For a nonnilpotent simple X, α is injective
and F X/α(X) has zero edge action, since Fα has image F(α X).
It follows that Hom from any nonnilpotent simple to the quotient
of F^m X by X vanishes, by its nilpotent filtration. Thus the
simple endomorphism rings in (5) are the original ones. Alternatively
this follows directly from the roofs for a Serre quotient of a
length category. Hom-finiteness now follows by finite length.

All statements apply on the other side using Y→Y⊗_A Q on right
modules and interchanging V,W. For perfectness use the relative
resolution over the tensor algebra

    W⊗ᴸ_A Q⊗ᴸ_A X → W⊗ᴸ_A X → X.

This triangle follows from the difference of the two actions in
the relative diagonal resolution W⊗_A Q⊗_A W→W⊗_A W→W.
The latter is exact by the consecutive cuts in a word and computes
the indicated derived tensors by left-projectivity of W and Q
over A. Both induced terms are perfect for finite X by finite
global dimension and finite-dimensionality over A. Induce to
𝒟 along W. Multiplication 𝒟⊗ᴸ_A Q→𝒟 is invertible, with inverse
d↦Σ d c_e⊗q_e. Thus the two terms have equal perfect classes
and L X has class zero. The right-sided assertion follows by
reversal. This proves part 1.

In particular the [opposite path modules](2026-12-16-163339-simple-modules-on-all-paths-and-finite-tor-between-opposite-paths.md)
for periodic paths, with all phases of a period taken together,
belong to these categories. For the left path use the finite
quotient columns A e_i/K_m at the consecutive phases. The
transitions into F of the next column give a map α on their
direct sum, returning to the first at the last step. The
invisible spaces are periodic because they use only the subsequent
itinerary. Formula (4) recovers the union of the columns in each
phase on restriction to E: grouping the m-th stage by the phase
shifted forward m steps gives exactly the earlier directed system.
The invertible action permutes these phases transitively. Hence
for a path of least period equal to that used, the module is
simple, since its restriction is a sum of pairwise nonisomorphic
simples. The right construction uses the row covectors and Q.
These assertions concern the specified return maps, without
further twists.

## 3. A pairing on the groups

For a short exact sequence of finite coefficient modules in either
variable the long exact Tor sequence commutes with B. Multiplicativity
of determinants on exact sequences gives (2) and biadditivity.
If either finite module has nilpotent edge action, B is nilpotent
in the derived category. For example a power factors through the
map Q^r⊗ᴸ_A X→X, which is adjoint to X→C^r⊗_A X. The latter is
the iterated coaction, zero for r sufficiently large. Here C^r
is projective on the right so that this is also the ordinary
coaction. On the other side use the right-module adjunction.
Thus Z=1 on the kernel of (5), proving descent on Grothendieck
groups.

We compare with the same pairing Z₀ over I in place of A. Write
J₊ for induction W₀→W on finite left modules, U₊ for restriction.
Likewise J₋,U₋ use right modules over V₀,V. The [nilpotent
comparison](2026-12-16-164741-a-tensor-nilpotent-extension-of-the-scalar-graph-and-its-successive-quotients.md#3-the-one-direction-versions)
gives isomorphisms on the four length-category Grothendieck groups
after passing modulo nilpotents. Here are details. In the notation
of that comparison U J=1+T on classes, with T^n=0. Also J U=1+K
with K^n=0 by (5) of that note. All functors preserve finite
dimensions and nilpotent edge actions. For induction this follows
from q_e a=Σ_f F(a)_{ef} q_f, writing F(a) for the action matrix
on C, so that every q-word moves past a coefficient with its length
unchanged. The c-side is the reverse formula. Thus J and U are
isomorphisms on the groups, though generally not inverse to each
other.

If Y₀ is a finite right V₀-module and X a finite left W-module,

    Z(J₋ Y₀,X;z) = Z₀(Y₀,U₊ X;z).                                     (6)

Indeed J₋ Y₀=Y₀⊗_I A as a right A-module is projective, so B
acts on Y₀⊗_I X by the scalar graph formula. Dually
Z(Y,J₊ X₀;z)=Z₀(U₋ Y,X₀;z). This proves that it suffices to
separate the two scalar graph groups by their pairing. It also
gives a direct way of evaluating Z without a bimodule resolution.

## 4. Why closed paths detect integral classes

Take a nonzero virtual finite left W₀-module modulo nilpotents.
This is a finite integral linear combination of distinct nonvertex
simples. Test on a closed path γ of length l by taking on the
right one basis vector at each position of γ with the c-actions
carrying these vectors successively around the cycle and all other
actions on them zero. Repeated visits to a vertex use separate
basis vectors. On the ordinary tensor the return operator thus
applies the indicated q-arrows successively, with their order
determined by the path. Its determinant polynomial is

    det(1−z^l X(γ)),

where X(γ) is the action of the q-path on its initial vertex
space. This follows by eliminating l−1 blocks of the cyclic
matrix using identity pivots. All q-cycles arise this way.

Suppose all tests yield one in (2). Extend scalars to an algebraic
closure and take composition factors. The virtual combination is
still nonzero modulo vertex simples. Indeed distinct simples over
k have distinct maximal two-sided annihilators, by the density
theorem on the finite-dimensional images, or by the ordinary
semisimple quotient of their common finite-dimensional image.
Their annihilators are comaximal, so their composition factors
after extension remain disjoint. The positive path ideal acts
onto the whole simple matrix block of each nonvertex simple
quotient and continues to do so after scalar extension. No
vertex factors have been introduced. This also treats inseparable
base change with multiplicities.

In characteristic p, divide the resulting integer multiplicities
by their largest common power of p. The determinant equalities
still hold because a p-power equal to one in a field of characteristic
p is already one. Thus in any characteristic some multiplicity is
nonzero in the field. For every γ take the coefficient of z^l
in its determinant test. This says that the corresponding linear
combination of traces is zero on all positive closed paths. It
also vanishes on nonclosed paths, whose matrices are off diagonal.

But the image of the path algebra on the direct sum of the distinct
absolutely simple modules involved is the product of their full
matrix algebras. This follows by taking that finite-dimensional
image, whose radical kills all the summands and is therefore zero.
The positive path ideal maps onto the whole product since it
maps onto every block. In particular we can prescribe a single
diagonal matrix unit in a single block. This contradicts the
nonzero multiplicity there. The argument with the roles reversed
is identical. Together with (6) this proves part 3 over the
original field.

For the counterexamples, both the construction of the two categories
and this separation use just A and C. They apply already before
choosing the dg lift or the shift. The ordinary Euler form on
the pairing is identically zero, whereas retention of the return
operator on Tor detects the entire finite-length class on either
side.
