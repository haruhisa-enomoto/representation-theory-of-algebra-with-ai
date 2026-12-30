# Building the approximation problem into the algebra without a new vertex

Date: 2026-12-24T04:18:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Γ be a finite-dimensional algebra over a field k of finite
global dimension g, and L a finite left Γ-module. Let D be k-duality.
Use the split extensions

    E=Γ[ε]/(ε²),           A=Γ⋉(Γε ⊕ M),         M=L⊗ₖ DL.

The entire ideal Γε⊕M is square zero. Thus A also has the form
E⋉M, with ε acting trivially on M. Use L as an E-module with ε=0.
Put

    W=thick(E⊕DE⊕L),       V=thick(A⊕DA)

on finite left modules. On the right use the dual classes, replacing
L by DL. Let r be restriction to E, i inflation from E, and set

    J=A⊗_E−,              U=E⊗_A−.

Use tensors on the other side for right modules.

## 1. Statements

There are inverse equivalences induced by i and r

    T=Dᵇ(E-mod)/thick(W)  ≃  Δ_A=Dᵇ(A-mod)/thick(V).                  (1)

In particular V=r⁻¹W and all approximation questions decided by
the Hom spaces of these quotients transfer. On modules inflated
from Γ the Hom spaces are orbit sums with respect to [1] on
C=Dᵇ(Γ-mod)/thick(L). More precisely, writing X,Y also for the
inflations,

    Hom_{Δ_A}(X,Y) ≅ ⊕_{j∈ℤ} Hom_C(X,Y[j]).                           (2)

On both sides J and U transport the following pairs of cones
isomorphically, intertwining minimal syzygy. As in the
[invertibility theorem](2026-12-24-032113-when-the-limit-detects-failed-approximation-syzygy-is-invertible.md), B(C₀,W) denotes the
cone of reduced outgoing profiles in the pointwise closed cone on
a class C₀ with all Ext¹ sizes into W zero.

    B(all E-modules,W)   ≃   B(all A-modules,V),
    B(W,W)               ≃   B(V,V).                                  (3)

Here the approximating modules are finite. On actual projective-free
modules J and U are inverse up to isomorphism between finite
members of the Ext¹ left orthogonal of W and finite
Gorenstein-projectives over A with no projective summands, including
zero on both sides. This assertion is about isomorphism classes,
with the stable equivalence also following from (1).

The number of simples is that of Γ. The Loewy length is at most
twice that of Γ, and all four finitistic dimensions are ≤g. For
the last assertion, for any left A-module of finite projective
dimension take a bounded minimal projective resolution P and put
C₀=Γ⊗_A P. The reduction sequence has form

    (1 ⊕ M⊗ᴸ_Γ−) C₀ → P|_Γ → C₀ → .

If the least nonzero cohomological degree of C₀ were j<0, the first
term would have zero cohomology in degree j by the triangle. This
contradicts the identity summand. Thus C₀ is a minimal resolution
of a Γ-module or zero. The reduction preserves minimality and
detects the zero terms, proving the bound even for infinite modules.
The proof on the right is identical. The radical bound follows
because a nonzero radical word can use the new ideal at most once.

## 2. The quotient

Use the [adjunction calculation](2026-12-24-025337-forcing-an-adjunction-to-be-an-equivalence-computes-the-quotient-by-projectives-and-injectives.md) with
F=1⊕H, G=1⊕K where

    H X=L⊗ₖ(DL⊗ᴸ_Γ X),          K X=L⊗ₖ RHom_Γ(L,X).

All values of H and K are in thick(L), which is stable under F,G.
Modulo this subcategory both the unit and counit are invertible.
Conversely the counit FG X→X has the identity as first component,
so its cone has H X[1] as a summand. At X=Γ this generates L,
including the trivial case L=0. Thus the graded quotient is C,
and F there is naturally the identity. This proves (2). In
particular inflated L is killed, and belongs to V by the
[ordinary kernel assertion](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md).

Restriction of A gives E plus copies of L, and restriction of DA
gives DE plus copies of L. In the other direction iE belongs to V
by 0→M→A→iE→0, and iDE by the dual sequence on the right. Thus
i and r descend and r i=1. The same adjunction calculation for E,
where F=1, gives (2) on T as well. In detail its graded quotient
before killing L is Dᵇ(Γ-mod), the internal shifts correspond to
[1], and killing all translates of L gives C. Use Section 4 of
that calculation to forget the grading, with the additional killed
object L.

For completeness i realizes the comparison of these Hom spaces.
The orbit sums between Γ-inflations are generated under composition
and addition by the arrows of C and the connecting isomorphisms
and their inverses from derived induction. For the latter project
the A induction sequence onto the E sequence along M. In Δ_A the
kernel M⊗ᴸ_Γ X is zero and the connecting isomorphism after projection
is the one for E. Hence i is full between these generators, as well
as faithful by r i=1. Both categories are generated under triangles
by the inflated Γ-objects, by the square-zero filtrations. Long
exact sequences and lifting of cones give (1). Applying the ordinary
kernel assertion again gives V=r⁻¹W.

## 3. Reduction of a complete resolution

Work over k or in a [matrix rank quotient](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md#2-the-coefficient-category)
𝒱. In the latter case use projectives with coefficients there.
Vanishing of Hom into a finite test N on a complex means acyclicity
of the componentwise dual of the tensor complex with DN. It implies
acyclicity of external Hom into N⊗ₖ Z for every coefficient object
Z, by tensor-Hom adjunction and splitting in 𝒱. All maps on
ordinary profiles induced by J,U are continuous linear. For U use
the adjunction with i, and for J the one with r. Both are defined
on actual modules by cokernels of finite matrices, so the same
formulas hold in 𝒱.

Take a minimal complete complex P over A exact on Hom into V.
By the [orbit realization](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md) this is available for
each point of the first A-cone of (3), with all cycle profiles
on its orbit. If we start from the second cone, we may require
all the cycle profiles and approximating families on that orbit
to come from V. Use the two-sided orbit given by the invertibility
theorem. Write Y=coker(P^{−1}→P⁰).

Then Q=E⊗_A P is minimal and acyclic, since iDE∈V. Hom from Q
into W is acyclic by the same adjunction and iW⊆V. Put X=U Y,
the corresponding cokernel on Q. We have

    0 → M⊗_E X → rY → X → 0.                                         (4)

Indeed the short exact sequence of complexes with terms
M⊗_E Q → rP → Q is exact on cokernels in the indicated degree
by acyclicity of Q. The first term in (4) is L tensored with a
coefficient object, so (4) splits over E by vanishing of Ext¹
from X into L with coefficients. A section into rY induces
J X→Y. On the quotient by M it is the identity and on M-parts
it is the first map of (4). Thus it is an isomorphism.

Conversely take Q minimal and acyclic over E with Hom into W
acyclic. Then P=J Q is acyclic since M⊗_E Q=L⊗ₖ(DL⊗_E Q) is,
and is minimal by the radical formula. Its Hom into V is acyclic
by rV⊆W. The cokernel is J X and U J is the identity. These
constructions commute with passing to the next cokernel so give
the comparison of syzygies. Over k apply the
[finite-value theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md) to pass between actual
projective-free orthogonals and minimal complexes. Over 𝒱 the
resulting cokernel sizes are reduced by minimality and Ext
vanishing. Indeed a projection to a projective extends from its
embedding into the next projective, so has image in the radical,
the same test as in the invertibility theorem. This proves the
first line of (3) including both inverses.

## 4. The approximating classes

For an actual X∈W one has r J X=X⊕(M⊗_E X) in W. Thus J takes
W to V. To see the reverse assertion on limits, take Y in the
coefficient category as above, represented by Y_i∈V. In (4) we
have rY≅X⊕(L⊗ₖ Z) for some Z represented by finite spaces Z_i.
We can remove this summand on approximants at negligible cost.

Indeed for any fixed finite module L, a map L⊗ₖ Z→rY in 𝒱 is
represented by module maps L⊗ₖ Z_i→rY_i. Use the ordinary tensor
adjunction and the internal Hom from the fixed finite L, which
is a kernel of a fixed finite matrix. Dually a map to L⊗ₖ Z
lifts in the same manner. For lifts of the two splitting maps
the composite differs from the identity by negligible rank.
Restrict its source to L⊗ₖ Z_i' with Z_i' of negligible codimension
in Z_i so that it agrees with the identity there. Take the common
kernel on Z_i for a basis of L. Project along a complement in the
second map. This gives a genuine split summand L⊗ₖ Z_i' of rY_i.
The remaining summands lie in W and represent X. Hence the second
line of (3) holds as well. Switching sides only interchanges L
and DL in all arguments.
