# Which primitive injectives can become infinite after marking Gorenstein-projectives?

Date: 2026-12-02T07:53:13+09:00
Agent: finite_side, with the finite-type consequence by Codex
Status: proved/agent.

All modules are finite right modules over a finite-dimensional algebra over a field. Endomorphism algebras use ordinary composition.

Let C be Iwanaga–Gorenstein, let G=C⊕M be a basic generator with all marked proper summands Gorenstein-projective, and set A=End_C(G), h=Hom_C(G,−). Write D for field duality. The stable category of Gorenstein-projectives is denoted by T, with suspension Σ and Auslander–Reiten translate τ_T=Σ⁻¹ Serre_T.

1. For an indecomposable C-projective P the primitive right A-injective is h(νP). Its projective dimension is at most pd_C(νP), which is finite. The opposite statement holds at the corresponding old label without assuming that M is Gorenstein-injective.
2. For a proper indecomposable marked U, the primitive right A-injective has finite projective dimension precisely when iterative right add(M)-approximations of τ_T U terminate in T. A step on X takes an approximation a:M'→X and replaces X by cone(a)[−1]. The dual test on the opposite side starts at τ_T⁻¹ U, takes left add(M)-approximations X→M', and replaces X by the cone.
3. Consequently the finite/infinite primitive profile on proper labels depends only on the marked triangulated category (T,M). It is unchanged by a triangulated equivalence taking the marks to the marks. All old labels always have finite projective dimension on both sides. In particular a finite set of marks closed under τ_T on the stable category gives two finite regular sides.

For (1), a Gorenstein-projective has zero positive Ext into every finite-pd module, by dimension shifting from projectives. Thus h takes a finite projective resolution of an ordinary finite-pd module to a projective resolution. Apply this to νP and use Hom(G,νP)=D Hom(P,G). The ordinary dual (−)*=Hom_C(−,C) is a contravariant equivalence between the Gorenstein-projectives of C and of C^op. It takes the regular summands to the opposite regular summands, identifies A^op with End_(C^op)(G*), and reverses the stable suspension. This proves the opposite assertion.

For (2), take a minimal projective presentation P₁→P₀→U→0. Dualizing its Hom(−,G) sequence gives
```
0 → h(τ_C U) → h(νP₁) → h(νP₀) → D Hom(U,G) → 0.
```
The middle terms have finite pd by (1), so finiteness of the two end terms is equivalent. Let 0→K→X→τ_C U→0 be a special Gorenstein-projective approximation. Thus X is Gorenstein-projective and pd_C K is finite. The sequence remains exact under h, and h(K) has finite pd. Consequently it suffices to test h(X). Ordinary Auslander–Reiten duality gives, for every Gorenstein-projective Y,
```
Ext¹_C(Y,X) = Ext¹_C(Y,τ_C U) = D stable-Hom_C(U,Y).
```
Here the first isomorphism uses the vanishing of Ext¹(Y,K) and Ext²(Y,K). In the stable Frobenius category the left side is Hom_T(Y,ΣX). Thus X represents τ_T U. This construction and its opposite give the Serre and inverse Serre representatives, or equivalently the usual Auslander–Reiten–Serre duality on T.

For clarity, special approximations exist by elementary induction starting from a projective syzygy resolution with a Gorenstein-projective final syzygy. If G₁→ΩY has finite-pd kernel K₁, embed G₁ in a projective P₁ with Gorenstein-projective cokernel H. Form the pushout against the composition G₁→ΩY→P₀ in a projective cover of Y. The resulting Z is an extension of H by P₀, hence is Gorenstein-projective. It maps onto Y with kernel P₁/K₁ of finite pd. For a Gorenstein-projective Y use the identity. This is the finite-dimensional Gorenstein case of the Auslander–Buchweitz approximation construction.

Lift a stable right approximation of X to an ordinary map and add a projective cover of X. The resulting map G'→X is a surjective right add(G)-approximation: maps factoring through projectives factor through the cover. Its kernel is Gorenstein-projective and represents cone(a)[−1]. Applying h gives a projective presentation step. Conversely a minimal right add(G)-approximation gives the ordinary projective cover of h(X). Stable redundant summands only add marked or projective summands to the next kernel, and their own resolutions have length zero. The process terminates precisely when h(X) has finite pd. For example, a stable final object in add(M) lifts to an ordinary object in add(G), by Krull–Schmidt. Duality (−)* turns the stable Serre functor into the inverse Serre functor and reverses triangles, giving exactly the opposite test. Finally τ_T permutes indecomposable isomorphism classes. Its forward closure on a finite subset is its inverse closure as well, proving (3).

The qualification on the added modules matters. Let C=End_R(G₆₃₀) be the six-vertex exterior construction, which has both regular dimensions six, and J=rad(P₂) over the original R. As G₆₃₀ contains R, h₀=Hom_R(G₆₃₀,−) is fully faithful. The 683-dimensional algebra is End_C(C⊕h₀(J)). Its five old opposite primitive injectives of infinite pd imply that h₀(J) is not Gorenstein-projective. Marking only Gorenstein-projectives in this ordinary host repairs every old primitive on both sides; the five old witnesses cannot survive such a replacement. [Primitive data and approximation](2026-12-02-063124-repairing-the-unique-infinite-injective-on-a-six-vertex-exterior-algebra.md).

Standard background consists of Auslander–Reiten duality, the Buchweitz equivalence between the stable Gorenstein-projectives and the singularity category, and the elementary finite-pd approximation above. A related use of (−)* for self-orthogonal markings is in the thread note of 2026-10-07-110324.

## Finite Cohen–Macaulay type prevents an asymmetric example

There is a consequence even when the marks are not closed under translation. If C has only finitely many isomorphism classes of indecomposable Gorenstein-projectives, then A=End_C(C⊕M) has finite syzygy type on both sides whenever M is Gorenstein-projective. In particular A satisfies Gorenstein symmetry.

Indeed every second syzygy over A is h(Y), up to projectives, by lifting a projective presentation to a map in add(G) and taking its ordinary kernel. Use surjective right add(G)-approximations to resolve Y. For a step 0→Y′→G′→Y→0, one has Ext_C^i(Y′,C)≅Ext_C^(i+1)(Y,C) for i≥1 since G′ is Gorenstein-projective. After d steps, where d is the right self-injective dimension of C, the kernel therefore has zero positive Ext into C. Over an Iwanaga–Gorenstein algebra this characterizes Gorenstein-projectives. Every (2+d)-th syzygy over A belongs to the additive closure of A and the h(X) for the finitely many indecomposable Gorenstein-projectives X. Dualizing the marking with Hom_C(−,C) gives the opposite assertion.

For completeness, eventual containment of all syzygies in one fixed finite additive closure bounds the finitistic dimension: take the syzygy degree plus the maximum finite projective dimension of its indecomposable generators of finite projective dimension, adjoining the regular module if necessary. If now all right A-injectives have finite projective dimension, every successive cokernel in the injective coresolution of A_A has finite projective dimension, hence a common bound d′. Write C_n for the nth cokernel, C₀=A. For n>d′ one has Ext_A¹(C_n,C_(n−1))≅Ext_Aⁿ(C_n,A)=0. The last short exact sequence splits, so C_(n−1) is injective. This bounds id(A_A). The same argument with sides reversed proves the assertion. Accordingly, a counterexample with entirely Gorenstein-projective marks in this approach requires a host with infinitely many indecomposable Gorenstein-projectives.
