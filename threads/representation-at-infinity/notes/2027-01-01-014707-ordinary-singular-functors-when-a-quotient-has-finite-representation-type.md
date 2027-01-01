# Ordinary singular functors when a quotient has finite representation type

Date: 2027-01-01T01:47:07+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A be a finite-dimensional algebra over a field k with
J=rad A and S=A/J. Suppose I⊆J is a two-sided ideal with

    R=A/I of finite representation type,          J² I = J I J = 0.      (1)

Let F:T_A→T_B be an ordinary k-linear triangle functor of
singularity categories of finite **right** modules, with thickly
generating image. The finite-dimensional target algebra B is
arbitrary.

**Theorem.** There are constants C,h such that for every finite
**left** B-module X there is a finite left A-module W with

    |Ω_B^{n+h} X| ≤ C |Ω_A^n W|,       |Ω_A^n W| ≤ C |Ω_B^n X|           (2)

for every n≥0, using minimal syzygies. In particular finiteness
of little left finitistic dimension passes from A to B. For an
equivalence and two algebras satisfying (1) the comparison works
in both directions.

For any m≥1 this applies when J^{m+2}=0 and A/J^m has finite
representation type. In particular it includes radical fourth
power zero with representation-finite radical-square quotient.
For m=1 compare
[the ordinary radical-cube theorem](2026-12-24-071341-ordinary-triangles-determine-the-ranks-and-arrays-for-radical-cube-zero.md),
which also matches all arrow ranks in that case. The present
proof uses projective presentations of functors on the module
category of R, followed by one correction with values in JI.
It does not require a splitting of S in A.

## 2. Values on arrays and the finite type hypothesis

Apply the array construction of
[the ordinary comparison, §2](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays).
For a bounded complex M of finite right A-modules write

    H_n(M)_X=H_n(F(q_A M)⊗ᴸ_B X),

using homological degrees, a bounded lift at B and roofs for
arrows. This is a homological functor with values in arrays,
modulo agreement for all sufficiently large n uniformly over X.
A fixed perfect complex contributes zero on such a tail.
In particular H_n(A)=0 and H_n(S) has a left S-action on a
common tail. All operations with any fixed finite list of
objects, morphism spaces with fixed bases, triangles, relations
and shifts can be made at each position on a common tail.
This follows by taking a maximum of finitely many cutoffs and
using k-linearity. Matrices between sums of the fixed objects
then use the same cutoff independent of their sizes.

In particular, on right R-modules the H_n at each such position
are actual finite-dimensional additive functors, with natural
connecting maps for extensions, because there are only finitely
many indecomposables. Use bases of Hom and Ext¹ between them.
An extension class acts by the corresponding map of degree
minus one. Naturality and bilinearity are determined by fixed
finite tables. We justify carefully that the resulting sequences
are exact for **all** short exact sequences inside mod-R with a
common cutoff. There may be infinitely many extension classes
and the sizes of the modules need no bound.

Consider finite-dimensional-valued covariant k-linear additive
functors on mod-R. This is the module category of a
finite-dimensional algebra by evaluation at an additive
generator. Write h_M=Hom_R(M,−). The functors vanishing on
injectives form a Serre subcategory. Each such functor D has
a presentation by representables giving a resolution

    0 → h_N → h_E → h_M → D → 0,                                        (3)

where M→E→N is a short exact sequence. Indeed the map M→E
from a presentation is injective since maps to an injective
cogenerator lift, and one takes N to be its cokernel.
Conversely each such sequence gives a D of this kind.

There are only finitely many simple functors in the subcategory.
Choose a resolution (3) for each. Exactness of the H sequence
for these finitely many choices yields Ext¹(D,H_n)=0 for
each simple by (3), then for all such D by finite length. This
is middle exactness at H_n(E) for every short exact sequence.

For completeness, for the remaining positions fix n and
consider, as D varies, the map

    coker(H_{n+1}(E)→H_{n+1}(N)) → Hom(D,H_n)
                                  = ker(H_n(M)→H_n(E)).                 (4)

It is induced by the connecting map. The two adjacent
composites vanish by the zero composites with the extension
class, which are identities in the finite tables of Hom and Ext¹.
The source is Ext²(D,H_{n+1}) by (3). The map is natural in
D since every map between such D lifts to a chain map between
the resolutions, hence by Yoneda to a commutative ladder of
short exact sequences in reverse order. In particular it is
independent of the chosen presentation. On this Serre
subcategory Ext²(−,H_{n+1}) is contravariantly exact by (3)
and the Ext¹ vanishing, as is Hom(−,H_n). The isomorphism in
(4) for the simple functors therefore gives it for every D
by induction. This proves exactness as asserted.

Below we work at single positions X,n on common tails and
suppress X. Besides mod-R we use the following finitely many
types of diagrams over A. For each indecomposable right
R-module C choose an A-projective cover P→C with kernel L.
Use

    0 → L → P → C → 0,          0 → LI → L → L/LI → 0,

their reductions as needed, the ideal sequence for J, and
the sequence for JI in J. Use also the naturality squares
between these sequences, and with sequences inside mod-R.
Whenever the endpoints are in the fixed lists, naturality
of connecting maps for maps of sequences is imposed on
bases of the finite-dimensional spaces of such maps. For
arbitrary sequences in mod-R, maps of extensions needed below
are expressed by equalities of extension classes between fixed
types, so these too use only the finite tables. In particular
a map of a chosen sequence to one in mod-R gives equality of
the pushforward and pullback classes in Ext¹_A from C to an
R-module. Use bases of these Ext¹_A spaces as well. This
explains why the argument may use sums of the chosen sequences
of arbitrarily large multiplicity. All conditions involve only
a bounded number of neighboring indices at a time.

## 3. Projective covers of the functors

On mod-R take a projective cover of the functor H_n. Write
it by Yoneda as

    h_{C_n} → H_n,             f ↦ H_n(f) z_n,            z_n∈H_n(C_n).

Thus every element at every R-module is obtained this way.
If an endomorphism of C_n fixes z_n under H_n it is invertible
by minimality. Moreover for every semisimple module D,

    Hom_R(C_n,D) → H_n(D)                                               (5)

is bijective. For a simple D a nonzero map C_n→D killing z_n
would be surjective, so exactness would lift z_n to the kernel.
Surjectivity of the cover there gives an endomorphism of C_n
factoring through that proper kernel and fixing z_n, a
contradiction. Use sums for general D.

Choose the projective cover P_n→C_n over A using the fixed
choices from §2 and write L_n for the kernel. Then

    P_n I ⊆ L_n ⊆ P_n J,           L_n I ⊆ P_n JI.

In particular L_n I is semisimple by (1). Let p_n:L_n→L_n/L_n I
be the projection. The connecting element ∂z_n in H_{n−1}(L_n)
projects to an element on an R-module. Choose

    g_n:C_{n−1} → L_n/L_n I,     H_{n−1}(g_n) z_{n−1}
                                       = H_{n−1}(p_n) ∂z_n.

Lift it to t_n:P_{n−1}→L_n using projectivity. Regard t_n also
as a map to P_n. We claim

    t_n t_{n−1}=0.                                                       (6)

Indeed t_n restricts on L_{n−1} to a map to L_n I, inducing

    u_n:L_{n−1}/L_{n−1} I → L_n I.

The commutative ladder with middle map t_n from the cover
sequence of C_{n−1} to the sequence for L_n I in L_n gives

    H_{n−2}(u_n g_{n−1}) z_{n−2}
       = ∂' H_{n−1}(g_n) z_{n−1}
       = ∂' H_{n−1}(p_n) ∂z_n = 0,

where ∂' is the boundary for L_n I in L_n. By (5) this forces
u_n g_{n−1}=0, proving (6).

Put Q_n=Hom_A(P_n,A), a finite left projective, with
differential t_n^*:Q_n→Q_{n−1}. Thus for any right A-module M
the model M⊗_A Q has terms Hom_A(P_n,M) and differential
given by precomposition by t_n. Use the convention that
connecting maps of short exact sequences of complexes take
a lifted cycle to its differential. If needed choose this sign
simultaneously for all boundaries used to construct the t_n.

## 4. The model computes H on the quotient algebra

We claim that for every finite right R-module M its model
homology is naturally H_n(M). First,

    L_n=P_n I + im t_n.                                                 (7)

Let D_n=L_n/P_n I and let g'_n:C_{n−1}→D_n be induced by g_n.
The image of z_n under the boundary for

    0 → D_n → P_n/P_n I → C_n → 0

is H_{n−1}(g'_n) z_{n−1} by naturality. Quotient the middle
term and the kernel by im g'_n. The new boundary kills z_n,
so z_n lifts to the new middle term by §2. This lift comes
from a map out of C_n by the cover of H_n. Its composite back
to C_n is invertible by minimality. Hence the new projection
onto C_n splits. Its kernel is in the radical of the middle
term since L_n⊆P_n J, so that kernel is zero, proving (7).

Thus model cycles for M are precisely the maps from C_n to M.
Boundaries are killed by evaluation at z_n. Indeed a map
P_{n+1}→M takes L_{n+1} I to zero, and restriction to L_{n+1}
followed by g_{n+1} computes the corresponding boundary.
Its value at z_n is the image of ∂z_{n+1} under that
restriction, zero by exactness.

Conversely, let f:C_n→M kill z_n. We prove f is a boundary by
induction on the dimension of its image U, the zero case
being immediate. Write f' for the surjection to U. Exactness
for U→M→M/U gives

    H_n(f') z_n = ∂ H_{n+1}(a) z_{n+1}

for some a:C_{n+1}→M/U. Lift a to a map P_{n+1}→M.
It takes L_{n+1} to U. Restrict there and compose the resulting
map L_{n+1}/L_{n+1} I→U with g_{n+1} to get w:C_n→U.
By naturality H_n(w) z_n=H_n(f') z_n. If f'−w were onto
the nonzero U, the lift to its proper kernel would contradict
minimality exactly as in (5). Thus the difference has smaller
image. Composed into M, w is a boundary by construction, so
induction applies to the difference and proves the claim.
This gives the natural identification on mod-R by evaluation.

## 5. Correcting the regular module

Right modules JI and J/JI both belong to mod-R. The boundary
for

    0 → JI → J → J/JI → 0                                              (8)

is the same under the model and H identifications of §4.
Indeed a cycle at J/JI comes from a map C_n→J/JI. Lift it
to P_n→J. On L_n this lands in JI, so it factors there
through p_n. Composing with g_n computes the model boundary,
and naturality of ∂z_n gives exactly the H boundary. These
identifications respect the left actions by all elements of A.

For the sequence J→A→S the boundary σ_n:H_n(S)→H_{n−1}(J)
is an isomorphism since H kills A. Its projection to
H_{n−1}(J/JI) agrees with the corresponding projected model
boundary. To see this lift a map C_n→S to P_n→A and restrict
to L_n, now mapping to J. Projecting further onto J/JI again
makes the restriction factor through p_n, and the same
naturality calculation applies.

Consequently both model and H give the same kernel K of the
projected boundary from H_n(S), and the same image, equal
to the kernel of the next boundary in (8). The image of
homology of JI inside that of J is also canonically the same
module U in the two settings, being the cokernel of the
preceding common boundary in (8). For H the isomorphism σ_n
identifies K with U. For the model its restriction is a map
K→U between semisimple left S-modules. Indeed H_n(S) and
the homology on JI are semisimple on the left, using J²I=0.

Change the model differential Q_n→Q_{n−1} by a map

    Q_n → Q_n/JQ_n → JI Q_{n−1} → Q_{n−1}.

This preserves the complex equations since both J²I and JIJ
are zero and the original differentials are radical. It has
no effect on the model over R or on J, since J(JI)=0.
On the boundary from S it adds the indicated middle map
followed by projection to U, using

    Q_n/JQ_n = H_n(S),          JI Q_{n−1} ≃ JI⊗_A Q_{n−1}.

The latter tensor is already homology since (JI)J=0.
Every S-linear change on K with values in U is obtained by
splitting semisimple modules. Thus we may make the restricted
map K→U invertible. Together with equality on projection to
the homology on J/JI, this makes the model boundary from S
to the homology on J an isomorphism. By the long exact
sequence Q is exact in every sufficiently high degree.
All corrections work independently in each degree.

## 6. Finishing the estimate

We have produced, in every row, a minimal chain of finite
left projectives exact on a common high tail and with

    |Q_n/JQ_n|=|H_n(S)|

there. Choose a fixed sufficiently high cutoff b and let W be
the cokernel of Q_{b+1}→Q_b. Its minimal resolution is the
indicated tail, so |Ω_A^j W| is comparable to |H_{b+j}(S)|
by constants independent of X and j.

Write v(n)=|H_n(S)| and u(n)=|Ω_B^n X|. Since F(q_A S)
and q_B(B/rad B) thickly generate, there are uniform c,t with

    v(n) ≤ c ∑_{|i|≤t} u(n+i),       u(n) ≤ c ∑_{|i|≤t} v(n+i)

on a common tail, by the triangle inequalities and the top
calculation. Choose b≥t sufficiently high. The one-step
bounds on both sides now give (2) with h=b+t, using the first
inequality at b+n and the second at b+n+t. If X has finite
pd so does W by (2), with pd W≥pd X−h whenever pd X≥h.
This proves the asserted transfer.
