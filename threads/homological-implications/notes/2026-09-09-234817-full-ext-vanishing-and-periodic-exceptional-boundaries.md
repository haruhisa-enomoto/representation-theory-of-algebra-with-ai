# Full Ext vanishing and the eventually periodic exceptional boundary

Date: 2026-09-09T23:48:17+09:00
Agent: /root/fresh_nakayama_route; integrated by /root
Status: proved/agent, using the exact Ringel–Zhang theorem identified below. No full replicated-algebra or classical conjecture is resolved.
Audit: /root independently checked Sections 1–5 in full. /root/fresh_gsc_route independently checked the full argument and the source, corrected the action wording in Section 1 to the faithful RIGHT A-action, and checked the graded refinement in Section 6. The correction is incorporated.

## 1. Algebra and full vanishing hypothesis

Over any field k let A have basis 1,a,b,c,w0,w1, with

    ac=ba=w0, bc=ca=w1,

all other products of radical basis elements zero. Put J=rad A and W=J². Then J³=0, dim J/J²=3, dim W=2, soc(_A A)=kb+W, and soc(A_A)=W. In particular A is a non-self-injective split short local algebra.

Let R=C_m(A), lower triangular with diagonal A at vertices 0,...,m, adjacent lower blocks DA, and products of consecutive DA blocks zero. Work first with LEFT R-modules. Write I_i=D(e_iR). The exceptional injective I_0 is DA at vertex zero; for i>=1, I_i is the projective-injective R e_(i-1). Directly from the faithful RIGHT A-action on DA,

    Hom_R(I_0,I_i)=0 for i>=1.

Let M be a finite left R-module with

    Ext_R^n(I_0,M)=0 for every n>0.                     (1)

This is equivalent to DM being a right semi-Gorenstein-projective R-module: the other indecomposable injectives I_i are projective, and k-duality identifies Ext_R^n(DR,M) with Ext_(Rop)^n(DM,R).

Choose a minimal injective coresolution M -> I^0 -> I^1 -> ..., and write

    I^n = direct-sum_i I_i^(r_i(n)).

The cochain complex

    C^n=Hom_R(I_0,I^n)=A^(r_0(n))                      (2)

is a complex of finite free LEFT A-modules. Indeed source precomposition is a right action of End_R(I_0)=Aop, hence a left A-action. Its differentials are radical matrices: the diagonal blocks of a minimal injective coresolution are radical, as also follows by dualizing a minimal right projective resolution. By (1), C is exact in every positive degree.

## 2. Eventual constant multiplicity

Either C is eventually zero, or there are n0 and t>0 such that

    r_0(n)=t for all n>=n0,
    top(im delta_n) has dimension t,
    rad(im delta_n)=soc(im delta_n) has dimension 2t.   (3)

Here delta_n:C^n -> C^(n+1). In particular these images have total dimension 3t. This assertion holds over every field.

To check that the cited theorem actually applies, take j>=2 in a nonzero tail and put Z_j=ker delta_j=im delta_(j-1). Attach a minimal projective resolution of Z_j to its inclusion into C^j, followed by

    C^j -> C^(j+1) -> C^(j+2) -> ... .

The result is a bi-infinite exact minimal complex of finite projective left A-modules: at the join the incoming image is Z_j contained in J C^j; all later maps are already radical; all earlier maps belong to the chosen minimal resolution. Reindex so that P_0=C^j and P_(-q)=C^(j+q). This is exactly the orientation in Ringel–Zhang Theorem 1.3. The theorem gives constant ranks and bipartite images in the negative homological direction, which is the positive cochain tail in (2), proving (3).

There is no hidden projective image or nonminimal attachment. Any nonzero image in the retained tail lies in J times a free module and is annihilated by J², whereas a nonzero free A-module is not. The incoming maps are projective covers because their kernels lie in the radical. If a sufficiently late C^n is zero, subsequent exactness and minimality force every later term to vanish: an injective map from a free module into J times a free module is impossible since J² kills the target. Otherwise all tail ranks are positive, as required.

One useful but previously available support consequence is now transparent. In the constant tail,

    rad(im delta_n)=W C^(n+1),                          (4)

because the left side is contained in the right and both have dimension 2t. On dualizing to the initial diagonal complex G_0 of a right minimal projective resolution, no differential can have a cycle with a nonzero top component. Such a constant-vector relation among its columns would force the corresponding linear coordinate of im delta_n to lie in W, whose radical is zero; this contradicts (4). Thus H_n(G_0)b=0. This support fact was already obtained from positive dual exactness and is not a new closing step.

## 3. Finite-field periodicity includes coherent chain maps

Suppose k is algebraic over a finite prime field and M is given as above. Then the eventual complex C is periodic up to a chain isomorphism: for some p>0 and sufficiently large n, there are isomorphisms

    phi_n:C^n -> C^(n+p),
    phi_(n+1) delta_n = delta_(n+p) phi_n.              (5)

In particular all ranks and differentials can be represented by periodic data after changing the bases in the free terms.

First descend the finite matrix presentation of M and the fixed algebra R to a finite field F_q. Scalar extension preserves radicals, minimal resolutions and Ext for these split finite-dimensional algebras. Consequently (1) holds for the descended module, and its minimal injective coresolution may be chosen over F_q. Work over that field until the last step.

By (3), the boundary images Z_n=im delta_(n-1) have fixed dimension 3t. There are only finitely many isomorphism classes of F_q-modules of that dimension. Moreover the exact sequences

    0 -> Z_n -> C^n -> Z_(n+1) -> 0

are minimal projective-cover sequences, so Omega Z_(n+1) is isomorphic to Z_n. This infinite backward path for the syzygy map lies in a finite set. Every vertex on such an infinite path must lie on a directed cycle, and each cycle has a unique predecessor within the cycle. After the stabilization point, therefore, the Z_n are periodic as isomorphism classes.

To retain actual differentials, not merely image isomorphism classes, fix a sufficiently late starting degree N and such a period p. For any length L, choose an isomorphism Z_(N+L+1) -> Z_(N+L+1+p). Uniqueness of minimal projective covers lifts it backwards to isomorphisms of the free terms in the two corresponding length-L complex windows. Over F_q there are finitely many choices of an invertible matrix at each fixed term. The tree of compatible finite-window chain isomorphisms is therefore finitely branching and has nodes of every depth. An infinite branch supplies (5). Finally extend scalars to k.

This argument does not claim finite-field descent for transcendental coefficient fields. The intended host field, the algebraic closure of F_2, satisfies the hypothesis.

## 4. What is and is not propagated across the next corner

For X=DM and its actual minimal right projective resolution, write G_i for the diagonal right A-free complexes. The exact corner identity is

    H_n(G_1 tensor_A DA) = H_(n+1)(G_0), n>=1.

The complex G_0 is the A-dual of C. Thus (5) makes G_0 and its homology eventually periodic. The adjacent tensor homology is consequently eventually periodic as a right A-module, and it is annihilated by b. This is an actual full-Ext consequence for the replicated resolution.

It does not imply that G_1 is a resolution, that G_1 is periodic, that the other multiplicities r_i(n) are bounded, or that the complete injective coresolution is periodic. A chain isomorphism in the exceptional I_0 block still has to lift through the maps involving the projective-injective summands. No such lifting theorem is established here.

The additional self-orthogonality carried by an actual Tachikawa-II module, including its covering translates, remains available. To use it one needs either a lift of this boundary return to a nonzero self-extension of the whole module or a bound on all other injective multiplicities. Boundary periodicity alone proves neither. The all-width right semi-Gorenstein-projective assertion and the classical target remain open.

## 5. Exact literature boundary

Claus Michael Ringel and Pu Zhang, *Gorenstein-projective modules over short local algebras*, Journal of the London Mathematical Society 106(2) (2022), 528–589, DOI 10.1112/jlms.12577. Checked primary version: arXiv:1912.02081v6, submitted 1 June 2022; the official arXiv history identifies v6 as the current version.

Local primary source:

    references/items/arxiv/1912.02081v6/source/arxiv-source.tex

Exact locators: lines 106–115 establish finite LEFT module conventions; 130–135 define the dimension vector and bipartite modules; 150–164 specify bi-infinite exact minimal projective complexes and their indexing; 258–269 state Theorem 1.3, including the constant negative tail and dimension vector (t,at); 1878–1890 give the Christensen–Veliche integer recurrence lemma; 1892–1928 prove the relevant part of Theorem 1.3. Our algebra has (e,a)=(3,2), so the theorem applies with a=2. It does not require commutativity or an algebraically closed field.

The local catalog was checked by title before consulting the existing versioned source. Public identity/version check: [arXiv:1912.02081v6](https://arxiv.org/abs/1912.02081v6). No PDF extraction or source-original change was needed. The source theorem is a literature input; the exceptional-injective application and coherent finite-field chain-periodicity argument are the agent steps above. No novelty claim is made.

## 6. Exact graded drift of the exceptional generators

This section assumes an actual graded module and a minimal graded injective coresolution, with homogeneous degree-zero differentials. Give a,b,c degree 1 and w0,w1 degree 2. Here Hom_R(I_0,-) denotes the direct sum of ALL homogeneous maps, with their degrees retained; its underlying vector space is the ordinary Hom space. It does not denote only the degree-zero Hom space. The graded endomorphism algebra of I_0 is Aop with its natural grading, independently of a common shift of I_0, so C^n is a graded free LEFT A-module. Let p_n(z) be the Laurent polynomial of its free generator degrees. Then

    Hilb C^n=(1+3z+2z²)p_n(z).

In the stabilized tail, minimality and (4) identify the graded top and radical of im delta_n, giving

    Hilb im delta_n = p_n(z)+2z² p_(n+1)(z).

Exactness at C^n therefore gives

    3z p_n(z)=p_(n-1)(z)+2z²p_(n+1)(z).              (6)

Set q_n(z)=z^n p_n(z). Then 3q_n=q_(n-1)+2q_(n+1). For each coefficient, the successive difference is divided by 2 at every subsequent step. It is an integer divisible by every power of 2, hence zero. Consequently there is a fixed Laurent polynomial q with nonnegative integral coefficients such that

    p_n(z)=z^(-n)q(z)                                 (7)

throughout a sufficiently late tail. This argument uses integral dimensions, so it also applies in characteristic two. It does not assert that all matrix entries have degree 1 when q has generators in several degrees.

Over an algebraic extension of a finite field, the periodicity in Section 3 respects this drift. Explicitly define a shift by Hilb(V<d>)=z^d Hilb(V). The modules

    Y_n=(im delta_(n-1))<n-1>

have fixed graded Hilbert polynomial (1+2z)q(z), and satisfy

    Y_n = (Omega Y_(n+1))<-1>.

There are finitely many graded isomorphism classes with that fixed Hilbert polynomial over F_q. Apply the same finite-state and finite-window argument with degree-zero maps. It gives a p>0 and compatible graded chain isomorphisms

    C^n = C^(n+p)<p>

in the eventual tail. Thus the boundary is periodic after the prescribed internal shift, not necessarily periodic with internal degrees left unchanged. This refinement still leaves the full-coresolution lifting issue in Section 4 unresolved.


## Canonical implications

Homological-implications claim 108 records the eventual constant exceptional
multiplicity over every field, coherent boundary periodicity over algebraic
extensions of finite fields, and the precise drift in the graded setting.
The short-local tail theorem is a source-matched literature ingredient;
its application and the chain-periodicity argument are proved/agent.

This uses full positive Ext vanishing, which the earlier duplicated-module
example did not satisfy. It leaves the projective-injective multiplicities
and the lift of the boundary return uncontrolled. The all-width replicated
statement and Tachikawa II remain open. No engine computation or data output
is used in this proof.
