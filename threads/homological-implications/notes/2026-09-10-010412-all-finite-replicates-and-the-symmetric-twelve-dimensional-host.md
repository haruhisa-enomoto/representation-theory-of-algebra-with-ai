# All finite replicates and the symmetric twelve-dimensional host

Date: 2026-09-10T01:04:12+09:00
Agent: /root
Status: proved/agent
Provenance: /root/fresh_nakayama_route proved the boundary normalization, adjacent recurrence and Kronecker cancellation. /root supplied the all-characteristic matrix extension and integrated the Tachikawa consequence. /root/fresh_arc_route, /root/fresh_gsc_route and /root independently audited the load-bearing matrix, kernel/cokernel splitting and induction arguments. The source provenance and scope are recorded in section 9.

## 1. Statement and conventions

Over any field k let A have basis 1,a,b,c,w0,w1, with

    ac=ba=w0, bc=ca=w1,

all other products of radical basis elements zero. Put J=rad A and W=J². Thus soc(_A A)=kb+W, soc(A_A)=W, Jb=0, bJ=W, and the kernel of the k-linear operator L_b on A is soc(_A A).

Let R=C_m(A) be the lower triangular replicated algebra on vertices 0,...,m, with diagonal A, adjacent lower blocks DA, and products of consecutive DA blocks zero. Then every finite RIGHT R-module X satisfying Ext_(Rop)^{>0}(X,R)=0 is projective, for every m>=0.

Equivalently, every finite LEFT R-module M satisfying Ext_R^{>0}(DR,M)=0 is injective. Write I_i=D(e_i R). Here I_0=DA at vertex zero and I_i=R e_(i-1) is projective-injective for i>=1. Consequently the full condition is equivalent to Ext_R^{>0}(I_0,M)=0.

Take a minimal injective coresolution I of M and write C_i for its diagonal complexes of finite LEFT A-free modules. In particular C_0=Hom_R(I_0,I), where source precomposition by End_R(I_0)=Aop gives the stated LEFT A-action. Hom means all maps in the ungraded argument; no gradability of M is assumed. The exceptional DA complex is U=DA tensor_A C_0. At vertex zero there is an actual exact sequence of complexes

    0 -> U -> e_0 I -> C_1 -> 0                     (1)

when m>=1. Its connecting homomorphism is induced by the actual adjacent differential, denoted alpha. The middle complex is exact in positive degrees. The tail C_0 is exact by the full Ext hypothesis.

## 2. All-field linear boundary normal form

The Ringel–Zhang application in the [exact-boundary note](2026-09-09-234817-full-ext-vanishing-and-periodic-exceptional-boundaries.md), with its exact source match, says that C_0 is either eventually zero or has a tail of constant free rank t>0 with

    delta_n(J C_0^n)=W C_0^(n+1),
    ker delta_n contained in J C_0^n.              (2)

The entire ungraded tail can be linearized by an actual chain isomorphism, in every characteristic. Namely, write delta_n=D_n+epsilon_n with linear and quadratic entries. The maps D_n and delta_n agree on radicals; (2) makes D_n injective on scalar tops, and implies equality of their kernels and images. Thus D is exact. Solve

    D_n H_n=H_(n+1)D_n-epsilon_n

with linear-entry H_n. Every finite window is soluble backwards using D_n(J C_0^n)=W C_0^(n+1). Finite consistency solves the whole row-finite scalar linear system: the constants define a functional on the span of the equation rows in the direct sum of the variable-coordinate spaces, and that functional extends to the full direct sum. Since H_n³=0, the maps 1+H_n are invertible and give delta_n(1+H_n)=(1+H_(n+1))D_n.

Extend scalars to an algebraic closure for the pencil classification. Use the column convention

    D_n(1 tensor x)=a tensor A_n x+b tensor E_n x+c tensor C_n x.

For a Kronecker pair X=(A,C):V -> T put

    R_X(x,y,z)=(C x+A y,C y+A z),
    F(X)=(ker R_X -> V; projections x,z).

The kernel identification supplied by exactness is

    theta_n=(A_n,E_n,C_n):V_n isomorphic_to ker R_(X_(n+1)),
    (theta_n,id):X_n isomorphic_to F(X_(n+1)).       (3)

In every characteristic, F replaces each permissible preprojective or preinjective block by two blocks of the same kind. With P_l of dimension (l,l+1) and Q_l of dimension (l+1,l),

    F(P_l)=P_(ceil(l/2)-1) plus P_(floor(l/2)-1), l>=2,
    F(Q_l)=Q_(ceil((l+3)/2)-1) plus Q_(floor((l+3)/2)-1), l>=0.

R is not surjective on P_0 or P_1. For P_l, the kernel equations have endpoint vectors x=(x_1,...,x_(l-2),0,0) and z=(0,0,x_1,...,x_(l-2)); the middle vector has the opposite sign. Splitting the coordinate chain into odd and even positions gives the displayed P formula. For Q_l, the kernel has l+3 consecutive parameters, and the endpoint maps take its first and last l+1 coordinates. Splitting by parity gives the Q formula, including F(Q_0)=Q_1 plus Q_0. These coordinate calculations are valid in every characteristic. On regular pairs the kernel triples give

    F(I,T)=(I,T²), through (x,-T x,T²x),
    F(T,I)=(T²,I), through (T²z,-T z,z).

Thus (3) makes both singular-block counts divisible by every power of two. They vanish. The full kernel identifications, including the middle projections, preserve the finite regular and infinity decompositions; hence these are compatible decompositions of the actual complex.

On the finite part normalize all A_n=I. The two product equations give

    E_n=-C_(n+1), C_n=C_(n+1)².                    (4)

On the infinity part normalize C_n=I. Then E_n=-A_(n+1) and A_n=A_(n+1)². These matrices are nilpotent of bounded size, so iterating the square identity forces every A_n=0. Thus the infinity differential is right multiplication by c. We do NOT diagonalize the finite matrices in general characteristic. No Frobenius or scalar normal form is needed in the remainder.

## 3. Matrix DA homology and the embedded first syzygy

Consider the finite part at degree n and put T=C_(n+1). Its differential has coefficients (I,-T,T²); the preceding one has parameter T². Write the dual basis of DA as alpha=1*, xi=a*, eta=b*, zeta=c*, u=w0*, v=w1*. On DA tensor V the differential acts by

    xi(x) -> alpha(x), eta(x) -> -alpha(Tx),
    zeta(x) -> alpha(T²x),
    u(x) -> zeta(x)-xi(Tx),
    v(x) -> -zeta(Tx)+xi(T²x), alpha(x) -> 0.

The incoming image is spanned by alpha(V) and (zeta-xi T²)(V). Therefore its cohomology is represented by

    top: v(x)+u(Tx),
    socle: eta(x)+xi(Tx).                           (5)

Direct LEFT multiplication gives a=T, c=I from top to socle and b=0. Denote this module by L_T. Its top and radical have dimension dim V, its radical equals its socle, and the top classes in (5) survive projection to DA/JDA. For the infinity block, the representatives u and eta give L_infinity with a=I and b=c=0. These statements, including signs in the incoming image, hold in every characteristic.

The minimal projective cover of L_T has kernel

    K_T=N_T direct_sum S^(dim V),
    N_T= sum_x A(a tensor x-c tensor Tx).           (6)

Here S is the unique simple module, represented in the cover by b tensor V. The indicated generators of N_T are independent modulo W; their a,b,c multiples are respectively -w0 tensor Tx, w0 tensor x-w1 tensor Tx, and w1 tensor x. Hence JN_T=W tensor V and N_T has top dimension dim V and radical dimension 2 dim V. The infinity case has N generated by c tensor V and the same dimensions. In the actual free cover F=A^t of the full sum H, this proves the concrete identity

    K=Omega H=N direct_sum S^t,
    K intersect W F=J K=W F,
    dim top K=dim J K=2t.                          (7)

From (1), H^n(C_1) is isomorphic to H^(n+1)(U), hence is a sum of these modules with total top and socle dimension t. The actual alpha maps J C_1^n into J U^(n+1), whereas all its target top classes survive modulo J U^(n+1). Choose cycles mapping to a basis of that top. They have independent scalar tops in C_1^n and therefore span a free direct summand F_n=A^t contained in the cycles. Their map onto H^n(C_1) is a minimal cover. The embedded kernel satisfies

    K_n intersect W C_1^n=W F_n=J K_n.              (8)

The elements b times these primitive cycles split off S^t from the incoming image B_n: they lie in its socle, are independent modulo W C_1^n, and its radical is contained in W C_1^n. This retains the actual gluing; the same conclusions do not follow from an arbitrary abstract homology isomorphism.

## 4. Constancy of the first adjacent ranks and simple multiplicities

Put P=C_1, B_n=im d_(n-1), Z_n=ker d_n, and H_n=Z_n/B_n. Let b_n=dim top B_n, rho_n=dim J B_n, and s_n be the multiplicity of S as a direct summand of B_n. We prove that the ranks of P, and the numbers s_n, stabilize. The proof uses the embedded kernel in (8).

The projective presentation P^n -> B_(n+1) has u_n redundant free summands: its kernel is Omega B_(n+1) plus A^(u_n). After splitting off the free summand F_n in that kernel, the remaining kernel is Omega B_(n+1) plus A^(u_n-t). Projection of B_n onto this remaining kernel is surjective. Indeed every remaining cycle has the same homology class as some element of F_n, so their difference is a boundary. Its kernel is B_n intersect F_n=K_n. Thus

    0 -> K_n -> B_n -> Omega B_(n+1) plus A^(u_n-t) -> 0.

The free quotient splits, but B_n is annihilated by W and cannot contain a free summand. Thus u_n=t. Since JB_n is contained in WP^n, equation (8) gives JB_n intersect K_n=JK_n. Surjectivity of B_n onto Omega B_(n+1) gives surjectivity of their radicals. The sequence is therefore exact on radicals and tops:

    b_n=2t+topdim Omega B_(n+1),
    rho_n=2t+raddim Omega B_(n+1).                  (9)

For every B embedded in J times a free module, the kernel of b acting on B is soc B. Write beta=topdim B and s(B)=beta-rank(b|B). In a minimal cover A^beta -> B, the W^beta in the source is contained in the kernel. The remaining kb^beta part of the source socle maps by the b action on the top of B; its kernel has dimension beta-rank(b|B)=s(B). Thus the socle of Omega B has dimension 2beta+s(B). Set w(B)=2beta-raddim Omega B>=0. Then

    s(Omega B)=s(B)+w(B).

The map b B_n -> b Omega B_(n+1) is onto. Its kernel is bB_n intersect K_n, contained in WP^n intersect K_n=JK_n, of dimension 2t by (8). Together with (9) this gives

    s_n >= s_(n+1)+w(B_(n+1)).                     (10)

Since the s_n are nonnegative integers, eventually s_n=s is constant and w(B_n)=0. The length formula for Omega B and (9) now give

    rho_n=2t+2b_(n+1), b_n=3b_(n+1)-2b_(n+2).

Integer differences are divisible by arbitrarily large powers of two, so b_n=b is eventually constant. Hence throughout a retained tail

    rank P^n=r=b+t,
    J B_n=W P^n,
    s_n=s>=t>0.                                   (11)

No monotonicity of arbitrary Betti numbers is used. This is an actual consequence of the first gluing and full exceptional Ext vanishing.

## 5. A pencil with homology must satisfy the exact-boundary recurrence

We now contradict the assumption t>0. The adjacent complex P has constant rank r and its image radicals fill W in (11). Separate its differential into linear and quadratic parts. The same linear equations used in Section 2 remove the quadratic parts by a chain isomorphism: this only needs the surjections D_n(J P^n)=W P^(n+1), not exactness or top-injectivity of P. The identities D_(n+1)D_n=0 follow from d²=0 and J³=0. All assertions in (11), including s and the homology dimensions, are unchanged by this chain isomorphism.

We may thus write

    d_n(1 tensor x)=a tensor A_n x+b tensor E_n x+c tensor C_n x

with V_n of constant dimension r. Reuse X_n=(A_n,C_n) and F from Section 2, and put T_n=(A_n,E_n,C_n). The maps R_(X_n) are surjective, so dim ker R_(X_n)=r. The space ker T_n of scalar-top cycles has dimension t: it is the redundant-free multiplicity u_n proved above. The scalar-top, linear, and quadratic parts of H_n have respectively dimensions t,t,0; the first is ker T_n and the last vanishes because W P^n is already a boundary. Equivalently, ker R_(X_n)/im T_(n-1) has dimension t.

The product equations now give an exact sequence of Kronecker representations

    0 -> Q_0^t -> X_(n-1) --(T_(n-1),id)--> F(X_n)
                                 -> Q_0^t -> 0,    (12)

where Q_0=(k -> 0) is the simple injective at the source. Both the kernel and cokernel are concentrated at the source. It remains essential to split the COKERNEL; its being injective would not alone split a surjection onto it.

The source-simple submodule of X_n is ker(A_n,C_n). Its dimension is s+t. Indeed T_n maps this common kernel onto the pure b-linear top vectors of the image B_(n+1), and its kernel is ker T_n of dimension t. Since the radical of this image is exactly W P^(n+1), those pure b-linear vectors are precisely its simple direct-summand top vectors, of dimension s. Thus

    dim ker(A_n,C_n)=s+t.                           (13)

The full source-simple submodule of F(X_n) consists of triples (0,y,0) with y in ker(A_n,C_n); it has dimension s+t. Its intersection with im T_(n-1) has dimension s. Indeed a vector T_(n-1)x has both endpoints zero precisely for x in ker(A_(n-1),C_(n-1)), and the middle projection E_(n-1) on that space has rank s by the same argument. Hence the map from this source-simple submodule onto the cokernel in (12) is surjective. A vector-space complement to its kernel provides a Kronecker section of the cokernel Q_0^t. This proves that the cokernel sequence splits.

The kernel sequence splits because Q_0^t itself is injective. Writing Y for the image in (12), we have

    X_(n-1) isomorphic_to Y plus Q_0^t,
    F(X_n) isomorphic_to Y plus Q_0^t.

Therefore

    X_(n-1) isomorphic_to F(X_n)                    (14)

throughout the infinite retained tail. The block calculation in Section 2 applies again: the number q_n of preinjective summands satisfies q_(n-1)=2q_n, so every q_n=0. But (13) gives a nonzero source-simple submodule, necessarily an actual Q_0 direct summand because Q_0 is injective. This is a contradiction. A nonzero exceptional tail cannot occur in the actual minimal core.

## 6. Removing an absent exceptional tail proves the all-width theorem

We prove injectivity of M by induction on m, without assuming that the whole core was periodic or that all its other multiplicities were bounded in advance.

For m=0, the core consists only of the exceptional DA complex U. If its multiplicity is eventually nonzero, Sections 2–3 give H^n(U) with positive dimension 2t in every retained degree, contradicting exactness of the actual core. Thus its terms eventually vanish. M has finite injective dimension, and Ext^{>0}(DA,M)=0 forces that dimension to be zero by duality and the nonvanishing top Ext of a nonzero finite-projective-dimension module. Thus M is injective.

For m>=1, Section 5 has proved that r_0(n)=0 in a late tail. Replace M by a sufficiently late cosyzygy M' so that its entire minimal core uses only I_1,...,I_m. The full coSGP condition persists under cosyzygies, since the middle terms are injective: for i>=1, Ext^i_R(DR,M') is a higher positive Ext group into M.

Put e=e_1+...+e_m. Then eRe=C_(m-1)(A), and eI_i is its indecomposable injective indexed by i-1. Restricting this minimal core gives the minimal injective core of eM'. In detail, restriction is exact, all the restricted terms are injective, and essentiality is preserved because the simple socle of each I_i lies at vertex i>=1 and is preserved by e. In each step that socle remains inside the restricted cosyzygy.

The exceptional Hom complex of the restricted core is exactly the diagonal A-free complex made from the I_1 terms. It is exact in positive degrees: it is e_0 I in the original core, since the I_0 terms have been removed and I_i for i>=2 have zero component at vertex zero. Hence eM' is coSGP over C_(m-1)(A). By induction it is injective. Its minimal core therefore has no positive terms. Every I_i with i>=1 restricts to a nonzero injective, so the original core of M' has no positive terms either. M' is injective.

It follows that M has finite injective dimension. As in the base case, the full coSGP condition makes that dimension zero. This proves the theorem over algebraically closed fields in every characteristic.

For arbitrary k, extend scalars to its algebraic closure. These algebras are split; radicals, simple modules, projective covers and injective envelopes extend to their corresponding minimal objects. Ext vanishing persists. Apply the theorem there and descend injectivity of M, equivalently projectivity of DM, by faithful scalar extension. This proves the assertion over every field.

## 7. Tachikawa II for the symmetric twelve-dimensional host

Put B=T(A)=A semidirect DA, of dimension twelve. We prove that every finite B-module M with Ext_B^q(M,M)=0 for all q>0 is projective, over every field. The same assertion for right modules follows by duality. This is a theorem for this fixed algebra and all its module dimensions, not for arbitrary symmetric algebras.

First take k algebraically closed. The fixed A has grading deg(a,b,c)=1 and deg W=2. Give B its two gradings by

    deg A_j=(j,0), deg D(A_j)=(-j,1).

The total degree (p,q) -> p+3q is positive. The [source-checked simultaneous-gradability theorem](2026-09-09-154032-two-gradings-and-the-smallest-tachikawa-candidate.md) gives every rigid finite B-module a compatible bigrading; self-orthogonality includes rigidity. We may choose an indecomposable nonprojective summand and use minimal graded syzygies and cosyzygies in both directions.

Here is the exact previously proved finite-strip reduction being used. For a projective-free self-orthogonal bigraded module X, with DA-support endpoints a,b, write C_X=X_b/(DA X_(b-1)) and K_X={x in X_a:DA x=0}. The completed positive-grading Euler identity gives End_DA(-b+a)(X)=0. This endomorphism space is Hom_A(C_X,K_X), and locality forces C_X=0 or K_X=0. Minimal covers and envelopes give the exact endpoint updates

    Omega X: [a+epsilon_X,b+1-g_X],
    Omega^(-1) X: [a-1+c_X,b-eta_X],

where g_X records C_X=0, c_X records K_X=0, and epsilon_X,eta_X record a projective bottom or injective top A-layer. Among all syzygies in both directions, choose the minimum DA width. A finite connected interval of minimum-width indices would give a nonzero positive mixed self-extension, by the [extremal Hom calculation](2026-09-09-165909-mixed-self-extensions-and-infinite-replicated-tails.md), Part I. Hence an infinite forward or backward minimum interval exists.

On a forward interval the support remains a fixed finite strip and the minimal resolution uses only its projective-injectives. The module is semi-Gorenstein-projective over the corresponding finite replicate C_m(A). For this A, the [left socle criterion](2026-09-09-173121-a-two-sided-socle-criterion-for-tachikawa-ii.md), section 2, applies: soc(_A A)=kb+W is not contained in soc(A_A)=W. Thus every left semi-Gorenstein-projective module over every C_m(A) is projective. Its strip cover uses only projective-injectives, so it is B-projective as well, a contradiction.

Duality sends a backward interval to a forward interval over T(Aop). The corresponding strip module is a right semi-Gorenstein-projective module over C_m(A), after reversing the vertex order. The theorem proved in sections 1–6 makes it projective and gives the same contradiction. This uses actual right-replicate freeness; no identification A=Aop and no reversal by a Serre shift is assumed. The detailed endpoint, strip-projective and orientation arguments are in sections 3–5 of the same [two-sided socle note](2026-09-09-173121-a-two-sided-socle-criterion-for-tachikawa-ii.md). Its second socle hypothesis was used there only to supply right-replicate freeness; sections 1–6 above now supply that assertion for the present A.

Thus no indecomposable nonprojective self-orthogonal B-module exists over an algebraically closed field. Extend scalars from any field to its algebraic closure. The algebra remains split, Ext vanishing is preserved, and projectivity descends faithfully. This proves the stated all-field theorem without assuming that the original module was gradable over its own field.

## 8. Independent normal-form consequences for abstract free complexes

The normal form in section 2 is useful also for an abstract nonzero exact minimal left A-free tail. Its images need not be attached to an actual replicated core. Ringel–Zhang gives its constant-rank tail, and the same proof linearizes it over the original field. Over an algebraic closure the regular part has differentials aI-bT_n+cT_n² with T_n=T_(n+1)², and the infinity part has differential cI. These abstract exact complexes do exist; the contradiction in section 5 requires the actual adjacent gluing.

If k is algebraically closed of characteristic two, every finite matrix T_n is diagonalizable: for arbitrarily large r, it is a 2^r-th power of a matrix of the same bounded size, and such powers kill the nilpotent parts of all Jordan blocks once 2^r exceeds that size. Moreover the identities T_n=T_(n+1)² make these diagonalizations coherent. Every T_n commutes with T_0; on each eigenspace of T_0 its eigenvalue is the unique 2^n-th root of that eigenvalue. Thus it is scalar on that eigenspace, and one basis diagonalizes every T_n. The whole tail is a direct sum of rank-one strands r_c and r_(a+theta_n b+theta_n² c), with theta_n=theta_(n+1)². This scalar conclusion is not used for the all-characteristic theorem.

## 9. Sources, audits and scope

The external tail input is Claus Michael Ringel and Pu Zhang, *Gorenstein-projective modules over short local algebras*, arXiv:1912.02081v6, Theorem 1.3. The local source `references/items/arxiv/1912.02081v6/source/arxiv-source.tex`, lines 258–269, states the eventual constant negative-homological tail and its bipartite images; lines 1892–1928 give the relevant proof. To apply it to a positive cochain tail, attach a minimal projective resolution to a late kernel and reverse indices, as checked in the [exact-boundary note](2026-09-09-234817-full-ext-vanishing-and-periodic-exceptional-boundaries.md), section 2. The abstract and current version were rechecked on the [primary arXiv page](https://arxiv.org/abs/1912.02081v6).

The Kronecker input is Maurice Auslander, Idun Reiten and Sverre O. Smalo, *Representation Theory of Artin Algebras*, Chapter VIII, section 7. Printed p.303 gives the singular matrices; Proposition 7.4 on p.307 and Theorem 7.5(a) on p.308 give the regular families and completeness over an algebraically closed field. The regular matrices (I,J_l(lambda)) and (J_l(0),I) realize those families through their Jordan filtrations and local centralizers. The original Benson PDF is `[local literature archive: an/auslander-reiten-smalo/representation-theory-of-Artin-algebras.pdf]`. The prepared derivative `references/derived/text/ars-kronecker-normal-forms.ocr.txt` covers PDF pages 312–318, printed pp.302–308. The load-bearing matrices and completeness statement were checked against the rendered source images. The original is unchanged and the derivative is cataloged.

The rigidity-to-gradability and finite-strip inputs for section 7 are separately source-checked or proved in the linked notes. The new proof is the ungraded linearization, regular matrix DA calculation, stabilization forced by the actual adjacent map, splitting of both ends of (12), and the resulting singular-block contradiction. No whole-core periodicity, a bound on all diagonal multiplicities, a finite Ext window, or a computer search is assumed.

This supplies a complete proof for the selected host and every finite replicate of its base. The full classical Tachikawa II conjecture remains open in the campaign. The focused current literature comparison did not supply a matching source for this exact host theorem; it was not a completed novelty or forward-citation audit. No publication novelty is certified. All new results have proved/agent status, not owner-checked status. No algebra-computation engine or data output was used.

## Canonical implications

The fixed-host theorem replaces the former dimension bound and makes its hypothetical backward minimum-width obstruction unnecessary in the present catalog. The all-replicate theorem replaces the conditional actual-boundary periodicity record and the replicated ARC divisibility restrictions as prerequisites. The abstract boundary normal form, the dual b-action criterion and its counterexample, and the general two-sided socle criterion retain independent scope. This is a proper-class result; the active goal of another complete classical resolution is not completed, and campaign resolution counts do not change.
