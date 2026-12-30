# FDA23-045: the quotient by a generator of endomorphism global dimension three

Date: 2026-11-21T06:28:55+09:00
Agent: Codex

**Question.** [Atlas §13.5, Question 13.41, p. 247](../QUESTIONS.md#fda23-045-bounded-spread-in-a-derived-equivalence-class) asks for a bound on global-dimension differences within one fixed derived-equivalence class. We prove a reduction for enlarging a generator and construct finite global dimensions unbounded at one fixed five-dimensional Frobenius corner with five simples in every endomorphism algebra. An integral derived invariant excludes a common derived class for the explicit family. The reduction identifies exactly the obstacle for equivalences that respect the approximating summands.

## The quotient and the two inequalities

Let R be a finite-dimensional k-algebra and M a finite generator-cogenerator such that every finite R-module Y has an epimorphic right add M approximation M_0→Y with kernel M_1 in add M. This is equivalent to gldim End_R(M)≤3 by Auslander's lemma. Let G=M⊕X, B=End_R(G), let e project onto M, and take C=B/BeB. Equivalently C=End_R(X) modulo maps through add M. Use right B-modules Hom_R(G,−) with action by precomposition. For C nonzero,
```
gldim C ≤ gldim B ≤ gldim C + 4
```
in the extended nonnegative integers. For C=0 the extra summands belong to add M and B is Morita equivalent to End_R(M). No restriction on the number of X summands or on representation type is needed.

Write F(Y)=Hom_R(G,Y) and U_Y for the quotient by maps factoring through add M. U_Y is a right C-module. The approximation supplies the exact sequence
```
0 → F(M_1) → F(M_0) → F(Y) → U_Y → 0.                 (*)
```
Only left exactness of ordinary Hom and the approximation property are used: a map via add M lifts at its last step. Both left terms are projective B-modules in add(eB). For Y∈add G, F(Y) is also projective and U_Y runs through all projective C-modules up to summands. In particular pd_B C≤2. For each C-projective P and C-module V, Ext_B^i(P,V)=0 for i>0 by this projective resolution, since Hom_B(eB,V)=Ve=0. Applying dimension shifting to a C-projective resolution now identifies Ext_C^i(U,V) with Ext_B^i(U,V) in every degree for C-modules U,V; degree zero is immediate for a quotient. This gives the lower inequality and a fully faithful restriction Dᵇ(C)→Dᵇ(B) by truncations. This is a homological ring epimorphism; the explicit resolutions provide the needed verification.

If d=gldim C is finite, every C-module has pd_B≤d+2 by resolving it over C. In (*) the image of F(M_0) has pd_B≤1, so pd_B F(Y)≤d+2. An arbitrary B-module has a projective presentation F(Y_1)→F(Y_0)→Z→0 with Y_i∈add G. The first map is induced by a map of R-modules, and its kernel is F(ker(Y_1→Y_0)). Thus pd_B Z≤d+4. These are bounds for all finite modules, which compute global dimension for a finite-dimensional algebra.

For later use, the restriction image of Dᵇ(C) equals the right orthogonal of thick(eB) in Dᵇ(B). Indeed Hom(eB,Y[i])=H^i(Y)e, so the orthogonal means that every cohomology module is a C-module. Full faithfulness, bounded truncation triangles, and triangle closure of the restriction image prove equality. Therefore an equivalence between two such B's which identifies their subcategories thick(eB) induces a derived equivalence of the two quotients C. Equivalences constructed by keeping the original M projectives fixed have this restriction.

## The wild three-arrow corner

Over an algebraically closed field let R have radical layers (1,m,1), J³=0, with R local Frobenius, m≥2. Let M=R⊕S⊕J, where S is simple. An indecomposable nonprojective module is annihilated by J² by the essential simple socle argument in the [two-loop note](2026-11-21-062259-two-loop-frobenius-generator-bound.md). Apart from S it is an m-arrow Kronecker pencil top V⇉radical W with W=socle. The radical multiplication is a nondegenerate bilinear form, so J is the injective pencil (k^m,k) with its coordinate functionals. The other indecomposable injective pencil is (k,0). Any pencil map from J to an indecomposable noninjective is zero: its image is a quotient of an injective in a hereditary module category, hence injective, so its inclusion would split. For a nonsimple indecomposable Y outside add M the epimorphism
```
R^{dim V} ⊕ S^{dim W} → Y
```
from a projective top cover and a socle basis is a right add M approximation (maps from J therefore factor through S), and its kernel projects isomorphically to J^{⊕dim V}. This verifies the hypothesis of (*). Now take any sum X of indecomposable pencils outside add M. End_R(X) maps onto the endomorphisms of its pencil, by taking top and radical maps; choose vector-space splittings to lift every pencil map. The kernel consists of all top-to-socle maps, all factoring through S. Every map through R has zero pencil part: the incoming nonprojective hits J and its radical hits J², which is annihilated at the target. Every map through J also has zero pencil part by injectivity as above. Thus C is **exactly** End_Kronecker(X).

It follows that adding a single indecomposable pencil gives finite global dimension iff its pencil endomorphism algebra is k, and then the global dimension is ≤4. Indeed C is local and a split finite-dimensional local algebra of finite global dimension has dimension one, by the integral Cartan determinant. More generally a semibrick of pencils has semisimple C and the same bound. This covers arbitrarily large wild bricks.

## Every finite-dimensional algebra occurs as the quotient

Fix m=3 and even fix R once and for all. For example, take basis 1,x_1,x_2,x_3,z with products x_i x_j=δ_ij z, Jz=zJ=0. The coefficient of z gives a nonsingular Frobenius form. For any finite-dimensional k-algebra C' choose finitely many algebra generators a_1,...,a_s. For a finite right C'-module V set W=V^{s+1}. Let U on W be block diagonal with pairwise distinct scalar entries, and let T have identity maps along a one-way chain through all blocks and the actions of a_i on diagonal blocks i=1,...,s (zero on block 0). Form the three-arrow pencil (1,U,T):W⇉W. A morphism is a single map on both spaces, diagonal on the blocks because of U; the identity chain makes all diagonal blocks equal, and the remaining equations say precisely that this map is C'-linear. This is an additive fully faithful functor, preserving indecomposables and reflecting isomorphisms. Every nonzero indecomposable image is outside add M by its equal top and radical dimensions and its invertible first arrow. Take X to be the image of the regular right C'-module. Then End_Kronecker(X)≅C'. For C' basic with t simples, B has exactly t+3 simple types.

Take for C' any of the two-simple smooth algebras of global dimension 2s+1 in [Orlov, Theorem 4.11 and Example 4.14](https://doi.org/10.4213/rm10139e) (the [author's full text](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10139&wshow=paper) gives the construction). For s≥2 the resulting connected B_s have five simples and
```
2s+1 ≤ gldim B_s ≤ 2s+5.
```
Connectedness follows since every summand type of G is joined to the R summand by nonzero Hom; a block decomposition would make these Hom spaces zero. The following computation separates these representatives numerically.

## Why this specific unbounded family cannot solve the Atlas question

Work in the projective basis with H_{ij}=dim Hom(G_i,G_j), using the order R,S,J, then the two pencil summands. For a three-arrow pencil summand with top and socle dimensions t_i,t_i, replace its basis vector by [X_i]−t_i[R]−t_i[S]+t_i[J]. Applying the same integral change on rows and columns preserves the Cartan bilinear form up to congruence. The result is
```
          ( H   0 )            (5 1 4)
          ( t d C₀)       H =  (1 1 1),    d=(0,2,1).
                               (4 3 4)
```
Here C₀ is the 2×2 pencil endomorphism Cartan matrix and t is a two-entry column. Indeed the old-to-new columns vanish by the base approximation. Before the change the row from a pencil with dimensions (t_i,t_i) to R,S,J is (2t_i,t_i,2t_i): the Frobenius duality gives the first, and Hom from a pencil to the sink injective has dimension equal to its socle-space dimension. Thus the new-to-old entries are t_i d. The bottom block is C₀ because in Hom_R(X_i,X_j) the top-to-socle term of dimension t_i t_j is removed by the column operation.

Let h=(C₀)₁₂−(C₀)₂₁. The symmetrization of the integral Euler form on perfect complexes is a derived invariant up to unimodular congruence. Its determinant here is
```
−32(4 det C₀ − h²) + 16 tᵀ adj(C₀+C₀ᵀ)t.                 (**)
```
Indeed H+Hᵀ has determinant −32 and d adj(H+Hᵀ)dᵀ=−16. Take the block determinant (the off-diagonal coupling has rank one) and use det(C₀+C₀ᵀ)=4 det C₀−h². These computations use the projective Hom form, with no alleged invariance of Cartan trace.

In the explicit block embedding of the regular right C'-module, t=p C₀ᵀ1, where p is the number of copies used in W, and 1=(1,1)ᵀ; the column sums count dimensions of the indecomposable right projectives. For any 2×2 C₀,
```
C₀ adj(C₀+C₀ᵀ) C₀ᵀ = (det C₀)(C₀+C₀ᵀ),
```
by linearity of the two-by-two adjugate. For the positively path-graded finite-global-dimension Orlov examples det C₀=1: graded simple resolutions give a polynomial inverse to the graded Cartan matrix, whose constant term is the identity. Evaluating at one proves this equality. Since 1ᵀC₀1=dim C', formula (**) specializes to
```
32 (h² − 4 + p² dim C').
```
It tends to infinity on Orlov's inputs (their numbers of arrows already tend to infinity), even if the block embedding uses different numbers p≥1 of copies. No single derived class can contain a subsequence of these B_s of unbounded global dimension. This explicitly eliminates the direct regular-module encoding as a counterexample, independently of whether equivalences preserve e.

## A compact-input test that also excludes nonstandard encodings

Here m is the number of reverse arrows in Orlov's input, and the Frobenius corner still has three loops. In [Orlov §4.3, relations (1)–(3), Lemma 4.5 and Theorem 4.11](https://doi.org/10.4213/rm10139e) take the forward arrow space of dimension two and m reverse arrows b_i. Choose distinct lines ℓ_0,...,ℓ_m, V_i=ℓ_{i−1}, W_i=ℓ_i (1≤i≤m). The intersection graph has the path b_m→v_m→b_{m−1}→...→b_1→v_1 and only downward shortcuts, so the global dimension is 2m+1. Its Cartan matrix up to transpose is
```
C₀ = ((m+1,m+2),(m,m+1)).
```
Indeed besides the two idempotents and arrows there are m length-two paths on each diagonal and m forward cubic paths. Here h²=4, and (**) reduces to 32(m+1)(t_1−t_2)². Thus in any single derived class with unbounded m, realizations by equal-top-and-socle pencils must have t_1=t_2=t on an unbounded subsequence. More precisely for all sufficiently large m the difference must vanish.

For t_1=t_2 the last two rows and columns of the symmetrized form are identical. Subtracting the last from the preceding corresponding basis vector gives a zero row and column. The determinant of the remaining four-dimensional block is
```
det(H+Hᵀ) · 2(m+1) − t² d adj(H+Hᵀ)dᵀ = 16(t²−4(m+1)).
```
Its absolute value is the gcd of the four-by-four minors (zero if all vanish), invariant under integral unimodular congruence. A faithful representation imposes a strict enough lower bound on t to force this invariant to grow.

To see this, write the two forward maps of any faithful representation as x,y:A→D with dim A=dim D=t and b_i:D→A. Set U=Σ im b_i, K=∩ ker b_i. The relations b_i c b_j=0 give xU+yU⊆K. Choose x generically in the forward space, avoiding all V_i,W_i; the m cubic elements x b_i x are independent by Lemma 4.5 (equivalently the degree-three part is ⊕_i(C/W_i)⊗b_i⊗(C/V_i)). Their actions remain independent by faithfulness. All factor through the two fixed maps x_U:U→K and x̄:A/U→D/K. Thus
```
m ≤ rank(x_U) rank(x̄).
```
Their ranks sum to at most t. Equality requires dim U=dim K and both maps invertible, since the sum is at most min(dim U,dim K)+t−max(dim U,dim K). If the sum is smaller, m≤(t−1)²/4. In the equality case express the distinct W_i as k(y−λ_i x). Then im b_i consists of eigenvectors of x_U⁻¹ y_U with eigenvalue λ_i. Each is nonzero by faithfulness, so m≤dim U≤t. This proves m≤max(t,(t−1)²/4). In particular for m→∞ one has t≥1+2√m eventually (when t≥m the same inequality holds for large m). Hence the gcd above is unbounded.

This argument applies to every realization of these C₀-algebras by two three-arrow pencils with equal top and socle dimensions individually, even without an invertible chosen arrow. The pencil action on the top spaces of their direct sum is faithful: the images of all arrows span the bottom space of each indecomposable, so a pencil morphism is determined by its top map. This gives exactly the faithful two-vertex representation used above (use the opposite if needed, interchanging the line families). Consequently merely replacing the regular block encoding by a more economical square-pencil encoding still cannot put an unbounded subsequence of these inputs in one derived class. For rectangular pencils (v_i,w_i), the lower-left block of the changed Cartan form has rows (0,3v_i−w_i,v_i), using [X_i]−v_i[R]−w_i[S]+v_i[J]; unlike the square case these rows may be independent.

## Removing the square-pencil assumption for the line-chain inputs

In fact **no** realization of the preceding line-chain algebras as endomorphisms of two rectangular three-arrow pencils produces an unbounded subsequence of the corresponding B's in one derived class. Here are the integral invariants and proof.

Order the two summands so C₀=((m+1,m+2),(m,m+1)). Write (v,w),(p,q) for their respective dimensions (top,bottom), Δ=(v−p,w−q), δ=pw−qv, and Q(x,y)=x²−3xy+y². In the integral projective basis from above the Cartan matrix is
```
A = ((H,0),(D,C₀)),      D=((0,3v−w,v),(0,3p−q,p)).
```
The old-to-new zero block uses the same projective-and-socle approximation as before. For a new-to-old row use (v+w,v,v+w)−v row_R−w row_S+v row_J. The lower-right pencil block remains C₀ since the removed term in Hom is v_i w_j.

Let c_i be the coefficient of z^i in det(A+zAᵀ), invariant under integral congruence. Direct determinant expansion gives
```
c₁ = −4(m+1) Q(Δ) + 10δ − 19,
c₂−3c₁ = 5((δ−4)²−1).
```
These two identities can be checked by forming the displayed 5×5 matrix; the [exact verification script](2026-11-21-wild-corner-euler-check.py) also checks them symbolically. For a single derived class δ consequently takes finitely many integral values. Then the first equation implies Q(Δ)=0 for all sufficiently large m in that class. Its two slopes are irrational, so Δ=0. Both summands have the same dimension vector (v,w), and δ=0. The last two symmetrized rows and columns agree. Their four-by-four minor gcd is now
```
16 |4(m+1)+Q(v,w)|.
```
Indeed the lower 2×2 corner of (H+Hᵀ)⁻¹ is ((−1/2,3/4),(3/4,−1/2)), so the Schur complement computation with (3v−w,v) gives the formula. Congruence in a fixed class forces 4(m+1)+Q(v,w) bounded, in particular Q(v,w)<0 for large m.

We can apply simultaneous Kronecker reflections to **both pencils** solely to obtain another faithful realization of their common endomorphism ring. There is no assertion that a reflection preserves the derived class of B. If w>3v/2, replace (v,w) by (3v−w,v) using sink reflection and exchange of vertex names. Explicitly take the kernel of V³→W and the three projections to V. On indecomposables other than the simple sink the displayed map is onto, and taking the cokernel of the joint injection recovers the original object and all morphisms. If v>3w/2 use the inverse construction. The negative value of Q is unchanged, so the two indecomposables never become simple. The sum of the coordinates strictly decreases in each chosen step. Eventually their common vector (a,b) satisfies 1≤max(a,b)/min(a,b)≤3/2. Writing t=min(a,b), this gives Q(a,b)≤−t²: when a=t, Q(a,b)+a²=(b−a)(b−2a)≤0, and the formula is symmetric.

Both the top and the bottom realizations of the endomorphism ring of the reflected pair are faithful. Generation of the bottom by all arrow images makes a morphism determined by its top; the common kernel of all arrows is zero since otherwise a source simple would split off, so it is also determined by its bottom. Use the smaller space of dimension t at each of the two idempotents. The faithful-representation rank bound of the preceding section applies to the same line-chain algebra. Thus t≥1+2√m for large m. It follows that
```
4(m+1)+Q(v,w) ≤ 4(m+1)−(1+2√m)² = 3−4√m.
```
This contradicts the fixed integral minor gcd and proves the exclusion for all rectangular realizations as claimed.

For a different two-simple input with Cartan matrix ((a,b),(c,d)), the same expansion gives the reusable screen
```
c₂−3c₁ = 5((δ−2(b−c))²−(ad−bc)).
```
In particular for inputs of Cartan determinant one the signed area δ must track twice the off-diagonal difference up to a bounded error. This is necessary, not sufficient for any equivalence.

## Boundary for the Atlas question

The reduction turns a proposed family of moving Kronecker summands into a concrete smaller endomorphism algebra whose finite global dimension differs by at most four. In the displayed family an equivalence preserving the subcategory of the three old projectives would already have to identify the derived categories of the chosen C' inputs. Consequently a mutation argument that only replaces X cannot independently bypass that issue. [Chang–Tang, November 2026, Problem 2](https://arxiv.org/html/2611.12492) records the boundedness question and treats gentle derived classes. These proofs and constructions give no claim to priority or resolution of the unrestricted question.

**再開点。** 三本 Kronecker の非 brick 一個だけを追加すると大域次元は無限になる。有限かつ非有界にするには少なくとも二つの追加直和因子を使える。上記の五単純族はその存在を与える。上の正則加群のブロック埋め込みは (**) で排除された。二次元の順矢空間に異なる直線を鎖状に並べる入力は、長方形も含む全三本 Kronecker 実現で除外された。再開するなら、別の入力（例えば Orlov 例 4.14 の n=m, k=1）に対し、正則加群のブロック埋め込み以外で δ−2(b−c) を有界にする二表現を構成する。続いて c₁ と整対称形式の小行列式を照合し、初めて元の三射影を動かす tilting mutation を試す。この構成では導来同値の証明には至っていない。
