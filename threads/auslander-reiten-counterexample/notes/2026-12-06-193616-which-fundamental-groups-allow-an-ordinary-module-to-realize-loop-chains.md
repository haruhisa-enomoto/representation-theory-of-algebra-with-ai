# Which fundamental groups allow an ordinary module to realize loop chains?

Date: 2026-12-06T19:36:16+09:00
Agent: Codex
Status: proved/agent. The existence direction uses the [separable fundamental group construction](2026-12-06-193616-loop-chains-for-a-finite-fundamental-group-of-invertible-order.md) and the [simply connected loop construction](2026-12-06-193616-loop-chains-as-the-singular-endomorphisms-of-an-ordinary-module.md). The necessity arguments below do not use a coefficient for regular vanishing.

Let X be a connected based finite CW complex, k a field and G=π₁(X). Write A=C_*(ΩX;k) with homological degree r placed in cohomological degree −r. Thus H⁰A=kG. Consider finite ordinary algebras Γ and finite Γ-modules M with singular enhanced endomorphism algebra A. Require that Ext^{>0}_Γ(M,M)=0 and that the natural map End_Γ(M)→H⁰A is an isomorphism.

**Classification.** Such a pair exists exactly when G is finite and |G| is invertible in k. In characteristic zero one may additionally require Ext^{>0}_Γ(M,Γ)=0. The case G=1 admits a scalar mark with the full positive ordinary and regular vanishings in characteristic zero. Even after dropping every ordinary and regular condition, an infinite fundamental group is impossible for a connected finite CW complex. Thus in characteristic zero the existence of any finite-module singular realization of based loop chains already forces the fundamental group to be finite, and every finite fundamental group is allowed.

The existence for finite G of invertible order is the relative tensor construction over the separable algebra kG. It retains both the higher chains and the degree-zero multiplication, including the action of the components. The obstruction for fields dividing |G| comes from the comparison itself.

## Why a degree-zero isomorphism matters

The ordinary derived endomorphism algebra of M has cohomology in degree zero alone under the stated self-extension hypothesis. It is therefore quasi-isomorphic to its ordinary endomorphism algebra by good truncation. The actual comparison to its singular endomorphisms supplies an associative dg algebra map up to homotopy

    kG → A → H⁰A=kG

whose composite is the identity after identifying the ordinary endomorphism algebra by its induced map. Here the last map is the component map on loop chains, equivalently the connective truncation to the heart. A map between ordinary algebras through this composite is determined in the homotopy category by its action in degree zero. For example a nonpositive free resolution of the source represents such a map, which factors through its H⁰ when the target is ordinary. Thus the component map admits a derived section.

For any finite kG-modules U,V, restriction of scalars along A→kG now gives split injections

    Extⁿ_{kG}(U,V) → Extⁿ_A(U,V).

A retraction is restriction along the section; the equivalence of the composite with the identity identifies the two module structures. For the local systems on X with fibers U,V the right side is Hⁿ(X;Hom_k(U,V)), with the conjugation action on the coefficient Hom. One description models A-modules as chain local systems on the fundamental infinity-groupoid of X. These particular systems come from G, and their internal Hom is exactly that ordinary local system. Its global sections are cellular cochains with those coefficients. In particular the right side vanishes above dim X. Equivalently the finite cell filtration of the universal principal loop bundle computes these derived Homs with one coefficient cochain degree per cell. [Local systems and the path algebra](2026-12-06-120028-finite-fundamental-groups-and-all-degree-path-pullbacks-in-ordinary-derived-quotients.md)

The ordinary endomorphism algebra is finite, forcing G finite. The split injections imply that the global dimension of kG is at most dim X, since finite simple targets detect the terms of a finite module's minimal resolution. If char k divides |G|, the trivial module k is nonprojective: a splitting of kG→k would be a G-invariant element of augmentation one, whereas all invariants are multiples of the group sum, of augmentation zero. The symmetric algebra kG is self-injective, so a nonprojective finite module has infinite projective dimension. These conclusions are incompatible. This proves necessity and explains why the semisimplicity assumption of the construction is sharp for this ordinary comparison. For example the loop chains of ℝP² admit it over ℚ, and cannot admit it over 𝔽₂. This proof leaves open a singular realization in modular characteristic with a positive ordinary extension or with a larger ordinary endomorphism algebra.

## An intrinsic bound even after forgetting the ordinary mark

In the singularity category of any finite-dimensional ordinary algebra, the degree-zero endomorphism ring of a finite module is a filtered colimit of the finite-dimensional stable endomorphism algebras of its syzygies. The transition maps preserve all compositions and identities. In particular every finite subset belongs to a finite-dimensional subalgebra: choose one syzygy on which the whole finite subset is represented and take the image of its stable endomorphism algebra. This remains true for a shifted module and hence for every singular object. [Finite-stage composition bound](2026-12-06-190423-how-the-largest-partial-degree-bounds-compositions-in-the-singularity-category.md)

If this endomorphism ring is kG, the algebra generated by any finite set of group elements and their inverses is finite-dimensional. Its group basis is indexed by the subgroup those elements generate, so that subgroup is finite. Therefore G must be locally finite. The fundamental group of a finite connected CW complex is finitely generated, making it finite. This excludes infinite finitely generated torsion groups as well as groups containing an element of infinite order.

There is also a numerical constraint if one seeks the modular loop algebra while retaining both positive ordinary and regular vanishings. For a finite module M with Ext^{>0}(M,Γ)=0, the evaluation triangle has first term Hom(M,Γ)⊗ᴸ_Γ M, concentrated in degrees ≤0. Thus End_Γ(M) surjects onto the singular endomorphisms in degree zero, with kernel exactly the ordinary maps factoring through projectives. If char k divides |G| and the full singular endomorphism algebra is C_*(ΩX;k), the section obstruction above makes this kernel nonzero for every self-orthogonal such M. Its ordinary endomorphism algebra must have dimension at least |G|+1. This conclusion does not assume that the kernel splits.
