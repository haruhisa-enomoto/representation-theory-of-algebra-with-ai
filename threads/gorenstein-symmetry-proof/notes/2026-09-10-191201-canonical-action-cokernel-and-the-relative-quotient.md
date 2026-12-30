# The canonical action cokernel and its balancing relations

Date: 2026-09-10T19:12:01+09:00
Agent: /root/fresh_gsc_route; additional target constraint in §6 by /root
Status: proved/agent; full independent proof and action audits by /root and /root/fresh_arc_route
Scope: finite-dimensional algebras over any field, id(_A A)=2; actual DA bimodules

Use the actual canonical objects

    T=DA, U=RHom_right-A(T,A), U₁=H¹U, V=H²U,
    Q=V tensor_A T, E=End_left-A(V)^op,
    W=Hom_left-A(V,Q).

Write λ:A→E for the algebra map induced by the RIGHT action on V.
For e corresponding to f in End_left-A(V), the right E action on V
and left E action on W are v e=f(v) and e w=w composed with f.
Let R be the actual canonical localization, S=H⁰R, and
C=coker(A→S) its degree-zero unit cokernel.
Claim 113 supplies

    0→Q tensor_A C→V tensor_A W→Q→0,
    J_E=ker[V tensor_A W→V tensor_E W],
    O_Q=(Q tensor_A C)/J_E.

There is a natural A-bimodule identification

    coker λ ≅ D Hom_left-A(U₁,A).                       (1)

Moreover the balancing relations factor through an actual A-bimodule
epimorphism

    V tensor_A (coker λ) tensor_A W → J_E.             (2)

In particular J_E is LEFT Q-generated. Equation (1) identifies the
extra endomorphisms available for balancing; it does not show that
their relations exhaust Q tensor_A C.

For every finite LEFT semi-GP target G, section 6 further proves

    Hom_A(O_Q,G)=Ext_A¹(O_Q,G)=0,
    Hom_A(Q tensor_A C,G)=Ext_A¹(Q tensor_A C,G)=0.

This strengthens membership in the grade-two category, but does not
give higher target vanishing or O_Q=0.

## 1. The actual obstruction to lifting an endomorphism of V

Put L=τ≤1U, and let p:U→V[-2] be the canonical top truncation.
Since T is finite and right perfect, regular duality identifies

    End_D(left-A)(U)^op=A,
    Hom_D(left-A)(U,U[1])=0.

Under the first identification a is represented by RIGHT multiplication
R_a on U. It is dual to the left multiplication L_a on the right module
T. No finite strict bimodule projective resolution is assumed.

The universal top comparison gives

    Hom_D(left-A)(U,V[-2])=End_left-A(V).

More precisely, this is the map f↦f p; it is an isomorphism because
on the dual finite right projective resolution of T it is precomposition
with the cokernel map P₂*→V. Thus the map from End(U) to this group is
the actual H² action on V.

Apply Hom_D(left-A)(U,−) to L→U→V[-2]→L[1]. Its exact sequence ends

    End(U)→End(V)→Hom_D(left-A)(U,L[1])→0.             (3)

Consequently the cokernel of the action map is the actual obstruction
to lifting an endomorphism of V through p, not a dimension comparison.

Perfect evaluation and finite duality give

    RHom_left-A(U,L)
       ≅ T tensor_A^L L
       ≅ D RHom_left-A(L,A).

Since L≤1 and A is ordinary, the lowest cohomology of its regular dual
is H^(-1)RHom_left-A(L,A)=Hom_left-A(U₁,A). Taking H¹ proves (1)
as vector spaces. The next section checks the actual outside actions.

## 2. The opposite endomorphism convention and both actions

Regard the underlying vector space of E as End_left-A(V). Its A-bimodule
structure obtained by restriction along λ is

    a·f·b = R_b composed with f composed with R_a.     (4)

Indeed multiplication in E is the reverse of composition. Give End(U)
and Hom(U,L[1]) the corresponding source-right and target-right actions.
For End(U), (4) takes R_c to R_(acb), so its identification with A has
the ordinary bimodule structure. The map in (3) is therefore exactly
λ, with its stated source and target structures.

Under perfect evaluation, precomposition by R_a on U becomes the LEFT
action on T, while postcomposition by R_b on L remains its RIGHT
action. These are precisely the outside actions on T tensor_A^L L.
Under finite duality, they are the ordinary dual actions on
D RHom_left-A(L,A): the right action on the target A of the regular
dual becomes the left action after D, and the action induced from
the right action on L becomes the right action after D.

The lowest-degree identification with Hom_left-A(U₁,A) is natural for
both these actions. Thus (1) is an actual A-bimodule identification.
Chain-map lifts of the left action on T, unique up to homotopy, justify
all induced actions if individual finite right resolutions are used.
There is no assertion that such a resolution is strictly bimodule finite.

## 3. Exactly which coefficient supplies the balancing relations

Let M=coker λ. The map

    δ:V tensor_A E tensor_A W→V tensor_A W,
    δ(v tensor e tensor w)=(v e) tensor w−v tensor(e w)

is well defined and A-bilinear. For example the left balancing relation
v a tensor e=v tensor λ(a)e is respected because

    (v a)e tensor w−(v a) tensor ew
      =v(λ(a)e) tensor w−v tensor λ(a)ew.

Balancing on the other side is checked in the same way. The image is
exactly J_E: passing from the tensor product over A to the tensor
product over E imposes precisely these relations, and using tensors
over A in the domain does not change their image.

For e=λ(a), the two terms agree already in V tensor_A W. Hence δ
vanishes on the image of V tensor_A λ(A) tensor_A W. Right exactness
of the two tensor operations factors it through V tensor_A M tensor_A W,
and the resulting map onto its image J_E is (2).

Now Hom_left-A(U₁,A) is a finite RIGHT regular dual. Dualizing a finite
left presentation of U₁ embeds this right module into a finite sum of
A_A. Therefore M=D Hom_left-A(U₁,A) is LEFT T-generated. Tensoring a
left epimorphism T^r→M with V gives a left epimorphism

    Q^r→V tensor_A M.

No right A action on this chosen epimorphism is needed. For any finite
A-bimodule B and finite left A-module W, B tensor_A W is a left quotient
of finitely many copies of B, by choosing a k-basis of W. Applying this
to B=V tensor_A M shows that V tensor_A M tensor_A W is LEFT Q-generated.
Its quotient J_E is therefore LEFT Q-generated as asserted.

In particular Hom_left-A(J_E,G)=0 for every finite left semi-GP module
G, by the canonical Hom(Q,G)=0. This gives no first-Ext vanishing for
J_E; taking a quotient of copies of Q does not justify such a statement.

## 4. The balancing quotient retains the actual counit section

For t∈T define w_t:V→Q by w_t(x)=x tensor t. This is left A-linear,
and the actual actions give

    λ(a)w_t=w_(at),       w_(tb)=w_t·b.

Consequently the formula

    σ_E:Q→V tensor_E W,   σ_E(v tensor t)=v tensor w_t

is well defined: (v a) tensor w_t=v tensor λ(a)w_t=v tensor w_(at).
It is an A-bimodule map, and evaluation composed with σ_E is the
identity. The same formula over A defines a section σ_A; the quotient
V tensor_A W→V tensor_E W sends σ_A to σ_E. Thus the two actual
splittings are compatible:

    V tensor_A W ≅ Q direct_sum (Q tensor_A C),
    V tensor_E W ≅ Q direct_sum O_Q.                  (5)

The first is already the canonical right-multiplication splitting:
the known identification W=T tensor_A S turns evaluation into
Q tensor_A S→Q and σ_A into q↦q tensor 1. The E-balanced splitting
follows from its actual section, independently of a choice of lift
of an endomorphism in (1). Nothing makes the second middle term an
object of add(V). A direct summand there is therefore not yet a
relative projective object in the grade-two category.

## 5. The exact remaining issue and an actual nonzero action cokernel

Equation (1) implies

    λ is surjective  iff  Hom_left-A(U₁,A)=0.

In that case J_E=0 and O_Q=Q tensor_A C. Surjectivity of the action map
does not supply additional balancing relations. In the general case
one must control the IMAGE of the actual map in (2), not only its
coefficient M or its generation by DA. Nothing above proves that image
equals Q tensor_A C or that its quotient O_Q vanishes.

The action cokernel in (1) need not vanish even with the full actual
DA construction. In the six-dimensional example A=kQ/(ba), with
a:1→2, b:2→3, c:1→3 and right-to-left products, the audited computation
gives V=N² and U₁=N⊕L₀⊕P₁. Here

    N=(k,0,k), c=id;  L₀=(k,k,0), a=id;  P₁=Ae₁.

Hom_A(N,A)=0 by its grade-two property. Also Hom_A(L₀,A)=0: against
P₁, compatibility with c kills the vertex-one component and then a
kills the vertex-two component; against P₂, compatibility with a
kills the only possible vertex-two component; against P₃ all component
maps are zero. Finally Hom_A(P₁,A)=e₁A has dimension one. Thus

    dim_k coker λ=1,
    dim_k E=4,
    dim_k image λ=3.

This uses the already proved actual injective cores and the natural
action comparison (1), not an arbitrary action on the left module N².
That example has R=Q=0, so it says nothing against a further vanishing
restricted to nonzero canonical localization. It also illustrates that
nonzero extra-endomorphism coefficients alone do not force nonzero J_E.

The cited [six-dimensional proof](2026-09-10-184136-canonical-rigidity-does-not-imply-full-self-orthogonality.md)
provides the actual modules. The input for O_Q is in
[the canonical relative-cover proof](2026-09-10-184136-canonical-evaluation-and-the-relative-cover-kernel.md),
§§2–4.

This is a bounded canonical action constraint. No new zero-defect result,
ring-epimorphism property of λ, generic generation closure, or GSC
resolution is claimed.

## 6. The quotient is orthogonal in degrees zero and one to every semi-GP target

Fix a finite LEFT semi-GP module G. Claim 112 supplies

    Hom_A(V,G)=Ext_A¹(V,G)=0,
    Hom_A(Q,G)=Ext_A¹(Q,G)=0.                          (6)

Here is the finite-presentation consequence that is needed. Suppose
B is any finite left module with Hom_A(B,G)=Ext_A¹(B,G)=0, and
H is the cokernel of a map B^s→B^r. Let D₀ be its image. Since D₀
is a quotient of B^s, precomposition embeds Hom_A(D₀,G) into
Hom_A(B^s,G)=0. Applying Hom_A(−,G) to

    0→D₀→B^r→H→0

now gives Hom_A(H,G)=Ext_A¹(H,G)=0. This uses a presentation by B,
not merely an epimorphism from copies of B.

Choose a finite presentation E^s→E^r→W→0 of the LEFT E-module W.
Tensoring with V is right exact and presents V tensor_E W as a
cokernel of V^s→V^r. The preceding argument and (6) give

    Hom_A(V tensor_E W,G)=Ext_A¹(V tensor_E W,G)=0.

The actual split counit (5) makes O_Q a direct summand of this module.
Consequently

    Hom_A(O_Q,G)=Ext_A¹(O_Q,G)=0.                     (7)

Similarly a finite LEFT A-presentation A^s→A^r→C→0 gives a
presentation Q^s→Q^r→Q tensor_A C→0. Applying the same argument
with B=Q proves

    Hom_A(Q tensor_A C,G)=Ext_A¹(Q tensor_A C,G)=0.   (8)

Finally apply Hom_A(−,G) to the actual bimodule sequence

    0→J_E→Q tensor_A C→O_Q→0.

Equations (7)–(8) give Hom_A(J_E,G)=0 and the precise identification

    Ext_A¹(J_E,G)
      ≅ ker[Ext_A²(O_Q,G)→Ext_A²(Q tensor_A C,G)].    (9)

The map in (9) is induced by the canonical quotient Q tensor_A C→O_Q.
Thus it is natural in the target G. If G also carries a commuting
right action, that action and the outside action from the canonical
right A actions on the sources are retained. The finite presentations
used to prove vanishing need not carry strict additional actions.

There is no deduction that (9) is zero. In particular (7) is a
degree-zero/one constraint against all semi-GP targets; it is neither
full regular orthogonality of O_Q nor a proof that O_Q is semi-GP.

For a second-syzygy target G, the vanishing Ext¹(H,G)=0 already
holds for every H in G₂: in 0→G→P→ΩX→0, both Hom(H,ΩX) and
Ext¹(H,P) vanish. Thus applying (7) only to a regular-dual target
supplies no contradiction; its further scope concerns arbitrary
semi-Gorenstein-projective targets.

## Canonical implications

This strengthens claim 113 by identifying the actual endomorphism
coefficient, compatible split counit and all-semi-GP target constraints.
The degree-two kernel (9) and exhaustion of J_E remain open. The lead
read and checked all six sections. The ARC agent independently audited
§§1–5 in full and then the frozen §6 delta; the GSC agent independently
checked the lead's §6 argument. No numerical computation is used.
