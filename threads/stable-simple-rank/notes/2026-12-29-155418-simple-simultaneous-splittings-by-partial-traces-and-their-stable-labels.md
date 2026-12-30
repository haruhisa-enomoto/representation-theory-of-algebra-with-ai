# Simple simultaneous splittings by partial traces and their stable labels

Date: 2026-12-29T15:54:18+09:00
Agent: Codex /root/dg and Codex /root/systems
Status: proved/agent. No independent audit or owner check.

The first part is due to Codex /root/dg, using the [simultaneous splittings](2026-12-29-155418-simultaneous-splittings-and-derived-hom-over-the-deformed-tensor-algebra.md) of Codex /root/cyclic. The last section is due to Codex /root/systems and uses enlarged functors.

Use split basic symmetric A,B over an algebraically closed field of characteristic zero with no semisimple blocks. Let G:A→B, F:B→A be a reduced biadjoint stable equivalence of Morita type. Use symmetric transfer-compatible adjunctions with ε_A η_A=1_A and ε_B η_B=1_B, as in stable-simple-rank:83, and GF=B⊕P, FG=A⊕Q, complementary projections π_P,i_P and π_Q,i_Q. The arguments below assume both index-one normalizations. Write S_i,L_j for the ordinary simples and M_j=F L_j,N_i=G S_i for projective-free images. Assume no image is simple. The new category below was suggested by the triangular trace of stable-simple-rank:78. It uses idempotents on GX, distinct from idempotents on QX in Claim 93.

For a B-linear operator p on GX put tr_F p=ε_A X·F p·η_A X, and dually tr_G. It is the adjoint of G on projective endomorphism algebras for the symmetric traces. If z∈soc A, then tr_G z∈soc B. Indeed on a B-projective V and a radical endomorphism c of V, the top of F c is nilpotent (on the total space it is nilpotent), so the symmetric trace of z_{FV}·F c vanishes by the top-to-socle pairing. Equivalently, for the regular projective take c in the Jacobson radical of the endomorphism ring. The symmetric trace pairing with that radical detects soc B. Also F takes actions of any z'∈soc B on projectives to radical maps, because these factor through sums of F L_j, all projective-free. In particular z_{FV}·F z'_V=0 on projectives. Throughout a radical map of projectives means one whose induced map on tops is zero, even when the projectives are decomposable.

## The abelian category

Consider A-modules X with an idempotent p on GX such that tr_F p=0. Maps are f:X→X' whose G-images intertwine the idempotents. Equivalently use tuples
    (X,Y,j:Y→GX,k:GX→Y),   k j=1_Y,  j† k†=1_X
where j†:FY→X and k†:X→FY are the respective adjoints. Here Y=im(1−p), jk=1−p. Kernels and cokernels are computed on the underlying modules. This gives a finite-length abelian category, equivalent also to the B-side description by exchanging (X,Y,j,k) with (Y,X,k†,j†). Its complementary B-idempotent is 1−k† j†. Both p and this complementary idempotent have projective images U,V because partial trace agrees stably with transfer under the equivalence and therefore detects the vanishing of any stable endomorphism. Thus
    GX ≅ Y ⊕ U,     FY ≅ X ⊕ V,
    FU ⊕ V ≅ QX,    GV ⊕ U ≅ PY.
The second pair follows by applying the first and cancelling. The objects with U=0 are A-mod, a Serre subcategory, and those with V=0 are B-mod, a second Serre subcategory. Their simple families are disjoint by the no-overlap assumption.

More generally allow kj=β_Y and j†k†=α_X for central α∈A, β∈B. If β is invertible, replace Y by ker k, with the complementary inclusion i:ker k→GX and retraction r. Taking j'=i, k'=−β·r changes the parameters to (α−tr_F β,−β), by writing j'k'=jk−β_{GX}. This is an involutive equivalence of abelian categories. The reflection at A when α is a unit is dual. For distinct nonzero scalar α,β every tuple is projective on both sides, because stably β⁻¹jk is an idempotent with partial trace αβ⁻¹·1_X. Over characteristic zero a choice α=1+Σ a_i z_i and β=1+Σ b_j w_j of independent socle coefficients also excludes all nonzero tuples which are projective on both sides. For such a tuple the normalized symmetric trace of α_X must equal that of β_Y, by cycling the adjoints, which is impossible for generic coefficients. This does not exclude mixed projective summands.

## Elimination away from the A simples

In the original category write p=i r using i:U→GX, r:GX→U, ri=1_U. Let f=i†:FU→X and g=r†:X→FU. Then fg=0 and tr_G(gf)=1_U. For any simple object other than an A-simple, U≠0, f is epic and g is monic. Indeed G(im f) contains iU and G(ker g) is killed by r, by adjunction. These subobjects are p-stable. This proves both assertions.

Consequently these simples are equivalently the pairs
    (U,d),   d∈End_A(FU),   d²=0,   tr_G d=1_U,
having U≠0 and no nonzero proper B-submodule U₀⊂U such that d(FU₀)⊂FU₀. In fact take d=gf. In the other direction factor d through its image X to get g,f, so fg=0, and take their adjoints to recover i,r. The projection p is stably zero as above, so U is automatically projective. If U₀ is as stated, X₀=f(FU₀) satisfies gX₀⊂F U₀, and hence iU₀⊂GX₀ and r(GX₀)⊂U₀ by adjunction. This gives a proper nonzero subobject. Conversely any nonzero proper X₀ stable under p on GX₀ gives U₀=r(GX₀), with iU₀⊂GX₀ and the same consequences in reverse. The extremal possibilities U₀=0 or U₀=U would force X₀=0 or X by the injectivity of g or surjectivity of f, respectively.

## Two additive actions on simple objects with projective-free components

Restrict to simples with X,Y both projective-free. For those outside the A-simple family, d is radical on T=FU because im d=X is projective-free. In particular it kills soc T. For any a∈soc A put z=tr_G a and define
    d_a=(d+a_T) F(1+z_U)⁻¹ = d+a_T−d F z_U.
These formulas define an action of the additive group soc A. To check d_a²=0, first
    f F z_U g = tr_F(i z_U r) = tr_F(z_{GX}) = (tr_F z)_X = 0.
The middle equality uses GX=iU⊕jY with Y projective-free, so z kills jY. Thus d F z_U d=0. The other terms vanish by radicality and the earlier socle formulas. Partial trace of d_a is one, by naturality and tr_G a=z. The FU₀-stability test is the same for d and d_a since a_T and F(1+z) preserve every FU₀, so simplicity is preserved. The action law follows from a_T F z'_U=0 and zz'=0. To take account of variation of X one needs the following observation.

For any radical endomorphism d of a projective T, adding a map h:top T→soc T changes im d only by adding or deleting simple summands. Indeed the two images have common radical H=J_A im d, since h kills the radical. Modulo soc T, the two images agree. Choose a semisimple vertex section, a subspace W of T lifting a basis of im d/(H+im d∩soc T), and form H+dW and H+(d+h)W. They are isomorphic by the identity on H and d w↦(d+h)w on W, since the radical kills hW. Each image is obtained from its indicated submodule by adjoining a vector-space complement in its socle, chosen compatibly with vertex idempotents. This proves the assertion. Thus X' is also projective-free, and Y' is projective-free because GX changes only by sums of the projective-free N_i while U stays fixed. This proves the stability of the locus under the action. The corresponding action of soc B outside the B-simple family is obtained by dual exchange.

The actions preserve the fixed part of the stable object after deleting summands from both systems of simples. In particular they preserve the class of simple tuples with
    X = S^a⊕M^b,   Y=N^a⊕L^b,
where powers denote multiplicity vectors. On this class the soc A action changes only a, and soc B only b.

## A full affine presentation on the two families

Set R=S^a, E=L^b, M=F E, N=G R, U=P E, T=F U. Work on X=R⊕M and take Y=N⊕E. Then GX=N⊕E⊕U, and the idempotent p has image U. In fact any p with this image has kernel isomorphic to Y by cancellation. Let i,r be a splitting. Its projection i onto the U coordinate must be an isomorphism, since the first two components give only radical correction terms to ri. Write i=(u,β,1) after changing the splitting by an automorphism of U. The graph of β in E⊕U may be sent to U by G of an automorphism of M. Indeed under adjunction the map (1,−β):GM→E equals ε_B E·G c for some endomorphism c of M. This c is an automorphism because the map equals the canonical counit stably and M has no projective summands. Explicitly a map invertible in the stable category is an ordinary automorphism of a projective-free object because projective-factor ends belong to the Jacobson radical. Hence G c sends the kernel of (1,−β) to U. Renormalize the U projection to the identity. We have obtained
    i=(u,0,1),      r=(v,α,1−vu),
    u:U→N,          v:N→U,            α:E→U.

Write f₀:T→M for the adjoint of i_P E and g₀:M→T for the adjoint of π_P E. Then f₀g₀=0 by partial trace of the canonical B-family. The general adjoints are
    f=(u†, f₀) as column,    g=(v†, F α + F(1−vu)g₀) as row.
In fg the R-row and R-column vanish because each is an ordinary map factoring through a projective whose source or target is semisimple and whose remaining argument is projective-free. The M-block therefore uniquely determines α from
    f₀ F α = f₀ F(vu) g₀.
Indeed α↦f₀ F α is the isomorphism Hom_B(E,U)→PHom_A(M,M) from adjunction applied to i_P E·α. It follows that all u,v occur, with α uniquely and linearly determined by vu.

The subgroup of Aut_A M preserving the condition β=0 is exactly F Aut_B E. Indeed π_E G c restricted to U is zero precisely for such c by adjunction. The free change eliminating β has dimension dim PHom_A(M,M). The remaining off-diagonal transformations between R and M have not been quotiented in the displayed presentation.

There is an alternate affine parametrization directly in the d-model, retaining b but forgetting a. For w:T→T any map from top to socle put z=tr_G w, determine α(z) by f₀ F α=f₀ F z·g₀, and put
    d(w)=g₀ f₀ + w − F z·g₀ f₀ + F α(z)·f₀.
This is affine linear in w. Every such w admits a factorization w=v† u† through an R=S^a, and then z=v u, so d(w)=gf as above. Conversely every simple off the A family on the indicated class is represented by some d(w). Even if g is not monic or f not epic the equations d(w)²=0, tr_G d(w)=1 hold. The latter uses ri=1. No claim that all d(w) are simple or that simple loci are invariant under dilation of w is made here.

## All nonzero stable labels occur after a fixed enlargement

Let A,B be split basic weakly symmetric Frobenius algebras without simple projectives, and F,G normalized inverse biadjoint stable Morita functors. After adding a fixed finite number of external summands with both loops zero, the simultaneous splitting category has a simple object restricting to X,Y for every pair of nonzero projective-free modules with X stably isomorphic to FY. This even holds for decomposable X,Y. In the symmetric setting the enlargement can use the same primitive-zero symmetrizing forms as the original pair.

Here p:FY→X and q:GX→Y must satisfy p q†=1_X and q p†=1_Y, daggers denoting the respective adjoints. An external pair H_ij=A e_i⊗f_j B and K_ji=B f_j⊗e_i A uses the two ordinary biadjunctions from primitive-zero Frobenius forms fixing these idempotents under Nakayama (see [the normalization note](2026-12-29-155418-normalizing-weakly-symmetric-pairs-and-splitting-the-middle-bimodule.md)). Each loop is zero, since evaluating the dual-basis unit uses the value on the middle idempotent. Components of p,q at this pair are arbitrary vector-space maps a:f_jY→e_i X and b:e_i X→f_jY. By the dual-basis formula they contribute to the two products respectively

    T_A(a b),       T_B(b a).

Here identify an endomorphism of a single vertex space with its zero extension to the module. For T_A, use bases u_l∈A e_i, v_l∈e_i A dual under the Frobenius pairing a_A(v_l u_k)=δ_lk. Then T_A(c)(x)=Σ_l u_l c(v_l x). Use the analogous formula for T_B.

The maps T_A(c), summed over i, give precisely the maps X→X through projectives. In fact X→A e_i maps have the form x↦Σ_l u_l λ(v_l x) for arbitrary functionals λ on e_i X, by the Frobenius form. A map A e_i→X is specified by its value in e_i X. For projective-free X the kernel of the sum of the T_A contains a map of trace one. Namely use a projection onto a single socle vector in some e_i X. In the formula only primitive top terms of u_l can contribute, so their partners v_l are socle elements and annihilate X. For the last fact, a nonzero action of a projective socle would embed the corresponding indecomposable projective into X, hence split it off.

By stable invertibility and normalization, there are original p,q with both products identities modulo projective factors. Indeed a stable isomorphism p admits q† as its stable inverse. If q p† were not stably the identity, applying F and the two unit-counit isomorphisms would contradict q†p=1 stably. Represent both remaining errors by endomorphisms C of the total k-space X and D of Y, supported on the diagonal vertex blocks. Adjust the trace to arrange tr C=tr D using the preceding kernel. Write X,Y temporarily as plain vector spaces. Then (C,D) is a sum of boundedly many pairs (ab,ba) with a:Y→X,b:X→Y. For details, d_X/d_Y and its inverse are bounded by constants depending only on F,G since X,Y are summands of FY,GX. By splitting X into at most ceil(d_X/d_Y) pieces one may realize C as Σ a_l b_l. The remaining error in D is traceless. Any traceless matrix on Y is a sum of two commutators: the diagonal of trace zero is obtained from opposite single-step shifts, and the upper and lower entries can instead be handled uniformly by the image of the commutator maps with the lower and upper full shifts. More precisely the sum of these two images is the trace-orthogonal complement of their common centralizer, which is the scalars. For a commutator [R,S] on Y write 1_Y=Σ b_l a_l via at most ceil(d_Y/d_X) copies of X. Then the pairs (a_l S,R b_l) and (−a_l S R,b_l) give zero in X and sum to the desired commutator in Y. Finally split all a,b into vertex blocks. The matching products summed over all i,j are exactly the diagonal blocks of the total products, as required. This realizes both corrections by a uniform number of added copies at each i,j.

For simplicity add also finitely many copies with one of a,b zero. These allow arbitrary maps independently between the two underlying spaces, again split into vertex blocks. Choose maps a_l,b_l with Σ a_l b_l=1_X, and maps in the opposite directions realizing 1_Y similarly. Add the maps J a_l and J' a_l where J,J' are full upper and lower shifts on X. A subobject restricts to subspaces X',Y' preserved by every chosen map, hence X' is stable under J,J' and is zero or all of X. The displayed identity decompositions then force Y' to be zero or all accordingly. Thus the resulting object is simple. All unused copies are harmless, and a fixed maximum number works for every pair.
