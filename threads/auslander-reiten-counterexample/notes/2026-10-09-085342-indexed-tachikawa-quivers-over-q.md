# Indexed quivers with relations for Tachikawa II and I over Q

Date: 2026-10-09T08:53:42+09:00
Agent: /root
Status: proved/agent for the construction; verified-computationally for the finite seed checks specified below

## Statement and conventions

This note specifies two finite bound quivers over Q, by finite rational-matrix
formulas. The first has eight vertices and defines a symmetric algebra A_II
with a specified indecomposable nonprojective left module M satisfying

    Ext^n_(A_II)(M,M)=0 for every n>0.

The second has nine vertices and defines

    A_I=End_(A_II)(A_II⊕M)^op,

which is not selfinjective and satisfies

    domdim A_I=infinity,    Ext^n_(A_I)(D A_I,A_I)=0 for every n>0.

Here D=Hom_Q(-,Q). The arrow sets and every relation coefficient are defined
below by ordered kernels and column selections from explicitly given rational
matrices. No choice of a generic map or unspecified nonzero stable morphism
remains. These are indexed presentations, not expanded lists of the large
matrices. Only the 20-dimensional auxiliary algebra has been materialized.

The reader is assumed to know finite-dimensional algebras, modules, Ext,
tensor products and basic linear algebra. The justification also uses stable
categories and complete projective resolutions. All modules in this note are
left modules. Path products are written in traversal order: an element of
e_i A e_j is an arrow from i to j. Thus a left representation acts on an arrow
in the reverse direction. Matrix formulas for left actions use column vectors.

The homological input is the constructing-agent
[symmetric transfer proof](2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md)
and its cited fourth-root construction, used at their recorded evidence level.
The present additions are a rational sign twist, deterministic matrix choices,
the two bound-quiver presentations, and the direct nine-vertex endomorphism
construction. These arguments have not been independently audited,
owner-checked, or formally verified. There is no claim that the complete
counterexamples were checked by a finite Ext computation.

## 1. Fixed rational linear-algebra conventions

An ordered basis determines coordinates throughout. Direct sums are ordered
as displayed; tensor products use lexicographic order, with the left factor
first. Dual bases retain the original order. For a rational matrix H:

- Col(H) is the submatrix obtained by scanning columns from left to right
  and retaining a column exactly when it increases their span.
- Null(H) has the usual nullspace basis from reduced row echelon form:
  take the free variables in increasing order, set one equal to 1 and the
  others to 0, and solve for the pivot variables.
- Quot(V/W) uses the first standard basis vectors of V that, appended to
  Col(W), extend it to a basis of V. Coordinates in that combined basis
  define the quotient projection and its fixed linear section.
- Solve(H,c) solves Hx=c by reduced row echelon form with all free
  variables zero. It is used only for systems proved consistent.

Restrictions, quotients and tensor products of modules inherit action
matrices by these rules. Explicitly, U⊗_S V is the quotient of U⊗_Q V by
the columns

    (u s)⊗v − u⊗(s v)

for ordered basis vectors u,s,v. Hom_S(U,V) is Null of the equations

    h L_s^U − L_s^V h=0

for the ordered basis s of S; matrices h are vectorized column by column.
Thus every use of Hom, kernel or tensor product below is a specified finite
rational matrix formula. These formulas are mathematical definitions; the
large module operations have not been executed in a separate host-language
implementation.

## 2. The four-arrow auxiliary algebra

Start with vertices e,f and arrows

    x,w : e→e,       u : e→f,       t : f→e.

Let T be the path algebra modulo the following six relations:

    x² = 0,
    w² = 0,
    wx + 2xw = 0,
    utu − 3xu = 0,
    tut − 6tx = 0,
    utw + 2wut + 6xw = 0.                         (1)

This is an auxiliary algebra; T alone is not asserted to refute Tachikawa II.
It has dimension 20 and radical sixth power zero. An ordered path basis is

    e, f, x, u, t, w, xu, xw, ut, tx,
    tu, tw, wu, xut, xwu, utw, txw, twu, xutw, txwu.

For the subsequent matrices it is convenient to use a second, fixed basis.
Let C have ordered basis

    e,x,y,z,u,v,t,j,f,n.

The corner supports are eCe=(e,x,y,z), eCf=(u,v), fCe=(t,j), fCf=(f,n).
In addition to the vertex actions, its nonzero products are

    xy=2z,   yx=z,   xu=yu=v,   tx=j,   ty=4j,
    ut=y+2x, vt=2z,  uj=z,      tu=3n,  nt=2j,  un=v.       (2)

All unlisted products are zero. Write c_0,...,c_9 for this basis, and
c_a c_b=sum_c m_ab^c c_c. Define an involution beta by the diagonal

    epsilon=(1,−1,−1,1,1,−1,−1,1,1,−1).             (3)

Equivalently beta(x)=−x, beta(u)=u, beta(t)=−t. Now take

    T=C⋉(DC)_beta,

where the subscript twists the right action. In the ordered basis
(c_0,...,c_9,c_0*,...,c_9*) its complete multiplication table is

    c_a c_b   = sum_c m_ab^c c_c,
    c_a c_b*  = sum_c m_ca^b c_c*,
    c_b* c_a  = epsilon_a sum_c m_ac^b c_c*,
    c_a* c_b* = 0.                                 (4)

The degrees of the C basis are (0,2,2,4,1,3,1,3,0,2); give c_a* degree
5−deg(c_a). Table (4) is homogeneous, its degree-zero part is Qe⊕Qf,
and its maximum degree is five. This also proves rad(T)^6=0 directly.

The map from (1) to (4) sends x,u,t to the corresponding C-elements and
w to z*. The following images also give a transparent basis comparison:

| Paths | Images in (4) |
|---|---|
| xu, xw, ut, tx, tu | v, y*, y+2x, j, 3n |
| tw, wu, xut, xwu, utw | 2v*, j*, 2z, t*, 2x*+2y* |
| txw, twu, xutw, txwu | u*, 2n*, 2e*, f* |

Python QPA verifies the six relations, dimension 20 and rank 20 of this
basis comparison. It also verifies all 8,000 associativity triples,
the Frobenius pairing phi(1), and the Nakayama involution

    nu_T(a,phi)=(beta(a),phi∘beta).

The four corner traces of beta are zero: respectively 1−1−1+1,
1−1, −1+1, and 1−1. See the
[finite certificate manifest](../../../results/auslander-reiten-counterexample/rational-sign-seed.md).

The sign twist permits Q as the field. To compare with the earlier proof,
extend to Q(i), i²=−1, and put h=e+i f. For the earlier graded twist
alpha(c)=i^deg(c)c, one has beta=Ad_h∘alpha. The bimodule isomorphism

    (DC)_beta → (DC)_alpha,       phi ↦ phi h

fixes the C-subalgebra in the induced algebra isomorphism. It commutes with
scaling the dual ideal. The seed, derived induction and scaling identities
used in the earlier proof therefore hold for (4): they can either be read
with beta and its zero corner traces directly, or descended through the
faithfully flat extension Q(i)/Q. The finite Hom and quotient spaces below
commute with that extension.

## 3. Explicit finite matrices for the connecting bimodule

Put

    E=T⊗_Q T,       B=C⊗_Q C⊂E,       R=E⊗_Q E^op.

Their dimensions are 400,100,160000. Tensor (4) to obtain their tables;
in particular (a⊗b^op)(c⊗d^op)=ac⊗(db)^op in R. A left R-module is an
E-bimodule by (a⊗b^op)n=a n b. Let chi:E→Q be the coefficient of f⊗f
under the quotient E→B→Q at that vertex. Write

    X=Q_chi,       p=f⊗f,       zeta=f*⊗f*∈E.

The notation N X below means N⊗_E X=N/(N ker chi) for an E-bimodule N.
The character module X embeds in Ep by 1↦zeta.

The next formulas specify a large but finite bimodule Y. For 0≤n≤6 set

    K_n=E⊗_Q B^(⊗n)⊗_Q E.

Give it the outer E-actions. For n≥1 define d_n by

    d_n(a⊗b_1⊗...⊗b_n⊗c)
      = ab_1⊗b_2⊗...⊗b_n⊗c
        + sum_(r=1)^(n−1) (−1)^r
          a⊗b_1⊗...⊗(b_r b_(r+1))⊗...⊗b_n⊗c
        + (−1)^n a⊗b_1⊗...⊗b_(n−1)⊗b_n c.

Each matrix entry is consequently a product-table entry from (2) or (4).
Set N_0=Quot(K_5/im d_6). For r=0,1,2,3 define

    J_r=Hom_Q(R,N_r),
    (a phi)(b)=phi(ba),
    eta_r(n)(b)=b n,
    N_(r+1)=Quot(J_r/im eta_r),
    Y=N_4.                                          (5)

The previous construction proves that Y is projective on each E-side and
represents (E⊗_B^L E)[−1] in the stable category of R. For finiteness alone,
if n_0=dim K_5−rank d_6, then

    dim Y=159999^4 n_0.

For H=2,4 let h_H fix C and multiply DC by H, and let
sigma_H=h_H⊗h_H on E. Its matrix is diagonal in the tensor basis from (4).
Let U_H=E_(sigma_H), a regular left E-module with right action
a·b=a sigma_H(b). Define the following two subspaces of Y by matrices:

    L = Y ker chi + zeta Y,
    V_H = { y∈Y : sigma_H(b)y−yb=0 for every basis element b of E }.   (6)

Use Col to form L and Null to form the ordered basis of V_H. Pick the first
basis vector of V_2 outside L and call it y_2. Pick the first basis vector
of V_4 outside L and call it y'_4. There is a unique nonzero rational lambda
such that

    y'_4−lambda y_2 ∈ L.

Determine lambda using Solve([y_2,Col(L)],y'_4), and put y_4=y'_4/lambda.
Thus this is a rule using only rational matrices, including the selection of
the two lifts.

Here is why the rules are defined. The earlier lifting argument gives a map
U_H→Y with nonzero stable evaluation for every H≠0. A bimodule map is precisely
a↦a y with y∈V_H. Its evaluation is represented by the class of y in Y X.
The maps X→Y X that factor through projectives have image vectors in
zeta(Y X), because Hom_E(X,E)=Q zeta. Hence its stable class is zero exactly
when y∈L. Furthermore stableHom_E(X,Y X)=Q, proving the stated existence
and uniqueness of lambda. This also proves rational existence without
selecting a map over an extension field and then making an arbitrary descent.

Let Q_Y=R⊗_Q Y, with R acting on its first factor, and define

    pi: U_2⊕U_4⊕Q_Y → Y,
    pi(a,b,sum r_j⊗n_j)=a y_2+b y_4+sum r_j n_j,
    F=Null(pi).                                      (7)

Use the induced E-bimodule actions on this kernel. The last summand makes
pi onto. As Y is projective on each side, F is projective on each side.
If y=dim Y, then dim F=800+159999y. Equations (2)–(7), together with the
fixed linear-algebra rules, determine every action matrix of F.

## 4. The eight-vertex algebra and its module

Define Lambda as the vector space E⊕F⊕E with multiplication

    (a,f,b)(a',f',b')=(aa', fa'+bf', bb').            (8)

This is the lower triangular algebra [[E,0],[F,E]]. Its eight primitive
idempotents are indexed, in lexicographic order, by

    I_8={ (epsilon,r,s) : epsilon∈{0,1}, r,s∈{e,f} }.

For epsilon=0 put r⊗s in the first E-summand of (8); for epsilon=1 put it
in the last. Let these idempotents be e_i, i∈I_8. Set

    A_II=Lambda⋉D Lambda,
    (a,phi)(b,psi)=(ab,a psi+phi b).                 (9)

Use the basis of (8) followed by its dual. The complete table of (9) is
given by formula (4) with every epsilon_a replaced by 1 and with the
Lambda structure constants in place of the C structure constants.
The algebra is symmetric and split basic with the same eight vertices.

For the module, first form F X=F/(F ker chi). The first two projections
in (7) give E-linear maps rho_2,rho_4:F X→X. Choose v in F X by Solve
from the finite equations

    (b−chi(b))v=0 for every basis element b of E,
    rho_2(v)=1,       rho_4(v)=−1.                  (10)

The equations are consistent: in the stable triangle
F X→X²→Y X the normalized lifts have equal nonzero classes, and the
earlier calculation gives stableHom_E(X,F X)=Q with projection (1,−1).
Actual and stable maps X→X agree, since X is a nonprojective simple.

Now let

    N=(F X⊕Ep)/Q(v,−zeta),
    Z=X⊕N,
    (a,f,b)(x,n)=(chi(a)x, [f⊗x,0]+b n).            (11)

The first component in the quotient N defines the displayed F-action.
The formulas respect (8), so (11) is an explicitly specified Lambda-module.

Remove projective summands deterministically as follows. Starting with Z,
scan i∈I_8, then the fixed Hom bases of

    a:Lambda e_i→Z,       b:Z→Lambda e_i.

If tr(ba)≠0, replace Z by ker b, using Null for its basis, and restart
the scan. Stop when no such pair remains, and call the resulting module Z_0.
Each step removes a copy of Lambda e_i. Indeed End_Lambda(Lambda e_i)
is local with residue field Q, so ba=scalar·1+nilpotent and the nonzero trace
makes ba invertible. Conversely, a projective summand gives such a pair;
bilinearity of the trace detects it on some pair of Hom basis vectors.
The process therefore terminates with no projective summands.

Finally define the module for Tachikawa II by the tensor quotient

    M=A_II⊗_Lambda Z_0.                             (12)

The action matrices in (12) are part of the construction and determine a
representation of the quiver in Section 6 by restricting to the specified
arrow elements of A_II.

## 5. Why this is a Tachikawa II counterexample

For completeness, the precise all-degree input used from the earlier proof is

    H^a Hom_Lambda(P_Z,Z)=Q for a=−1,0,
                        =0 otherwise,              (13)

where P_Z is a totally acyclic complex of finite projectives representing
(11). The proof applies to any side-projective representative (5), the
normalized lifts in (6), the free surjection (7), and the representative (10).
It uses q=2, H_1=2, H_2=4. Its determinant factors are

    2^(−m)−2^(−2m)≠0     (m≥1),
    2^(m+2)−2^(2m+4)≠0  (m≥0).

Section 2 transfers the needed seed and scaling identities to Q. Formula
(13) is an all-degree proof input, not a conclusion from the seed computation.

The upper component X of Z is not E-projective, so Z is not Lambda-projective.
Its stable endomorphism ring is Q by (13). After removing the projective
summands, Z_0 is therefore indecomposable and

    End_Lambda(Z_0)/rad End_Lambda(Z_0)=Q.

To see indecomposability, two nonprojective summands would give a nontrivial
idempotent in its stable endomorphism ring. The ideal of maps through
projectives is then exactly the radical of this local endomorphism ring.
All complete Ext groups in (13) are unchanged by removing projectives.

The symmetric transfer applied to Z_0 now gives Ext^n_(A_II)(M,M)=0 for n>0.
The transfer uses precisely the negative degrees −n−1 in (13), including
degree −2 when n=1. It also gives nonprojectivity: quotienting a hypothetical
projective M along A_II→Lambda would make Z_0 projective.

The module M itself is indecomposable. Set I=D Lambda⊂A_II, so I²=0 and
M/IM=Z_0. The map

    End_(A_II)(M) → End_Lambda(Z_0)

is onto, because each endomorphism of Z_0 induces one of M. Its kernel has
square zero: an endomorphism in the kernel sends M into IM and kills IM.
Consequently its source is local with residue field Q. This also fixes the
number of vertices in the next construction.

## 6. The actual indexed bound quiver for A_II

The following finite rule writes the arrows and relations directly from a
multiplication table S, primitive idempotents e_1,...,e_s, a specified basis
of J=rad S, and an integer L with J^L=0. It will be applied twice.

First form Col(J²) from all products of the ordered J basis vectors. For
each ordered pair (i,j), form the corner bases

    W_ij=Col({e_i w e_j : w in the chosen J² basis}),
    V_ij=Col({e_i v e_j : v in the chosen J basis}).

Scan V_ij and retain precisely the vectors extending W_ij, in order. Denote
the retained vectors by a_ij,1,...,a_ij,r_ij. The quiver has exactly the arrows

    alpha_ij,h : i→j,       1≤h≤r_ij.               (14)

Here r_ij and each a_ij,h are fixed rational-matrix formulas, not unspecified
basis choices. Order arrows by (i,j,h), and paths first by length and then
lexicographically. Let P_ij be the resulting list of paths i→j with lengths
2,...,L−1. Let E_ij be the matrix whose column for a path
alpha_1...alpha_d is the S-coordinate vector of a_1...a_d. For each column
(c_p)_(p∈P_ij) of Null(E_ij), impose the relation

    sum_(p∈P_ij) c_p p=0.                           (15)

Also impose every path of length L equal to zero. This defines the finite
list Rel(S,J,L). Empty path lists or nullspaces contribute no relations.

These are admissible relations: every relation has length at least two,
and every path of length L is killed. The quotient is S. Indeed the arrow
images span J/J², and hence generate S with its idempotents. Any relation
has zero constant and linear coefficients, by reduction modulo J and J².
Modulo length-L paths it is exactly a linear combination of (15).

For A_II, use the eight vertices I_8 and the table (9). Specify the radical
without any radical-finding subroutine:

    J_T=span of all table basis elements except e,f,
    J_E=J_T⊗T + T⊗J_T,
    J_Lambda=J_E⊕F⊕J_E,
    J_II=J_Lambda⊕D Lambda.                         (16)

All sums and spans in (16) use Col. Since J_T^6=0, we have J_E^11=0,
J_Lambda^22=0 and J_II^44=0. In a product in J_Lambda there can be at most
one F-factor; in a product in J_II there can be at most one D Lambda-factor.
These observations give the stated bounds without computing the huge tables.

The requested eight-vertex presentation is, explicitly,

    Q_II: vertices I_8; arrows (14) for S=A_II, J=J_II,
    R_II: relations (15) for L=44, and all paths of length 44,
    A_II ≅ Q Q_II / (R_II).                         (17)

Every entry used in (14)–(17) is determined by (2)–(9) and the fixed rational
linear-algebra conventions. Thus (17) specifies a single finite bound quiver.
It does not assert that its arrow counts or coefficient matrices have been
expanded or evaluated.

## 7. The nine-vertex Tachikawa I presentation

For i∈I_8 set G_i=A_II e_i and set G_*=M. These nine modules are pairwise
nonisomorphic indecomposables: the first eight are the distinct projectives
of the split basic algebra A_II; M is indecomposable and nonprojective.
In particular G=direct_sum G_i⊕G_*=A_II⊕M.

Compute the ordered rational Hom bases

    H_ij=Hom_(A_II)(G_i,G_j),       i,j∈I_9=I_8∪{*},

by the equations in Section 1. Regard their direct sum as the vector space
of A_I. If h∈H_ij and g∈H_jk, define hg=g∘h by ordinary rational matrix
multiplication; nonmatching corner products are zero. This gives the complete
multiplication table of End_(A_II)(G)^op. The primitive idempotents are
1_(G_i), i∈I_9.

Its radical is explicitly the direct sum of all off-diagonal Hom spaces
and the diagonal subspaces

    J_ij=H_ij                       (i≠j),
    J_ii=ker(tr:H_ii→Q).                            (18)

For the diagonal basis one can apply Col to
h−tr(h)/dim(G_i)·1_(G_i), as h runs through the Hom basis. This works
because each diagonal endomorphism ring is local with residue Q; its
radical consists of nilpotent endomorphisms and is precisely the trace-zero
subspace. The use of Q makes division by dim(G_i) legitimate.

Let d=sum_(i,j) dim H_ij. Then (rad A_I)^d=0. Apply (14)–(15) to the
composition table above, the radical (18), and L=d. The requested presentation
is

    Q_I: vertices I_9; arrows (14) for S=A_I and J from (18),
    R_I: relations (15) for L=d, and all paths of length d,
    A_I ≅ Q Q_I / (R_I).                            (19)

This is again a finite rational-matrix specification of every arrow and
relation. Hom dimensions in its indices are nullities of the displayed
linear equations, not additional existence assumptions.

To justify Tachikawa I, the symmetric algebra A_II has Nakayama functor
isomorphic to the identity. The module G is a selforthogonal
generator-cogenerator. The endomorphism Ext comparison gives, with the
left-module/opposite convention used here,

    Ext^n_(A_I)(D A_I,A_I)
      ≅ Ext^n_(A_II)(nu G,G)=0       (n>0),
    domdim A_I=infinity.                            (20)

This is Proposition 2.3 of Enomoto–Marczinzik,
[*On the homological conjectures for Artin algebras*, arXiv:2609.19172v2](https://arxiv.org/html/2609.19172v2#S2),
translated from right modules. The local source locator is
`references/items/arxiv/2609.19172v2/source/main.tex`, lines 298–350.
Its Lemma 2.4, lines 352–360, shows that selfinjectivity of A_I would
make G injective over A_II. Since A_II is selfinjective, M would then be
projective, contradicting Section 5. Thus (19) is a Tachikawa I counterexample.
No three-fold extension is needed after obtaining the symmetric pair.

## Computational scope and canonical implications

The finite verifier is
`experiments/auslander-reiten-counterexample/check_rational_sign_seed.py`.
It uses the Python QPA binding over Q only. Its local output is
`data/auslander-reiten-counterexample/rational-sign-seed.json`; the tracked
[manifest](../../../results/auslander-reiten-counterexample/rational-sign-seed.md)
gives the invocation, versions, exact checks and expected output.

The full matrices (5)–(19) have not been materialized, and no all-degree
claim is certified by that seed computation. The indexed presentations
are a constructing-agent mathematical specification based on the earlier
homological proof. Their eight and nine vertices are proved from the split
basic structure and the indecomposability argument, not guessed from a
finite calculation.

Claims 3 and 4 retain their existing infinite-order field scope. This note
adds explicit indexed presentations over Q with eight and nine vertices,
respectively, and removes the need for a fourth-root field extension in
this rational example. It records the direct endomorphism transfer for the
symmetric pair. It neither changes the external source's verification scope
nor edits a manuscript or resumes a parked conjecture campaign.
