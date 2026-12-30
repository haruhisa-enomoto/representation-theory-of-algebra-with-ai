# Literal spherical descent with a cluster-tilting generator

Date: 2026-10-24T13:07:09+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)
Status: proved/agent for the literal action, Hom calculation, and descent;
proved/literature for Erdmann's stated 3-cluster-tilting module over C.
Not independently audited or owner-checked. This construction gives
Cartan determinant 1, not a CDC counterexample.

The methodological change is that finite global dimension is supplied by an
actual cluster-tilting approximation theorem before the sign is calculated.
The involution is a literal algebra/module action, rather than an isometry
of an Euler matrix. Only this action and this canonical module are treated.
No enumeration of other involutions is included.

## 1. Source and field scope

Use Karin Erdmann, *Some cluster tilting modules for weighted surface
algebras*, arXiv:2101.11499v1, local source

    references/items/arxiv/2101.11499v1/source/arxiv-source.tex.

Exact locators: the field assumption (algebraically closed, arbitrary
characteristic) is at lines 272--275; the spherical Gabriel quiver and
presentation are at lines 640--754; the canonical module M is defined at
lines 796--807; projective dimensions as vector spaces and the uniserial
Omega^2 modules appear at lines 814--845; and the corollary proving M
3-cluster tilting is at lines 1145--1152.

Take k=C and choose lambda=2. More generally the same argument works over C
for every real lambda different from 0 and 1. The spherical algebra is
R=S(lambda). It has vertices 1,...,6 and arrows, in traversal convention,

    alpha:1->2, beta:2->3, nu:3->5, delta:5->1,
    rho:1->6, omega:6->3, gamma:3->4, sigma:4->1.

The eight cubic relations are

    alpha beta nu = rho omega nu,
    beta nu delta = lambda beta gamma sigma,
    nu delta alpha = lambda gamma sigma alpha,
    delta alpha beta = delta rho omega,
    gamma sigma rho = nu delta rho,
    sigma rho omega = lambda sigma alpha beta,
    rho omega gamma = lambda alpha beta gamma,
    omega gamma sigma = omega nu delta.

The zero relations, grouped in pairs for the action below, are

    alpha beta nu delta alpha,    gamma sigma rho omega gamma;
    beta nu delta rho,            sigma rho omega nu;
    nu delta alpha beta nu,       rho omega gamma sigma rho;
    delta alpha beta gamma,       omega gamma sigma alpha;
    beta gamma sigma rho,         sigma alpha beta nu;
    delta rho omega gamma,        omega nu delta alpha;
    beta nu delta alpha beta,     sigma rho omega gamma sigma;
    delta alpha beta nu delta,    omega gamma sigma rho omega.

All presentations and modules in this note are over C; the real algebra
constructed later is a genuine fixed algebra, not an unproved extension of
the algebraically closed-field theorem.

## 2. Literal algebra action and coherent module action

Define q on vertices by

    (1 3)(2 4)(5 6),

and on arrows by

    alpha <-> gamma, beta <-> sigma,
    nu <-> rho, delta <-> omega.

It swaps cubic relations 1<->5, 2<->6, 3<->7, 4<->8, preserving their
coefficients. Each displayed zero-relation pair is also swapped. Hence q is
an actual involutive automorphism of R, defined over R for real lambda.

Relabel the vertices as

    a_1=1, a_2=3, b_1=2, b_2=4, d_1=5, d_2=6.

Then q interchanges subscripts 1 and 2 within each letter. Erdmann's module is

    M=R direct_sum S_(a_1) direct_sum S_(a_2)
       direct_sum U_(b_1) direct_sum U_(b_2)
       direct_sum U_(d_1) direct_sum U_(d_2),
    U_v=Omega^2(S_v).

The four U modules are the uniserials

    U_(b_1)=(a_1,d_2,a_2),   U_(b_2)=(a_2,d_1,a_1),
    U_(d_1)=(a_2,b_2,a_1),   U_(d_2)=(a_1,b_1,a_2),       (1)

listed from top to socle. Their nonzero arrow maps may be normalized to 1.
These strings follow the literal Gabriel arrows, so q sends each U to the
one with opposite subscript, with a coefficientwise map squaring to the
identity. The same is true for the two simples and the six projectives.
Alternatively the maps on U can be taken as the restrictions of q to the
kernels in the first two projective covers. The arrow permutation carries
those cover maps to each other and its square is the identity.

Let c be ordinary complex conjugation of coefficients. The map q c therefore
gives a semilinear involution s on the direct sum M, with

    s(mr)=s(m) q(c(r)),       s^2=1.

It induces a genuine semilinear involution on

    B=End_R(M),       f |-> s f s^(-1).

Set B_0=B^(s). Galois descent gives B_0 tensor_R C isomorphic to B.
All twelve indecomposable summands occur in pairs. Thus

    B_0/rad B_0 = C^6

as a real semisimple algebra. In particular the residue divisions of the
six descended primitive labels are C, not R.

## 3. Finite global dimension comes first

The cited corollary says that M is 3-cluster tilting. Here is the exact
approximation argument that turns this into the needed bound, so no
unstated global-dimension theorem is required.

For any R-module N take a right add(M)-approximation M_0 -> N. It is
surjective because M contains R. If its kernel is K_1, surjectivity on
Hom(M,-) gives Ext^1(M,K_1)=0. Repeat with M_1 -> K_1 and kernel K_2.
Dimension shifting and Ext^1(M,M)=Ext^2(M,M)=0 give

    Ext^1(M,K_2)=Ext^2(M,K_2)=0.

Hence K_2 belongs to add(M), by the cluster-tilting property. Applying
Hom(M,-) gives a projective resolution of Hom(M,N) of length at most 2.
Any B-module has a two-term projective presentation induced by a map
between add(M)-objects. Its second kernel is Hom(M,K) for the kernel K of
that module map. Consequently every B-module has projective dimension
at most 4:

    gldim B <= 4.

The bound descends to B_0. For finite-dimensional modules, flat base change
identifies Ext over B_0 after tensoring with C with Ext over B. Faithfulness
of C over R therefore gives Ext^(>4)_(B_0)=0 and

    gldim B_0 <= 4.                                       (2)

No finite-resolution search is part of this construction.

## 4. Hom entries from the projectives and four strings

Use right modules and put H_ij=dim_C Hom_R(M_i,M_j), with order

    P_(a_1),P_(a_2),P_(b_1),P_(b_2),P_(d_1),P_(d_2),
    S_(a_1),S_(a_2),U_(b_1),U_(b_2),U_(d_1),U_(d_2).

All endomorphism rings use usual composition. For B=End_R(M), the thread's
left-projective convention gives C_B(i,j)=dim_C e_i B e_j=H_ji. Thus C_B=H^T.
The source-row Hom convention below is fixed throughout, and transposition
preserves the determinant.

The host-projective block is

    C_R=
    [2 2 1 1 1 1]
    [2 2 1 1 1 1]
    [1 1 2 1 1 0]
    [1 1 1 2 0 1]
    [1 1 1 0 2 1]
    [1 1 0 1 1 2].                                      (3)

For example P_(a_i) has its top and socle at a_i, one occurrence of the
other a on each of the two length-four cycles, and one occurrence of each
outer vertex. For an outer vertex v, the sequence

    0 -> U_v -> P_(target of the outgoing arrow from v)
      -> P_v -> S_v -> 0

and (1) give the remaining four rows of (3).

Hom(P_v,N) has dimension dim N_v. R is symmetric, so also
Hom(N,P_v) has dimension dim N_v. Thus (1) determines both projective-to-U
and U-to-projective blocks. The projective/simple blocks are determined
in the same way.

The two simples have identity Hom matrix. Hom(S_a,U) is one-dimensional
exactly when a is the socle of U; Hom(U,S_a) is one-dimensional exactly
when a is its top. For the four U modules, a map is determined by the
image of its top. If target and source tops differ, the unique possible
nonzero map is the map to the target socle, giving dimension 1. If they
have the same top but distinct middle vertices, their first-arrow actions
force that image to vanish. A module's own endomorphism space is C.
Therefore

    dim Hom(U_i,U_j)=1 if i=j or their tops differ,
                     0 otherwise.                       (4)

These statements give every entry of H without an endomorphism-algebra
presentation or an unrecorded module calculation.

## 5. The two actual sector matrices

Choose paired representatives

    P_(a_1),P_(b_1),P_(d_1),S_(a_1),U_(b_1),U_(d_1),

with partners obtained by subscript exchange. In paired order write
H=[P Q;Q P]. Equations (1)--(4) give

    H_plus=P+Q=
    [4 2 2 1 2 2]
    [2 3 1 0 0 1]
    [2 1 3 0 1 0]
    [1 0 0 1 1 1]
    [2 0 1 1 2 1]
    [2 1 0 1 1 2],

    H_minus=P-Q=
    [0 0 0  1  0  0]
    [0 1 1  0  0 -1]
    [0 1 1  0 -1  0]
    [1 0 0  1 -1  1]
    [0 0 -1 1  0  1]
    [0 -1 0 -1 1  0].

Their exact determinants are

    det H_plus=1,    det H_minus=1,    det H=1.             (5)

The companion matrix-only verifier checks (5) from the explicit entries and
checks consistency with the module formulas. It performs only integer matrix
arithmetic; it is not a replacement algebra/module engine or a proof audit.

For B_0, scalar extension sends a descended projective to the sum of the two
paired complex projectives. It sends the corresponding simple to the sum
of the paired complex simples. Hence its composition multiplicities are
obtained by adding paired columns and taking one representative row. Thus,
the thread's Cartan matrix is H_plus^T. Here H_plus is symmetric, so

    C(B_0)=H_plus,       det C(B_0)=1.                     (6)

The residue-division dimension 2 is already accounted for by this descent
calculation; using the raw real Hom dimensions as Cartan entries would be
incorrect.

## 6. Scope

This gives a complete natural-action construction chain

    spherical R -> actual 3-cluster-tilting M -> End_R(M)
      -> coherent real descent B_0,

with finite global dimension supplied independently by (2), and with actual
sector orientation given by (5). It does not give a negative sign. Its scope
is the displayed half-turn and the canonical generator, not all Frobenius
models, all cluster-tilting generators, or all categorical group actions.

For the next construction, changing the exact/Frobenius model or the
cluster-tilting construction could change the projective Hom contribution
while retaining the approximation proof in Section 3. Merely permuting more
vertices of this same canonical generator is not pursued here.

## Computational record and canonical implications

The [matrix record](../../../results/cartan-determinant-counterexample/2026-10-24-spherical-cluster-descent.md) gives the integer-only verifier and its exact local output. This is an actual application of Claim 60 with both sector determinants one. It supplies a finite-global-dimension realization and coherent real descent, but closes the displayed half-turn on this canonical generator as a source of a negative sign. The next construction must change more than its coefficients or the same displayed module maps.
