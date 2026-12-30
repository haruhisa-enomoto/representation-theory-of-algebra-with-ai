# Auslander–Reiten framings force linear growth of extension defects

Date: 2026-10-26T00:12:04+09:00
Agent: /root
Status: proved/agent, using the literature Auslander–Reiten formula;
not independently audited or owner-checked

All modules are finite-dimensional left modules over an algebraically
closed field k of arbitrary characteristic. The main application takes
A basic, connected and nonsemisimple. Write L=soc(_A A).

If A/L is brick-finite, the total cross-extension defect in the
[full-socle completion](2026-10-25-233912-full-socle-completions-and-ordinary-grassmannian-fibres.md)
controls the dimension of a brick. More precisely, for a nonsimple
brick B put

    a(B)=sum_(S_i in supp soc B)
       dim ker[Ext_A^1(B,S_i) -> Ext_A^1(soc B,S_i)].

There is a constant K depending only on A such that

    a(B)>0 implies dim B<=K a(B).                     (1)

There are only finitely many bricks with a(B)=0. Consequently, under
U(A), every bounded range of a(B) contains only finitely many bricks.
In a minimal counterexample the total defect must grow at least
linearly with brick dimension. This closes the bounded-defect test;
it supplies no uniform upper bound on the defects.

## 1. Submodules that detect endomorphisms

Let C be brick-finite. For each torsion class T in mod C choose a
finite generator P_T with T=Fac P_T and a finite projective
presentation of P_T. There are only finitely many torsion classes.
Set

    c_C=1+max_T (dim P_T)(dim Omega_C P_T).

For the zero torsion class the contribution is zero. Suppose X is a
submodule of a C-module Q and

    Hom_C(Q/X,Q)=0.                                  (2)

Then

    dim Q<=c_C dim X.                                (3)

This is the proof of the quotient bound in Claim 59 with its actual
Hom-vanishing hypothesis retained; Q need not itself be a brick.
Indeed the C-modules M with Hom_C(M,Q)=0 form a torsion class. It
contains Q/X and therefore its generated torsion class. Choose the
generator P of that class. Then Hom_C(P,Q)=0 and Q/X belongs to
Fac P. The exact sequence 0 -> X -> Q -> Q/X -> 0 gives

    Hom_C(P,Q/X) injects into Ext_C^1(P,X).

Evaluation by all maps P -> Q/X is onto, and hence

    dim(Q/X)<=dim P dim Hom_C(P,Q/X)
             <=dim P dim Omega_C P dim X.

Adding dim X proves (3). If X=0, (2) already forces Q=0.

## 2. Representable covers of framing functors

Let F_1,...,F_r be k-linear covariant functors from mod C to finite
vector spaces. Suppose there are fixed C-modules R_i and natural
surjections

    pi_(i,Q):Hom_C(R_i,Q) -> F_i(Q).                  (4)

Fix Q and vector subspaces N_i of F_i(Q), of dimensions a_i, with
sum_i a_i>0. Assume that their common stabilizer algebra is scalar:

    {f in End_C(Q): F_i(f)(N_i) subset N_i for all i}
       =k id_Q.                                     (5)

Then

    dim Q<=c_C sum_i (dim R_i)a_i.                   (6)

The same bound holds under the weaker assumption that the only
endomorphism of Q annihilating all the N_i is zero.

Choose linear lifts alpha_i:N_i -> Hom_C(R_i,Q) of the inclusions
in (4), and let X be the sum of all their images in Q. Thus
dim X<=sum_i (dim R_i)a_i. If g:Q/X -> Q, its composite f with
Q -> Q/X annihilates X. Naturality in (4) gives F_i(f)(N_i)=0 for
every i. By (5), f is scalar; because some N_i is nonzero, that
scalar is zero. Therefore g=0. Now (3) proves (6).
This proof also establishes the weaker-hypothesis assertion.

There is also an ordinary-algebra interpretation. Put R=direct-sum R_i,
as a C-k^r bimodule, and form the triangular algebra

    Lambda = [ C   R  ] .
             [ 0  k^r ]

The tuple (Q,(N_i),(alpha_i)) is a Lambda-module, using the evaluation
maps R_i tensor_k N_i -> Q. An endomorphism (f,(g_i)) satisfies
f alpha_i=alpha_i g_i. Applying (4) and then (5) forces f and every
g_i to be the same scalar, so this Lambda-module is a brick. The
quotient removing the new vertices is C. Claim 59 also bounds its
dimension by the total dimension at those vertices.

The lifts are choices, and different lifts need not give isomorphic
Lambda-modules. This construction does not transfer U or brick-
discreteness from an original algebra to Lambda. In particular,
families caused by changing the lifts are not evidence for families
over the original algebra.

## 3. The completion works at a full isotypic part of the socle

Fix a nonempty set I of simple types, put e_I=sum_(i in I) e_i, and
let S_I(B) be the full I-isotypic part of soc B. The ideal

    L_I=e_I L

is two-sided: L is killed on the left by rad A, so its left
isotypic components are left submodules, and right multiplication
preserves each of them. Also L_I B is contained in S_I(B).

Let B be a nonsimple brick for which each i in I occurs in soc B.
Write

    S=S_I(B)=direct-sum_(i in I) S_i^{m_i},
    Q=B/S,       h_i=dim Ext_A^1(Q,S_i),
    a_i=h_i-m_i.

Then Q is an A/L_I-module, Hom_A(Q,S_i)=Hom_A(B,S_i)=0, and a_i>=0.
The proof of the full-socle completion applies to this characteristic
isotypic submodule as well. For clarity, form the universal extension

    0 -> S_h -> Z -> Q -> 0.

The connecting maps Hom(S_h,S_i) -> Ext^1(Q,S_i) are isomorphisms,
so Hom(Z,S_i)=0. Extending the components of the extension defining
B to bases gives

    0 -> S_a -> Z -> B -> 0.                         (7)

The full I-isotypic socle of Z is S_h: every S_i submodule, i in I,
maps into S_I(B), whose inverse image in (7) is S_h.

Every map between such universal extensions preserves this full
isotypic socle and descends to Q. Conversely a map on Q determines
the map on S_h by the universal extension classes and lifts uniquely,
because Hom(Q,S_i)=0. Thus End_A(Z)=End_A(Q). Let

    H_i=D Ext_A^1(Q,S_i),       N_i subset H_i,
    dim N_i=a_i

describe the kernel S_a inside S_h. An endomorphism of B descends
to Q and lifts uniquely to Z; the lifted map preserves S_a. Conversely
every endomorphism of Q preserving these N_i descends to B. The
uniqueness uses Hom(Z,S_i)=0. Hence

    {f in End_A(Q): f(N_i) subset N_i for every i}
       =End_A(B)=k.                                 (8)

No faithfulness or U hypothesis is needed for this statement. The
long exact sequence gives the exact meaning of the defect:

    a_i=dim ker[Ext_A^1(B,S_i) -> Ext_A^1(S_I(B),S_i)]. (9)

## 4. Auslander–Reiten duality supplies the covers

Suppose Q in Section 3 is annihilated by an ideal J_0 and C=A/J_0
is brick-finite. One may take J_0=L_I there. For the full socle one
may instead take J_0=L, since L always annihilates B/soc B, even
when B is not faithful.

Put T_i=tau_A^{-1} S_i, with T_i=0 if S_i is injective, and set

    R_i=T_i/J_0 T_i.

The functorial Auslander–Reiten formula identifies

    D Ext_A^1(Q,S_i)=stable Hom_A(T_i,Q),              (10)

where stable Hom means modulo maps through A-projectives. It follows
that the fixed covariant functors F_i(Q)=D Ext_A^1(Q,S_i) on mod C
have natural surjective covers

    Hom_C(R_i,Q)=Hom_A(T_i,Q) -> F_i(Q).              (11)

In particular these maps respect the End_C(Q) actions. Applying
Section 2 to (8) gives, whenever sum_i a_i>0,

    dim Q<=c_C sum_i (dim R_i)a_i.                   (12)

To recover a bound on B, let I_i=I_A(S_i). The injective-envelope
sequence and Hom(Q,S_i)=0 give

    h_i<=dim Hom_A(Q,I_i/S_i)<=dim Q dim(I_i/S_i).

Since dim B=dim Q+sum_i m_i and m_i<=h_i, we obtain

    dim B <= [1+sum_i dim(I_i/S_i)] c_C
             sum_i (dim R_i)a_i.                    (13)

This is the desired linear bound with fixed constants. It uses the
full Hom spaces in (11) as covers; it does not replace a stable
endomorphism ring by an ordinary brick endomorphism ring.

If every a_i is zero, (7) gives B=Z, and (8) makes Q a C-brick.
There are finitely many such Q and the universal extension determines
B. Thus only finitely many B have zero defect for each fixed I,C.

For the full socle, take C=A/L throughout and range over the finitely
many nonempty supports I. This proves (1) and the zero-defect finiteness
stated at the beginning. Enlarging constants gives dim B<=K'(1+a(B))
for every nonsimple brick. The reverse linear inequality a(B)<=K'' dim B
follows at once from a_i<=h_i and the displayed injective-envelope bound.
If A is brick-discrete, a bounded defect therefore allows only finitely
many brick classes. Without brick-discreteness, it only bounds dimensions.

The hypotheses of Claim 156 suffice for this application: every brick
over A/L is an unfaithful A-brick, so finiteness of the latter makes
A/L brick-finite. The excesses in its tilting presentation are exactly
the full-socle restriction kernels used here. Its selected family
therefore satisfies dim B<=K'(1+sum_i a_i).

## 5. Each regular-socle type forces a quadratic quotient centralizer

Assume now that A is a minimal brick-infinite counterexample to U.
Every proper quotient is brick-finite, and all but finitely many bricks
are faithful, by Claim 58. Fix i with e_i L nonzero. For a faithful
brick B, its S_i-isotypic socle is nonzero. Define

    m_i(B)=dim Hom_A(S_i,B),
    Q_i(B)=B/S_i^{m_i(B)},
    alpha_i(B)=dim ker[Ext_A^1(B,S_i)
                          -> Ext_A^1(S_i^{m_i(B)},S_i)].

The quotient A/e_i L is brick-finite. Sections 3 and 4 with I={i}
therefore give a constant K_i such that, outside finitely many bricks,

    alpha_i(B)>=dim B/K_i.                           (14)

Choose a fixed nonzero z_i in e_i L. Its image on B lies in the
S_i-isotypic socle. Claim 59's action-rank bound supplies lambda_i>0
with

    m_i(B)>=rank(z_i on B)>=lambda_i dim B.           (15)

The canonical isotypic-cut identity under U, also in Claim 58, is

    dim End_A(Q_i(B))-1=m_i(B) alpha_i(B).            (16)

Combining (14)--(16) yields

    dim End_A(Q_i(B))>=1+(lambda_i/K_i)(dim B)^2      (17)

outside a finite set. The elementary upper bound is (dim Q_i(B))^2.
Thus these particular socle-quotient centralizers have quadratic size.

The individual alpha_i uses restriction to the full S_i-isotypic
socle only. It is not the component a_i obtained by restricting to
the entire socle: one only has a_i<=alpha_i. The full-socle conclusion
proved here is linear growth of the sum a(B), not of every a_i.

## 6. Inputs and remaining proof obligation

The finite torsion classes and their finite generators in Section 1
are the same brick-finiteness input as in Claim 59. We use that claim
at its recorded proved/agent status; no new independent audit is made.
Only constants for the fixed algebras and modules are needed here;
no uniformity over all algebras of a given dimension is used.

For (10), Adachi--Iyama--Reiten, *Tau-tilting theory*,
[arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4), uses finite left
modules over a basic algebraically closed algebra at local source
`TAUTILTING5.tex`, lines 153--156. Lines 444--454 define the projective
stable category and give functorial AR duality. Taking X=tau^{-1}S_i
gives (10); an injective S_i has zero Ext and is omitted. The inverse
form is also explicit in Xiao-Wu Chen, *The Auslander bijections and
universal extensions*, [arXiv:1312.6560v2](https://arxiv.org/abs/1312.6560v2),
local `arxiv-source.tex`, lines 410--444, equation `equ:AR2`. Its example
at lines 428--432 includes finite modules over Artin algebras. These
are source-verified inputs, not a literature claim for (13) or (17).

The result forces the previously unresolved excess to grow. It does
not bound it above independently of B, and therefore does not prove
finite-size uniqueness. It rules out an infinite family with bounded
positive defect, just as the earlier zero-defect result ruled out that
case. What remains is the case in which brick dimensions, defects and
the relevant endomorphism spaces grow together. The auxiliary triangular
algebra is only a tool for lifting framings; no transfer of U to it
has been proved or used.

## Canonical implications

Record the representable-cover bound and its extension-defect application
as Claim 157. Strengthen the selected-family conclusion of Claim 156
from finiteness at zero excess to finiteness at every bounded total
excess. Update the active route and ledger with the growth conclusion,
retaining the absence of any uniform upper bound. No QPA computation,
data/ output, manuscript edit or independent audit was performed.
