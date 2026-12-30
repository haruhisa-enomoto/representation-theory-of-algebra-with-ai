# Matrix identities forced by canonical augmentation inputs

Date: 2026-09-23T05:43:39+09:00
Agent: /root
Status: proved/agent for the dual obstruction; proved/literature for the
explicit characteristic-zero matrix-identity bound cited below

## The dual obstruction

Let k be an infinite field and S a connected graded k-algebra generated
by its finite-dimensional degree-one space V. Set d=dim_k V, choose a
basis s_1,...,s_d, and suppose that some integer b>=1 satisfies

    L^(br)=0 for every r>=1 and every L in M_r(V).             (1)

Write Id_d(M_r(k))_N for the vector space of homogeneous polynomials of
degree N in d noncommuting indeterminates that vanish under every
substitution by r-by-r matrices over k. There is an injective linear map

    (S_N)^* -> Id_d(M_r(k))_N       whenever N>=br.           (2)

In particular

    dim_k S_N <= dim_k Id_d(M_r(k))_N.                       (3)

Here the dual is over k. Each S_N is finite-dimensional because it is
spanned by the d^N words in the chosen generators.

To prove (2), for a functional phi on S_N define

    f_phi(X_1,...,X_d) = sum_(|w|=N) phi(s_w) X_w.           (4)

The words s_w span S_N, so f_phi=0 forces phi=0. For any matrices
A_1,...,A_d in M_r(k), the element

    L = sum_i A_i tensor s_i

lies in M_r(V). Equation (1) gives L^N=0 when N>=br. Its expansion is

    sum_(|w|=N) A_w tensor s_w=0.

Applying id tensor phi gives f_phi(A_1,...,A_d)=0. This proves (2).
The polynomial in (4) is an identity of the scalar matrix algebra;
no polynomial-identity assertion about S itself is being inferred.

## Consequence for an infinite input

Let mu_d(r) be the smallest positive degree of a nonzero homogeneous
identity in d variables for M_r(k), with value infinity if there is
none. If S is infinite-dimensional, then S_N is nonzero for every N.
Indeed, a zero homogeneous piece kills all higher pieces because S
is generated in degree one. Consequently (2) at N=br implies

    mu_d(r) <= br for every r>=1.                            (5)

Thus an infinite S satisfying (1) supplies nonzero matrix identities
in a fixed number of variables, in degree at most a fixed constant
times matrix size. The constant is independent of r.

Conversely, if mu_d(r)>br for even one r, then S_(br)=0, and hence
S is finite-dimensional with (S_+)^(br)=0. More generally, absence of
a nonzero identity at any degree N>=br forces S_N=0. In particular,

    unbounded mu_d(r)/r as r varies
        implies that every S satisfying (1) is finite-dimensional. (6)

Equation (6) is conditional. No unboundedness estimate is proved here.
It must not be replaced by the familiar minimum degree 2r for matrix
identities with an unrestricted number of variables: that estimate
does not yield (6). Nor does an upper bound of order r log r imply
the required lower bound. For d=1, (1) already gives s_1^b=0, so S
is finite-dimensional without any matrix-identity estimate.

The two-variable minimum-degree asymptotics were explicitly raised by
Andreas Thom in the October 10, 2017 question
[Matrix identities in two variables](https://mathoverflow.net/questions/283193/matrix-identities-in-two-variables).
That question is background for the distinction above, not evidence
that a particular asymptotic statement is true or remains open today.

## A finite characteristic-zero consequence

Over a characteristic-zero field, M_4(k) has no nonzero two-variable
polynomial identity of degree at most 12. This is the precise finite
result of Vesselin Drensky and Boyan Kostadinov used here, from
*Central polynomials of minimal degree for matrices*,
[arXiv:2601.07750v2](https://arxiv.org/abs/2601.07750v2).
The local original source is
`references/items/arxiv/2601.07750v2/source/Paper_VD_BK-revised-arXiv.tex`.
The characteristic assumption and combined assertion are at lines
179--182; the reduction for identities is at lines 635--639, and the
degree-12 proposition and proof are at lines 915--993. The degree-10
and degree-11 cases precede that proposition in the same section.
The proof uses finite highest-weight calculations; they have not been
rerun in this campaign. This is literature evidence, not a new
computational certificate.

Therefore, if d=2 and b<=3 in (1), then S_12=0, by (2) with r=4 and
N=12. An infinite characteristic-zero two-generator input satisfying
(1) necessarily has b>=4. This bound does not address larger b or
positive characteristic.

## Canonical implications

For the homogeneous Beilinson encodings of Claim 115, the
[proper-tail theorem](2026-09-23-030924-the-proper-augmentation-tail-excludes-noetherian-inputs.md)
supplies (1) if the augmentation brick is on either boundary of a
bicompact torsion pair. Thus (2)--(5) apply to every such canonical
augmentation input. The same conclusions transfer through the corner
and quotient transports already included in Claim 115.

This strengthens the necessary conditions on the surviving
nonnoetherian input. It supplies neither that input nor a general
finite-dimensionality theorem. In particular it does not resolve
Asai's conjecture, the other campaign nodes, or the goal. The localized
inhomogeneous encodings from the preceding checkpoint are not newly
excluded by this argument.
