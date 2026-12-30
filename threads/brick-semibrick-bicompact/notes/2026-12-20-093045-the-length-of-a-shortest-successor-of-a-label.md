# A bound on the size of a shortest successor at each label

Date: 2026-12-20T09:30:45+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Dual direction of 2026-12-20-092638-a-bound-at-the-first-change-of-sign-of-a-label.md, using both a finite tilted heart and the largest stage of a label. Uses 2026-12-15-235429, 2026-12-16-032436, 2026-12-20-050045 and 2026-12-20-051413. No assumption on escape.

Use the notation of 2026-12-20-074803 for the minimum model. For a positive label P write d(P)=dimₖ P and p(P)=θ[P]. Let D(P) be the least dimension of a positive label surjecting properly onto P. For a negative label use the dual definition, and use absolute weights. These successors exist. For S=S(P) the largest stage admitting P, write C_S=(dimₖ e_i S e_j) in the old coordinates, b_L(S)=−θᵀC_S 1 and q(S)=θᵀ C_S θ.

For all sufficiently long positive labels one has

    p(P) D(P) ≤ 2 p(P) d(P) + 2 b_L(S).                              (1)

On the negative side replace b_L by b_R(S)=1ᵀ C_S θ. Thus on either side limsup p(P)D(P)≤4b as d(P)→∞, with b the common limiting regular weight. In particular at b=0 the products tend uniformly to zero. Together with 2026-12-20-092638-a-bound-at-the-first-change-of-sign-of-a-label.md, this implies that on the moving list at parameter r of 074803,

    max{p(P)/√r, √r d(P)} ≤ 2√b + o(1)

uniformly as r→0. Indeed p(P)/D(P)≤r≤W(P)/d(P), where W(P) is the least weight of a predecessor, and every nonzero proper quotient of a positive P has a positive label quotient of weight at least W(P). Thus r≤r⁺(P). Dualize for negative labels.

## A second heart

Fix P sufficiently long. Take

    p(P)/D(P) < r < p(P)/d(P).

Put w=θ−r 1. We first prove a joint epimorphism assertion at all rational weights g/s sufficiently close to w, with s>0 and g integral. Put V_g equal to the ordinary torsion class given by strict positivity on nonzero quotients. Thus P∈V_g, and V_g⊆t. For every Y∈V_g,

    θ[Y] ≥ hom_B(Y,P) p(P).                                       (2)

Choose a functorially finite class D from a full lower chamber with normalized weight u strictly below θ and sufficiently close to θ. Put E=D^⊥. Work in the finite tilted heart H=E[1]*D. Choose u strictly above g/s coordinatewise, so V_g⊆D. Moreover we require all E-modules of ordinary dimension <D(P) to belong to f. This follows by taking u sufficiently close since each bounded-dimensional t-submodule lies in D by strict positivity on all its nonzero quotients. Finally with r′=‖θ−u‖∞ require r′ so small that

    p(P) < (r−r′)D(P).

In H let V be the torsion class of objects positive on each nonzero H-quotient for the weight g/s evaluated on the ordinary signed class. Every E[1] belongs to V: the weight is strictly positive there by the choice of u, and these objects form a torsion class in H. Every Y∈V_g belongs to V too. Indeed the ordinary zeroth cohomology of an H-quotient of Y is an ordinary quotient of Y, and its remaining part lies in E[1].

We claim P is a positive relative simple of V in H. A nonzero H-subobject L⊆P lies in D. Its ordinary image is P by the original positive-label test, and its ordinary kernel K belongs to E. Since θ[K]≤r′d(K), if d(L)≥D(P) then

    w[L] ≤ p(P) + r′ d(K) − r d(L) < 0,

with the strict sign uniform after replacing w by g/s sufficiently close. If d(L)<D(P) then K∈f. Take any positive label submodule of L by a t-filtration. Its map to P is nonzero by Hom(t,f)=0, hence epic. If it is an isomorphism then L=P since K is a direct summand in t∩f. Otherwise we have a successor of smaller dimension than D(P), impossible. Thus no proper H-subobject of P lies in V. This proves the claim.

## Joint evaluation

Every nonzero map from an object of V to P is epic in H. We verify that all independent maps from any such object to P are jointly epic in H by the argument of 2026-12-20-050045 in the opposite finite heart. Here are the test details to justify using that argument locally. In Hᵒᵖ the class D taken oppositely is a torsion class satisfying the oriented equal-class test of 2026-12-16-032436, 'Two torsion classes in finite hearts'. Thus P belongs to this class and so do its Hᵒᵖ-quotients. This supplies the equal-class, nilpotence and two-copy tests of 050045.

In the first-dependence argument use the torsion-free class Vᵒᵖ in Hᵒᵖ, minimizing the number of maps and then the length of the relation kernel. The same argument works since that class is closed under subobjects and extensions and all maps from P into one of its objects are monic or zero. The relation kernel in Hᵒᵖ becomes a positive relative simple Z of V in H. Indeed it has no nonzero proper V-subobject by minimality. It is a quotient in H of a sum of copies of P.

We need the infinitesimal trace test at Z. If Z∈D this is the same oriented test as at P. Otherwise the canonical E[1]-subobject of Z must be all of Z by relative simplicity. Write Z=F[1]. Then F is a negative relative simple of E since a nonzero proper quotient of F lying in E would give a nonzero proper E[1]-subobject of F[1]. A nonzero component P→F[1] of the quotient onto Z is epic in H since Z is a positive relative simple. The corresponding ordinary extension

    0 → F → T → P → 0

has T∈D by this epimorphism. Hence θ[F]>−p(P). This forces F∈𝒦 for all sufficiently long P. Indeed 𝒦={}^⊥N for a fixed N∈f⊆E, and any nonzero map F→N would be monic by the E-relative-simple property. Then F∈f and its absolute weight would be bounded below by a fixed positive constant by bounded dimension and strictness. Now (𝒦∩E)[1] is a torsion class in H with the oriented test by the other assertion in the same 'Two torsion classes' calculation, so the trace test at Z holds, also upon dualizing. This supplies all hypotheses for the variation and support argument in 050045. The joint epimorphism follows.

Applied to Y∈V_g the joint map Y→P^h, h=hom_B(Y,P), is thus epic in H. It is an ordinary epimorphism with kernel in D, proving (2).

## Application at the largest stage

Take g/s→w as above. Local coverage gives the two-term presilting of class g, with ordinary cokernel M_g. It lies in V_g since every quotient is in Fac M_g and every nonzero such quotient has strictly positive g-weight. By adjunction

    Y=S⊗_B M_g,              hom_B(Y,P) ≥ hom_S(Y,P) = g[P].

Here hom_B(M_g,P)=g[P] by strict g-positivity on all quotients of P, using the two-term test. Also Y is an ordinary quotient of M_g since S/B on the right is dual to an object of f and M_g∈t. Thus Y∈V_g.

The induced differential need not be monic. Its kernel K lies in f since the left regular S belongs to f. Hence

    θ[Y] = θᵀ C_S g + θ[K] ≤ θᵀ C_S g.

Combining this with (2), dividing by s and taking limits gives

    (p(P)−r d(P)) p(P) ≤ q(S) + r b_L(S).

The largest-stage bound of 2026-12-15-235429 is q(S)≤p(P)²/2. Substitute it and let r decrease to p(P)/D(P) to obtain (1). The largest stages tend cofinally to F on either sign. Apply 2026-12-20-051413 to get the asymptotic bound.

## Oriented tests for the negative case

For a long negative label U apply the preceding proof over the opposite algebra at P*=DₖU with the opposite cut (Dₖ f,Dₖ t) and separator −θ, writing Dₖ for k-duality. The lower finite heart used there identifies contravariantly, via duality with a shift, with an ordinary upper heart H=E[1]*D over B. Here D comes from a full chamber just above θ, E=D^⊥ and t⊂D⊆𝒦. The last inclusion holds since N lies in E for sufficiently close choices.

The opposite of the heart used in the variation proof thus identifies with this H, and P* identifies with U[1] there. Since U∈𝒦 by length and U∈E for the chosen sufficiently close upper chamber, U[1] and all H-quotients lie in the oriented test class (𝒦∩E)[1]. For the trace test at the minimizing kernel, if it is unshifted in H it lies in D, so use the dual test for D as before. Otherwise it is of the form F[1] for F∈E by relative simplicity in the opposite heart and the canonical sequence there. By the same relative simplicity, a nonzero component F[1]→U[1] is monic in H. Thus F→U is an ordinary monomorphism with cokernel in E. A proper nonzero quotient of U belongs to t⊆D, so F=U. This gives the trace test in all cases. The other arguments on the opposite side only use the numerical signs and the stage bounds.
