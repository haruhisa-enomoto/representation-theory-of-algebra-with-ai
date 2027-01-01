# Ordinary singular equivalence preserves finite syzygy type

Date: 2027-01-01T04:04:00+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The theorem

Let k be any field. For a finite-dimensional k-algebra A write T_A for the
ordinary singularity category on finite **right** modules and
q_A for the quotient. Say A has finite right syzygy type if
for some b≥0 all b-th syzygies of finite right modules belong
to add G for one finite right module G. Use minimal syzygies.

**Theorem.** Suppose there is a fully faithful k-linear triangle
functor

    F:T_A→T_B

such that every object of T_B is a summand of an image object.
If A has finite right syzygy type, then B does too.

In particular this property is invariant under ordinary
k-linear triangle equivalence.
There is no hypothesis that the endomorphism rings in the
singularity category be regular, locally separable or
finite-dimensional. No enhancement of F is assumed.

We first lift F on a fixed finite list of modules to the
stable category at B, allowing a common number of syzygies.
For bounded families of diagrams a Zariski openness argument
gives a common cutoff for the preservation of weak kernels. To
handle arbitrary matrix sizes we add one column at a time
and use a particular extension of kernels with a fixed
quotient. The number of syzygies required is independent of
the number of columns.

## 2. Stable kernels

Write underlines for passage to finite modules modulo projectives.
We use the stable descriptions in §3 of
[the local separability criterion](2027-01-01-035755-local-separability-in-the-singularity-category-is-left-right-symmetric-and-forces-finite-syzygy-type.md).
In particular

    Hom_{T_A}(q_A X,q_A Y) ≅ colim_r Hom_under(Ω^r X,Ω^r Y),            (1)

and for a map f:D→E put K(f)=ker(f,p_E), where p_E:P_E→E
is a projective cover and the domain of (f,p_E) is D⊕P_E.
The stable object K(f) depends only on the stable arrow
up to isomorphism, and
Ω K(f)≅K(Ω f) stably. These facts also hold over B.
For an extension of X by Y represented by f:Ω X→Y the first
syzygy of its middle term is stably K(f).

The projection a:K(f)→D is a weak kernel of f in the stable
category. This means fa=0 there and every map to D with zero
composite factors through a there. Indeed if a composite
factors through a projective it lifts to P_E, so the assertion
follows from the definition. We will also use the sequence

    Ω D → Ω E → K(f) → D → E,                                      (2)

where the first map is Ω f and the second, denoted β, is
the inclusion of ker p_E. The composite β Ω f is zero stably.
Indeed a lift of f to covers and the cover of D give a map
P_D→K(f) with a choice of sign, whose restriction to Ω D is
β Ω f up to sign.

The weak kernel property is preserved by applying Ω.
It suffices to check it for the displayed projection a.
For any short exact sequence L→M→N the induced sequence
Ω L→Ω M→Ω N is represented by a short exact sequence up
to projectives, by lifting a cover of N into M and adding a
cover of L. In the stable category this is the original
sequence with Ω applied. Use this for

    0 → K(f) → D⊕P_E → E → 0.

The kernel of a surjection is a stable weak kernel, since
maps through projectives lift through the surjection. This
proves the assertion. The same cover construction, or the
pullback of the surjection along P_N→N, shows that in

    Ω M → Ω N → L

the first map is a stable weak kernel of the connecting
map. Indeed the pullback is isomorphic to L⊕P_N, surjects
onto M with kernel Ω N, and applying the same pullback
argument once more gives the preceding pair up to signs.
In detail one lifts a cover of M into L⊕P_N and obtains
a surjection Ω N⊕P_M→L⊕P_N whose kernel is Ω M. Projection
of that kernel to Ω N is Ω(M→N) up to sign.

## 3. Lifting finite diagrams

For each fixed finite list of right A-modules Z, at a
sufficiently high common stage n choose finite right
B-modules Z_n representing F(q_A Z)[−n]. This is possible
by truncation of projective resolutions. At higher stages
use their successive syzygies. Use (1) at B to lift the
images of a basis of each stable Hom space on the list,
passing to a common higher stage so that the finite tables
of identities and compositions hold. This gives a k-linear
additive functor on sums of the listed objects to the
stable category of B. At subsequent stages apply Ω_B.
We write f_n for the corresponding stable maps, using
matrices on sums. We can work with summands too by splitting
idempotents or including the needed indecomposable summands
at the outset.

Suppose a fixed pair of stable maps

    P → D → E

is the first two arrows of a distinguished triangle in T_A
after applying q_A. Its images at B are then a stable weak
kernel pair for all sufficiently large n. Indeed the stable
maps at a first common stage have second arrow g. The
projection K(g)→D_n followed by g also gives a triangle in
T_B, by the short exact sequence of §2. By uniqueness of
the cone up to isomorphism with the two specified objects
fixed, the first objects are isomorphic compatibly in T_B.
Use (1) to lift this isomorphism and its inverse with the
specified equality at a higher stage. Now apply §2.
This reasoning applies equally to rotated short exact
sequence triangles, with the usual signs irrelevant to
the weak kernel assertion.

## 4. Uniformity for bounded extensions

We need one simultaneous version of §3. Fix a finite right
A-module H and a finite additive category of modules add C,
where C is a finite right A-module. Use §3 on a list
including H, C and their syzygies, with the indecomposable
summands. For every short exact sequence

    0 → L → M → H → 0,                L,M ∈ add C,                   (3)

consider the stable pair

    Ω M → Ω H → L                                                    (4)

with its connecting map. Then at every sufficiently high
stage the images of (4) under §3 are weak kernel pairs
**simultaneously for all (3)**.

First the sizes in (3) can be bounded. For each indecomposable
C_i occurring in C the component of the extension class in
Ext¹(H,C_i)^{a_i}, for multiplicity a_i in L, can be put into
the first dim Ext¹(H,C_i) coordinates by a change of basis
over k. Hence (3) is a direct sum of a sequence of bounded
size and a split sequence with zero quotient. The bounded
middle term still lies in add C. The extra summand in (4)
does not affect the assertion. Thus there are only finitely
many choices for the three modules up to isomorphism.

For fixed modules in (3), the pairs in (4) range over a
subset of a finite-dimensional affine space of pairs of
stable arrows. Give this subset the subspace Zariski topology
on k-points. We do not need any assumption on this subset.
At each stage the lifted arrows depend linearly on the
stable maps by §3. The zero composite is preserved. We
claim that the weak kernel property is open among pairs
with zero stable composite and fixed three terms at B.

To see this take linear sections to choose ordinary module
representatives

    l:P'→D',             g:D'→E'.

Take fixed covers p_D:Q_D→D' and p_E:Q_E→E'. With

    K(g)=ker((g,p_E):D'⊕Q_E→E'),

consider the map of modules

    w:P'⊕Q_D⊕Ω E' → K(g),

given on the three summands by (l,u), (p_D,v), (0,inclusion).
Here p_E u=−g l and p_E v=−g p_D. These lifts exist by the
zero stable composite and projectivity respectively. They
can be chosen polynomially in the parameters, by fixed
linear sections of the maps on Hom onto their images.
Thus w viewed as a map into D'⊕Q_E depends polynomially
on the parameters.

The weak kernel property is equivalent to w being a split
surjection. Indeed it is equivalent to factorization of the
projection K(g)→D' through l stably, by §2. In actual modules
this means factorization through (l,p_D). Lift such a
factorization using the first two components of w. Its
composite back differs from the identity of K(g) by a map
with zero projection to D', hence by a map through the last
component of w. This gives a section. Conversely a section
gives the required factorization.

At any pair with this property fix a section from its
kernel K₀ into P'⊕Q_D⊕Ω E'. On a Zariski open neighbourhood
the composite from the fixed K₀ via this section and the
varying w into D'⊕Q_E remains injective by a minor.
It lands in K(g), whose vector-space dimension is constant
because (g,p_E) is surjective for all g. Thus the composite
is an isomorphism onto K(g), and w remains split surjective.
This proves openness over arbitrary k.

Consequently the success sets on the pairs (4) are open.
They increase by §2 and cover by §3, so one of them is the
whole subset. Indeed every subspace of the Noetherian
Zariski space is quasi-compact. This proves uniformity.

We can replace H by any member of a fixed finite list, using
one cutoff. Projectives added or deleted in the other two
positions do not affect (4), provided the sequence used before
passing to the stable category is short exact.

## 5. All matrices between sums of two fixed objects

Choose b,G for finite right syzygy type of A, including
the projectives in add G. Every syzygy of order ≥b belongs
to add G. Fix finite right modules D,E over A. We claim
that for all matrices

    f:D^a→E^d

the pair

    Ω^{b+1} K(f) → Ω^{b+1} D^a → Ω^{b+1} E^d                         (5)

goes to a weak kernel pair at a stage independent of a,d,f.
Apply §3 on add G, including in the finite list also the
objects required by §4 for C=G and H=Ω^b D. All the maps
used below have source and target in add G up to stable
isomorphism. We choose stable identifications with sums
of the listed indecomposables throughout. Different choices
give isomorphic diagrams.

Write f_j:D^j→E^d for the first j columns and x_j:D→E^d
for the j-th column. Set K_j=K(f_j), using a fixed projective
cover of E^d, and write a_j:K_j→D^j and β_j:Ω(E^d)→K_j as
in (2). For j≥1 there is an exact sequence

    0 → K_{j−1} → K_j → D → 0,                                      (6)

by projecting to the last D coordinate. Its connecting map
Ω D→K_{j−1} is ±β_{j−1} Ω x_j. Indeed lift x_j along projective
covers and use its negative and the last D coordinate to lift
the cover of D to K_j.

By horseshoe, (6) after b syzygies can be represented by
a sequence (3) with ends Ω^b K_{j−1}, Ω^b D and middle term
Ω^b K_j plus a projective. The connecting map is the b-th
syzygy of the original connecting map up to sign. To see
this already for one syzygy, write the middle term of the
first syzygy sequence as the kernel of the surjection
from P_L⊕P_H onto M for (3). It is the pullback over L of
P_L→L along the negative of the connecting map Ω H→L.
Thus its extension class is represented on Ω² H by the
negative syzygy of that map. Iterate. Consequently §4
gives the stable weak kernel assertion at B for

    Ω^{b+1} K_j → Ω^{b+1} D → Ω^b K_{j−1},                           (7)

the last arrow being ±Ω^b β_{j−1} Ω^{b+1} x_j, at a stage
independent of every choice including j.

Fix such a stage and any test object W in the stable category
at B. Write H(−) for stable Hom from W after the additive
lift at this stage. We prove exactness at the middle of (5)
after applying H by induction on the number of columns.
It holds at zero columns. Suppose u in H(Ω^{b+1} D^j) maps
to zero by the arrow for f_j. Its last component v maps by
the arrow for x_j into the image of the arrow for f_{j−1}.
The latter image is killed by the arrow for Ω^b β_{j−1}
by (2). Thus v lifts by (7) to H(Ω^{b+1} K_j). Subtract
the image of such a lift under the arrow for Ω^{b+1} a_j.
The last component is now zero and the vector remains in
the kernel, since f_j a_j=0 stably. Apply induction to the
first j−1 components and use K_{j−1}→K_j to lift them.
All these relations are preserved by the additive functor
on add G. This proves exactness for every W and hence the
claim about (5).

## 6. Returning to modules at B

Fix finite right B-modules D',E'. We prove that there
is a common r for which all

    K(g),                 g:(D')^a→(E')^d,

have r-th syzygy in the additive closure of a single finite
right B-module.

Choose objects of T_A with images having q_B D', q_B E'
as summands respectively. After a common negative shift
they can be represented by finite right A-modules. Enlarge
the arrows by zero on complementary summands. By fullness
a basis of stable maps D'→E', so enlarged in T_B, comes
from maps in T_A. By (1) after a further common negative
shift the preimages can be represented by stable maps D→E
of finite modules over A. All choices so far are independent
of g. Denote by f:D^a→E^d the corresponding matrix for g.
A stable representative suffices in this construction.

Use §5 at a high stage. By (1) at B, after increasing the
stage once for the finitely many summand maps and basis
maps, the lifted second arrow of (5) has the form

    Ω^s g ⊕ 0

up to stable isomorphism, for one common s accounting for
all shifts. Indeed the fixed split inclusions and projections
of the summands lift with their equations, and the enlarged
maps equal the composites using these inclusions, the shifted
basis maps and the projections. Thus this holds for all
matrices. Fix the stage once and for all.

For a stable arrow p:X→Y over B and a weak kernel l:Z→X,
one has

    K(p)∈add(Z⊕Ω Y)                    in the stable category.          (8)

In fact the canonical weak kernel a:K(p)→X factors through
l and conversely. Choose maps t:K(p)→Z, u:Z→K(p) with
a=lt, l=au. Then 1−ut is killed by a, so factors through
Ω Y→K(p) stably. For this last assertion apply §2 to
K(p)→X⊕P_Y→Y or lift a projective factorization of the
projection to X through K(p)→X, which is surjective.
This proves (8).

The first term of the lifted (5) is in the additive closure
of the fixed image of G at this stage. The last term is also
in that closure. Hence (8) bounds the possible indecomposable
summands of the stable kernels of the lifted second arrows.
They include those of K(Ω^s g)≅Ω^s K(g) by additivity and
§2. Add the projectives to conclude the assertion with r=s.

Finally apply this assertion to D'=Ω X, E'=Y for fixed finite
modules X,Y at B. By §2 all extensions of sums of X by sums
of Y have a uniformly high syzygy in the additive closure
of a finite module. Split sequences allow summands of sums
as well. Induction on Loewy length now gives finite right
syzygy type for B. Indeed write a module as an extension
of its top by its radical and use horseshoe after a fixed
number of syzygies given by the induction hypothesis, as
in §3 of the local separability criterion. This proves the
theorem.
