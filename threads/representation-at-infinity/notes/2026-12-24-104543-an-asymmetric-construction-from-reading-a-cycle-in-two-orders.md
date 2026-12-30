# An asymmetric construction from reading a cycle in two orders

Date: 2026-12-24T10:45:43+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Start with the permutation of 0,1,…,n that advances by one cyclically.
Keep 0 marked. On two lists of n states one can visit all of the
first list and then all of the second, or alternate the two lists.
There is a unique relabelling between the two cycles fixing 0. We
turn this observation into an example of [losing the first
representation](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md).

Over every field the result is an ordinary finite-dimensional algebra
with a one-dimensional injective simple M satisfying

    Hom(M,regular)=0,           Extⁱ(M,regular ⊕ M)=0     (i>0).

It is nonprojective since it is nonzero. No algebra with a prior
homological failure enters the construction.

The distinction from a construction by presilting orbits matters in
this example. We produce representations E_n in a finite directed
dg category with

    H* RHom(E₀,E₀) = k in degrees 0 and 3 only,
    RHom(E₀,E_n) = 0,                    dim Ext²(E_n,E₀) = n²     (n≥1).

In fact we will see that after the finite lift, positive self-maps
persist in the square-zero complex of infinite grade. One needs a
further operation to get the asserted M.

**Provenance.** Use the cycles and the changes of coordinates of the
[commutator presentation](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#5-the-matrices-and-the-length-calculation)
with the term C p m π₁ C **deleted**. The
[six-vertex diagram of bundles](../../auslander-reiten-counterexample/notes/2026-12-16-122412-a-directed-diagram-of-projective-lines-and-one-direction-of-the-weight-comparison.md)
suggests this choice, by omitting the corresponding feedback. We
will use only matrices. In contrast with the
[target-zero argument](../../auslander-reiten-counterexample/notes/2026-12-12-151209-target-length-zero-and-a-tensor-product-suffice-for-arc.md),
the helpful vanishing will be for **source** length zero. We give
the proof for the modified equations, including the comparison on
arbitrary dimensions. The cited repository results are proved/agent.

## 1. The rule

Use left modules and products in composition order. The letters
are blocks of three invertible matrices W, g, J and three more
maps Z,m,P on spaces E,B. Here E is the root space and B the space
of states.

    W=(r,b;c,d) on E⊕B,         g on E,       J on B⊕B,
    Z:E→B,          m:B→E,          P:B→B.

Write bars on the four blocks of W⁻¹. On E⊕B₁⊕B₂ let p,p* be the
root inclusion and projection, i₁ the inclusion of the first list,
and W_j the operation W on E and list j. Put

    w=r m+b P,        V=Z r+P c,          j=g⊕J,
    C=W₂ W₁,          D=C+i₁ V p*,
    R(e,s,t)=(r(e+m s)+b t−w s, c(e+m s)+d t, s).

There are just two equations

    d P − P d = Z b − c m,                 j R = D j.                  (1)

Call this the common diagram. Adding g=1 gives the pinned diagram.
The cohomology test attached to equations is specified below. On
ordinary spaces we can just work with (1). Notice that

    R⁻¹(e,s,t)=(r̄(e+w t)+b̄ s−m t, t, c̄(e+w t)+d̄ s).

On P_n take E=k, B=kⁿ, W the stated cycle with 0 the root, and
Z,m,P zero. Take g=1 and J the relabelling, so j carries the alternating
order in R to the consecutive order in C. This includes P₀, where
W=1. In particular a vector at position i of list one goes to
position 2i−1 of the combined list.

## 2. What the equations test

For each of the two diagrams use a free degree −1 symbol for each
block of each equation with differential its defect. Keep the
invertible matrices. This defines the dg category of the diagram.
On ordinary actions the complex computing maps consists of

    changes of bases → variations of letters → variations of defects    (2)

in degrees 0,1,2. Variations from X to Y are upper-right blocks, with
Y on the top left and X on the bottom right. Thus the first arrow
takes the difference of the two actions and the second is the
product rule. Inverting a matrix introduces no independent variations.
For example, one may use R⁻¹ j⁻¹ D j−1 as the second defect, since
this is an invertible linear change on the free symbols. The
[finite-diagram argument](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations)
gives (2) by the diagonal resolution, with inverses differentiated
by the inverse rule. It applies to arbitrary vector spaces.

Here are three facts that will suffice.

* In the common diagram the self-maps of P₀ are k in degrees 0,1
  only. In the pinned diagram only the identity survives. Indeed the
  derivative of r=r² at r=1 eliminates δr and the optional equation
  eliminates δg.
* In the common diagram there are **no maps in any degree from P₀**
  to an ordinary pinned action with r=0 and 1−J₂₁ invertible. Here
  J₂₁ goes from list one to list two, identifying both lists with B.
  In particular all P_n with n>0 qualify. The map J₂₁ on P_n sends
  a position i to zero or to 2i−1−n<i. It is nilpotent.
* In the reverse direction the common cohomology from P_n to P₀
  for n>0 consists of n copies of k in each of degrees 1 and 2.

To prove the second fact, the only varying letters are r,c,Z,g.
Eliminate δr by the root change of basis, a unit since the two
r values are 1 and 0. The only equation slots are the root column
of jR=Dj. Before variation this column compares

    (g r, J(c,0)ᵗ)            and            (r², c+V, c r) g.

The root equation eliminates δg with coefficient one. The bottom
equation on the two lists now reads (J₂₁−1)δc=0. The first list
eliminates δZ, with coefficient a unit since the source r is 1.
All these eliminations are invertible, giving the assertion.

For the third fact eliminate δr,δg as above with the roles reversed.
The two state columns are the variations of b,m. The m terms
cancel in R and there is no m correction in D. The remaining
map on a row h=δb is

    h ↦ (0,h) − (h,h)J.

This is injective. In its kernel the entries of h in all odd
positions vanish by the first list. For 2i≤n the second list
gives h_{2i}=h_i. Induction gives h=0. There are 2n output
positions and n free m inputs, proving the dimensions. This is
where deleting a term changes the conclusion.

## 3. One more state

We explain the construction at the level of the equations. It must
apply to other diagrams as well as to the cycles. Write B'=B⊕E,
with inclusions i,τ and projections π,ρ. Use the columns and inverse
rows

    U₊=(d,b)ᵗ,       c₊=(c,r)ᵗ,       U₋=(d̄,c̄),       c₋=(b̄,r̄).

Set

    W′(e,s,u)=(u,c₊e+U₊s),         g′=g,
    Z′=U₊ Z,        m′=mπ,          P′=iPπ+iZρ+τwU₋.                   (3)

Then w′=wU₋, V′=iV. Substitution in the first defect gives the old
one multiplied by i and π. For example Q=c m+dP satisfies
Q′=(Q,w)ᵗπ+U₊Zρ, and the defect is Q−Z b−P d.

List the two new state coordinates last as (e,s,t,u,v). If H has
output (e₀,s₀,t₀) on the old entries, write H⁺ for the operation
with output (v,s₀,t₀,e₀,u). Use

    T_R(e,s,t,u,v)=(e,s,t,u−w t,v−w U₋(s,u)ᵗ),
    T_C(e,s,t,u,v)=(e,s,c u+d t,r u+b t,v).

Then T_R R′=R⁺ T_R and T_C D′=D⁺ T_C. In the first identity the
last two entries after applying T_R are r(e+ms)+bt−ws and u−w t.
In the second, applying W to (u,t) moves the first extra state
past the second list, giving C⁺. The new summand i₁′ V′ p* adds
just V e to the old first list and T_C fixes that list. These
calculations hold before imposing the equations. Hence take

    j′ = T_C⁻¹(j ⊕ g ⊕ g) T_R.

The normalized defect is the old one extended by two zero blocks
and conjugated by T_R. This gives an actual dg substitution by
the same formulas on the relation symbols, keeping the symbol for
g−1. On P_n the new W adds one final position in the cycle, the
three extra letters stay zero, and the comparison fixing the root
must be exactly the new relabelling. Thus we have P_n↦P_{n+1}.

## 4. Removing that state

For pinned actions define γ=1+b̄ V. Since D is invertible, so is γ,
by writing C⁻¹D=1+C⁻¹ i₁ V p* and taking the root entry. In fact

    p*D⁻¹=γ⁻¹ p*C⁻¹,                 r=r²,            r̄=γ⁻¹ r̄².

The last two comparisons use jR=Dj and g=1. Thus the two open tests

    1−r and γ−r̄ are invertible                                        (4)

force r=r̄=0. Every inserted pinned action satisfies them.

Write a given solution of (4) with primes. Since b′c̄′=1, identify
B' with ker b′ ⊕ im c̄′. Then W′ has form (3) for an invertible
old W, since W′(0,c̄′u)=(u,0). Write

    Z′=U₊ Z+c₊ α,                     w′=wU₋+β c₋.

In coordinates w,Q instead of m,P the state equation reads

    Q=Z b+(c̄ w+d̄ Q)d.                                                 (5)

Using d′=U₊π, d̄′=iU₋ and c̄′=τ, its primed version reads

    Q′=Z′ρ+τ w π+i Q π,              Q=U₋Q′U₊.

Multiplication by U₋ and U₊ gives (5). Recovering m′,P′ with W′⁻¹
now gives

    m′=mπ+α ρ,       P′=iPπ+iZρ+τw′,          V′=iV+τβ.

The root entries of R′² and R′⁻² are −β and −α by the formulas for
R and its inverse. Those of D′² and D′⁻² vanish. Indeed p*D′=p*C′
and p*C′i₁′=0 at r′=0. For the inverse use the displayed inverse
row and D′⁻¹p=C′⁻¹p since r̄′=0. Both root entries for C′ vanish at
these powers by its form with the two final states. Thus α=β=0.
After the changes T_R,T_C the comparison fixes the root and its
covector. The root and its first two inverse iterates identify the
two new state vectors in both orders, and the forward rows identify
their covectors. What remains is exactly the old comparison.
This recovers (3) naturally on maps, including with any commuting
extra actions.

## 5. The comparison of maps under insertion

In (2) the induced map for two pinned ordinary actions is a
quasi-isomorphism, both for the pinned and for the common
calculation. This concerns all pairs, including infinite-dimensional
spaces. We spell out the relative calculation to see why deleting
the term is legitimate.

Split off the old slots as graded vector spaces. Project W′ to its
state outputs on the old inputs, use the frames in (3) and (5)
for the state letters and use the old blocks after T_C,T_R
for the comparison. The two defect maps on old symbols are split
inclusions by §3. In the quotient perform the following cancellations
on rectangular variations.

1. The extra state changes of basis iaρ+τbπ+τcρ, with a,b,c here
   arbitrary rectangular maps, have W′ entries −b,−c on the root
   output from the two state blocks and −a in the U₊ component of
   the last state column. Cancel these slots. Besides old entries
   there remain δr′,δr̄′, the second being minus the c₋ component
   on that last state column by differentiation of the inverse.
2. With the W′ entries fixed use Z′,w′,Q′. The extra entries of
   Q′ outside i(−)π cancel by identity against (5), since the term
   d̄′Q′d′ lies in the old block. The free extra entries are α and
   β of §4. All g variations are already old, as is the g−1 slot
   when present.
3. Write R₀=R⁺ in the changed coordinates and L for the variation
   of the normalized defect. The difference of the conjugated D and
   R has variation R₀ L. Taking root entries of differences of
   powers 1,−1,2,−2 gives respectively

       v*L p,       −p*L v,       u*L p+v*L R₀ p,       −p*L u−p*R₀⁻¹ L v.

   Here u,v also denote the two new inclusions. As throughout, in
   products involving a variation the matrices to the left use the
   target, those to the right the source. The four expressions
   replace the four root-to-new and new-to-root slots by an invertible
   triangular change, since R₀ p and p*R₀⁻¹ are supported on old
   states and possibly u, with zero root entry. Thus the extra
   terms in the two last expressions use only state-to-state
   entries. The root equations of §4 give unit pivots on δr′,δr̄′.
   With those zero and the state equation eliminated on the extra
   entries, the second powers give unit pivots on β,α. These are
   rectangular identities by applying §4 to upper triangular
   blocks. The second-power calculation only uses the old block
   of Q′ to define m,P, without requiring (5) on the old block.
4. Only state entries of the comparison matrix and the corresponding
   defect slots outside the old block remain. Write the variation as
   the target comparison times φ on the states. Up to sign the
   remaining linear map is

       φ ↦ φ − state(R₀⁻¹) φ state(R₀),

   with state deleting the root row and column. In the correcting
   term every new row or column moves from v to u to old, and old
   stays old. It is nilpotent modulo the old block.

This exhausts the quotient. In particular the insertion comparison
is valid on the entire range needed for the following finite
construction.

## 6. A finite diagram with two copies of the rule

We recall explicitly how to keep the easy common calculation of §2
together with the pinned reconstruction of §4. Use the
[finite presentation by layers and a span](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations)
from the earlier argument. In each of the common and pinned diagrams
use layers 0,…,3 of the two vertices. Add forward links and the
letter arrows between adjacent layers. Add symbols of degree −1
whose differentials are commutation of letters with links over each
two-step interval, and the defects of (1) and of the pin when
present from layer 0 to 3, padding by links. Use jR−Dj in this
presentation, whose words have length at most three. Call the two
finite directed nonpositive dg categories A₀ and A.

Inverting the links and the specified matrix arrows gives back the
two calculations above. On ordinary actions identify the layers.
On maps, changes of bases modulo the constant changes cancel the
link variations by successive differences. Variations of copies of a
letter modulo constant variations cancel the commutation slots in
the same way. The resulting complex is (2).

Take the diagram with three blocks

    A ⊗ A₀        ←        A₀ ⊗ A₀        →        A₀ ⊗ A.

An object has a representation on each block with a map from the
middle one to the restriction of each outer one. This is a finite
directed nonpositive triangular dg category, say B₀, using extension
of scalars on both arms. Invert the two transitions on every vertex,
as well as the links and matrices. The localized ordinary objects
now have two commuting coordinates and are pinned in both, since
each is pinned on one arm. On derived maps we retain the three
calculations in a homotopy pullback, by the induction triangle for
the span. Define E_n by putting P_n in both coordinates with
identity transitions.

There are two equivalent localizations of B₀. On the second side
impose additionally (4) and invert 1−J₂₁ in each coordinate. On the
first side require invertibility of 1−J₂₁ **after insertion** in
each coordinate. The equivalence is insertion in both coordinates.
To see this, ordinary inversion and reconstruction on the pinned
actions are §§3–4 and preserve all commuting actions. On the three
map complexes of the span the comparisons are §5 applied one
coordinate at a time. More explicitly one uses the tensor product
of the two finite diagonal resolutions. Keep the other coordinate's
slots fixed and apply the comparison on rectangular vector-space
entries in the moving coordinate. It commutes with the other
actions. The resulting quasi-isomorphism is preserved by the finite
total complex and then by the span fibre. This includes the middle
term since the endpoint actions there are restrictions of pinned
ones. Insertion is compatible with forgetting each pin by the
literal formulas on the symbols.

These are localizations at perfect tests. Besides cones of links
and transitions, use cones of the stated matrices between vertex
sums. Expressions with inverse letters are tested after inverting
the matrices, or use the invertible diagonal blocks and their Schur
complements to clear the inverses. All conditions are on ordinary
cohomology. For the passage to arbitrary complexes use the
[truncation argument for these diagrams](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations).
The substitution on the localized diagrams uses finite sums on
vertices, so preserves truncations, limits and colimits. The
comparison on arbitrary heart objects extends by triangles to bounded
objects, then by truncations on both sides to all objects. The
essential image contains the local heart and is closed under these
same constructions. This proves equivalence onto the second
localization without claiming an inverse on all unpinned actions.
Every E_n is in the first description, and it corresponds to E_{n+1}
in the second.

## 7. Why the first representation is lost

For the auxiliary subcategory 𝒟 of the [criterion](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#1-a-criterion-for-moving-representations)
annihilate all components with a state vertex and invert the
links, transitions and root letters W=r and g on the surviving
vertices. This means using the vertex projectives at the excluded
vertices and the cones of the indicated maps. In the heart both
pins apply and r=r² is invertible, hence r=1. The two coordinates
leave just a vector space with identity identifications, a sum of
copies of E₀. These tests describe precisely all complexes with
cohomology of that form.

Maps from E₀ to **every** ordinary object on the second localization
vanish. Each of the three terms of the span has a common coordinate
and the second calculation in §2 kills it. One can take this
cohomology first in the two coordinate resolutions, with no tensor
decomposition of the target. The conclusion extends to arbitrary
objects of that localization since the tests are on cohomology
and E₀ has a finite projective model. For example a finite number
of cohomology degrees suffices to compute any given degree of maps
out of E₀ by its finite cells.

Thus extension to the second localization kills E₀. The test on
cohomology gives the upper bound in [§6 of the criterion](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#6-how-to-check-the-loss-at-the-origin),
so it kills 𝒟 as well. A single double-root vertex reads the line
on E₀. All hypotheses hold and the criterion gives the asserted
ordinary counterexamples.

## 8. What would go wrong with the direct self-map test

At equality for P₀ the cohomologies on an arm and on the middle of
the span are respectively k ⊗ A' or A' ⊗ k, and A' ⊗ A', where A'
has one line in each of degrees 0 and 1. The difference of the
restrictions has kernel the common scalar and cokernel one line in
degree 2. Thus E₀ has a degree 3 self-map in addition to its unit.

For P_n→P₀, n>0, let U denote common cohomology. It has dimensions
n,n in degrees 1,2. The pinned cohomology maps onto U with one
extra kernel line in degree 2, because the classes of degree 1 in
§2 have δg=0. Indeed the pinned complex is obtained by adding the
single g−1 slot in degree 2. Hence the difference of the restrictions
on the two arms surjects onto U ⊗ U. Its kernel has the dimensions
of U ⊗ U and two copies of U raised two degrees. In particular
the dimensions of the maps E_n→E₀ in degrees 2,3,4 are

    n²,                  2n²+2n,                n²+2n.

The opposite direction was zero. These numbers are optional for
the construction. Their significance is that we have deliberately
kept growing extension spaces.

Finally X₀ in the finite lift of the criterion is E₀^{⊠3} ⊠ Z
up to equivalence. Tensoring a degree-three endomorphism above
with the other identities leaves it nonzero. The square-zero
inflation preserves the class since restriction retracts inflation.
In particular the complex of infinite grade obtained there still
has positive self-maps. It is [extracting a line and contracting
the two arms](../../auslander-reiten-counterexample/notes/2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md) that makes the last step possible.
