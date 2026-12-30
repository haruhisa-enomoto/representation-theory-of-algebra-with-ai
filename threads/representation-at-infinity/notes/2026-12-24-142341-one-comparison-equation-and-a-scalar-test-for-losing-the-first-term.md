# A single comparison equation for an orbit that loses its first term

Date: 2026-12-24T14:23:41+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In characteristic zero we can use the same two tours as in
[the all-field construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
with just one comparison and a shear on each side. There is
no equation of commutators on the states. In fact we give a
criterion on a scalar h that works also in arbitrary characteristic.
It reduces the condition at the origin to the spectra of
explicit integer matrices with at most two nonzero entries
per row. Any rational noninteger, or a rational number of
absolute value greater than two, works in characteristic zero.
A transcendental scalar works in every characteristic. We
do not assume this test has a solution in finite fields.

The result is an ordinary finite-dimensional algebra over
the given field with a one-dimensional injective simple of
infinite grade. The [loss of the first term](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md)
and the [transfer from any complex of infinite grade](../../auslander-reiten-counterexample/notes/2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md)
are used as proved/agent. The point is to shorten and vary
the input, with no need for vanishing of maps in the reverse
direction.

## 1. A scalar test on two tours

For n≥1 and a column z=(z₁,…,z_n) prepare a column y
of length 2n by the recursion

    y_{2i}=z_i,                 y_{2i−1}=y_{n+i}           (1≤i≤n).
    (K_n z)_i = y_i − y_{n+i}.

Each odd position refers to a strictly larger position.
Every y_j is one of the z_i. In particular K_n is an integer
matrix, its eigenvalues are algebraic integers and have
absolute value at most two over ℂ by the maximum norm.

**Criterion.** Take a scalar h such that

    h I − K_n   is invertible for all n≥1.                              (1)

The constructions below work over any field satisfying (1).
In particular the examples of scalars in the introduction
follow by the preceding bounds, integrality, or the monic
characteristic polynomial reduced to the prime field. For
a very simple choice take h=3 over ℚ. For clarity, h=0 fails
already at n=1 and h=1 over the field of two elements fails
at n=2, where (K₂ z)₂=z₁−z₂.

## 2. One equation

Use spaces E at the root and B at the states. Take invertible

    W=(r,b;c,d) on E⊕B,             J on B⊕B,           g on E,

and maps Z:E→B and m:B→E. Let W_i act on E and the i-th
copy of B and write j=g⊕J. In E⊕B⊕B let p be inclusion
of the root and p* projection to the root. With a₁=a+m s
put

    R(a,s,t) = (r a₁+b t, c a₁+d t, s+Z a₁),
    C=W₂ W₁,          D(a,s,t)=C(a,s,t)+(0,h Z a,0).

The common equation and the optional pin are

    j R = D j,                       g=1.                               (2)

R is always invertible. On input (x,y,z) to the inverse,
take (a₁,t)=W⁻¹(x,y), then s=z−Z a₁ and a=a₁−m s.
We require 1+mZ invertible as well, an open condition.
Use a bar for blocks of W⁻¹. In any solution the map
γ=1+h b̄ Z is invertible because C⁻¹D is identity plus a
column times p*, and D is invertible.

At length n take P_n on E=k, B=kⁿ with W the cycle through
root and states, Z=m=0 and g=1. Use j to relabel the
alternating tour as the consecutive tour, fixing the root.
Thus J sends position i of list one or two respectively
to position 2i−1 or 2i in the combined list. This includes
P₀ with no states.

## 3. Why (1) is the right test at zero

For maps use the three-term complex of rectangular blocks

    changes of basis → variations of letters → variations of equations

as in [the calculation with relation symbols](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md#2-what-the-equations-test).
On an upper-right variation all letters on the left act at
the target and letters on the right at the source. The
differential is the product rule, including the inverse rule.
This computes all cohomology in the layered diagram described
in §6.

For maps in the common diagram from P₀ to P_n, n>0, the
only varying letters are r,c,Z,g. Remove δr by a change of
root basis since the two root blocks are 1 and 0. The root
row of the root column of (2) cancels δg by a unit. The
other rows of that column give, with u=δc, z=δZ,

    J (u,z)ᵗ = (u+h z,u)ᵗ.                                           (3)

Indeed the column of R is (r,c,Z)ᵗ and that of D is
(r²,c+h Z,c r)ᵗ. If y is the left hand side of (3), the
second equality says exactly that y_{2i−1}=u_i=y_{n+i}.
The first then says K_n z=h z. All eliminations were
square and invertible, except possibly this last matrix.
This proves vanishing precisely under the n-th test of (1).
At P₀ itself, the variation of r=r² removes δr. The common
cohomology consists of k in degrees zero and one, and the
pin leaves just degree zero.

In the reverse direction remove δr,δg in the same way.
The state rows of the source contribute variations v=δb
and w=δm. With row notation the remaining condition is

    (w,v)=(v,v)J.

Thus w is determined by the odd positions, while v_i=v_{2i}
with indices read cyclically in 1,…,n. In particular every
constant row works. More precisely the kernel and cokernel
have the same dimension, namely the number of cycles of
doubling on ℤ/n. The equality of dimensions uses squareness,
and on each finite functional graph component the functions
constant on arrows are the constants. This example genuinely
retains reverse maps.

## 4. Inserting a last state and recovering it

Replace B by B'=B⊕E. Write i,τ for its two inclusions and
π,ρ for the two projections. Put

    W′(a,s,u)=(u,c a+d s,r a+b s),       Z′=iZ,   m′=mπ,    g′=g.

In coordinates (a,s,t,u,v) with the new states last, use

    L(a,s,t,u,v)=(a,s,c u+d t,r u+b t,v),
    j′=L⁻¹(j ⊕ g ⊕ g).

For H(a,s,t)=(a₀,s₀,t₀) let H⁺ have output
(v,s₀,t₀,a₀,u). Direct substitution gives

    R′=R⁺,                       L D′ L⁻¹=D⁺.

Indeed the first shear has no coefficient on the added
state and the other two outputs Z a₁ and h Z a stay on old
states. This holds before imposing equations. The normalized
comparison defect R⁻¹ j⁻¹ D j−1 therefore just acquires
two zero blocks. This also defines the substitution on the
symbols for the equations. The pin is unchanged and the
step takes P_n to P_{n+1}.

On the pinned side impose further invertibility of

    1−r,                         γ(1+mZ)−r̄.                           (4)

In fact taking the root entry of the comparison and its
inverse gives

    r=r²,                  (1+mZ) r̄ = γ⁻¹ r̄².

For the latter equality use the formula for R⁻¹ and
p*D⁻¹=γ⁻¹ p*C⁻¹. Hence (4) gives r=r̄=0. All inserted
actions satisfy (4), since both root blocks vanish and
the other two factors are invertible.

Take any pinned solution of (4) and denote it by primes.
Split B'=ker b′ ⊕ im c̄′ using b′ c̄′=1. Thus W′ is exactly
as in insertion since W′(0,c̄′u)=(u,0). Write the additional
coordinates as α=ρ Z′, β=m′ τ. Then

    p* R′² p=α,               p* R′⁻² p=−β,
    p* D′² p=0,               p* D′⁻² p=0.

Indeed the root output of R′ is b′t and that of the inverse
on a vector supported on the second list is −m′t. On the
root R′⁻¹ takes values in the last position of the second
list. For D′ the root output is b′t, and D′p has no component
there. The inverse row has just γ′⁻¹ b̄′ on the first list,
while the inverse column lies in the second list by r̄′=0.
Comparison forces α=β=0.

It remains to recover j. After the change by L the two
actions are of the form H⁺. The first and second inverse
images of the root are v and u respectively, and the
first two forward root rows are their projections. Thus
the intertwiner fixing root and root projection fixes
these two summands with no crossing. What remains on the
old spaces is precisely (2). This recovery works naturally
on arbitrary vector spaces and respects extra commuting
actions.


## 5. The comparison on rectangular variations

We check the step on the three-term complexes between any
two inserted pinned actions, in the common diagram as well
as the pinned one. All quotients here are by the old
complex mapped in by insertion. In degree zero the map
includes the old state changes and uses the root change
also on the two extra positions. In degree one the data
W,Z,m,g are read from their old positions and the old
J from L j′. In degree two the normalized defect includes
the old matrix as a block. These are split inclusions on
underlying vector spaces.

The extra changes of state basis remove three rectangular
slots in δW′. In the row at the root from the states they
remove both entries of δb′, by b′=ρ. From the added state
column they remove the component of δd′τ in the image of
(d,b)ᵗ. Indeed a change sending the added state into the
old states gives minus this inclusion applied to that change
and does not affect δb′. The complementary component is
read by (b̄,r̄), using W⁻¹, and is exactly −δr̄′ by the
inverse rule. After dropping the old coordinates, one has
just δr′,δr̄′ on W′ and just δα,δβ on Z′,m′. All g slots
and the optional pin are old.

Use four entries of the defect to remove these four
coordinates. In detail, write H=R⁺ and let A be the
variation of the normalized defect. The difference of
the compared operators has variation H A. The root entries
of the differences of powers 1,−1,2,−2 are, in this order,

    v* A p,             −p* A v,
    u* A p+v* A H p,     −p* A u−p* H⁻¹ A v.

Here u,v stand for the new inclusions and stars for their
projections. The formulas follow by varying products and
inverses and using the two root columns and rows of H
described in §4 for the operation of adjoining two slots.
Both H p and p*H⁻¹ are supported on the old states and
possibly u. Neither uses the root. In particular, in the
last two expressions all the terms besides the leading
one use only state-to-state slots of A. Therefore these
four formulas are an invertible
change replacing four slots connecting the root with new
states. They vanish on the old block.

The first two comparisons have unit pivots on δr′ and
δr̄′ by the first two powers in §4, using invertibility
of 1+m′ Z′. They are independent of the state comparison
matrix because j′ preserves the root and its complement.
With both root variations zero the second powers have
unit pivots on δα,δβ by §4. These arguments in rectangular
blocks work by applying the identities to upper triangular
matrices with both diagonal actions pinned. In the common
diagram one may set the off-diagonal δg to zero by removing
the old coordinates first.

There remain the state slots of J and the state-to-state
slots of the normalized defect outside the old block.
Writing the variation of j in the transformed coordinates
as the target comparison times φ, the remaining map is

    φ ↦ φ − state(H⁻¹) φ state(H),

where state deletes the root row and column and we use
target and source operators on the respective sides. In
the correcting term a new row or column moves from v to u
to old, and an old one remains old. Indeed projecting away
the root, H takes u to v, v to zero and old states into
old states plus u. For H⁻¹ the positions reverse. Thus the
correction is nilpotent modulo the old block, proving
invertibility. This finishes the comparison.

## 6. Applying the loss criterion

We specify how to pass from the matrix calculation to the
conclusion without requiring any per-length choices. Use
the [finite layers and span construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md#6-a-finite-diagram-with-two-copies-of-the-rule)
with (2) instead of the two former equations. Use as many
successive layers as the greatest word length in the
unnormalized defects, at least two. Use one degree −1
symbol per block of each defect and the symbols for
commuting with the forward links. The change to normalized
defects in §5 is invertible on the symbols after the matrix
inversions. Take two coordinates, with both common in the
middle of the span and one pin on each outer arm. Invert
the transitions, the links and the required matrices in
each coordinate.

On the second side additionally require (4). Impose also
the invertibility of the remaining matrix on δc and δZ
in the maps from P₀, after the two root cancellations
of §3. On an arbitrary pinned target with r=0 it is
exactly (3) with its current J. It is a matrix of paths
and on every P_n for n≥1 it is invertible by (1).
Use its inverse-image test after insertion on the first
side. All are perfect tests by the same block elimination
as in the cited construction.

The heart equivalence in §4 and the comparison on arbitrary
rectangular entries in §5 give the two equivalent derived
localizations used there. More explicitly the span computes
maps by the fibre of the two restrictions to the middle.
On each block take one coordinate of the finite resolution
at a time, using the remaining slots as coefficients. The
base changes are natural for the commuting actions. The
same proof by bounded truncations and then both unbounded
truncations applies, since the tests are on ordinary
cohomology and substitution uses fixed finite sums. The
paired marks at lengths n and n+1 correspond under this
equivalence.

Finally killing all state vertices and inverting the
root maps leaves just sums of the length-zero mark in
the heart. All maps from that mark to the shifted chart
vanish, since every block of the span has a common
coordinate and the last invertibility test gives exactness
in that coordinate. This also works on complexes by the
finite projective model. The [test at the origin](2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md#6-how-to-check-the-loss-at-the-origin)
applies, as the vertex projectives on the localized diagram
have no positive maps to each other by the heart description.
The root vertex reads a line. We obtain the asserted ordinary
counterexamples. In particular the scalar bound of §1
suffices for the full construction, without a claim that
the equation works at an arbitrary specialization.
