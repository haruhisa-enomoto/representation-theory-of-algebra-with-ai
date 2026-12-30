# Cyclic coextensions and the persistent reverse extension

Date: 2026-09-10T00:12:24+09:00
Agent: /root/fresh_arc_route; integrated by /root
Audit: /root and /root/fresh_gsc_route independently checked the long exact sequences, the cyclic-envelope obstruction, recurrence and retained hypotheses.
Status: proved/agent construction and obstruction; no classical resolution

## 1. The actual Wakamatsu setting

Let T be a finite left Wakamatsu tilting A-module of finite projective
dimension, and let X be the non-add(T) part of a late regular cokernel
as in HI104--107. Assume Ext_A^q(X,X)=0 for q>=2. Write X_i for its
indecomposable types, or select a full strongly connected component
of their degree-one support graph. Work over any field k. All modules
are finite LEFT modules and all extension classes are ordinary module
extensions.

Put F=Filt(X_1,...,X_r), allowing finite direct sums. HI107's elementary
two-variable filtration argument gives

    Ext_A^q(M,N)=0 for every M,N in F and q>=2.         (1)

Every object of F has projective dimension at most d=max_i pd(X_i),
belongs to both positive T-perpendiculars, and has a complete
Hom_A(-,T)-exact add(T)-coresolution. The latter is the actual finite-term
extension horseshoe in the proof of HI107, not a limit argument. These
facts apply to every construction below. The initial X_i remain actual
summands of the given regular tail; later extensions need not themselves
be regular cokernels of the original core.

## 2. A surjective reverse-extension invariant

For any short exact sequence in F,

    0 -> M --i--> E --p--> U -> 0,

restriction in the first variable and pushout in the second give a
canonical surjection

    Ext_A^1(E,E) --i*--> Ext_A^1(M,E)
        --p*--> Ext_A^1(M,U).                         (2)

Both component maps are onto: their following groups in the two long
exact sequences are Ext_A^2(U,E) and Ext_A^2(M,M), respectively, and
these vanish by (1). Thus

    dim Ext_A^1(E,E) >= dim Ext_A^1(M,U).              (3)

There is no assumption on any endomorphism division ring or on
degree-zero maps. Universality of the extension is not required.

Also, for every original type X_j, restriction gives a surjection

    Ext_A^1(E,X_j) -> Ext_A^1(M,X_j),                 (4)

because Ext_A^2(U,X_j)=0. Consequently the reverse Ext profiles cannot
decrease along any chain of monomorphisms with successive quotients in F.

## 3. No rigid finite envelope of the whole cyclic component

Take M_0=direct_sum_i X_i^{m_i}, with every m_i>0. Suppose every vertex
in the selected support graph receives an arrow from another vertex
of that graph, allowing a self-loop. This holds for every strongly
connected cyclic component. Then

    Ext_A^1(M_0,X_i)!=0 for every i.                  (5)

For every nonzero U in F, choose the last nonzero factor X_i in a
filtration. Its quotient U->X_i induces a surjection

    Ext_A^1(M_0,U) -> Ext_A^1(M_0,X_i),

since the following Ext_A^2(M_0,ker(U->X_i)) vanishes. Therefore
Ext_A^1(M_0,U)!=0 for every nonzero U in F.

It follows from (2) that every proper finite envelope

    0 -> M_0 -> E -> U -> 0,  0!=U in F,

has nonzero Ext_A^1(E,E). The case U=0 also has nonzero self-Ext by (5).
In particular, no finite iteration of coextensions of M_0 by objects of F
can produce a rigid module. The total quotient remains in F, so this
statement also permits later quotients that are newly constructed
filtered modules, not merely direct sums of the original types.

This is a restriction on envelopes retaining the whole initial sum as
a submodule. It does not exclude a rigid generating replacement obtained
by removing or quotienting that initial sum, or by leaving this filtration
category. Selecting a cyclic component also does not assert that this
component alone generates the full relative derived category.

## 4. Exact growth under simultaneous universal coextensions

Define the integer matrix

    B_(ji)=dim_k Ext_A^1(X_j,X_i),

and let m=(m_i) be the initial multiplicity column. For M_l in F put

    v_(l,j)=dim_k Ext_A^1(X_j,M_l),
    U_l=direct_sum_i X_i^{v_(l,i)}.

For each i choose a k-basis of Ext_A^1(X_i,M_l) and let

    0 -> M_l -> M_(l+1) -> U_l -> 0                  (6)

represent all these classes simultaneously. This is a legitimate finite
module extension. For every j, the connecting map

    Hom_A(X_j,U_l) -> Ext_A^1(X_j,M_l)

is onto: the coordinate copies of X_j and their identity maps supply
the chosen basis. This uses no simplification of End(X_j), and includes
all degree-zero maps from all other summands as well.

The long exact sequence and (1) yield isomorphisms

    Ext_A^1(X_j,M_(l+1)) = Ext_A^1(X_j,U_l).

Hence the recurrence is exact, not just a dimension bound:

    v_(l+1)=B v_l,   v_0=B m,   v_l=B^(l+1)m.        (7)

The formal filtration multiplicity column for M_l is

    m+B m+...+B^l m.                                 (8)

In particular its dimension, composition vector and Grothendieck class
are obtained by taking this linear combination of those of the X_i.
No linear independence of their Grothendieck classes is assumed.

Let w_(l,i)=dim Ext_A^1(M_l,X_i). By (4),

    w_(l,i)>=w_(0,i)=(m^t B)_i.

Equation (3) now gives the explicit lower bound

    dim Ext_A^1(M_(l+1),M_(l+1))
       >= sum_i v_(l,i) w_(l,i)
       >= sum_i (B^(l+1)m)_i (m^t B)_i.              (9)

Every directed cycle gives a nonzero contribution for every l, so this
particular universal process never becomes rigid or terminates. If C is
a simple directed cycle, every v_(l,i)>=1 for i in C, since one can follow
the cycle for l+1 steps and every initial multiplicity is positive. Thus

    dim M_l >= dim M_0 + l * sum_(i in C) dim X_i.    (10)

If the product p of the edge multiplicities on a cycle of length h is
greater than one, then (B^(qh)m)_i>=p^q m_i at a cycle vertex i, giving
exponential growth along that subsequence. The product-one case still
has the linear lower bound (10). Throughout,

    pd_A M_l <= d,                                   (11)

and both T-perpendicularities and the full add(T)-coresolutions remain
valid. There is no growth in this projective-dimension bound.

## 5. What remains missing

The simultaneous k-basis construction is not asserted to be minimal.
Using projective covers over End(X) instead changes its multiplicity
recurrence; the extension invariant (2) and the cyclic envelope
obstruction in section 3 remain valid. The new construction therefore
does not rely on an artificial minimality or division-ring hypothesis.

Finite projective dimension alone supplies no contradiction to (10),
because the dimensions grow inside the fixed bound (11). The full-rank
count for T cannot be applied: the constructed modules remain nonrigid,
so no actual silting or tilting completion has been obtained. Canonical
trace identities also cannot be assigned automatically to each M_l as
though it were a new regular cosyzygy; it is generally only a filtered
extension of original tail summands.

Any continuation through the genuinely cyclic component needs a new
operation that does not keep its whole initial sum as a submodule, or a
new consequence of the regular Wakamatsu/DA coupling. Repeating finite
universal coextensions inside the component cannot provide the desired
rigid object. No full WTC, GSC or ARC result is claimed.

The source-matched universal coextension ingredient in HI107 is unchanged.
No new literature theorem or novelty claim is used.

## Canonical implications

Claim 107 now includes the obstruction to finite extension envelopes of
the whole cyclic component. Its acyclic GSC criterion is unchanged.
The exact recurrence shows why repeatedly applying the same universal
construction cannot address the remaining cycles: length grows while
the finite projective-dimension bound and positive self-Ext persist.
Removing or quotienting part of the initial sum remains unexcluded.
No target allocation, full classical resolution, computation or data output
is added.
