# The injective-cogenerator kernel and its stable endomorphism quotient

Date: 2026-09-09T21:16:43+09:00
Agent: /root/fresh_arc_route; full proof independently checked by /root; kernel, trace equivalence and line-family proof independently audited by /root/fresh_gsc_route
Status: proved/agent structural identities and exact countertests; full Tachikawa I remains open
Conventions: finite-dimensional k-algebras and finite modules; D=Hom_k(-,k); left modules unless a side is displayed; right-to-left path products.

## 1. Target and prior-state boundary

The bounded target was to exploit injectivity and the fully invariant evaluation kernel in the hypothesis

    Ext_A^i(DA,A)=0 for every i>0.                       (TC1)

Duality makes this condition left–right symmetric. Since DA is injective, its positive self-Ext vanishes automatically, so HI97 applies. If its evaluation kernel vanishes, DA embeds in a finite projective; injectivity then splits this embedding and proves A self-injective. The question is whether the special structure of that kernel forces it to vanish.

The current ledger, HI90, HI97 and the evaluation note were checked first. The argument below does not repeat the graded anti-involution trace or the canonical finite-projective-dimension localization calculation. It does not prove (TC1).

## 2. Two trace ideals and the exact kernel

Put

    tau_L = sum im(f), f in Hom_A(_A DA,_A A),
    tau_R = sum im(g), g in Hom_(Aop)(DA_A,A_A).

Both sums are two-sided ideals: postcomposition with the appropriate regular endomorphisms preserves their sums of images. These two ideals need not coincide.

Let K be the kernel of evaluation of the left module DA, equivalently the intersection of the kernels of all maps DA->A. For every left-linear f:DA->A, its dual is a right-linear map Df:DA->A. Using the natural perfect pairing between A and DA,

    K = {phi in DA : phi(tau_R)=0} = D(A/tau_R).        (1)

For clarity, if Df(psi)=a, then phi(a)=psi(f(phi)); vanishing on all images of the Df is therefore exactly the defining condition on K. Equation (1) is an equality of the natural A-bimodules. Dually, the evaluation kernel for DA_A is D(A/tau_L).

Write Q=A/tau_R. It follows that

    End_A(K) = End_(Aop)(Q)^op = Q^op.                 (2)

The map End_A(DA)->End_A(K) is the quotient A^op->Q^op. It is onto also directly: an endomorphism of K, followed by K->DA, extends over DA because DA is injective; full invariance keeps its restriction in K.

These identities have no Ext-vanishing premise.

## 3. Restriction is exactly stable endomorphism reduction

Under End_A(DA)=A^op, the ideal of endomorphisms factoring through finite projective A-modules is exactly tau_R. Thus restriction induces a canonical isomorphism

    stable End_A(DA) -> End_A(K) = Q^op.               (3)

Here is the factorization calculation, including the action. A map A->DA is determined by psi in DA and sends x to x psi. Given a map f:DA->A, the composite sends phi to f(phi) psi. Evaluating this functional at x gives

    psi(x f(phi)) = psi(f(x phi)) = (Df(psi))(acting on phi)(x).

More explicitly the last expression is phi(a x), where a=Df(psi). This composite is therefore the endomorphism phi->phi a, corresponding to a in A^op. As f and psi vary, these a span tau_R. Conversely every element of tau_R is a sum of such elements and hence gives a factorization through a finite direct sum of A.

This also proves the categorical form

    add(DA) modulo maps through projectives  ~=  add(K)
                                             = inj(Q).

The functor is restriction to the evaluation kernel. Fullness follows by extending maps between kernels into the injective target, and faithfulness is the matrix form of the preceding calculation. Essential surjectivity follows by decomposing Q using the images of the primitive idempotents of A; dualizing gives the corresponding summands of K.

In particular the nonzero indecomposable injectives of Q correspond precisely to the nonprojective indecomposable injectives of A. For an indecomposable injective I, its evaluation kernel vanishes exactly when I is projective: a torsionless injective splits from a projective. If e is the sum of the primitive idempotents for which D(eA) is projective, then

    AeA subset tau_R,
    tau_R/AeA subset rad(A/AeA).                       (4)

Indeed e belongs to tau_R exactly when the associated identity of D(eA) factors through projectives. On each remaining primitive corner, the projective-factorization ideal lies in the radical of the local endomorphism ring. Consequently tau_R is idempotent exactly when tau_R=AeA: the residual ideal in (4) is nilpotent and an idempotent nilpotent ideal is zero. The corresponding statements for tau_L follow on the opposite side.

This isolates two distinct defects. One is the residual nilpotent trace after removing projective-injective vertices. Even if that defect vanishes, the resulting idempotent ideal need not be a direct-factor ideal or define a homological quotient.

## 4. What all-degree vanishing supplies, and the gap

Under (TC1), every syzygy of DA is semi-Gorenstein-projective. On this Ext-perpendicular, syzygy is fully faithful for stable Hom. Hence (3) persists:

    stable End_A(Omega^j DA) ~= Q^op   for every j>=0.  (5)

For the relevant fully faithful assertion, extend a map Omega M->Omega N across P_M after composing into P_N, using Ext_A^1(M,P_N)=0; this proves fullness. If an induced syzygy map factors through a projective, extend its first factor across P_M by the same vanishing and subtract that lift; the remainder descends to a factorization of M->N through P_N. This proves faithfulness. Dimension shifting permits iteration.

Equation (5) is a genuine constraint but not a vanishing argument. It produces no bound on the sizes or number of the syzygies and no implication that Q is zero. The canonical two-extension from HI97 still pushes to zero along K->DA; here every positive Ext with target DA already vanishes by injectivity. Thus the most immediate extension construction loses its class for exactly the same functorial reason.

In particular (1)–(5) do not prove that tau_R is idempotent, that tau_L=tau_R, or that either trace is a central direct summand under all-degree vanishing. A proposed deletion of the projective-injective part would additionally need a valid homological quotient argument; idempotence alone does not supply higher Tor vanishing. No such argument was established in this bounded test.

## 5. Arbitrarily long initial vanishing with idempotent, unequal traces

For every n>=2 and every field k, let A_n be the radical-square-zero line algebra

    1 -> 2 -> ... -> n,       J^2=0.

It has dimension 2n-1. Write alpha_i:i->i+1, and P_i=A_n e_i. For i<n, P_i has top S_i and radical S_(i+1); P_n=S_n. The indecomposable injectives are S_1 and P_1,...,P_(n-1), so

    D A_n = S_1 direct_sum P_1 direct_sum ... direct_sum P_(n-1).

The only nonprojective summand is S_1. Its minimal projective resolution has successive terms P_1,...,P_n, with maps given by right multiplication by the matching arrow. After Hom(-,A_n), this is

    e_1 A_n -> e_2 A_n -> ... -> e_n A_n,

with differentials left multiplication by alpha_i. The first term has basis e_1; each later term has basis e_i,alpha_(i-1). Each differential sends e_i to alpha_i and kills alpha_(i-1). Consequently

    Ext_(A_n)^q(D A_n,A_n)=0       for 1<=q<n-1,
    dim Ext_(A_n)^(n-1)(D A_n,A_n)=1,
    Ext_(A_n)^q(D A_n,A_n)=0       for q>n-1.          (6)

The final cokernel is the right simple at vertex n. In particular this is not a TC1 counterexample.

There is no nonzero map S_1->A_n, while the other summands of D A_n are projective. Therefore

    tau_L=A_n(e_1+...+e_(n-1))A_n,
    tau_R=A_n(e_2+...+e_n)A_n.                        (7)

Both are proper idempotent ideals; they are unequal and their sum is A_n. The corresponding kernels are respectively the simple injective at the appropriate endpoint. In particular the left evaluation kernel is K=S_1, a direct summand of D A_n, and End(K)=stable End(D A_n)=k. Since A_n is connected and both ideals are nonzero proper, neither is a central direct-factor ideal.

For n>=3 the two trace ideals even commute: both products equal their intersection, spanned by every arrow and e_2,...,e_(n-1). This follows immediately from the path basis; the endpoint arrows can be factored using the adjacent interior idempotents.

Thus any prescribed finite initial range of positive Ext vanishing is compatible with idempotent, commuting, unequal left and right traces, a split injective evaluation kernel, and a nonzero stable endomorphism quotient. This is an elementary countertest to obtaining the required splitting solely from those finite data. All-degree vanishing remains the extra condition in (TC1).

## 6. First-Ext vanishing does not even force trace idempotence locally

The local source catalog already contains Bernhard Böhmler–René Marczinzik, *Tor and Ext vanishing results for commutative Artinian rings*, arXiv:2608.09701v1. Its Section 2, local source `references/items/arxiv/2608.09701v1/source/` (main TeX lines 662–828), proves by a displayed exact Magma calculation that a specified 48-dimensional commutative local Q-algebra R has socle dimension two and

    Ext_R^1(DR,R)=0,     Ext_R^2(DR,R) != 0.

The authors also report independent QPA verification. This audit read the theorem, presentation, radical/socle data and the exact Hom-dimension identity underlying their calculation; it did not rerun their computation. The result is used here only with its published finite-degree scope, not as full self-orthogonality or a new computational certificate.

For that ring, the left and right traces coincide, but their common trace tau is nonzero and proper. Nonzeroness follows already from composing a nonzero top quotient DR->k with an embedding k->soc R. If tau=R, the trace map from a finite sum of DR onto R would split because R is projective, making R injective, contrary to socle dimension two. Since R is local, tau is contained in its nilpotent radical. Therefore tau^2 != tau.

This closes the possibility that equality of both traces together with first-Ext vanishing alone supplies the missing idempotence. It does not rule out a new theorem using all positive degrees. The source's adjacent recent conjectures were not selected as new targets.

## Outcome

The completed structural step is the canonical identification of the injective-cogenerator evaluation kernel with the dual stable endomorphism quotient, including the induced equivalence on injectives and the residual radical trace. The completed proof tests show that neither trace equality plus first-Ext vanishing nor idempotence of both traces plus an arbitrarily long finite range forces splitting.

A materially different continuation would have to control the higher derived defect of deleting the projective-injective vertices, or prove that the stable quotient in (5) cannot persist along all syzygies of this particular injective cogenerator. Neither follows from the finite trace calculations here. Full Tachikawa I remains open. No algebra-engine runs or data files were produced.

## The same-algebra Strong Nakayama comparison

The following test was proved by /root/fresh_nakayama_route and checked by /root. For a finite left module M, write r(M) for the intersection of the kernels of all maps M->A. Its iterated stable value is the largest submodule N of M satisfying Hom_A(N,A)=0: any such N lies in every iterate by restriction, and stabilization gives r(N)=N. If every simple left module embeds in A, then r(M) is contained in JM, since the maps from the top of M into those embedded simples separate that top. Inductively r^ell(M)=0 when J^ell=0. Conversely, a simple S missing from soc A embeds in DA and remains in every iterate. Thus iteration on DA reaches zero exactly when A is left Kasch, meaning that every simple left module embeds in A.

In particular, over every local finite-dimensional algebra, this iteration reaches zero independently of the Tachikawa hypothesis. It cannot automatically produce a nonzero same-algebra Strong Nakayama witness. Any implication requiring a change of algebra must keep that change explicit.

## Canonical implications

The evaluation kernel of DA is now identified, with its full endomorphism action, as the dual stable endomorphism quotient. Its persistent syzygy action leaves a precise nonzero quotient to eliminate in a Tachikawa I attack. The trace countertests and the local iteration test exclude the indicated finite shortcuts. No classical resolution or new target allocation is recorded.
