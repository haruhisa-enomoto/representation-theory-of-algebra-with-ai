# One-arrow crossed corrections have symmetric dual perfection

Date: 2026-10-15T03:20:49+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.

## Scope and actual data

Work over any field k. Paths multiply in traversal order. Fix

    S=k(0 --a--> 1 --b--> 0)/(ba),
    B=S/(ab)=k(0 ⇄ 1)/(ab,ba).

Let M be ANY finite S-bimodule and h:M→S an S-bimodule map satisfying

    image h=k·ab,             m h(n)=h(m)n.

Put E=(M→S) in degrees -1,0, with negative products zero, and K=ker h.
All differentials and both actions on M remain part of these data. In
particular, this is not a formality assumption on E. The ordinary context is

    A=[[S,S],[M,S]],

with the two pairings s·m=s h(m) and m·s=h(m)s.

**Theorem.** DE is right-perfect if and only if it is left-perfect.
Consequently every such ordinary A satisfies GSC.

This covers every multiplicity and every actual coupling in the
[six-core normal form](2026-10-13-185354-six-crossed-cores-for-the-two-vertex-base.md),
and also the other possible missing vertex of the left negative socle.
It does not classify all finite duals, assign their dimensions, or cover a
branched base having two independent arrows in one direction.

The argument uses the recorded
[sincere-socle theorem](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md),
[perfect-cross theorem](2026-10-13-214118-local-dg-corners-and-perfect-cross-module-obstruction.md),
and [single-column theorem](2026-10-14-004808-single-column-descent-and-protected-negative-generators.md)
at their proved/agent evidence levels. The new part is an actual minimal-cell
window argument; there is no load-bearing computation.

## 1. A one-vertex negative socle is an inclusion

The crossed identity implies h(M)K=Kh(M)=0, so K is a B-bimodule.
If K=0, the quotient E→B is a quasi-isomorphism and B is self-injective.
Both duals are then perfect.

Suppose K≠0. If its LEFT socle is sincere, the sincere-socle theorem already
says that right perfection implies left perfection. Otherwise that socle is
supported at exactly one vertex i. Let j be the other vertex, and write

    c:i→j,       d:j→i,
    U=e_iK,      V=e_jK.

Thus (c,d)=(a,b) if i=0, and (c,d)=(b,a) if i=1. The vanishing of the
socle at j says precisely that left multiplication

    c:V→U

is injective. Since cd and dc vanish on K, left d is zero. Identify V
with its image in U. These are actual right B-modules, and the inclusion
is right B-linear. All of U is the left socle of K.

Write P_l=e_lE. Every degree-zero radical coefficient with right endpoint
i kills U: the reverse arrow d kills it, and the only possible diagonal
radical ab belongs to h(M) and kills K. Negative coefficients kill K
because E has no degree -2 products. These annihilation statements, not
merely the dimensions of U and V, will control the cell differential.

## 2. The proper-inclusion window

Assume in this section that

    0≠V⊊U.

Let F be a perfect right E-module whose cohomology lies in degrees 0,1,
and suppose top_B H^1(F) is supported only at i. Put

    Q_c=Cone(c:P_j→P_i),

with the actual multiplication map c and the internal differential h.
Then

    F belongs to add(P_i[-1] ⊕ Q_c[-1]).                (1)

The notation [-1] moves a degree-zero cell generator to degree one.

### 2.1 No generator can have negative degree

Use a finite minimal projective cell model of F, allowing perfect summands.
The usual nilpotent lifting argument for such models applies to
rad S⊕M, as in the cited socle arguments: its degree-zero coefficients
are radical and its negative coefficients lie in M. Let g be the least
cell-generator degree.

If a P_i-cell occurs in degree g, multiplying its generator by a nonzero
u∈U produces a cycle of degree g-1. All external coefficients kill u by
Section 1. It cannot be a boundary because there are no cells of smaller
generator degree and E has no term below -1. In particular, when g<0,
all cells of degree g must be of type P_j.

Suppose g<0 and let p>0 be their number. Let q be the number of P_i-cells
in degree g+1. The only degree-zero off-diagonal coefficient between these
types is a scalar multiple of c. Thus the relevant differential is a scalar
matrix C times c. On negative cycles it is

    V^p --C⊗c--> U^q.                                  (2)

All other differential terms kill V: a diagonal radical coefficient acts
through h(M), and a negative coefficient has zero product with V. If (2)
were not injective, its kernel would give H^(g-1)(F)≠0. Since c is
injective and V≠0, injectivity implies rank C=p, so q≥p.

Every element of U^q in these P_i-cells is itself a cycle of total degree g.
Its incoming boundaries from the degree-g cells meet this subspace exactly
in the image of (2). This assertion also retains the primitive lift of ab:
if j=0, a degree-g P_j-cell can contain a negative coefficient m with
h(m)≠0. Its internal differential has a component h(m) in that SAME
lowest cell, in addition to any components in higher cells. No external
term from another cell of least degree can cancel such a component, since
an external differential increases generator degree. Therefore a boundary
lying purely in the displayed U^q must have h(m)=0 in every lowest cell.
Only V-coefficients can contribute, giving exactly (2). The case j=1 has
no such primitive lift at all.

At a right vertex l with dim Ue_l>dim Ve_l, the surviving cycle quotient
has dimension

    q dim Ue_l - p dim Ve_l > 0.

Such l exists because V⊊U. Hence H^g(F)≠0, contradicting g<0.
All generators have degree at least zero.

### 2.2 The entire differential is one arrow matrix

The highest-cell top argument bounds every generator degree by one:
a generator of greatest degree gives a nonzero cohomology class in its
top, since all incoming coefficients and the image of h are radical.

No P_i-cell can occur in degree zero. Its product with a nonzero u∈U
would be a cycle in degree -1, while the model has no elements in degree
-2 that could bound it. No P_j-cell occurs in degree one either: its top
would contribute the simple at j to top_B H^1(F), contrary to hypothesis.

The whole model therefore has p cells P_j in degree zero and q cells
P_i in degree one. Its external differential is precisely

    C c:P_j^p→P_i^q,

because e_iSe_j=k·c. There is no second arrow matrix and no possible
negative external coefficient between these two generator degrees.
Absence of degree-minus-one cohomology again forces rank C=p, since
V≠0. Constant invertible changes of bases put C into an identity block
and zero rows. They commute with the internal differential h and preserve
the E-actions. The actual model consequently splits as

    Q_c[-1]^p ⊕ P_i[-1]^(q-p),

which proves (1). Neither the h-differential nor the coupling of M has
been replaced by its cohomology.

## 3. A perfect dual forces a perfect primitive cross-module

Still suppose 0≠V⊊U and assume DE is right-perfect. For l=0,1 put

    I_l=D(Ee_l).

Its cohomology is D(Be_l) in degree zero and D(Ke_l) in degree one.
The top of the latter is supported at i with multiplicity dim Ue_l,
because the left socle of Ke_l is Ue_l. Moreover

    End_(D(E))(I_l)=e_lBe_l=k,

by duality from the left representable Ee_l. Thus I_l is indecomposable.

Apply (1). Both summands P_i[-1] and Q_c[-1] have nonzero degree-one
cohomology, and each has one copy of the simple at i in its top. An
indecomposable nonzero I_l therefore requires exactly one such summand.
Consequently

    dim Ue_0=dim Ue_1=1.                                (3)

If Ue_l were zero, (1) would instead force I_l=0, already contradicting
its nonzero degree-zero cohomology. Thus no zero-column exception to (3)
is being discarded.

Consider the primitive corner C_j=e_jEe_j. If Ve_j=0, its cohomology is
just k in degree zero, so k→C_j is a quasi-isomorphism. The perfect-cross
theorem then excludes asymmetric dual perfection.

Otherwise (3) and injectivity give dim Ve_j=1 and c:Ve_j→Ue_j an
isomorphism. The actual dg subalgebra

    F_j=k·e_j ⊕ (e_jKe_j),

where the second summand is in degree -1, includes quasi-isomorphically
in C_j. If j=0, this inclusion retains the acyclic complement containing
the primitive lift x→ab rather than identifying it with zero inside E.
On restriction to F_j the cross-module e_iEe_j is free of rank one:
its degree-zero generator is c, and multiplying c by the negative basis
of F_j gives the nonzero basis of Ue_j. Its differential is zero, since
h has diagonal image. Thus e_iEe_j is right-perfect over C_j, by the
quasi-isomorphism F_j→C_j. Claim93 gives left perfection of DE.

This proves right-to-left dual perfection in the proper-inclusion case.
It also gives the useful stronger restriction (3), without asserting that
(3) alone suffices for either dual to be perfect.

## 4. The two remaining inclusion cases

If V=0, the same corner C_j has cohomology k and the perfect-cross theorem
applies directly.

If c:V→U is an isomorphism, then, with its actual right action,

    K ≅ Be_j⊗_k U.

If Ue_j=0, again C_j is quasi-isomorphic to k. Otherwise right perfection
of I_j and the single-column theorem applied to

    Ke_j ≅ Be_j⊗_k Ue_j

force dim Ue_j=1. The right e_jBe_j-action here is the actual scalar
action, since e_jBe_j=k. As in Section 3, the inclusion F_j→C_j is a
quasi-isomorphism and e_iEe_j restricts to a free rank-one right F_j-module.
The perfect-cross theorem again forces both duals perfect.

We have proved right-to-left perfection for every possible left socle,
without a multiplicity restriction or a hypothesis about the right socle.
The opposite crossed data are in the same family: in S^op rename

    a'=b^op,       b'=a^op.

Then b'a'=0 and the pairing image is k·a'b'. Applying the proved implication
to E^op proves the reverse implication for E. This completes the dg theorem.

The source S has global dimension two: the radical of its right projective
at 0 is the projective at 1, and the radical of the latter is the simple at
0, of projective dimension one. The
[finite-base conversion](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md)
therefore identifies the two ordinary regular-finiteness tests with the two
dg dual-perfection tests. Hence every actual A in the theorem satisfies GSC.

## 5. The changed 26-dimensional construction has both regular sides infinite

The exploration leading to the window argument used a genuinely coupled
coefficient, rather than another right-semisimple column. Here is its complete
construction over ANY field, independently of the probe.

Let U be the right B-module P_1²⊕L_1², with basis

    at 0: w_D,w_E;       at 1: u_D,u_E,u_C,u_A,
    u_D b=w_D,          u_E b=w_E.

Let V=L_0⊕P_1⊕L_1 have basis

    at 0: v_D,t_E;       at 1: v_E,v_C,
    v_E b=t_E.

All other right arrow actions vanish. Define K with row 0 equal to U,
row 1 equal to V, left b zero, and left a given by

    a v_D=w_D,  a t_E=w_E,  a v_E=u_E,  a v_C=u_C.

This is an injective map of right B-modules. Thus dim K=10. Adjoin x in
corner (0,0), put h(x)=ab and h(K)=0, and specify

    x a=u_D,           b x=v_D.

The longer-path actions are consequences, in particular

    x(ab)=w_D=(ab)x.

These rules commute with the two actions, respect ba=0, and satisfy the
crossed identity: only the pair x,x can give a nonzero value, and both
sides are w_D. They define the actual M of dimension 11, so the ordinary
context has dimension 3·5+11=26.

Here 0≠V⊊U and the right dimension vectors of U,V are (2,4),(2,2).
The necessary condition (3) fails, so DE is right-nonperfect. The RIGHT
socle of K is sincere: w_D and u_A already supply its two vertices.
The opposite sincere-socle theorem would make a perfect left dual equal
to E[-1]. That is impossible since

    dim H^0(DE)=dim B=4,       dim H^0(E[-1])=dim K=10.

Thus DE is also left-nonperfect. Finite-base conversion proves BOTH
regular injective dimensions of this 26-dimensional algebra infinite,
over every field. Its failure is not inferred from a nonterminating prefix.

For orientation only, one exact GF(2), bound-4 QPA probe gave right
injective projective dimensions [None,None,0,2] and left dimensions
[0,2,None,None], using engine 0.2.1. It reconstructed core D_1 with
zero-pairing E_1,C_1,A_1 from the earlier disposable normal-form script.
The log is disposable at

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-15-coupled-two-vertex/coreD-E1-C1-A1-GF2-bound4.jsonl

Those None entries certify no infinity and have no role in the proofs.
No data/ files were produced.

## Canonical implications

Record the all-field crossed-family symmetry theorem. The six-core record
remains useful as a classification of actual data, but none of its arbitrary
multiplicities can furnish asymmetry. This theorem also covers the missing
left-socle vertex not classified by that normal form. Do not continue finite
resolution searches over this fixed S with pairing image k·ab as a GSC route.

The obstruction uses a real structural limitation: after the cell-degree
reduction there is only one arrow matrix, which splits into elementary cones.
A branched crossed base can have two independent matrices; that splitting
argument no longer applies. Neither the general branched dg route, higher
negative amplitudes, nor the genuine three-level counit route is closed here.
No counterexample or qualifying finite regular side has been constructed,
and none of the four counterexample-goal tasks is completed by this exclusion.
