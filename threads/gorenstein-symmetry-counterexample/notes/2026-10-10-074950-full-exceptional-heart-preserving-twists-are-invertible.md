# A full exceptional-heart-preserving ordinary twist is invertible

Date: 2026-10-10T07:49:50+09:00
Agent: /root/adjoint_construction; recorded by /root.
Status: `proved/agent`; not independently audited or owner-checked.
Field: Q. No new computation or classification of all endomorphisms.

Let A be the fixed rational A25, B=thick(E,F,G), P=B^perp, and l⊣j⊣r.
For any unital algebra endomorphism rho:A→A, assume

    Res_rho(B) ⊆ B.                                      (1)

Then rho is an automorphism, Res_rho(B)=B, and its induced phantom
return U=l Res_rho j is an autoequivalence. In particular no singular
ordinary restriction twist preserving the full exceptional heart can
supply a nonzero killed phantom object. The proof permits arbitrary
idempotent images; vertex preservation is a conclusion after inner
conjugation, not an initial assumption.

## 1. The exact source and ordinary-heart input

The actual source is Liu–Shen arXiv:2609.27191v1, local
`references/items/arxiv/2609.27191v1/source/draft5.tex`, lines167–298.
The durable matrix/convention locator is
`results/gorenstein-symmetry-counterexample/liu-shen-phantom-seed-maps.md`,
with standalone source-faithful program
`experiments/gorenstein-symmetry-counterexample/check_liu_shen_phantom_seed_maps.py`.
We use paper-left column matrices and

    dim E=(3,2,1), dim F=(1,1,1), dim G=(1,2,4).

Canonical claim69 identifies the ordinary modules in B exactly as
add(E,F,G). Restriction of scalars is exact and preserves the underlying
vector space, so(1) implies that each Res_rho(T), T=E,F,G, belongs to
this ordinary additive category, with unchanged total dimension.

## 2. G forces the vertex idempotents to be fixed up to inner conjugacy

The total dimensions of E,F,G are6,3,7. The only nonnegative integral
solution of 6a+3b+7c=7 is (a,b,c)=(0,0,1). Therefore

    Res_rho(G) ≅ G.                                      (2)

Put f_i=rho(e_i). By(2), all three idempotents f_i act nontrivially on G,
so none is zero. A nonzero idempotent cannot belong to rad A. Their
images in A/rad A=k³ are three nonzero orthogonal idempotents summing
to1; hence they are the three primitive idempotents in some order.
Write f_i≡e_sigma(i) modulo rad A.

This complete set is simultaneously conjugate to the standard one.
Indeed u=sum_i f_i e_sigma(i) is congruent to1 modulo rad A, hence a
unit, and f_i u=u e_sigma(i). Thus u^-1 f_i u=e_sigma(i).

Conjugation preserves ranks on G. By(2), rank(f_i|G)=dim G_i, whereas
rank(e_sigma(i)|G)=dim G_sigma(i). The entries1,2,4 are pairwise distinct,
so sigma is the identity. Replacing rho by its inner conjugate therefore
makes rho(e_i)=e_i. This changes restriction only by a natural isomorphism.

## 3. The ordinary exceptional modules are now fixed individually

For a vertex-preserving rho, restriction preserves dimension vectors.
The three dimension columns E,F,G have determinant1, so the decomposition
of each of these columns as a nonnegative integral combination of them is
unique. Condition(1) consequently gives

    Res_rho(E)≅E, Res_rho(F)≅F, Res_rho(G)≅G.             (3)

The isomorphisms in(3) are sufficient; no choice of bases making rho act
pointwise identically on these modules is assumed.

## 4. E and G detect both arrow spaces faithfully

Let U=span(a1,a2,a3,a4)=e2Ae1 and V=span(b1,...,b5)=e3Ae2.
Because rho fixes vertices, it maps each of these spaces to itself.

For z=sum c_i a_i, the action on E is

    [ −2c4       c1+c2     0 ]
    [ −c1−2c2      0      2c4 ].

If z acts as zero, c1=c2=c4=0. The remaining a3 acts nontrivially on
G, with matrix (0,−1)^t. Hence the combined action of U on E⊕G is faithful.

The action of V on G alone is faithful. For z=sum d_j b_j, its matrix is

    [    0       2d1+d2 ]
    [  d1+d2      d3−d4 ]
    [    d2      d3−2d4 ]
    [  d3−d4       −2d5 ].

Vanishing of this matrix first gives d2=d1=d5=0, and then d3=d4=0.

If z∈ker(rho|U), its action on both restricted E and restricted G is
zero. By(3) it acts as zero on E and G themselves, hence z=0. Similarly
ker(rho|V)=0 by G. Both finite-dimensional arrow maps are invertible.
Thus the image of rho contains all arrows and all vertex idempotents,
which generate A. It is surjective and therefore an automorphism.

This proof does not claim E⊕F⊕G is a faithful A-module: the combined
length-two action has a nonzero annihilator. Faithfulness on rad/rad²
is the exact property used, and it suffices to force the algebra map
invertible.

## 5. Actual ordinary bimodule and complete shortcut scope

The tested bimodule is N={}_rho A, with ordinary right multiplication
and left action a·n=rho(a)n. Its tensor functor is exactly Res_rho.
After the conclusion above, N is an invertible bimodule. The equivalence
Res_rho sends B onto B by(3), and therefore sends P=B^perp onto itself.
Consequently l Res_rho j is its restricted equivalence on P; its actual
right adjoint is the inverse equivalence. Neither has a nonzero mortal
object.

For the ordinary shortcut use F=D_k N. Its two actual evaluation maps

    N⊗_A^L DN → DA,         DN⊗_A^L N → DA

are isomorphisms for this invertible N. In the first order the map is
D rho after the standard twisted identification; invertibility of rho
makes it an isomorphism. The second order is the analogous inverse-twist
evaluation. These vanishings do NOT remove the other complete forward
seed contribution from the two-evaluation cone on B. The full claim67
interface still retains that term and the fixed nonzero reverse category
r S^-1(B).

The reverse seed survives because U^R is an equivalence. Hence the left
regular dimension is infinite. The complete whole-mirror bounded-mortality
transfer applies with both kernel filtrations zero and forces the right
regular dimension infinite too. This is not a claim that vanishing of the
two kernel defects makes the entire forward seed vanish.

## 6. Remaining changed construction

The theorem closes only ordinary restriction twists satisfying(1),
including the proposed full-heart-preserving singular mechanism. A
noninvertible ordinary bimodule may preserve B without being a rank-one
regular restriction twist, and a singular endomorphism need not preserve
B. Neither family is classified here. A positive construction must change
one of those hypotheses rather than seek a singular rho within(1).

## Canonical implications

Claim69 excludes every singular ordinary restriction twist preserving the full exceptional block, without a vertex-preservation hypothesis. This does not classify matrix-valued actions or arbitrary bimodules preserving that block.
