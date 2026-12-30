# Both approximations to a hull from one module category

Date: 2026-12-29T08:14:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the assumptions of the [finite-count theorem](2026-12-29-080151-one-finite-count-gives-the-hull-preserving-bijection.md).
Let T=add t be finite and closed under deflation targets.
Let B=H(T)=S(T) be its hull, choose a projective p deflating
onto t, write D for Artin duality and set

    W = D C(p,−)|T,        V = {}^⊥W in mod T.

Here mod T denotes finite contravariant modules, the perpendicular
uses Hom and hₐ=T(−,a).

**Lemma.** B is contravariantly finite. If V is covariantly finite,
so is B. The same holds for the hypothesis on V taken in
mod(T/[Q(0)]), even after reduction to the residue algebra
and the central socle of W over a local base. This is the direction
of the [finite algebra
criterion](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
needed for counting.

For any map f:a→b in T put M_f=coker h(f). Membership in V means
C(p,f) is onto, equivalently f is a deflation by lifting a projective
deflation onto b and cancelling. In this case write

    X_f ─i_f→ a ─f→ b,            δ_f ∈ 𝔼(b,X_f).

Then X_f belongs to B, and all of B arises this way by the two
closures. A module map M_f→M_g lifts to a square on presentations
by projectivity and hence to a morphism of conflations if both maps
are deflations. On the subfunctors

    M_f ⊆ 𝔼(−,X_f)|T,         [v] ↦ v^*δ_f

it acts by pushforward on first terms.

## Right approximations

Fix Y and choose z with τz representing Y modulo injectives. There
is an identification natural in these diagrams

    C(X_f,Y) / im C(i_f,Y)
        ≅ D coker C(z,f)
        ≅ Hom(M_f, D C(z,−)|T).

Indeed the cokernel is the kernel of 𝔼(z,i_f). Apply AR duality
and note that maps into injectives extend along i_f. The second
isomorphism uses the presentation. Take the V-radical of the
last target, the sum of all images from V, which belongs to V
by finite length and quotient closure. Present it as M_g.
The inclusion thus gives a fixed map X_g→Y. For each map X_f→Y
factor the corresponding module map through this inclusion and
lift M_f→M_g as above. The difference factors through i_f, so
appending a right T-approximation of Y suffices.

## Left approximations

Fix Y and take a left T-approximation q:Y→a. Choose d:a→b in T
with dq=0 through which all maps from a into T killing q factor.
For both choices take generators of finite-length modules of maps
to t. Under the hypothesis take a left V-approximation

    M_d ⊕ h_t → M_f.

We claim that every map Y→X with X in B factors through add(t,X_f).
This suffices by Hom-finiteness.

Write X=X_g with g:c→e in T. For s:Y→X write i_g s=u q and
g u=v d. The square (u,v) induces M_d→M_g. Together with an
epimorphism h_t^m→M_g this gives a surjection

    M_d ⊕ h_t^m → M_g.

It factors through M_f^l for some l by the approximation. Lift
M_d→M_f^l to a square (u₀,v₀) and M_f^l→M_g to a morphism of
conflations (j,u₁,v₁). As f^l u₀ q=0 there is s₀:Y→X_f^l with
i_f^l s₀=u₀ q. Equality on cokernels and then weak exactness give

    v−v₁v₀ = g w,           u−u₁u₀−w d = i_g h.

Hence i_g(s−j s₀−h q)=0.

**Every map killed by i_g factors through j.** Indeed M_f^l→M_g
is onto. Evaluating at e and lifting [1_e] gives an extension
η in 𝔼(e,X_f^l) with j_*η=δ_g. Realize η with middle L.
The pushout construction of Nakaoka–Palu, lines 1683–1775
along j gives a conflation

    X_f^l → X ⊕ L → c

whose components at X are j and i_g up to signs. Apply weak
exactness to the column with first entry s−j s₀−h q and second
entry zero. This proves the claim even for a nonmonic inflation.
This half of the argument uses no AR duality.

## Two elementary changes of algebra

Here are direct proofs for the reductions needed above. A torsion
class is covariantly finite exactly when it is Fac G, the quotients
of sums of one module G. For necessity approximate the regular
module. Conversely for a projective presentation P₁→P₀→M→0 take
a left add G-approximation P₀→G′ and use M→coker(P₁→G′).
This works by lifting from P₀ to a sum of G.

**Removing Z=Q(0).** W vanishes on Z. Write π for quotienting
a module by its trace from the representables on Z, so that
M belongs to V exactly when πM belongs to the perpendicular in
mod(T/[Z]). Suppose the latter is Fac G. Take a presentation
P₁ ─d→ P₀ of G as a T-module. Take a left approximation
u:P₁→P_Z by representables on Z. Put G′=coker(d,u), using
the column. Then πG′=G and every map G→πM lifts to G′→M.
Indeed lift first on P₀. Its composite with d lands in the
trace and thus factors through u by projectivity of P₁.
Consequently G′ and the representables on Z generate V under
quotients of sums.

**The central radical.** Now let A be the algebra after removing Z,
over a local Artinian ring with maximal ideal m. Write A₀=A/mA.
For a finite module M put M₀=M/mM. Then

    Hom_A(M,W)=0   iff   Hom_{A₀}(M₀,W[m])=0

by taking the socle over the base ring. Suppose the perpendicular
over A₀ is covariantly finite. The target G of a minimal left
approximation of the regular A₀-module generates it under
quotients of sums and is Ext-projective in it. Indeed lift
the approximation along any extension ending at G and use
minimality.

Take a minimal projective presentation d:P₁→P₀ of G.
For every N in the perpendicular, Hom(d,N) is onto. Given
v:P₁→N, reduce modulo v(ker d). The resulting map descends
to im d and extends across P₀ by Ext-projectivity, since
N/v(ker d) is still in the class. Lift the extension to N
and subtract its composite with d. The new image lies in
v(ker d), contained in rad(im v) by minimality. Iterate until
the error vanishes.

Lift d arbitrarily between the lifted projectives over A,
with cokernel G′. For every M in the perpendicular upstairs,
every map G→M₀ lifts to G′→M. Indeed mM has a filtration by
the successive central layers, each a quotient of a sum of M₀
by centrality. Evaluation of the lifted differential into
mM is therefore surjective by the preceding paragraph and
projectivity of the terms. Lift first on the degree-zero
projective and correct the error on the other term using
this surjectivity. Now G′ itself belongs to the perpendicular
and generates it under quotients of sums by Nakayama's lemma.

Thus the entire approximation implication from the residue
test to the hull uses only ordinary module presentations
and the extriangulated arguments above.
