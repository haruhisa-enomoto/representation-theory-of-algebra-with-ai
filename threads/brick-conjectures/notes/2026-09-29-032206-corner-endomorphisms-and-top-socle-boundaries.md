# Corner endomorphisms and top--socle boundaries

Date: 2026-09-29T03:22:06+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement

Let A be a basic finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic, let D=dim_k A, and use
finite-dimensional left modules. Fix a nonzero sum e of primitive vertex
idempotents and put C=eAe. For an A-module M define

    m=dim_k M,
    delta_e(M)=dim_k (1-e) top M + dim_k (1-e) soc M.

Thus delta_e counts the multiplicities at the deleted vertices in
the top and socle, rather than in the whole module.

**Theorem.** For every M,

    |dim End_C(eM)-dim End_A(M)|<=D^2 m delta_e(M).           (1)

Suppose, in addition, that there is a real number kappa>0 such that

    dim End_C(X) >= kappa (dim X)^2
                  for every finite C-module X.             (2)

Then

    dim M <= 2D/sqrt(kappa) sqrt(dim End_A(M))
              +(2D+D^4/kappa) delta_e(M).                  (3)

In particular, every A-brick M satisfies

    dim M <= 2D/sqrt(kappa)
              +(2D+D^4/kappa) delta_e(M).                  (4)

Condition (2) holds for a representation-finite C, and also for a
finite product of local algebras, including representation-infinite
local factors. Explicit constants are given below.

For these corners, infinitely many brick classes with bounded
delta_e force an infinite fixed-dimensional semibrick of A.
Under finite-size uniqueness, only finitely many such bricks exist.

This does not assert (2) for every brick-finite algebra. The
minimal-counterexample reduction supplies brick-finite proper
corners, and that hypothesis alone has not been shown here to
supply (2). Nor does (4) bound a family whose deleted top and
socle multiplicities grow with its dimensions.

## The intermediate extension and the two discarded pieces

Let K be the Serre subcategory of modules killed by e. Define

    N=the largest submodule of M belonging to K,
    Mbar=M/N,
    I=(AeM+N)/N,
    Q=M/(AeM+N).

There are exact sequences

    0 -> N -> M -> Mbar -> 0,
    0 -> I -> Mbar -> Q -> 0,                              (5)

with N,Q in K. Put a=dim N+dim Q. Then dim I=m-a.

The intermediate extension c:mod C->mod A is the image of the
canonical natural map

    Ae tensor_C X -> Hom_C(eA,X).

It is fully faithful, as proved in the
[corner-descent note](2026-09-10-215114-corners-and-top-socle-supports.md).
Here

    I=c(eM),        End_A(I)=End_C(eM).                    (6)

Indeed, the unit M->Hom_C(eA,eM) has kernel N. Composing it
with the multiplication map Ae tensor_C eM->M gives the
canonical map defining c(eM), whose image is precisely the
image of AeM in Mbar. No exactness of c is used.

Write s=dim (1-e) soc M and t=dim (1-e) top M. Since soc N
embeds in (1-e) soc M, an injective envelope bounds dim N by
D s. Since Q is a quotient of M killed by e, its top has
dimension at most t; a projective cover bounds dim Q by D t.
Consequently

    a<=D(s+t)=D delta_e(M).                                (7)

Finally, I is a quotient of Ae tensor_C eM, which in turn is
a quotient of Ae tensor_k eM. Hence

    dim I<=D dim eM,       dim eM>=(m-a)/D.                 (8)

These assertions hold also when some of the modules in (5)
are zero.

## Comparing endomorphism spaces through the boundary

For arbitrary finite A-modules U,V, a free presentation gives

    dim Ext_A^1(U,V)<=D(dim U)(dim V).                      (9)

For the first sequence in (5), applying Hom_A(Mbar,-) gives

    Hom(Mbar,M) -> End(Mbar) -> Ext^1(Mbar,N).

Precomposition with the quotient M->Mbar embeds
Hom(Mbar,M) into End(M). Therefore

    dim End(Mbar)<=dim End(M)+D(dim Mbar)(dim N).            (10)

For the second sequence, applying Hom_A(-,I) gives

    Hom(Mbar,I) -> End(I) -> Ext^1(Q,I).

Postcomposition with I->Mbar embeds Hom(Mbar,I) into
End(Mbar). Combining with (10) gives

    dim End(I)
      <=dim End(M)+D(dim Mbar)(dim N)+D(dim Q)(dim I)
      <=dim End(M)+D m a.                                 (11)

For the opposite inequality, the kernel of the restriction map
End_A(M)->End_C(eM) consists precisely of maps with image in N.
It is therefore Hom_A(M,N), of dimension at most m dim N.
Consequently dim End_A(M)-dim End_C(eM)<=m dim N.
Together with (6), (7) and (11), this proves (1).
This argument applies to every module; brickness is used
only when setting dim End(M)=1 in (4).

## Converting a quadratic estimate on the corner into a size bound

Put h=dim End_A(M). By (2), (8) and (11),

    kappa (m-a)^2/D^2 <= h+D m a.

Taking square roots and using sqrt(x+y)<=sqrt(x)+sqrt(y),

    m <= a+D/sqrt(kappa) sqrt(h)
             +sqrt(D^3/kappa) sqrt(m a).

The elementary inequality

    sqrt(D^3/kappa) sqrt(m a)
           <=m/2+D^3 a/(2 kappa)

now gives

    m <= 2D/sqrt(kappa) sqrt(h)+(2+D^3/kappa)a.

Insert (7) to obtain (3). Since an ordinary brick over an
algebraically closed field has endomorphism ring k, (4)
follows.

In the special case delta_e(M)=0, the sharper inequality
directly before taking square roots gives

    dim M<=D/sqrt(kappa) sqrt(dim End_A(M)).

The constants above are explicit once kappa is specified.
There is no claimed characteristic-uniform kappa for an
arbitrary family of corner algebras.

## Two classes of corners supplying the estimate

**Representation-finite corners.** Let X_1,...,X_r represent
all indecomposable C-modules and put

    L_C=sum_(j=1)^r (dim X_j)^2.

For X=direct-sum_j X_j^(b_j), the diagonal blocks of its
endomorphism algebra give

    dim End_C(X)>=sum_j b_j^2
                   >=(sum_j b_j dim X_j)^2/L_C
                   =(dim X)^2/L_C.

The middle inequality is Cauchy--Schwarz. Thus (2) holds
with kappa=1/L_C, and (4) becomes

    dim M<=2D sqrt(L_C)+(2D+D^4 L_C) delta_e(M).            (12)

No bound on the number of indecomposables is estimated here;
the fixed complete list defines the constant.

**Products of local algebras.** First let C be local, of
dimension d, and X nonzero. As C is basic over k, its unique
simple module is k. Put u=dim top X and v=dim soc X.
A projective cover and injective envelope give

    dim X<=d u,            dim X<=d v.

Composition with X->top X and soc X->X embeds

    Hom_C(top X,soc X)

into End_C(X), and this space has dimension u v. Therefore

    dim End_C(X)>=(dim X)^2/d^2.

If C is a product of local algebras C_j of dimensions d_j,
apply this estimate to the respective summands of X and
Cauchy--Schwarz once more. Condition (2) holds with

    kappa=1/(sum_j d_j^2).                                 (13)

This includes local corners of infinite representation type.
It does not address a general brick-finite corner.

## Consequences for the finite-size campaign

Assume C satisfies (2). If infinitely many pairwise
nonisomorphic A-bricks have delta_e<=r, (4) puts them in
finitely many total dimensions. At least one dimension
contains infinitely many bricks. The fixed-dimension
Mousavand--Paquette theorem produces an infinite semibrick
in that dimension, and hence contradicts finite-size
uniqueness U(A).
For the finiteness of bricks with bounded delta_e, the weaker
hypothesis of brick-discreteness already suffices directly.

The input is *Hom-orthogonal modules and brick-Brauer-Thrall
conjectures*, arXiv:2407.20877v2, local source
`references/items/arxiv/2407.20877v2/source/arxiv-source.tex`,
lines 580--607. Its precise scope and passage between
blocks are recorded in the
[bounded-rank note](2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md).
The present argument uses that inherited input without a
new source audit.

More quantitatively, set

    alpha=2D/sqrt(kappa),      beta=2D+D^4/kappa.

Every brick has delta_e(M)>=(dim M-alpha)/beta.
Thus an unbounded brick family must have linearly growing
deleted top/socle multiplicities for every corner satisfying
(2). This conclusion itself does not require U(A).

If a single vertex i is deleted, a nonsimple brick cannot
have S_i in both its top and socle: the composite through
S_i would be a nonzero noninvertible endomorphism. Therefore
the bound says that whichever of those multiplicities is
nonzero must grow linearly, whenever eAe satisfies (2).
In a minimal U(A) counterexample whose corresponding corner
is representation-finite, this quantitatively strengthens
the existing assertion that i eventually belongs to the top
or socle support.

The earlier quotient bound controls dim e_i M through
brick-finiteness of A/Ae_iA. This result instead controls
top/socle multiplicities outside e through a quadratic
endomorphism estimate on eAe. Neither subsumes the other.

## Remaining gap and canonical implications

Record the corner comparison and its two proved sources
of kappa as a separate reusable claim. The estimate makes
a potential reduction precise, but it has two limits:

- General proper corners in the minimal-counterexample
  reduction are brick-finite, not necessarily
  representation-finite or products of local algebras.
  A uniform quadratic endomorphism estimate for those
  arbitrary corners is not established here.
- Even where the estimate applies, all relevant top and
  socle multiplicities can grow proportionally. This has
  not been converted into a forbidden n-element semibrick.

The full finite-size criterion remains open and the goal
remains active. No computation, data output, manuscript
edit or new target selection is part of this checkpoint.
