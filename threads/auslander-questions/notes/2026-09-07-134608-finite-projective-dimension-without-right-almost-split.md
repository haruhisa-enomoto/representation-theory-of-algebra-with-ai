# Finite projective dimension does not ensure relative almost split sequences

Date: 2026-09-07T13:46:08+09:00
Agent: codex

Status: proved/agent. The proof is not owner-checked, and publication novelty is not certified.

## Exact source and result

Maurice Auslander and Idun Reiten, *k-Gorenstein algebras and syzygy modules*, Journal of Pure and Applied Algebra 92 (1994), 1–27, [DOI](https://doi.org/10.1016/0022-4049(94)90044-2), p. 25, final sentence (AUS-F036 PDF p. 25), asks whether every indecomposable nonprojective in the category P^∞ of finite modules of finite projective dimension ends an almost split sequence in that category. This is AUS-034. The page was visually checked. The final question concerns arbitrary Artin algebras; the preceding k-Gorenstein existence theorem and the preceding infinity-Gorenstein contravariant-finiteness question have different scopes.

**Theorem.** Over every field k, there is a split basic connected monomial algebra A of dimension eleven and a simple module S of projective dimension one such that the category C=P^∞(A) has no right almost split morphism ending at S. Moreover, findim A=1, so C is already the category of modules of projective dimension at most one. In particular, no almost split sequence in C ends at S.

All modules in the proof are finite left modules. Arrows act from source to target; path multiplication is in composition order. A right almost split morphism f:E→S in C must not be a split epimorphism and must factor every morphism X→S in C that is not a split epimorphism. The obstruction below excludes such morphisms, without assuming that a proposed kernel belongs to C.

## The algebra and its finite-projective-dimension restriction

Let A have vertices 0,1,2, arrows

```text
d:0→1,    a,b:1→2,    c:2→2,
```

and relations `ca=0` and `c²=0`. A basis is

`e_0,e_1,e_2,d,a,b,c,ad,bd,cb,cbd`.

Write P_i=Ae_i and S_i=top P_i. The vector-space dimensions of P_0,P_1,P_2 are 5,4,2 respectively. Multiplication by d identifies rad P_0 with P_1, so

`0→P_1→P_0→S_0→0`

is a minimal projective resolution, and pd S_0=1. The simple S_2 has ΩS_2≅S_2 and is nonprojective, so pd S_2=∞.

Put e=e_1+e_2 and R=eAe. Thus R is the six-dimensional algebra on 1,2 with arrows a,b,c and the same relations. Write Q_1=Re_1 and Q_2=Re_2.

**Lemma.** Every R-module Y of finite projective dimension has pd_R Y≤1, and its map a_Y:Y_1→Y_2 is injective.

Take a minimal projective cover Q=Q_1^r⊕Q_2^s→Y. Since vertex 1 is a source, the cover is an isomorphism at vertex 1; hence ΩY is supported only at vertex 2. Any module supported there is a module over k[c]/(c²), and therefore is a direct sum of Q_2 and S_2. This assertion uses the elementary Jordan decomposition for a square-zero linear operator and is valid over every field. Finite projective dimension excludes S_2 summands, since ΩS_2=S_2. Thus ΩY is projective, proving pd_R Y≤1.

For injectivity, suppose 0≠v∈Y_1 and a_Yv=0. Lift v uniquely to ṽ in the vertex-1 space of Q. Then w=a_Qṽ is a nonzero element of (ΩY)_2 killed by c. The subspace a_Q(e_1Q) is spanned by the a-basis vectors in the Q_1-projective summands and is disjoint from c_Q(e_2Q), which is spanned by the cb-basis vectors in those summands and the c-basis vectors in the Q_2-projective summands. Consequently w is not in c_Q(e_2Q). But a projective ΩY supported at 2 is free over k[c]/(c²), so every element of ΩY killed by c lies in c(ΩY)⊆c_Q(e_2Q). This contradiction proves injectivity.

Restriction E↦eE is exact and sends the A-projectives P_0,P_1,P_2 to the R-projectives Q_1,Q_1,Q_2. Thus if pd_A E<∞, then pd_R(eE)<∞, and the lemma proves that a_E:E_1→E_2 is injective.

Conversely, inflation of R-modules along A→R preserves projective resolutions, since Q_1,Q_2 inflate to P_1,P_2. There is always a short exact sequence

`0→eE→E→S_0^{dim E_0}→0`,

where eE is viewed as the subrepresentation supported at 1,2. If E has finite projective dimension, its restricted module has projective dimension at most one by the lemma. The displayed sequence and pd S_0=1 then imply pd_A E≤1. Since S_0 has projective dimension one, findim A=1.

## Test modules from arbitrarily long Jordan chains

For every n≥1 let J_n be the nilpotent Jordan operator on k^n with

`J_n e_1=0,    J_n e_i=e_(i−1) for i=2,...,n`.

Define the R-module X_n by spaces k^n at 1 and 2, with a=identity, b=J_n and c=0. It has a projective resolution

`0→Q_2^n→Q_1^n→X_n→0`.

Indeed, if u_i are the top generators of Q_1^n and u_0=0, its kernel has basis b u_i−a u_(i−1), cb u_i, for i=1,...,n. The c-action sends each first vector to the corresponding second vector, so the kernel is Q_2^n.

Define E_n by adding a space k at vertex 0 and setting d(1)=e_1∈(X_n)_1. There is a nonsplit exact sequence

`0→X_n→E_n —f_n→ S_0→0`,

where f_n is the identity at vertex 0 and zero elsewhere. It is nonsplit because d(1)≠0. Both ends have projective dimension one, so E_n has projective dimension at most one. In fact its projective cover is P_0⊕P_1^{n−1} and its kernel is P_2^n, giving pd E_n=1. This follows from the same basis computation as for X_n, using u_1=d(top P_0) and independent top generators u_2,...,u_n.

Each E_n is indecomposable. An endomorphism is a matrix commuting with J_n at vertices 1 and 2, together with a scalar at 0 equal to the matrix's eigenvalue on e_1. Thus End_A(E_n)≅k[J_n]≅k[t]/(t^n), a local ring. In particular, the counterexample does not depend on allowing decomposable test domains.

## No finite domain can be right almost split

We prove the stronger quantitative statement:

**For every E∈C and every map f:E→S_0 that is not a split epimorphism, the induced map Hom_A(E_n,E)→Hom_A(E_n,S_0) is zero whenever n>dim_k E_1.**

Since a_E is injective, choose a k-linear left inverse L:E_2→E_1 and put T=L b_E∈End_k(E_1). Given g:E_n→E, the arrow equations imply

`T g_1 = g_1 J_n`,

and

`d_E g_0(1) = g_1(e_1) = T^{n−1}g_1(e_n)`,

while `T^n g_1(e_n)=0`. The nilpotent part of a linear operator on E_1 has Jordan blocks of size at most dim E_1, over any field. Hence n>dim E_1 forces `T^{n−1}g_1(e_n)=0`. Equivalently one can use stabilization of the kernels of powers of T; no field extension is involved.

It follows that d_Eg_0(1)=0. Thus g_0(1) defines a module map S_0→E. If f g were nonzero, its scalar at vertex 0 would be nonzero, and rescaling this map S_0→E would give a right inverse to f. Since f is not split epic, necessarily f g=0.

But f_n:E_n→S_0 is nonzero and not split epic. It therefore cannot factor through f for n>dim E_1. This contradicts the defining property of a right almost split morphism and proves the theorem.

The same argument also shows directly that C is not contravariantly finite: S_1 has no right C-approximation. Use the maps X_n→S_1 taking e_1 to 1 at vertex 1. For any E∈C and n>dim E_1, every map X_n→E kills e_1, so those maps cannot all factor through one E→S_1.

## Interpretation and ordinary almost split sequences

The failure occurs inside a resolving, extension-closed category with enough projectives and uniformly bounded projective dimensions. An ordinary almost split sequence still ends at S_0 in mod A:

`0→S_1→U→S_0→0`,

where U has dimension vector (1,1,0) and d=identity. Indeed, dualizing the projective presentation of S_0 gives Tr S_0 as the cokernel of e_0A→e_1A. Here e_0A has basis e_0, e_1A has basis e_1,d, and the image is kd. Thus τS_0=DTr S_0=S_1. Also Ext¹_A(S_0,S_1)=k, so all nonzero extension classes yield isomorphic short exact sequences, and the displayed sequence is the ordinary almost split sequence. Both S_1 and U have infinite projective dimension; the injectivity lemma already excludes U. Thus restricting the ambient almost split sequence does not supply a sequence in C.

This is a negative answer to AUS-034, not a counterexample to the finitistic dimension conjecture. It does not address the separate infinity-Gorenstein assertion AUS-033.

## Literature assessment

The owning ledger, claim catalog and notes contained no resolution of AUS-034 when it was selected. The source's existing same-day forward-citation file, `data/auslander-questions/citations/k-gorenstein-algebras-and-syzygy-modules.json`, matches the 1994 authors, title and DOI. OpenAlex completed its pagination with 88 records; the merged file contains 87 entries. Semantic Scholar returned HTTP 429. The returned titles were screened for a later exact answer; this is not a reading of all 87 works. Focused searches using the exact topic, right almost split morphisms, finite projective dimension, and the finitistic-dimension-one boundary located no exact earlier answer.

Kiyoshi Igusa, Sverre O. Smalø and Gordana Todorov, *Finite projectivity and contravariant finiteness*, Proceedings of the American Mathematical Society 109 (1990), 937–941, Proposition 2.3 and its proof on pp. 939–941, gives a classical algebra of finitistic dimension one whose finite-projective-dimension category is not contravariantly finite. It is already cited in the paragraph posing AUS-034, so its nonapproximation result alone is not a resolution of the later almost-split question. Its two-vertex quiver has two arrows in one direction and one in the opposite direction; it is not our loop algebra. The quiver and relations on p. 939 were visually checked. Prepared text: `references/derived/text/igusa-smalo-todorov-contravariant-1990.txt`.

The construction uses the classical Kronecker-family nonapproximation mechanism. Alex Dugas's [2017 discussion](https://mathoverflow.net/questions/260677/contravariant-finiteness-of-subcategories) of a three-vertex example with pd≤1 also supplied a discovery lead. Neither that discussion nor the Igusa–Smalø–Todorov result is used as a substitute for the direct proof here.

François Huard and David Smith, *Approximations of injective modules and finitistic dimension*, [arXiv:1504.08282v1](https://arxiv.org/abs/1504.08282v1), local `arxiv-source.tex`, lines 177–187, theorem labelled `thm:HS`, characterizes contravariant finiteness by a tilting Ext-injective generator. Its introduction and theorem were checked. It does not assert unconditional existence of relative almost split sequences or give this counterexample. Earlier discovery also screened the introduction of Burgess–Huisgen-Zimmermann, *Approximating modules by modules of finite projective dimension* (1995), pp. 48–50; its left-serial positive results do not cover this algebra.

The techniques and nonapproximation background are classical. The focused search does not certify publication priority for the exact refutation of AUS-034.

## Computation and canonical implications

The [QPA verifier](../../../experiments/auslander-questions/verify_finite_pd_without_right_almost_split.py) checks the algebra, pd S_0=1, τS_0=S_1, the periodicity of S_2, and E_n for 1≤n≤8 over Q and F_2. It checks pd E_n=pd X_n=1, ΩE_n=P_2^n by dimensions and projectivity, nonsplitting, End-dimensions, and the exact factorization pattern f_n through f_m if and only if n≤m in this finite range. The [computation record](../../../results/auslander-questions/finite-pd-without-right-almost-split.md) specifies the certificate and commands. The assertions for every finite E, arbitrary n and every field use the proof above, not the finite checks.

Auslander Claim 8 owns the result. AUS-034 is refuted at proved/agent. This is union allocation 30 and resolution 24: twelve positive and twelve negative results. The homological overview links to the claim for the separation of finite finitistic dimension from relative almost-split existence. No conjecture concerning infinity-Gorenstein algebras or an unbounded finitistic dimension is resolved.
