# Finite-support actions determine an infinite-radical corner

Date: 2026-10-24T04:58:09+09:00
Agent: /root/field_reductions; recorded by /root
Status: proved/agent for the theorem, finite-field descent and A_4
consequences below; representation-type inputs are identified separately.
Not independently audited or owner-checked.

This is a new construction argument toward Claim 82. It proves nonzero
infinite-radical projective maps for A_4=Aus(k[t]/(t^4)), and gives a
finite-support characterization of the remaining corner uncertainty.
It does not establish that its ambient graded corner has infinite global
dimension.

## 1. The finite-support annihilator theorem

Let A be a finite-dimensional algebra over a field k. Let P be an
indecomposable projective with an isomorphism nu P~=P, where

    nu P=D Hom_A(P,A).

In particular P is injective. Put

    E=End_A(P),       I=rad_modA^infinity(P,P).

The Nakayama isomorphism provides a linear form theta:E->k such that, for
every finite module X, the pairing

    Hom_A(P,X) x Hom_A(X,P) -> k,
    (f,g) |-> theta(g f)

is nondegenerate. Indeed the usual projective evaluation isomorphism
D Hom_A(P,X)=Hom_A(X,nu P), followed by nu P~=P, is natural in X;
evaluation at X=P gives this form and composition formula. In particular
E is Frobenius with this form.

For a in E define its support to be the set of isomorphism classes of
indecomposable modules X for which

    Hom_A(P,X) a != 0.

Let F be the set of a whose support is finite. Then

    F={a in E : I a=0}
     ={a in E : theta(h a)=0 for every h in I}.       (1)

Thus the finite-support endomorphisms are exactly the right annihilator
of the infinite radical, equivalently its Frobenius orthogonal space.
The set F is a two-sided ideal: the support of a sum is contained in the
union of the supports, and the support of a product ab is contained in
each of the supports of a and b.

### Proof of finite support implies annihilation

Suppose a has finite support. Include P in that finite set and let C be
the full additive category on it. The radical of C is nilpotent, since
C has a finite additive generator. Fix a nilpotency exponent L.

Consider a composite f_L ... f_1 of L radical maps from P back to P,
with indecomposable intermediate objects. If

    f_L ... f_1 a != 0,

then every partial composite f_j ... f_1 a is nonzero. Thus every
intermediate object belongs to the support of a. All L factors then lie
in the radical of C, and their composite is zero, a contradiction.
After expanding through indecomposable summands and taking sums, this
shows

    rad_modA^L(P,P) a=0.

In particular I a=0, and therefore theta(I a)=0.

### Proof of the converse

For each r there are only finitely many indecomposables X for which

    Hom_A(P,X) != rad_modA^r(P,X).                   (2)

One can see this without a description of the AR component. Starting
at P, take a left almost split map and then left almost split maps out
of its finitely many indecomposable middle terms, iterating r times.
There are finitely many objects at these finitely many steps. If X is
not isomorphic to one of the objects reached before step r, every map
from a current object to X is a nonsection and factors through the next
left almost split map. Repeating gives membership in rad^r(P,X).
For an indecomposable injective, its quotient by its socle supplies the
left almost split map; thus this construction also applies to P itself.

Now suppose a has infinite support. For each r choose an indecomposable
X in its support outside the finite set in (2). Choose f:P->X with
f a nonzero. Then f belongs to rad^r(P,X). Nondegeneracy of the displayed
pairing gives g:X->P with

    theta(g f a) != 0.

Since g f belongs to rad^r(P,P), a is not orthogonal to rad^r(P,P).
The descending chain of subspaces rad^r(P,P) eventually stabilizes at I,
because E is finite dimensional. Taking r after stabilization proves
theta(I a)!=0. This proves (1).

In particular,

    I=0 if and only if Hom_A(P,-) has finite indecomposable support. (3)

For the reverse implication in (3), use (1) with a=1. No finite global
dimension assumption occurs in the theorem.

## 2. The truncated-polynomial case

Suppose E=k[t]/(t^n), and use its Frobenius form taking the coefficient
of t^(n-1). All ideals are powers of (t). If

    I=(t^d),       0<=d<=n,

where (t^n)=0, then (1) becomes

    F=(t^(n-d)).                                    (4)

Thus determining the infinite-radical endomorphisms of P is equivalent
to determining which powers of t act nontrivially on only finitely many
indecomposables through Hom_A(P,-). This criterion concerns the actual
ambient module category; no finite cap is substituted for it.

## 3. Representation type over a finite field and its algebraic closure

For a finite-dimensional algebra A over k=F_q,

    A is representation-finite iff A tensor_k kbar is representation-finite.
                                                               (5)

Here is a proof recording the field scope needed below.

Suppose first that A is representation-finite, with indecomposables
M_1,...,M_s. Any finite-dimensional A_kbar-module descends to a finite
extension L/k, since its matrices have finitely many algebraic entries.
If X is such a model, X tensor_L kbar is a direct summand of

    (Res_(L/k) X) tensor_k kbar.

This follows from the product decomposition of L tensor_k kbar, since
L/k is finite separable. Decompose Res X into the M_i. Every
indecomposable over kbar must therefore occur among the finitely many
indecomposable summands of the M_i tensor_k kbar.

Conversely suppose A_kbar has finitely many indecomposables Y_1,...,Y_s.
For an indecomposable A-module M, its endomorphism algebra is local and
its residue division ring is a finite field F_(q^d). Base change preserves
its radical: the old radical extends to a nilpotent ideal, and its
quotient becomes kbar^d, which is semisimple. Also endomorphism spaces
commute with this field extension. Therefore

    End_(A_kbar)(M tensor kbar)/rad = kbar^d.

Krull--Schmidt decomposition shows that M tensor kbar is a sum of
pairwise nonisomorphic indecomposables, each with multiplicity one. Thus

    dim_k M <= sum_i dim_kbar Y_i.

There are only finitely many module structures of these bounded
dimensions over the finite field. This proves the other implication.

This argument makes no assertion about arbitrary inseparable base changes.

## 4. Application to A_4

Let k=F_q, let R_i=k[t]/(t^i), and put

    A=A_4=End_(R_4)(R_1 direct_sum R_2 direct_sum R_3 direct_sum R_4)^op.

Let P_i denote the corresponding projectives. Then

    dim A=30,       gldim A=2,
    E=End_A(P_4)=k[t]/(t^4),       nu P_4~=P_4.

The last assertion follows from the symmetric Frobenius form of R_4:
Hom_R(sum R_i,R_4) is the injective corresponding to the same vertex as
its projective label. It also follows from the projective-injective
description in Eiriksson's source, Section 4, cited below. The elementary
simple resolutions and dimension formula for A were recorded in the
[preceding constructing note](2026-10-24-042501-a-hereditary-radical-limit-and-an-unresolved-depth-table.md).

Let t_4 be multiplication by t on P_4. The quotient

    A/(A t_4 A)

is the preprojective algebra of Dynkin type A_4. In the doubled-line
presentation, the relations at vertices 1,2,3 are already the mesh
relations; quotienting by t_4 adds the missing zero mesh relation at
the last vertex. The harmless signs in the usual preprojective convention
can be removed by rescaling arrows, also in characteristic two.

The two representation-type inputs are:

* A_4 is representation-infinite over an algebraically closed field.
* The preprojective algebra of type A_4 is representation-finite over
  an algebraically closed field.

Dlab--Ringel state these respectively in the remark after Proposition
7.2, and in Proposition 6.3; exact source locators are below. Applying
(5) gives both statements over each F_q, including F_2. Thus there are
infinitely many indecomposable A-modules on which t_4 acts nontrivially:
only finitely many indecomposables are modules over A/(A t_4 A).

Under Hom_A(P_4,X)=e_4X, this is precisely infinite support of the
endomorphism t in the sense of Section 1. Consequently t is not in F.
Since F is an ideal of k[t]/(t^4),

    F subset (t^2),       I=(rad_modA^infinity)(P_4,P_4) superset (t^2).
                                                               (6)

In particular multiplication by t^2 on P_4 has infinite categorical
radical depth. This is stronger than merely establishing a nonzero
infinite radical or showing t^3 has infinite depth.

The socle endomorphism t^3 has finite support: if f:P_4->X is nonzero
on soc P_4, its kernel misses the essential simple socle, so f is a
monomorphism. It splits because P_4 is injective. For indecomposable X,
this forces X~=P_4. Hence t^3 belongs to F. Combining this with (4)-(6)
leaves exactly two possibilities:

    F=(t^2), I=(t^2),       or       F=(t^3), I=(t).  (7)

The remaining endomorphism-corner question is therefore whether t^2
has finite support on Hom_A(P_4,-). This question was not resolved here.

## 5. Propagation to another projective Hom block

Let j_3:P_3->P_4 and q_3:P_4->P_3 be induced respectively by

    R_3->R_4, 1|->t,       and       R_4->R_3, 1|->1.

Their composite j_3 q_3 is t_4. Since rad P_4=P_3, j_3 is the right
almost split radical inclusion, and for every module X and r>=0,

    rad^(r+1)(X,P_4)=j_3 rad^r(X,P_3).             (8)

The proof factors the last map in a radical composite through j_3;
the opposite inclusion follows because j_3 is radical. The map j_3
is injective, so taking intersections in (8) gives

    rad^infinity(X,P_4)=j_3 rad^infinity(X,P_3).

By (6), t_4^2=j_3(q_3 t_4) belongs to the left side for X=P_4. Thus

    q_3 t_4 in rad^infinity(P_4,P_3).              (9)

This is a valuation-one map R_4->R_3. It is not in the ideal A t_4^2 A,
whose (P_4,P_3) block contains only valuation at least two. Consequently
the full infinite-radical ideal on the projectives is strictly larger
than A t_4^2 A. Equality with that four-dimensional ideal is ruled out.

For a more concrete lower bound, let K be the two-sided projective-map
ideal generated by q_3 t_4. Its block dimensions, with row i the source
P_i and column j the target P_j, are

    dim K = [0 0 0 0
             0 0 0 0
             0 0 1 1
             0 1 2 2].                             (10)

Indeed a factorization R_i->R_4->R_3->R_j through this map has minimum
valuation 5-i+max(0,j-3). All higher permitted valuations are obtained by
multiplication by t, which gives (10). Thus dim K=7 and K is contained
in the actual infinite-radical ideal.

The ordinary projective Hom matrix is C=(min(i,j)). Subtracting (10)
gives

    C(A/K)=[1 1 1 1
            1 2 2 2
            1 2 2 2
            1 1 1 2],

whose rows 2 and 3 agree. Hence A/K has Cartan determinant zero. This
does not prove that the actual ambient graded corner is singular:
the full infinite-radical ideal may be larger than K, and further
quotients can change this determinant. Neither equality I_projective=K
nor the full ambient depth table is asserted.

## 6. Sources, provenance and remaining scope

The local catalog was checked before external lookup. The representation
type inputs above are from Vlastimil Dlab and Claus Michael Ringel,
*The Module Theoretical Approach to Quasi-hereditary Algebras*, in
*Representations of Algebras and Related Topics*, 1992, pp. 200-224:

* Proposition 6.3, author PDF page 20: preprojective A_n is
  representation-finite for n<=4.
* Remark following Proposition 7.2, author PDF page 22: the Auslander
  algebra A_n is representation-finite only for n<=3; A_4 has tubular
  type E_7.

Author copy: https://www.math.uni-bielefeld.de/~ringel/opus/good-d-r.pdf.
Local original: `references/inbox/dlab-ringel-module-theoretical-approach.pdf`.
Prepared pages 20-22:
`references/derived/text/dlab-ringel-module-theoretical-approach.txt`, with
the corresponding `.metadata.json`. The displayed statements were also
checked on rendered pages 20 and 22. The source orders the projectives
in the reverse direction: its P(1) is our P_4. Opposite conventions do
not affect the two representation-type inputs. Only their algebraically
closed scope is used; Section 3 supplies the finite-field conclusion.

For the projective-injective identification, see Ogmundur Eiriksson,
*From Submodule Categories to the Stable Auslander Algebra*,
arXiv:1607.08504v2, Section 4, the lemma labelled `lem:proj-inj`, local
source lines 597-617. The Nakayama pairing and all radical/support
arguments used in this note are proved above.

Theorem (1) is independent of finite global dimension and of the choice
of a finite field. The concrete application (6)-(10) is proved over
every finite field. It shows that the A_4 radical limit loses at least
seven projective Hom dimensions and eliminates the proposed
four-dimensional equality. It does not supply the singular-limit
hypothesis in [Claim 82's retraction theorem](2026-10-24-045329-radical-limit-is-a-retract-of-every-large-finite-corner.md). The finite-support criterion is recorded in Claim 84; the full ambient radical ideal and the limit global dimension remain open. No computation or data output is used.
