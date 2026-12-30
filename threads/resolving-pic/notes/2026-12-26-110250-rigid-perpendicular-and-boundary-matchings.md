# The first perpendicular of a rigid object preserves the count difference

Date: 2026-12-26T11:02:50+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let C be a contravariantly finite resolving subcategory of finite left
modules over a finite-dimensional algebra A over a field k. Use the
inherited exact structure and let T be a basic relative injective
cogenerator. Write p=s(A), i=|T| and q for the number of common
indecomposable projective and injective types in C.

Fix M in C with Ext¹(M,M)=0. Use a projective cover P_M→M with
kernel ΩM and let n be the number of distinct nonprojective
indecomposable summand types of ΩM. Put

    R = {X in C | Ext¹(M,X)=0}.

**Theorem.** The inherited exact category R is equivalent to a
contravariantly finite resolving subcategory over a finite-dimensional
k-algebra. Its projective and injective counts are

    p_R = p+n,       i_R = i+n.

Its exact Grothendieck group identifies by inclusion with the exact
Grothendieck group of C for conflations preserved by Hom(ΩM,−).
Its injectives are add(T ⊕ τ_C ΩM), where τ_C is the relative
Auslander–Reiten translation, omitting projective inputs.

We use [functorial finiteness and relative injectives](../CLAIMS.md),
the [dualizing realization](2026-10-08-201702-dualizing-exact-equivalences.md)
and [relative AR duality](2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md#relative-ar-duality-and-a-heart-object).
Write underlined Hom for maps in C modulo projectives and overlined
Hom for maps modulo add T. Thus

    D Ext¹(X,Y) ≅ Hom̲(τ_C⁻¹Y,X) ≅ Hom̅(Y,τ_C X).

Here D denotes k-duality. The translation bijects indecomposable
nonprojectives with indecomposable noninjectives.

## Approximations and realization

For X in C choose a universal extension

    0 → X → U_X → M_X → 0,            M_X in add M,              (1)

meaning that Hom(M,M_X)→Ext¹(M,X) is onto. One may take finitely
many generators over k as components. Rigidity gives U_X in R.
The inclusion is a left R-approximation because Ext¹(M_X,R)=0.

To obtain a right R-approximation of Y in C, take a left
add(τ_C M)-approximation f:Y→L and a right add T-approximation
g:T'→L. Let K be the kernel of (f,g):Y⊕T'→L, with image B.
Here K and B are initially taken in mod A. Every map M→B lifts
to Y⊕T'. Indeed, its composite into L factors through add T by
AR duality and rigidity, hence lifts to T'. Also the map

    Ext¹(M,Y⊕T') → Ext¹(M,L)

is injective. The T' part vanishes, and the dual map onto
Hom̅(Y,τ_C M) is surjective by the choice of f. The map on Ext¹
to B is therefore injective as well. The kernel sequence gives
Ext¹(M,K)=0.

Take a special C-precover C_K→K. Its kernel belongs to the right
class of the complete hereditary pair of C. Vanishing of Ext¹ and
Ext² from M to this kernel gives C_K in R. For X in R every map
X→Y, composed with f, factors through add T by AR duality. It
therefore lifts to K after choosing a component into T', and then
lifts to C_K. Thus C_K→Y is the required approximation. Composing
with C-approximations gives functorial finiteness of R in mod A.

The category R is extension- and summand-closed. Its projectives are
add(M ⊕ U_A). Indeed these objects are projective by (1) and the
defining vanishing. For X in R, extend an epimorphism A^d→X over
U_A^d using (1), and append a right add M-approximation of X.
The kernel belongs to C by resolving closure and to R by surjectivity
on Hom(M,−). Thus R has a projective generator. The dualizing
realization quoted above applies, since functorial finiteness makes R
a dualizing k-variety. It also supplies enough injectives.

## The injectives

All summands of T remain injective. If X belongs to R, then every
map ΩM→X extends to P_M. In particular Hom̲(ΩM,X)=0. AR duality
gives Ext¹(X,τ_C ΩM)=0. Taking X=M shows τ_C ΩM belongs to R
and the full assertion makes it injective there.

Conversely write any indecomposable R-injective outside add T as
τ_C L for an indecomposable nonprojective L in C. Then Hom̲(L,X)=0
for every X in R. In (1) for L the inclusion L→U_L therefore
factors through a projective. Choose a projective cover P→M_L
and a lift P→U_L. This gives an epimorphism L⊕P→U_L with kernel
isomorphic to Ω(M_L). The inclusion of L into U_L lifts along this
epimorphism through a projective. Subtract that lift from the
canonical inclusion L→L⊕P. The difference factors through Ω(M_L),
and its L-component is the identity modulo maps through projectives.
By locality of End(L) that component is invertible. Thus L splits
off Ω(M_L), proving the asserted description and i_R=i+n.

## The exact group

Write C' for C with the conflations preserved by Hom(ΩM,−).
Every R-conflation belongs to C', since maps from ΩM to its last
term extend to P_M. The same holds for (1), since M_X belongs to R.

For X in C consider

    w(X) = [U_X] − [M_X]      in K₀(R).

This is independent of the universal extension. Given two choices,
use their two classes together as an extension of the direct sum of
the two last terms by X. Its middle term is an extension of the
second last term by the first middle term, hence splits because the
first middle term belongs to R. Interchanging the two choices gives
the same difference in the split group.

For a C'-conflation X→Y→Z, the map Ext¹(M,Y)→Ext¹(M,Z) is onto.
Indeed each class is represented by a map ΩM→Z, which lifts to Y.
This surjectivity also holds with M_Z in place of M. Choose (1) for
X and Z. Make an extension of M_X⊕M_Z by Y using on M_X the
pushout from X, and on M_Z a lift of the chosen extension by Z.
This is universal by the exact sequence

    Ext¹(M,X) → Ext¹(M,Y) → Ext¹(M,Z) → 0.

The chosen pushout on M_X induces a monomorphism from U_X to this
middle term. Its cokernel is the extension of M_Z by Z obtained by
pushing out the lifted class along Y→Z, namely U_Z. Hence we have
a conflation U_X→U_Y→U_Z in R with M_Y=M_X⊕M_Z. This proves
additivity of w on C'. The resulting map K₀(C')→K₀(R) inverts
inclusion, using (1) in C' and the trivial choice M_X=0 for X in R.

The [relative rank formula](2026-12-23-050229-left-hom-relations-with-relative-projectives.md#cost-of-the-tests-on-c)
with H=A⊕ΩM gives rank K₀(C')=rank K₀(C)+n.
The [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
for C and the resolving realization of R now gives

    (p_R+i_R)/2 = (p+i)/2 + n.

Since i_R=i+n, we get p_R=p+n.

## A necessary matching in a minimal counterexample

Suppose there is a counterexample over the field k. Among such
categories take one minimizing p+i−2q. For any subset of m
nonprojective indecomposable injective types, let M be their direct
sum. They are rigid, and now belong to both boundaries of R.
The old common types also remain on both boundaries. Thus q_R≥q+m.
Minimality applies since the theorem preserves the signed discrepancy,
and gives

    p+i−2q ≤ p_R+i_R−2q_R ≤ p+i−2q + 2(n−m).

In particular n≥m for every subset. Hall's theorem gives an injection
from the nonprojective indecomposable injectives to the nonprojective
indecomposables of C, assigning to each a summand of its syzygy.
In fact the matching may avoid all summands L with τ_C L projective
in C. Each such L counted in n supplies one further common type in R,
because its translate is outside add T, remains projective and becomes
injective. If a of these types occur, q_R≥q+m+a and n−a≥m.

The opposite exact category has a resolving realization over the same
field by the dualizing realization, since C has an injective cogenerator.
The dual matching therefore assigns to every noninjective indecomposable
projective a distinct noninjective summand of its relative cosyzygy
whose inverse translate is noninjective.

## Canonical implications

Passing to the first right perpendicular of a rigid object preserves the
count difference and gives matching restrictions on both boundaries
of any counterexample minimizing the total number of noncommon types.
The matched objects need not lie on the opposite boundary. The argument
does not prove counting.
