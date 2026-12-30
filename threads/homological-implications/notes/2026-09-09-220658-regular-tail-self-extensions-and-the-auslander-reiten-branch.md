# Regular-tail self-extensions and the nonzero spliced classes

Date: 2026-09-09T22:06:58+09:00
Agent: /root/fresh_arc_route and /root; lead audit by /root
Status: proved/agent identities and branch reduction; no full WTC resolution
Audit: /root checked the full proof; /root/fresh_gsc_route independently audited sections 1–5, and /root/fresh_arc_route independently audited the purity argument and section 6.
Conventions: finite left modules over a finite-dimensional k-algebra A; T is Wakamatsu tilting and pd_A T=n<infinity. The field is arbitrary.

## 1. Retaining the regular initial object

Take a minimal Hom_A(-,T)-exact coresolution and write its short sequences as

    0 -> K_i -> T_i -> K_(i+1) -> 0,
    K_0=A, T_i in add(T).                            (1)

This note retains the actual projective initial module A. Every K_i has finite projective dimension. Put d_i=pd_A K_i when K_i is nonzero. The elementary bounds are

    d_i <= n+i-1 for n>=1 and i>=1,
    d_i <= i for n=0.                               (2)

Hom_A(-,T)-exactness, self-orthogonality and induction give

    Ext_A^{>0}(K_i,T)=0 for every i.

Applying Hom_A(T,-) to (1) gives, for q>0,

    Ext_A^q(T,K_i)=Ext_A^(q+i)(T,A).

Consequently K_i belongs to both Ext-perpendiculars of T for i>=n. None of these assertions discards the finite projective dimension of any K_i.

Write `[T](X,Y)` for the maps factoring through add(T), and put

    Q_i=End_A(K_i)/[T](K_i,K_i).

On the tail i>=n, the relative cosyzygy in (1) induces isomorphisms Q_i~=Q_(i+1). More generally it is fully faithful on the corresponding Hom quotients between tail objects. To lift a map between the cokernels to their T-terms, use Ext_A^1(T_i,K_j)=0. To show that a map whose induced cokernel map factors through add(T) already factors through add(T), lift that factor through T_j->K_(j+1), subtract it, and factor the remainder through T_i. The required map out of K_i extends over T_i because the coresolution is Hom(-,T)-exact. This proves the relative full faithfulness directly.

In a nonterminating minimal coresolution Q_i is nonzero: its identity vanishes exactly when K_i is a summand of an object of add(T), in which case the next minimal approximation is an isomorphism and the coresolution stops. Thus the common tail ring Q=Q_n is a nonzero finite-dimensional unital ring in the hypothetical nonterminating case.

## 2. The positive self-extension algebra is already nilpotent

Dimension shifting in the second variable, using Ext_A^{>0}(K_i,T)=0, gives

    Ext_A^q(K_i,K_i)=Ext_A^(q+i)(K_i,A), q>=1.       (3)

By (2), all these groups vanish for q>=n when n>=1; for n=0 they vanish for every q>0. In particular, the positive-degree ideal of the self-Ext algebra is already nilpotent, with exponent at most n for n>=1. No termination assumption was used.

For i>=n the entire positive self-Ext stabilizes. The source sequence in (1) identifies

    Ext_A^q(K_i,K_i)=Ext_A^(q+1)(K_(i+1),K_i),

because Ext_A^{>0}(T_i,K_i)=0. The target sequence identifies the latter with Ext_A^q(K_(i+1),K_(i+1)), because Ext_A^{>0}(K_(i+1),T_i)=0. Thus every fixed positive self-Ext group persists on the tail. These are the usual connecting isomorphisms, with the ordinary dimension-shifting signs when identifying Yoneda products.

Nilpotence of this positive self-Ext algebra therefore cannot be the extra hypothesis forcing termination: it is already present under the full assumptions.

## 3. The arbitrarily long mixed products are identities

Let xi_(i,r) be the Yoneda class of the actual splice of r successive sequences (1):

    xi_(i,r) in Ext_A^r(K_(i+r),K_i), r>=1.

For i>=n there is an isomorphism

    Ext_A^r(K_(i+r),K_i) ~= Q_(i+r) ~= Q_i,         (4)

under which xi_(i,r) corresponds to the identity.

Indeed shift in the target through K_i,...,K_(i+r-1) to reach Ext_A^1(K_(i+r),K_(i+r-1)). The last short exact sequence gives this as

    End_A(K_(i+r)) /
    image[Hom_A(K_(i+r),T_(i+r-1))->End_A(K_(i+r))].

The denominator is exactly [T]: any map T'->K_(i+r), with T' in add(T), lifts through T_(i+r-1) because Ext_A^1(T',K_(i+r-1))=0. Connecting the identity gives precisely the spliced extension. This proves (4), not just a dimension equality.

The same argument starting at A gives, for r>=n+1,

    Ext_A^r(K_r,A) ~= Q_r,
    xi_(0,r) corresponds to 1_(Q_r).                (5)

Only the last cokernel-lifting step needs r-1>=n; the earlier shifts use the left perpendicular, valid for every K_r.

Consequently a nonterminating tail has nonzero mixed Yoneda products of arbitrary length. They do not live in the positive self-Ext algebra of any fixed module: the source changes from K_(i+r) as r increases. Neither the radical of a fixed endomorphism ring nor finite projective dimension of a fixed K_j supplies a nilpotence bound for this family. Under (4), these classes are units, not radical endomorphisms.

This is the exact failure of the proposed nilpotence step. It uses all the stated regular-initial-object hypotheses, rather than importing the earlier nonregular module example.

## 4. The exact surviving self-Ext degree and the zero-offset branch

In the hypothetical nonterminating case, (5) implies d_r>=r for r>=n+1. Once i>n, this puts d_i>pd T_i, and the long exact Ext sequence gives

    d_(i+1)=d_i+1.

Together with (2), this yields

    d_i=i+c for all i>=n,
    0<=c<=n-1 when n>=1,
    c=0 when n=0.                                  (6)

The extension from i>=n+1 back to i=n follows from the same short exact sequence: if d_n>n, strict dimension shifting applies; if d_n<=n, the bound on d_(n+1) forces d_n=n in the c=0 case.

For a finite module of finite projective dimension d, its last minimal projective differential shows Ext_A^d(-,A)!=0. Applying this to K_i and using (3) shows:

* if c>0, Ext_A^c(K_i,K_i)!=0 and all higher self-Ext vanish;
* if c=0, every positive self-Ext of every tail K_i vanishes.

Thus (6) identifies the exact top surviving self-extension, not only an upper bound. The possibility c=0 must be retained for WTC; it cannot be removed by the stronger c>=1 statement specific to the canonical GSC setting.

In the c=0 branch,

    V=T direct_sum K_n

is an actual classical tilting module. It has finite projective dimension, all its positive self-Ext vanish by the tail orthogonality and the preceding calculation, and

    0 -> A -> T_0 -> ... -> T_(n-1) -> K_n -> 0

is a finite add(V)-coresolution. For n=0, V=T direct_sum A is projective and contains the regular module, giving the same assertion directly.

This does not prove K_n in add(T). Instead it reduces this branch, after the classical tilting equivalence G=RHom_A(V,-), to a projective Wakamatsu module. Indeed put Gamma=End_A(V)^op and P=G(T), which is projective. The infinite add(T)-coresolution of V obtained by adjoining a split T summand to the tail begins at V. All its cokernels belong to V^perp: Ext_A^{>0}(K_n,K_j)=0 for j>=n follows by shifting in the target from the self-orthogonality of K_n. Hence G sends it to a genuine exact add(P)-coresolution of Gamma, retaining Hom(-,P)-exactness. Thus P is Wakamatsu tilting of projective dimension zero. In the nonterminating case it is not a generator, because K_n is not in add(T).

A proper projective Wakamatsu module is not excluded by a general theorem here. Its exact remaining classical obstruction can be expressed as Auslander--Reiten, as follows.

Put E=End_Gamma(P)^op. Ordinary Wakamatsu balancedness and the dual self-orthogonality give

    Gamma=End_(right E)(P),
    Ext_(right E)^{>0}(P,P)=0.

The right E-module P is a generator. Indeed the left Gamma-projectivity of P makes it a summand of Gamma^r; applying Hom_Gamma(-,P) shows that E is a summand of P^r as a right E-module. Hence P satisfies the full right ARC hypothesis

    Ext_(right E)^{>0}(P,E direct_sum P)=0.

If ARC holds for E, then P is right E-projective. It is therefore a right E-progenerator, and ordinary Morita theory with Gamma=End_(right E)(P) forces P to be a left Gamma-generator. Under the tilting equivalence this says K_n belongs to add(T), so the original coresolution terminates. With basic representatives one may write P=Gamma e, in which case E=e Gamma e and its right regular module is visibly a summand of P.

This is an exact classical residual condition. At universal scope, the assertion that every projective Wakamatsu module is a generator is equivalent to ARC. For the converse construction, start with a finite right R-module X satisfying the ARC hypothesis and put M=R direct_sum X and Gamma=End_(right R)(M). Then _Gamma M is projective, since Hom_R(R,M)=M is a summand of the left regular Gamma-module. The generator property of M_R gives End_Gamma(M)=R^op. Apply Hom_R(-,M) to a right projective resolution of M: self-orthogonality gives an exact add(_Gamma M)-coresolution of Gamma, and applying Hom_Gamma(-,M) recovers the original resolution. Thus _Gamma M is projective Wakamatsu. If it is a generator, its projective generator Morita equivalence forces M_R, hence X_R, to be projective. No finite-pd condition on X is being smuggled into this converse.

The projective-injective special case additionally contains the classical Nakayama obstruction. Neither the projective case nor its ARC-equivalent universal formulation is settled by the reduction.

## 5. The finite-stage obstruction to a product retraction

Let C_l be the finite coresolution complex with terms T_0,...,T_l in degrees 0,...,l. Its canonical augmentation fits in the triangle

    A -> C_l -> K_(l+1)[-l] -> A[1].               (7)

Root's independently audited purity argument gives an actual splitting

    A -> product_(l>=0) C_l -> A.

For a compact object P represented by projectives in a fixed finite interval, both Hom(P,K_(l+1)[-l]) and Hom(P,K_(l+1)[-l-1]) vanish once l is sufficiently large, irrespective of the module K_(l+1). Therefore Hom(P,A)->Hom(P,C_l) is eventually an isomorphism, so the diagonal augmentation into the product is a pure monomorphism. The finite-dimensional object A is endofinite in D(A-Mod), hence pure-injective, and this pure monomorphism splits. This argument does not prove that the retraction has finite support.

The connecting morphism is exactly xi_(0,l+1). Therefore A->C_l has a retraction if and only if that extension class is zero. For l>=n, (5) identifies this with the vanishing of the identity of Q_(l+1).

Suppose a retraction of the canonical map A->product_l C_l factors through a finite subproduct. If L is the greatest index in that subproduct, all its augmentation maps factor through A->C_L via the projection maps in the inverse tower. The putative retraction would therefore split A->C_L. Under nontermination this contradicts (5). This conclusion applies to any product retraction constructed by purity or another argument; it does not deny the existence of such an infinite-product retraction.

One can locate every finite-stage return map in a fixed ideal. For l>=n the long exact sequence of (7) gives

    image[Hom_D(A)(C_l,A)->End_A(A)]
       =ker[End_A(A)->Q_(l+1)].                    (8)

The latter map sends a regular endomorphism to its induced endomorphism of K_(l+1), modulo add(T). It is well defined by lifting along the approximations; it is unital, and under (5) its value is the pushout action on xi_(0,l+1). These kernels are independent of l>=n, by the relative cosyzygy identifications. They are proper in the nonterminating case. The same stabilization follows directly because Ext_A^(l+1)(T_(l+1),A)=0 makes Hom(C_l,A)->Hom(C_(l+1),A) onto for l>=n.

Thus every finite sum of return maps stays in this proper ideal. An infinite-product retraction need not have finite support and is not controlled by its nilpotence or by the dimensions of the finite-stage Hom spaces. The missing finite-support assertion is precisely where the nonzero splice persists.

There is already a field-level countertest to finite support of an individual retraction: a linear functional k^N->k may vanish on k^(N) and take the constant sequence 1 to 1. Extend that nonzero class in k^N/k^(N) to a basis. Such a functional retracts the diagonal while vanishing on every coordinate summand, over every field including F_2. This does not contradict generation over k; it tests only the proposed finite-support property of a given retraction.

The source ingredients of this paragraph were read directly at the following exact local TeX locators:

* Conde--Gorsky--Marks--Zvonareva, *A functorial approach to rank functions on triangulated categories*, arXiv:2209.00898v2, rank_functions.tex 1200--1240: purity and endofinite implies pure-injective. The application to the regular augmentation is root's calculation above.
* Oppermann--Psaroudakis--Stai, *Partial Serre duality and cocompact objects*, arXiv:2104.12498v2, main.tex 390--470: the only cocompact object in D of a Grothendieck category with exact products is zero; 0-cocompactness has a different vanishing premise.
* Oppermann--Stovicek, *Generating the bounded derived category and perfect ghosts*, arXiv:1006.3568v2, arxiv-source.tex 625--650: bounded objects are cocompact in the right-bounded derived category of finite modules, only for products existing in that category. The present product does not exist there, since Hom(A,-) would give an infinite product of the nonzero finite-dimensional Hom(A,C_l), whereas Hom(A,Y)=H^0(Y) is finite-dimensional for every object Y of that category.

## 6. The earlier finite-module fixture really has infinite projective dimension

The preceding argument does not reuse the 37-dimensional completion fixture as a regular or finite-pd counterexample. Root supplied the following exact certificate, independently checked here.

For that Gamma, in vertex order 0,1,2,X, its Cartan matrix and the dimension vector of its module M are

    C = [[2,3,6,1],
         [3,2,3,1],
         [6,3,2,1],
         [1,1,1,1]],
    dimvec M = (5,2,1,1).

The matrix consists of the symmetric trivial-extension Cartan block plus the Hom dimensions to and from the brick X. Every projective column has the value 16,16,24,8, respectively, under the integral functional (3,0,1,4). The value on M is 20. If M had finite projective dimension, its dimension vector would be an integral alternating sum of projective columns, impossible modulo 8. Thus pd_Gamma M=infinity. The rational Euler vector (-1/2,1,1/2,0) also multiplies to the displayed dimension vector, consistent with this obstruction.

This certificate pinpoints why that earlier example cannot replace the current finite-pd regular cokernels. No engine computation is needed.

## Outcome

The new regular-tail step identifies the entire fixed-object self-Ext bound, its exact eventual top degree, and the actual mixed products that survive as identities in the relative endomorphism quotient. It also gives an explicit obstruction to restricting a product retraction to finitely many coresolution stages, and a classical-tilting reduction of the zero-offset branch to the projective Wakamatsu case.

No canonical identity was shown to vanish. The remaining step is to kill the common tail quotient Q, or equivalently force a finite-stage splitting; fixed-object self-Ext nilpotence does neither. In the zero-offset branch it is enough to prove ARC for the specified endomorphism algebra E, and projective Wakamatsu termination at universal scope is exactly ARC. This is a bounded proof obstruction and reduction, not a WTC resolution. Current HI state and the local Wakamatsu source catalog were checked; the purity sources fetched by root were independently read at the locators above. No algebra-engine runs or data outputs were made.

## Canonical implications

HI104 records the regular-tail identities, the exact positive self-Ext
bound, and the ARC reduction of the zero-offset branch. The
[previous completion argument](2026-09-09-213938-wakamatsu-completion-and-a-finite-module-countertest.md)
provides the canonical inverse system and the 37-dimensional fixture.
Its finite module now has a proved infinite projective dimension,
strengthening HI103. The earlier [derived evaluation and biduality note](2026-09-09-175548-derived-evaluation-and-regular-biduality.md)
contains the exact source match for balanced Wakamatsu duality.
The full conjecture remains open.
