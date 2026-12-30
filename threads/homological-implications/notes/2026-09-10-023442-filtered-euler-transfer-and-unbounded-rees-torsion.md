# Finite injective dimension, filtered Euler transfer, and an all-degree Rees obstruction

Date: 2026-09-10T02:34:42+09:00
Agent: /root/fresh_nakayama_route; independently audited and consolidated by /root and /root/fresh_arc_route
Status: proved/agent; independently audited; no publication-novelty claim. This is a Strong Nakayama comparison, not a resolution for arbitrary algebras.

## 1. The exact filtered extension

Let A be a finite-dimensional algebra over any field, J=rad A, and G=gr_J A. Suppose

    id(_G G)=n<infinity.                              (1)

Then id(_A A)<=n, and the ordinary regular Euler matrices of A and G agree, with the same simple-module and primitive-idempotent labels. Consequently the positive-graded finite-id theorem proves Strong Nakayama for EVERY finite left A-module. Its quantitative estimate transfers as well.

Here is a direct filtered-resolution justification, including the finiteness needed for the Euler assertion. Give each simple S_i the filtration concentrated in degree zero. A finite graded projective cover of gr S_i lifts to a strict filtered epimorphism from a finite sum of appropriately shifted Ae_j. At every stage lift homogeneous generators of the associated graded kernel and repeat. Finite filtrations make surjectivity and strictness follow from their associated graded versions. With the induced kernel filtrations this constructs a filtered projective resolution P_* of S_i such that gr P_* is a genuine graded G-projective resolution of S_i. The A-resolution need not be minimal.

Filter Hom_A(P_*,Ae_j) by map degree, with Ae_j carrying its radical filtration. Since the P_q are sums of shifted Ae_l, its associated graded complex is exactly

    Hom_G(gr P_*,G e_j).

The filtered-complex spectral sequence therefore has first cohomology page

    Ext_G^q(S_i,G e_j)                               (2)

with its internal-degree decomposition, and limit gr Ext_A^q(S_i,Ae_j). Every term of the filtered Hom complex is finite-dimensional and has a finite filtration. In each total degree the finite filtration stabilizes, so the spectral sequence converges to the stated cohomology filtration. Under (1), page (2) is also finite-dimensional in TOTAL: only q=0,...,n can occur, and every individual Ext group is finite-dimensional. Thus the ordinary alternating sum is legitimate on every later page and at the limit. It gives

    sum_(q=0)^n (-1)^q dim_k Ext_A^q(S_i,Ae_j)
      =sum_(q=0)^n (-1)^q dim_k Ext_G^q(S_i,G e_j).    (3)

It also gives Ext_A^q(S_i,A)=0 for q>n, which implies id(_A A)<=n. Equation (3) is entrywise, so it retains the right-module components and the division-ring weights of the nonsplit Euler calculation. The simple division rings of A and G agree. Ordinary finite Euler additivity then extends the invertible Euler matrix to every finite ungraded A-module, just as in the positive-graded theorem.

For a basic A with simple division dimensions delta_i and Delta=diag(delta_i), let F_G be the right composition-multiplicity Euler matrix on left simples. Then F_A=F_G and

    dim_k M <= ||Delta F_G^(-1) Delta^(-1)||_1
                  sum_(q=0)^n dim_k Ext_A^q(M,A)

for every finite left module M. One may replace the constant by its ceiling. For a nonbasic A, ordinary Morita reduction gives the same qualitative conclusion and a dimension estimate with the corresponding Morita constant.

No claim is made that (1) follows from finite id(_A A). The next calculation shows that this missing implication fails even when A is symmetric.

## 2. A symmetric algebra whose radical associated graded algebra has infinite injective dimension

Over any field k set

    A=k[x,y]/(xy,x^2-y^3,y^4).

This commutative local algebra has basis 1,x,y,y^2,y^3 and radical J=(x,y). Its radical powers are

    J^2=span(y^2,y^3), J^3=k y^3, J^4=0.

The coefficient functional tau(y^3)=1, zero on the other basis elements, defines a nondegenerate associative symmetric pairing tau(ab): the basis 1,y,y^2,y^3 pairs antidiagonally, while x pairs with itself by x^2=y^3. Hence A is symmetric and id(_A A)=0.

Its radical associated graded algebra is

    B=gr_J A=k[X,Y]/(X^2,XY,Y^4),                    (4)

where X,Y have degree one. Indeed x^2=y^3 has higher radical order than two. In B the socle is kX plus kY^3. We now compute all positive regular Ext groups of the simple module directly, rather than merely invoke the local non-Gorenstein criterion.

Put K=B/(X,Y) and V=YB. Then

    Omega K=J_B=kX direct_sum YB = K direct_sum V,
    Omega V=ann_B(Y)=kX direct_sum kY^3 = K^2.        (5)

Here multiplication by Y is the displayed projective cover B->V. Moreover

    dim Hom_B(K,B)=2,
    Hom_B(V,B)=ann_B(X,Y^3)=J_B, of dimension 4.

The restriction B=Hom_B(B,B)->Hom_B(J_B,B) has rank 5-2=3. Since the latter Hom space has dimension 2+4=6,

    dim Ext_B^1(K,B)=3.

Similarly restriction B->Hom_B(K^2,B) in the resolution of V has rank 5-4=1, whereas Hom_B(K^2,B) has dimension 4. Thus

    dim Ext_B^1(V,B)=3.

Using (5) and dimension shifting, the pair of positive Ext dimensions satisfies

    mu_(i+1)=mu_i+nu_i, nu_(i+1)=2mu_i,
    mu_1=nu_1=3.

Therefore, for every i>=1,

    dim Ext_B^i(K,B)=dim Ext_B^i(V,B)=3*2^(i-1).      (6)

In particular id(_B B)=infinity. This calculation works unchanged in every characteristic.

The original A itself admits the positive weights |x|=3, |y|=2. The example concerns the canonical radical filtration specifically; it is not an assertion that A has no useful positive grading.

## 3. The canonical Rees algebra and actual regular-dual torsion

Let S=k[t] and form the extended radical Rees algebra

    R=sum_(d in Z) J^d A t^(-d),

with J^d A=A for d<=0. Its canonical S-basis is

    1, X=x t^(-1), Y=y t^(-1), Y^2, Y^3.

The multiplication above gives an S-algebra presentation

    R=S[X,Y]/(XY,X^2-tY^3,Y^4).                      (7)

This is finite free of rank five over S. Reduction modulo t is B, and inverting t gives A[t,t^(-1)]. The Rees module of the simple A-module k is the ACTUAL module

    mathcal K=S, with X and Y acting as zero.

Take a resolution P_* of mathcal K by finite free R-modules and put

    H^i=H^i Hom_R(P_*,R)=Ext_R^i(mathcal K,R).

The ring R is noetherian and finite over S, so the H^i are finitely generated S-modules. Every syzygy in P_* is S-free: it is an S-submodule of a finite free module, and the successive quotients are S-free by induction from mathcal K. Thus reduction modulo t of P_* is a genuine free B-resolution of K.

Generic symmetry implies

    H^i[t^(-1)]=0 for EVERY i>=1.                    (8)

Each positive H^i is consequently a finite t-primary S-module. The degree-zero group is explicit. An element of R annihilated by both X and Y must be an S-multiple of Y^3: multiplication by Y first leaves only the X and Y^3 coefficients, and X times an X coefficient is that coefficient times tY^3. Since S is a domain, the X coefficient vanishes. Hence

    H^0=S Y^3.                                      (9)

The termwise multiplication-by-t sequence for Hom_R(P_*,R) gives exact sequences

    0 -> H^i/tH^i -> Ext_B^i(K,B) -> H^(i+1)[t] -> 0. (10)

At i=0, the map from H^0/tH^0 identifies its image with kY^3 in soc B=kX plus kY^3. Thus

    dim_k H^1[t]=1.

For i>=1 let lambda_i be the number of cyclic S/(t^a) summands of H^i. Equivalently,

    lambda_i=dim_k(H^i/tH^i)=dim_k H^i[t].

Equations (6) and (10) give

    lambda_1=1,
    lambda_i+lambda_(i+1)=3*2^(i-1).

It follows by induction that

    lambda_i=2^(i-1) for EVERY i>=1.                 (11)

In particular the canonical regular Rees dual has nonzero torsion cohomology in EVERY positive degree, despite the original algebra having injective dimension zero and all positive generic regular Ext groups vanishing. Formula (11) determines the number of elementary t-primary summands; it does not assert their exponents.

## 4. Scope for the current classical attack

The positive result in section 1 is an exact filtered extension of the positive-grading Euler theorem. Its hypothesis is finite injective dimension of the associated graded regular module. The example shows why finite injective dimension on the original algebra cannot replace that hypothesis in the argument: infinitely many special regular-Ext groups are canceled by actual Rees torsion.

This is an all-degree obstruction retaining the canonical regular target and finite original self-injective dimension. It does not use a substitute test module as the target, does not merely prescribe a long finite Ext window, and does not depend on a field extension.

The generic simple in the example has nonzero Hom_A(k,A). Consequently it is not a Strong Nakayama witness. The extra degree-zero vanishing in a hypothetical witness may still impose a stronger constraint; nothing here removes that remaining possibility.

The practical next distinction is therefore precise: prove a new constraint that uses Hom_A(M,A)=0 together with all positive vanishing, or obtain a finite exact replacement controlling the action on the Euler radical. Finite original injective dimension alone does not justify finite total support of the canonical filtered Euler calculation.

## 5. Dependencies and canonical implications

The filtered transfer uses [GSC67](../../gorenstein-symmetry-proof/notes/2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md)
and the strict filtered resolutions proved in section 1. Sections 2–3
are direct algebraic proofs; the termwise base-change sequence is also
proved there. These are symbolic all-field proofs, not bounded engine
computations, and no computation data files are needed.

GSC67 records the filtered Euler extension. HI111 records the all-degree
regular Rees obstruction alongside its independently useful
[finite-window family](2026-09-10-013400-radical-degeneration-and-arbitrarily-long-ext-vanishing.md).
The new example is not a nongradable algebra: A admits weights |x|=3
and |y|=2. Its significance is the failure of its canonical radical
filtration to preserve finite injective dimension, with explicit torsion
in every positive regular Rees Ext group. The Hom-zero condition of a
hypothetical Strong Nakayama witness remains essential and untested by
this example. No full classical conjecture is resolved; the goal and
resolution counts remain unchanged.

The local source catalog and a focused public comparison were checked.
No new external theorem is load-bearing, no source was downloaded, and
publication novelty is not certified.
