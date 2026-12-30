# Centrally finite scalar actions force bounded brick families

Date: 2026-09-24T06:09:39+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field k,
of arbitrary characteristic. Modules are left A-modules. A commuting right
D-action means an A,D-bimodule structure, where D is a division k-algebra
and k is central in D. Write cogen N for the finite A-modules embedding
in finite direct sums of N, and Add M for direct summands of arbitrary
direct sums of M.

## Finite descent or a bounded brick family

**Theorem.** Suppose D is finite-dimensional over its centre, with

    [D:Z(D)]=s^2,

and N is an A,D-bimodule of finite right D-dimension d. Assume

    Ext^1_A(cogen N,N)=0.                                    (1)

Then at least one of the following holds:

1. There is a finite-dimensional A-module M, of k-dimension d, such that
   N is isomorphic to M tensor_k D as an A,D-bimodule.
2. For some positive integer e<=d s, there are infinitely many
   isomorphism classes of e-dimensional A-bricks.

More precisely, if N does not belong to Add M for any finite A-module M,
then the second conclusion holds. Every infinite indecomposable summand G
of N is a generic grain. Put

    E_G=End_A(G),   Delta_G=E_G/rad E_G,
    ell_G=length_(E_G) G.

Then Delta_G is finite-dimensional over its centre, say of dimension
s_G^2, and

    ell_G s_G <= d s.                                       (2)

The generic brick S=soc_(E_G) G has endomorphism division ring Delta_G
and supplies an infinite family in dimension

    e=length_(Delta_G) S times s_G <= d s.                   (3)

In particular, when D=K is a commutative field extension of k, the bound
is e<=dim_K N. The chosen indecomposable summand need not be preserved
by the K-action. No E-tameness, finite generation of Z(D)/k, or condition
on the characteristic is required.

The two alternatives need not be exclusive: a brick-continuous algebra
can also have scalar extensions of finite modules satisfying (1).

## Division rings attached to summands

We first prove (2) without the rigidity hypothesis (1). This is the
point where a scalar action on the whole module controls a summand
which may not inherit that action.

Set R=End_A(N). The right D-action embeds D^op in R when N is nonzero.
Every R-submodule of N is a right D-subspace. Consequently N has finite
length as a left R-module, at most d. In particular it is endofinite.
Its indecomposable summands are endofinite and have local endomorphism
rings.

Let G be one such summand and let p in R be its projection. Then
pRp=E_G and pN=G. Choose a composition series of the left R-module N.
Its simple factors V_j have finite right D-dimensions q_j, and

    sum_j q_j=d.                                           (4)

The exact functor V |-> pV sends each simple factor either to zero or
to a simple left E_G-module. Since E_G is local, every nonzero pV_j
is isomorphic to its unique simple module Delta_G. The number of such
nonzero factors is therefore exactly ell_G.

We need two elementary facts about this restriction on simple modules.
If V and W are simple left R-modules with pV and pW nonzero, then

    Hom_R(V,W) -> Hom_(pRp)(pV,pW)                          (5)

is an isomorphism. Indeed V=R pV. Given a pRp-linear map alpha:pV->pW,
define its extension by

    sum_i r_i v_i |-> sum_i r_i alpha(v_i),   v_i in pV.

If the expression on the left is zero and y denotes the expression on
the right, then p t y=0 for every t in R, by pRp-linearity. A nonzero y
would generate W, contradicting pW!=0. Thus the extension is well
defined, R-linear and unique. This proves (5).

It follows that all V_j with pV_j!=0 are isomorphic: their restrictions
are the same simple E_G-module, and (5) extends an isomorphism and its
inverse. Call this common simple module V, and put q=dim_D V. The
isomorphisms are R-linear, hence right D-linear. Thus (4) gives

    ell_G q <= d.                                         (6)

Taking V=W in (5) also gives

    End_R(V) = End_(E_G)(pV) isomorphic to Delta_G^op.        (7)

Every R-endomorphism of V commutes with the right D-action. Hence

    Delta_G^op embeds in End_D(V) isomorphic to Mat_q(D).    (8)

The matrix ring on the right has degree q s over Z(D). After a splitting
field extension it becomes Mat_(q s) over a field, so it satisfies the
standard polynomial identity of degree 2 q s. The division ring on
the left inherits that identity. Kaplansky's theorem makes Delta_G
finite-dimensional over its centre, with degree s_G<=q s. Multiplying
this inequality by ell_G and using (6) proves (2).

This argument never identifies D with Delta_G, embeds D in E_G, or
assumes p commutes with D. It also does not require R itself to satisfy
a polynomial identity: for example, scalar extension of a finite
module can make R contain a full endomorphism ring of an infinite
k-vector space.

## Extracting the finite bricks

An endofinite module is a direct sum of copies of finitely many
indecomposable endofinite modules. If all these types are finite over k,
then N belongs to Add M_0 for a finite A-module M_0. The finite-summand
descent lemma in the
[free-division-ring construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md)
applies to the given right D-action: it gives an A,D-bimodule isomorphism

    N isomorphic to M tensor_k D

for M in add M_0. Comparing right D-dimensions gives dim_k M=d. This is
the first alternative. In this case M also inherits cogen-rigidity,
since it is an A-module summand of N and cogen M is contained in cogen N.

Otherwise choose an infinite-dimensional indecomposable summand G.
It is endofinite and pure-injective. Condition (1) passes to G because
cogen G is contained in cogen N and Ext^1_A(X,G) is a direct summand of
Ext^1_A(X,N). Thus G is a generic grain.

Schlegel's generic-grain lemma gives the generic brick

    S=soc_(E_G) G,

with End_A(S)=Delta_G and
length_(Delta_G) S<=ell_G. The division-ring argument above proves
that Delta_G is finite over its centre. Apply the
[finite-centre generic-brick theorem](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md):
a generic brick of endolength r and central division degree t gives
infinitely many finite bricks of dimension r t. With r=length_(Delta_G) S
and t=s_G, this proves (3) and the second alternative.

For the zero module take M=0; the first alternative applies.

## Consequence for ordinary rigidity

For any fixed dimension e, there are only finitely many ordinarily rigid
A-modules up to isomorphism. Indeed, Ext^1_A(X,X)=0 makes the orbit of X
open in the representation variety, and each of its finitely many
irreducible components contains at most one open orbit. Thus the family
in the second alternative contains infinitely many nonrigid bricks.

Consequently, if all but finitely many finite A-bricks are ordinarily
rigid, every N satisfying the theorem must descend to M tensor_k D for
a finite cogen-rigid M of dimension d. The same conclusion holds if A
has only finitely many bricks in each dimension at most d s.

This does not prove brick finiteness from either hypothesis. It excludes
large modules with the specified scalar realization; it does not show
that brick infinitude produces such a realization.

## Scope of the construction route

The universal free division ring used for an arbitrary nonrigid integral
class need not be finite-dimensional over its centre. The theorem does
not replace that ring by a centrally finite one. Specializing finitely
many noncommutative rational expressions to matrices can preserve rank
conditions, but preservation of (1) has not been established. In
particular it does not follow merely by taking kernels of the specialized
presentation matrices.

The countability route also still needs an infinite pure-injective grain.
Sentieri's existence of a large brick or an almost torsion module does
not by itself supply that property. Neither attempted transfer resolves
one of the full campaign targets.

## Source checks

- Louis H. Rowen, *Ring Theory, Student Edition*, Academic Press, 1991,
  Digression 6.1.17 and Remark 6.1.18, printed page 442, give the matrix
  standard identity and its degree bound. Theorem 6.1.25, printed page
  446, is Kaplansky's theorem with the bound on central dimension. The
  hypotheses impose no characteristic restriction. Both pages were
  checked visually in the Benson copy
  `maths-papers/r/rowen/ring-theory-student-edition.pdf`, physical pages
  474 and 478. The prepared derivative is
  `references/derived/text/rowen-pi-division-bound.ocr.txt`; its metadata
  preserves the source hash and page map.
- William Crawley-Boevey, *Tame algebras and generic modules*, Proc.
  London Math. Soc. (3) 63 (1991), 241--265, Lemma and Theorem 1.1,
  printed pages 242--243: finite-endolength decomposition, locality of
  indecomposable endomorphism rings, and endolength of summands. The
  existing derivative is `references/derived/text/crawley-boevey-tame-generic.txt`.
  These particular statements hold for arbitrary rings; the tameness
  hypothesis of later parts of that paper is not used.
- Kevin Schlegel, *Infinite tau-tilting theory*,
  [arXiv:2606.23297v1](https://arxiv.org/abs/2606.23297v1),
  `source/preprint.tex`, lines 701--735, Lemma `genericbrick`:
  the endomorphism socle of a generic grain is a generic brick, its
  endomorphism ring is the residue division ring, and its endolength
  is at most that of the grain. This lemma does not assume tameness.
- The two earlier agent proofs linked above supply finite-summand
  descent and the finite-centre generic-brick-to-family implication.
  They are used at their recorded evidence level, not as owner-checked
  results. The new contribution here is the summand residue-ring bound
  (2) and its application to a possibly decomposable scalar realization.

## Canonical implications

Claim 139 gains a sufficient condition for a bounded-dimensional infinite
brick family without E-tameness: a cogen-rigid module of finite rank d
over a centrally finite scalar division ring of degree s, not in Add of
any finite module, gives such a family in dimension at most d s. A
commutative scalar field gives the bound d. No eligible full conjecture
is settled, and the positive-proof campaign remains active.
