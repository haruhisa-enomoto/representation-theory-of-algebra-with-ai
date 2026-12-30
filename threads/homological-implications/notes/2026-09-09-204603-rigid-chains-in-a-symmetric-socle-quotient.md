# Arbitrarily long rigid chains in a symmetric socle quotient

Date: 2026-09-09T20:46:03+09:00
Agent: /root/fresh_nakayama_route and /root; family and higher-Ext test proposed by /root; independent source and full proof checks by /root and /root/fresh_arc_route
Status: proved/agent; source-matched Beilinson and Happel equivalences
Conventions: arbitrary field k; finite left modules; products of paths composed from right to left; cohomological suspension [1].

## 1. Exact countertest

There is a fixed symmetric algebra A of dimension 30 and Loewy length four such that B=A/soc A has dimension 27 and radical cube zero, with a sequence of finite modules F_1,F_2,... annihilated by soc A satisfying:

* each F_m is an indecomposable nonprojective module over A and B, with endomorphism ring k;
* Ext_A^1(F_m,F_n)=Ext_B^1(F_m,F_n)=0 for every m,n;
* Hom_A(F_j,F_i)=Hom_B(F_j,F_i)=0 whenever j>i, hence the corresponding stable Hom groups vanish too;
* every F_m is individually a syzygy over A, as A is self-injective.

Thus there is no bound on the length of chains with these rigidity and backward stable-Hom conditions, even over an actual socle quotient of a symmetric radical-four-zero algebra. The examples do not form a demonstrated consecutive syzygy chain of one self-orthogonal A-module. In fact they fail self-orthogonality in a precise degree:

    Ext_A^p(F_m,F_m) has dimension binomial(3r+2,2) if p=3r, r>=1,
    and is zero for every other p>0.

In particular the first positive self-extension is Ext_A^3, of dimension 10. This is a countertest to removing the additional hypotheses in the proposed chain argument, not a counterexample to ARC or Tachikawa II.

## 2. The Beilinson algebra and the modules

Put S=k[x_0,x_1,x_2], with S_d its homogeneous degree-d part. Let Gamma have vertices 0,1,2, three arrows x_i:0->1 and three arrows y_i:1->2, i=0,1,2, and relations

    y_i x_j=y_j x_i  for 0<=i<j<=2.

There are three idempotents, six arrows, and six independent paths of length two. Hence dim Gamma=15 and J(Gamma)^3=0. The projectives P_i=Gamma e_i have dimension vectors (1,3,6), (0,1,3), (0,0,1). The simple at vertex 2 is projective, rad P_1=P_2^3, and the minimal presentation of rad P_0 has kernel P_2^3, one copy for each commutation relation. It follows that gl.dim Gamma=2.

For m>=0 define the representation

    F_m=(S_m, S_(m+1), S_(m+2)),

with all arrow maps multiplication by the matching variable. In particular F_0=P_0. We use m>=1 in the countertest.

Here is the precise geometric convention. On P^2_k put

    T=O(2) direct_sum O(1) direct_sum O,

ordered as written, and let Gamma=End(T)^op. Vertex 0 corresponds to O(2), vertex 1 to O(1), and vertex 2 to O. A sheaf map O(t)->O(t+1) reverses under precomposition on Hom(T,-), giving our arrows 0->1->2. Beilinson's theorem, after twisting its collection O,O(-1),O(-2) by O(2), gives the equivalence

    Phi=RHom(T,-): D^b(coh P^2_k) -> D^b(Gamma-mod).

All higher cohomology of O(m+2-i), i=0,1,2, vanishes for m>=0, so Phi(O(m+2)) is precisely the honest module F_m, not a shifted complex. The three projectives correspond to O(2), O(1), O respectively. Therefore, for q>=0,

    Ext_Gamma^q(F_m,F_n)=H^q(P^2_k,O(n-m)).                 (1)

For completeness, the cohomology values used here are

    H^0(O(d))=S_d for d>=0, and zero otherwise;
    H^1(O(d))=0 for every integer d;
    H^2(O(d))=D S_(-d-3) for d<=-3, and zero otherwise.

These formulas hold over every field. They follow directly from the standard affine-cover Cech complex: a Laurent monomial contributes in degree zero exactly when every exponent is nonnegative, and in degree two exactly when every exponent is strictly negative; the other monomial subcomplexes are exact. The degree-two monomials correspond to triples of nonnegative integers with total -d-3 by replacing each exponent a_i<0 by -a_i-1.

Equation (1) proves End(F_m)=k, all positive self-Ext over Gamma vanishing, all pairwise first Ext vanishing, and Hom(F_j,F_i)=0 for j>i. Moreover, for m>=1,

    Hom_Gamma(F_m,Gamma)=0,  Ext_Gamma^1(F_m,Gamma)=0,
    Ext_Gamma^2(F_m,P_2)=D S_(m-1) !=0.                 (2)

Thus pd_Gamma F_m=2. In particular these are not semi-Gorenstein-projective over Gamma. For a backward gap j-i>=3, (1) also gives

    dim Ext_Gamma^2(F_j,F_i)=binomial(j-i-1,2).

## 3. The symmetric algebra and its socle quotient

Let A=T(Gamma)=Gamma direct_sum D Gamma, with multiplication

    (a,f)(b,g)=(ab, a g+f b),

where (a f b)(z)=f(bza). Its usual symmetrizing form is tau(a,f)=f(1), so A is symmetric. Its radical is J(Gamma) direct_sum D Gamma. In a product of four radical elements, any term with two dual factors vanishes, and a term with one dual factor evaluates on a product containing three factors from J(Gamma), hence vanishes. Terms with no dual factors vanish too. Thus J(A)^4=0.

The left socle, which equals the two-sided socle because A is symmetric, is

    soc A=0 direct_sum D(Gamma/J(Gamma)).                 (3)

Indeed annihilation by every element of D Gamma forces the Gamma component to be zero, and annihilation by J(Gamma) then says that the functional vanishes on J(Gamma). This socle has dimension three. It equals J(A)^3: if p=y_0 x_0 and f=p^*, then f p, x_0 f y_0, and p f are respectively the three dual idempotents. Each is a product of three radical elements. The reverse inclusion follows from J(A)^4=0 and (3). In particular A has Loewy length exactly four.

Consequently

    B=A/soc A=Gamma direct_sum I,
    I=D Gamma / D(Gamma/J(Gamma)),

is a split square-zero extension of Gamma by the bimodule I. It has dimension 27, J(B)^3=0 and J(B)^2!=0. Inflate each F_m through B->Gamma and A->Gamma; these are the same underlying vector spaces and Gamma actions.

Finite-dimensional tensor-Hom duality and (2) give

    D(D Gamma tensor_Gamma F_m)=Hom_Gamma(F_m,Gamma)=0,

and therefore

    D Gamma tensor_Gamma F_m=0,
    I tensor_Gamma F_m=0.                               (4)

The second vanishing follows by right exactness of tensor from D Gamma onto I.

## 4. Why first extensions survive inflation exactly

For an arbitrary Gamma-bimodule I and the split square-zero extension C=Gamma direct_sum I, let M,N be inflated Gamma-modules. There is a natural vector-space decomposition

    Ext_C^1(M,N)
      = Ext_Gamma^1(M,N) direct_sum Hom_Gamma(I tensor_Gamma M,N).   (5)

Here restriction of extensions to Gamma is split surjective, with section inflation. Its kernel consists of Gamma-split extensions. Choose a Gamma-linear splitting to identify such an extension with N direct_sum M. Since I kills both the submodule and quotient, I can act only by an off-diagonal map I tensor_Gamma M->N. Associativity is exactly bimodule balance and Gamma-linearity, while I^2=0 holds automatically. Changing the Gamma splitting does not change that off-diagonal map, because I acts trivially on M and N. This proves (5) without a change-of-rings assumption.

Apply (5) first with I=D Gamma and then with its quotient from Section 3. Equations (1) and (4) give Ext_A^1(F_m,F_n)=Ext_B^1(F_m,F_n)=0 for every m,n. Hom groups are unchanged by inflation, so the endomorphism and backward-Hom assertions follow as well.

Nonprojectivity over Gamma implies nonprojectivity over A and B: tensoring a projective C-module with Gamma via Gamma tensor_C - produces a projective Gamma-module, whereas this functor fixes an inflated F_m. Since End(F_m)=k, the modules are indecomposable and have no nonzero projective summand. Over the self-injective A, embedding F_m into a finite injective, hence projective, module exhibits it as a syzygy of the cokernel. In fact it is isomorphic to the minimal syzygy: Schanuel gives stable equality with that minimal syzygy, and both are projective-free. A minimal syzygy over a self-injective algebra has no projective summand, since such a summand would split inside the projective cover while lying in its radical. No identification of these different cokernels with the other F_n is asserted.

## 5. Exact positive self-Ext over the symmetric algebra

We use the canonical normalization of Happel's equivalence

    D^b(Gamma-mod) -> stable grmod T(Gamma)

which sends a Gamma-module to its actual inflation concentrated in internal degree zero. Here is a direct verification of this normalization. Grade A with Gamma in degree zero and D Gamma in degree one, and let U be the degree-zero inflation of the regular Gamma-module. Exact inflation, followed by the quotient of D^b(grmod A) by bounded complexes of graded projectives, gives an exact functor H from D^b(Gamma-mod) to stable grmod A. The last identification uses self-injectivity of A.

For Gamma-projectives P,Q, the graded projective cover A tensor_Gamma P -> P has kernel D Gamma tensor_Gamma P in internal degree one. Every positive syzygy of P is therefore supported in internal degrees at least one. For j>0, calculate stable Hom(P,Q[j]) using Hom(Omega^j P,Q); for j<0, use Hom(P,Omega^(-j) Q). Both ordinary graded Hom spaces vanish by their supports.

In cohomological degree zero no nonzero map P->Q factors through a graded A-projective. A graded summand A e generated in internal degree d can meet degree zero only for d=0 or d=-1. For d=0 the image of a map P->A e lies in Gamma e and is annihilated by D Gamma, hence is zero: linear functionals separate the points of Gamma. For d=-1 every map A e->Q is zero because Q has no component in the generator's degree. Consequently H preserves all Hom spaces between shifts of Gamma-projectives, including End(U)=Gamma^op. Finite global dimension and triangle induction prove full faithfulness on D^b(Gamma-mod).

For density, finite Gamma-projective resolutions put all degree-zero inflated Gamma-modules in thick(U). The graded exact sequences

    0 -> D Gamma tensor_Gamma P, in internal degree one
      -> A tensor_Gamma P -> P, in internal degree zero -> 0

then put all Gamma-injectives in internal degree one in thick(U). Finite Gamma-injective resolutions put every Gamma-module in that internal degree there, and iteration gives all positive internal degrees. Shifting the same exact sequences internally so that the kernel has degree zero gives all Gamma-projectives in internal degree minus one; projective resolutions and iteration give all negative degrees. Finally every finite graded A-module has a finite filtration by internal-degree tails whose successive factors are inflated Gamma-modules in single degrees. This proves density and the claimed normalization for the actual modules F_m. It does not infer their identification just from matching simple modules. The grading-shift convention is the source-matched one in HI claim 94; the Serre identity determines it independently of the choice of equivalence.

Let nu=D Gamma tensor_Gamma^L - be the left Serre functor. Under Phi, it is tensoring with O(-3)[2]. This can also be checked without an extra geometric theorem: the monomial Cech calculation gives the natural perfect pairings H^q(O(d)) with H^(2-q)(O(-d-3)), and Beilinson generation extends this Serre pairing from the line-bundle generators to the whole category.

The internal degree shift in the stable graded category corresponds to nu[1]. Forgetting the grading decomposes stable Hom into the finite-support sum of its homogeneous components. Thus for every integer p,

    Hom_st(A)(F_m,F_n[p])
      = direct_sum_(s in Z) Hom_Db(Gamma)(F_m,nu^s F_n[p+s])
      = direct_sum_(s in Z) H^(p+3s)(P^2_k,O(n-m-3s)).    (6)

For finite modules the homogeneous decomposition also respects the ideal of maps through projectives: decompose the maps through an ordinary projective into their homogeneous components, each of which factors through a suitable graded projective shift. Hence no density assertion for arbitrary ungraded modules is used.

Set n=m and p>0. If s=0, only p=0 would contribute, so this term vanishes. For s=-r<0, the twist O(3r) has only H^0, which contributes exactly when p=3r. Its dimension is binomial(3r+2,2). For s>0 the only possible cohomology is degree two, requiring p=2-3s<0, so it gives no positive Ext. This proves the formula in Section 1. It also shows from (6) that Ext_A^2(F_j,F_i)=H^2(O(i-j)), so backward gaps of at least three already have nonzero second extensions.

The construction retains arbitrarily long rigid, backward Hom-orthogonal chains over the desired socle quotient. It does not retain the full positive self-Ext vanishing or the consecutive syzygy compatibility of a hypothetical counterexample. Those conditions cannot be removed from a valid extension of the radical-cube-zero argument.

## 6. Exact sources and evidence boundary

The local catalog was checked before discovery. The original primary paper was then found by targeted lookup in the owner's Benson archive:

* A. A. Beilinson, *Coherent sheaves on P^n and problems of linear algebra*, Functional Analysis and Its Applications 12 (1978), 214-216, DOI 10.1007/BF01681436. Original submitted 10 January 1978; translation of the Russian paper 12(3), 68-69. The source is `[local literature archive: be/beilinson/coherent-sheaves-on-Pn-and-problems-of-linear-algebra.pdf]`. Printed page 215, Section 3, Lemma 2 identifies the polynomial multiplication and higher-Ext vanishing; Section 4, the unnumbered Theorem and its proof establish the equivalence and generation by O(-i), over the arbitrary field k fixed in Section 3. The source image of printed page 215 was inspected because its extracted formulas are visibly garbled. Reusable derivative: `references/derived/text/beilinson-coherent-sheaves-projective-space-1978.txt`; verified image: `references/derived/pages/beilinson-coherent-sheaves-projective-space-1978/coherent-sheaves-on-Pn-and-problems-of-linear-algebra_p2.png`.
* A. Chan, E. Darpo, O. Iyama, R. Marczinzik, *Periodic trivial extension algebras and fractionally Calabi-Yau algebras*, arXiv:2012.11927v4, local `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`: lines 499-523 define nu, state Happel's equivalence and the graded Serre diagram; line 864 gives the shift nu[1]; line 894 identifies simple modules with their inflations concentrated in degree zero. These are the same source and convention already audited in HI claim 94. Passing to the opposite algebra gives our left-module formulation. No later separability or periodicity hypothesis is needed here; Gamma is in any event split over k.

Beilinson's equivalence and the Happel/Serre convention are sourced inputs. The explicit modules, square-zero inflation calculation, actual symmetric socle quotient, and their application to the chain proposal are the agent argument above, with the family and all-degree self-Ext discriminator proposed by root. The independent audit by /root/fresh_arc_route verified the full proof and supplied the direct normalization argument in Section 5. No claim of publication novelty is made. No algebra engine or bounded computational search was used.

## Canonical implications

The source-checked radical-cube-zero ARC theorem is in [the evaluation-kernel note](2026-09-09-203857-evaluation-kernels-and-projective-approximation.md). Its separated hereditary rank argument cannot be extended by retaining only rigidity, backward stable-Hom vanishing and the symmetric socle-quotient condition. The consecutive-syzygy and full self-orthogonality hypotheses still need a new argument. This example adds no classical resolution or allocation. No computation data files were produced.
