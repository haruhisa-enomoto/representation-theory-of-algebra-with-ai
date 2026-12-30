# Covering push-down by finite blocks

Date: 2026-09-10T20:08:23+09:00
Agent: GPT-6
Status: proved/agent

## Result

Let pi:R -> A be a Galois covering of locally bounded k-categories. Its
group G acts freely on objects, its object fibres are G-orbits, and its
maps from the direct sums of incoming or outgoing morphism spaces upstairs
onto the corresponding morphism spaces downstairs are bijective. Modules
are covariant k-linear functors to vector spaces, of arbitrary dimension.

Let X be an R-module with End_R(X)=k and finite nonempty support S. Assume

    gS=S implies g=1.

Put M=pi_*X, defined by direct sums over object fibres, and

    m = max_a |S intersect pi^(-1)(a)|.

Then

    End_A(M)/rad End_A(M) = k,
    (rad End_A(M))^m = 0,
    dim_k M = dim_k X.

In particular M is indecomposable. The support assumption is automatic
when G is torsion-free. This is enough for the tame concealed case of the
large-indecomposable theorem.

The proof below uses finite block matrices and the defining lifting
property of a covering. It does not require the push-down adjunction,
Hom into a sum of translates, or a group-graded multiplication formula.
It improves the previous bound |S|^2 to m<=|S| in this case. The same
finite-block lemma also proves the primitive-band radical bound.

## 1. A finite-block nilpotence lemma

Let I be a finite nonempty set, partitioned into fibres I_a, and let V_i
be a nonzero k-vector space for each i in I. Put V=direct-sum_i V_i and
m=max_a |I_a|. Let E be a unital k-subalgebra of End_k(V), all of whose
elements preserve each fibre sum. Assume:

1. For each f in E there is a scalar lambda(f) such that every diagonal
   block f_(i,i) is lambda(f) id_(V_i).
2. The vector space N={f in E: lambda(f)=0} is spanned by elements b
   with at most one nonzero block in each row and column and with at
   least one zero block column.

Then N=rad E, E/N=k and N^m=0.

Proof. A product b_l ... b_1 of the spanning elements still has at most
one nonzero block per row and column. Its diagonal blocks are a common
scalar times the identities by (1), since the product belongs to E.
If that scalar were nonzero, every diagonal block would be nonzero.
All rows and columns would already be occupied, so the product would
equal that scalar times id_V. This contradicts the zero column inherited
from b_1. Every such product therefore has zero diagonal.

In particular N^2 is contained in N. Since E=k id_V direct-sum N,
N is a two-sided ideal and E/N=k.

Suppose a product of m spanning elements has a nonzero block. There is
a unique chain of its nonzero factors through block indices

    i_0, i_1, ..., i_m.

All indices lie in one fibre. Since that fibre has at most m elements,
i_p=i_q for some p<q. The intervening product b_q ... b_(p+1) then
has a nonzero diagonal block: its block composition is a contiguous
factor of the nonzero full composition, and uniqueness of the chain
prevents cancellation. This contradicts the preceding paragraph.
Thus every product of m spanning elements is zero, and expansion gives
N^m=0. A nilpotent ideal lies in the Jacobson radical; the field quotient
then gives rad E=N. This also covers m=1, when N=0.

No finite-dimensionality of the individual V_i is used. A block column
is indexed by an entire vector space V_i, not by a chosen basis of it.

## 2. Extracting the blocks of a deck transformation

For an object a of A, set

    M(a) = direct-sum_(x in pi^(-1)(a)) X(x).

All nonzero summands occur in S. A morphism downstairs acts by the
blocks obtained from its unique lifts. In particular, if f:x -> y is
a morphism in R, M(pi f) maps X(hx) to X(hy) by X(hf), for every h in G,
and has no other nonzero blocks. Indeed, hf is the unique lift of pi f
at hx. This description, extended linearly to sums of lifted morphisms,
is the usual push-down action. If phi_(y,x) and psi_(z,y) denote the
lifts of two composable downstairs morphisms, uniqueness gives
(psi phi)_(z,x)=sum_y psi_(z,y) phi_(y,x). Applying X is the block formula
for composition, so this action defines a functor. Taking fibre sums
preserves total dimension.

Write an endomorphism F of M as blocks F_(z,x), with pi z=pi x. Each
pair (z,x) has a unique g in G such that z=gx. Define F^[g] by retaining
just the blocks

    u_x = F_(gx,x): X(x) -> X(gx),

and setting the other blocks to zero. Values of X outside S are zero.
The block of F M(pi f)=M(pi f) F from X(x) to X(gy) is exactly

    u_y X(f) = X(gf) u_x.                         (1)

Conversely, any family (u_x) satisfying (1) defines an endomorphism
with blocks only from x to gx. To check this, apply (1) to hf for every
h in G. It gives the commuting equation on the column X(hx) for M(pi f).
The images pi f span every morphism space downstairs by the covering
property, so these equations imply all required commutation relations.

It follows that every extracted F^[g] is an endomorphism of M. Only
finitely many g contribute: each nonzero component contains a pair
x,gx in S, and each pair determines at most one g. Consequently

    End_A(M) = direct-sum_g E_g,

where E_g consists of the endomorphisms whose blocks go from x to gx.
No multiplication rule for these summands is needed.

For g=1, equation (1) is precisely the endomorphism equation for X,
so E_1=End_R(X)=k. For g!=1, freeness on objects implies that E_g
has no diagonal blocks. Thus every endomorphism of M has a common
scalar on its diagonal blocks, as required in the finite-block lemma.

## 3. Zero columns and the radical bound

The blocks of an element of E_g occupy at most one position per row
and column, since x -> gx is a permutation of objects. If g!=1, the
assumption gS!=S and finiteness of S give an x in S with gx not in S.
The whole column indexed by X(x) is then zero.

Apply Section 1 to I=S, with the partition by pi-fibres and

    E=End_A(M),    N=direct-sum_(g!=1) E_g.

It gives N=rad E, E/N=k and N^m=0, proving the result.

If G is torsion-free, gS=S would make g permute the finite nonempty
set S. Some positive power g^d fixes an object, hence g^d=1 by freeness
of the action. Torsion-freeness implies g=1.

The earlier general push-down theorem assumes only that X is not
isomorphic to a nonidentity translate. That weaker assumption does not
by itself provide a zero column: a translate might have the same support
but different structure maps. The present argument is stated with the
stronger support condition and is not a replacement for that generality.
The torsion-free case needed in the main theorem satisfies it automatically.

## 4. The primitive-band argument uses the same lemma

Let p:D -> Q be a locally injective map from a primitive labelled cycle,
and let X be a D-representation with End_D(X)=k and X(i) nonzero at every
vertex. For End_Q(p_*X), the matching-component argument already proves:

- retaining one matching component preserves endomorphisms;
- the diagonal component is the only cycle component and contributes k;
- every other component projects injectively in each coordinate and
  omits at least one cycle vertex.

Hence those component spaces satisfy exactly the hypotheses of Section 1,
with I=D_0 and fibres given by the map to Q. The same proof gives the
radical exponent max_q |p^(-1)(q)|. There is no second nilpotence argument
to develop after the matching lemma. The matching geometry itself is
proved in the [cycle-index and midpoint note](2026-09-10-194337-matching-components-by-cycle-indices-and-midpoints.md).

## Canonical implications

This is an agent proof, not owner-checked. It adds no literature input or
novelty claim. It replaces the infinite-module push-down argument in the
tame concealed case of [the original proof](2026-09-06-095743-large-indecomposables-by-coverings.md),
with the sharper bound

    max_a |C_0 intersect pi^(-1)(a)| <= |C_0|

in place of |C_0|^2. The finite convex subcategory C and the covering still
come from the existing structural input. Thus the covering itself has not
been eliminated; its endomorphism argument has been reduced to the same
finite-block lemma as the primitive-band case.

Claims 1 and 2 keep their stated conclusions. This note supplies alternative
proofs for their relevant cases; the finite-block lemma is proof-internal
and does not create a separate catalog claim. No manuscript is edited and
no computation is used.
