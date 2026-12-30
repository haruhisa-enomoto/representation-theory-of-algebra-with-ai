# Rank preservation does not make the relative generator tilting

Date: 2026-10-25T15:45:50+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent refutation of an auxiliary implication; not independently audited or owner-checked.

For the general nested-torsion-class construction, retaining all n
summands and faithfulness of the relative generator P do not imply
pd_A P<=1. This already fails over a brick-finite algebra, hence under
U(A). The counterexample uses an existing six-simple algebra and module
package. It does not have the canonical endpoints T(DA),{}^perp A, and
does not settle the remaining projective-dimension question for those
endpoints under brick-infinitude.

## The inherited example

Use right modules over an algebraically closed field k in this note.
Take the 19-dimensional algebra A and the modules T,B,I from
[the faithful singular-contraction note](2026-09-05-125216-faithful-brick-finite-singular-contraction.md),
at that note's existing evidence level. The vertices are 0,1,2,3,4,5,
the arrows are

    a:0->2, c:0->4, u:1->0, b:2->0,
    v:3->2, d:4->0, w:5->4,

and the relations in traversal order are

    ab+cd=0,       ba=bc=da=dc=0.

The existing package proves the following facts.

- A is brick-finite, as a quotient of a Dynkin E_6 preprojective algebra.
- T is faithful, indecomposable and tau-rigid, with pd_A T=1.
- There is an exact sequence 0 -> I -> T -> B -> 0. The brick B is
  faithful, rigid, and has infinite projective dimension.
- I has one-dimensional components at 1 and 0, its u-map is the identity,
  and all other components vanish. There is an epimorphism T -> I.
- Hom_A(I,B)=0 and dim Ext^1_A(I,B)=1.
- B_1=k^2, B_0=k^3, and B(u):B_1 -> B_0 is injective of rank two.

No new independent audit or rerun of that package is used here.

## Two functorially finite torsion classes

Put

    T_0=Fac I,       T_1=Fac T,
    H=T_1 intersect T_0^perp.

The class T_1 is functorially finite because T is tau-rigid. The
epimorphism T -> I gives T_0 subset T_1.

The objects of Fac I are precisely direct sums of I and S_1. Indeed,
they are supported on the arrow 1->0, whose map is surjective. Such
representations split into copies of the identity-arrow module I and
the source simple S_1. Surjectivity is preserved under extensions, so

    T_0=add(I direct-sum S_1)

is a torsion class and is functorially finite. In particular the general
cotilting-model construction applies to H.

Let T' be the basic Ext-progenerator of T_1. The module T is a summand
of T', since Ext^1_A(T,Fac T)=0. Since T' contains the faithful T,
it is faithful and is a classical tilting A-module. Thus T' has exactly
six indecomposable summands.

Neither I nor S_1 is Ext-projective in T_1. For I this follows from
Ext^1_A(I,B)!=0 and B in T_1. For S_1 there is a projective resolution

    0 -> e_0 A -> e_1 A -> S_1 -> 0,

where the first map sends e_0 to u. It is injective: the bases
(e_0,a,c,ab) and (u,ua,uc,uab) correspond. Applying Hom_A(-,B)
identifies the restriction map with B(u):B_1 -> B_0. Consequently

    dim Ext^1_A(S_1,B)=3-2=1.

It follows that no indecomposable summand of T' lies in T_0.

## All six summands survive, including B

Let f_0 be the torsion-free quotient for T_0, and set P=f_0(T').
The surjection End_A(T') -> End_A(P) from the general model shows that
each surviving summand remains indecomposable and that distinct surviving
summands remain nonisomorphic. No summand is killed, by the preceding
paragraph. Hence P has exactly six indecomposable summands, and its
endomorphism algebra has six simple classes.

The sequence 0 -> I -> T -> B -> 0 is the T_0-torsion sequence of T:
I is in T_0, while Hom(I,B)=0 puts B in T_0^perp. Thus f_0(T)=B.
Because T is a summand of T', B is a summand of P. Therefore P is
faithful and

    pd_A P=infinity.

This gives the claimed refutation under U(A). The right-versus-left
module convention here is inherited from the concrete example; taking
opposites gives the left-module form of the general construction.
The bound on the other action of P in the cotilting-model note remains
valid. A bound on that endomorphism-algebra action is not a bound on
its projective dimension as an A-module.

## Canonical implications

Add this obstruction to the cotilting route's active map and ledger.
Rank equality cannot, by itself together with faithfulness
and U(A), upgrade the general relative generator to a classical tilting
module. Any such upgrade for the canonical finite-boundary intersection
must use its additional endpoints or cofinite brick-infinitude.

This is a deduction from the existing example, not a new computational
search. No data file was produced. The inherited input certificate is
`data/brick-semibrick-bicompact/e6-faithful-contraction.json`; its scope,
verification command and algebra/module conventions are in the cited note.
