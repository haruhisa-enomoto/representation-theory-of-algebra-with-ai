# A positive-weight cutoff for genuine multiobject return algebras

Date: 2026-10-24T12:43:28+09:00
Agent: /root/graded_realization (constructing agent); /root (recording and synthesis)
Provenance: preserved constructing-agent argument; not independently audited or owner-checked.

Status: proved/agent, not independently audited or owner-checked.
No computation. This note gives a design restriction for the negative-source
construction, not a counterexample or a general positivity theorem.

## 1. Exact source boundary and inherited construction

Raedschelders--Stevenson, arXiv:1903.02849v4, Proposition labelled notlocal,
local source
references/items/arxiv/1903.02849v4/source/proper-connective-dgas_-_journal_revision_2.tex,
lines 1561--1579, proves that a smooth proper dg algebra with H^0=k, either
connective or coconnective, is quasi-isomorphic to k. The proposition itself
has no algebraic-closure hypothesis. Its later corollary for a general local
H^0 does impose algebraic closure. We use only the proposition.

The actual multiobject return construction is supplied by /root/field_reductions
in [the exact return construction](2026-10-24-124328-exact-return-dg-algebra-for-external-tensor-extensions.md). Its input is a finite-dimensional algebra Gamma
of finite global dimension and a square-zero extension

    A=Gamma direct_sum_alpha J,
    J=direct_sum_(a=1)^m X_a tensor_k Y_a,

where X_a is a left Gamma-module, Y_a a right Gamma-module, and alpha is an
actual normalized Hochschild 2-cocycle. Its minimal return dg algebra is

    R=T_E(W),      E=k^m,
    W_ab in homological degree n+1 = Tor_n^Gamma(Y_a,X_b).

The differential lowers homological degree by one and is decomposable.
It retains the transferred cocycle insertions; those higher operations are
not set to zero. The source construction supplies

    H_n(e_a R e_b)=Tor_(n-1)^A(Y_a,X_b),  n>=1,
    H_0(R)=E.

There are finitely many positive-degree generators because Gamma has finite
global dimension. Such a tensor dg algebra is smooth. If A has finite global
dimension, R is proper. More generally, properness of R alone is a useful
weaker target: it already supplies a smooth connective dg input for the
[iterated ordinary-realization theorem](2026-10-24-124328-iterated-cone-framing-with-strict-ordinary-covers.md).

## 2. Positive weights force orientation one

Let R=T_E(W) be any tensor dg algebra on finitely many strictly positive
homological generators, with decomposable differential. Suppose each generator
has a positive integer auxiliary weight and every nonzero term in its
differential has the same auxiliary weight as that generator. Assume total
homology H(R) is finite dimensional.

Then the Euler matrix of H(R) has determinant 1.

Here is a proof using actual modules. The augmentation ideal I is, as a
graded right R-module, W tensor_E R, by splitting off the first arrow of a
nonempty path. Its differential need not be the product differential. However,
when the differential of a generator is expanded, each possible first arrow
has strictly smaller homological degree. Thus I has a finite semifree
filtration, ordered by the homological degrees of W. Its successive quotients
are the shifted representables indexed by the generators W, with their actual
auxiliary weights. The augmentation sequence

    0 -> I -> R -> E -> 0

is an exact sequence of dg modules, homogeneous for the auxiliary weights.

Write D(t) for the matrix of homological Euler characteristics of H(R),
recording auxiliary weight by t, and V(t) for the corresponding signed
matrix of generators W. Properness and positivity imply that D(t) and V(t)
are finite polynomial matrices with integral coefficients. The augmentation
sequence and the finite filtration give, with a consistent path convention,

    (I-V(t))D(t)=I.                                      (1)

Reversing the module-side convention reverses the order; the determinant
conclusion is identical. The determinants in (1) are units in Z[t]. Their
constant terms are both 1, since all generators have positive weight. Hence

    det D(t)=det(I-V(t))=1.                               (2)

Setting t=1 proves the assertion. This is an Euler calculation on finite
homology and a finite semifree filtration. It does not evaluate the infinite
unsigned path series at t=1.

The same argument applies to positive rational weights after a common integer
rescaling. In particular, if the decomposable differential has one fixed arity
q>=2, the automatic weights

    weight(w)=(q-1)|w|+1

work: a q-fold output has total homological degree |w|-1 and thus exactly
that weight. A purely quadratic minimal return model can never reverse the
Euler orientation if it is proper.

## 3. All generator degrees at most four are covered

Suppose W is supported in homological degrees 1,2,3,4. Degree considerations
alone imply

    d(W_1)=d(W_2)=0,
    d(W_3) subseteq W_1 W_1,
    d(W_4) subseteq W_1 W_2 + W_2 W_1 + W_1 W_1 W_1.

No composability assumption is omitted: each product denotes only the paths
whose labels match. Give these four generator groups weights

    weight(W_1)=1,   weight(W_2)=2,
    weight(W_3)=2,   weight(W_4)=3.

Every displayed differential is weight preserving. Consequently every proper
minimal return algebra supported in these generator degrees has Euler
determinant 1. Both quadratic and cubic transferred operations are allowed.

For the actual external-tensor extension in Section 1, this applies whenever

    gldim Gamma <= 3.                                    (3)

The conclusion is independent of the number of return objects and of the
chosen Hochschild cocycle.

## 4. Exact ordinary Cartan consequence

Assume Gamma is split basic and use the thread's simple-row/projective-column
Cartan convention

    G_ij=dim_k e_i Gamma e_j.

Let U have columns the dimension vectors of X_a and V have columns the
dimension vectors of Y_a. The underlying vector space of A gives

    C_A=G+UV^T.

The matrix

    M=V^T G^(-1) U

has entries chi(Y_a tensor_Gamma^L X_b). Since the return generators are
shifted up one homological degree,

    chi(W)=-M.

The ordinary determinant lemma, and (1) at t=1 when R is proper, give

    det C_A = det G * det(I+M)
            = det G * det(I-chi(W))
            = det G / det Euler(H(R)).                   (4)

Therefore, if gldim Gamma<=3 and the return algebra R is proper,

    det C_A=det C_Gamma.                                 (5)

In particular this holds if A has finite global dimension. Such extensions
cannot create the first negative sign from a positive-sign base. If an
actual extension over such a base has a different Cartan determinant, its
return homology is unbounded: some Tor_n^A(Y_a,X_b) is nonzero in arbitrarily
large degrees. This gives a structural infinite-projective-dimension
obstruction without a bounded-resolution extrapolation.

## 5. The next construction must change the degree-five compatibility

The first generator degree at which the automatic degree-four weights need
not respect the differential is 5. Its differential can contain both

    W_1 W_3 or W_3 W_1       (weight 3),
    W_2 W_2                 (weight 4),

and further cubic or quartic terms of total homological degree four.
Accordingly the next genuine external-tensor return mechanism requires
Gamma of global dimension at least four and essential interaction of these
bands. This is only the first place where degree counting ceases to settle
weight compatibility. It does not assert that a degree-five example has no
positive weights, that an apparent conflict survives changes of generators,
or that a specified differential is proper.

A negative source must evade every positive compatible weight system, not
just the displayed choice. It must also be an actual dg algebra with d^2=0
and finite total homology. Those are construction obligations for the next
stage; no formal generator matrix is being promoted to a source.

## Canonical implications

Claim 93 excludes a sign-changing proper return construction over a split basic base of global dimension at most three, for any number of external-tensor summands and every cocycle. A construction using this route must escape the positive-weight constraint; base global dimension at least four is necessary but not sufficient.
