# Realizing an exact tensor operation by syzygies of indecomposables

Date: 2026-12-24T12:07:56+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be a finitely presented k-algebra, possibly infinite
dimensional. Let T be tensor on finite left modules by a
k-central bimodule finitely generated projective on the right.
We build an ordinary module X(V) which reads T²V and whose
tenth syzygy is X(TV). **Indecomposability of T²V will imply
indecomposability of X(V)**. The two extra arrows used for
each of two purposes below are essential to the proof of this
last assertion.

## 1. Statement

There is a split basic finite-dimensional k-algebra A with
92 simples and radical fourth power zero. For any d≥10 one
can use 7(d+3)+1 simples instead. There is a construction on
isomorphism classes of finite modules, respecting direct sums,
satisfying

    Ω^d X(V) ≃ X(TV),                  c |T²V| ≤ |X(V)| ≤ C |T²V|,    (1)

where |−| denotes k-dimension and c,C>0. It has the following
properties.

* On the full subcategory on these objects there is a functor
  to B-mod sending X(V) to T²V up to natural identifications.
  Its kernel on maps is in the radical. Every T²f for a map
  f:V→W is in its image. In particular X(V) is indecomposable
  whenever T²V is indecomposable, and the assertion holds
  absolutely too. If T is an equivalence this gives a full
  functor with radical kernel, an equivalence after dividing
  by that kernel.
* The projective dimension is finite exactly when T^j V=0
  for some j. If the last nonzero time is t≥2 then

      d(t−2) ≤ pd X(V) ≤ d(t−1)−1.

* On the closed cone of positive multiples of matrix ranks on
  finite modules, (1) gives a continuous positive linear map
  Φ to the closed cone of outgoing Hom profiles, carrying the
  closed cone from terminating modules to the corresponding
  finite-pd cone. For P induced by T and S by syzygy one has

      S^d Φ = Φ P,                      L Φ = P²,                       (2)

  with L a continuous positive linear test on the image cone.
  Here d_M(N)=dim Hom_A(M,N) and Φ(r_V)=d_{X(V)}.
* The bounds and termination assertions of the
  [matrix realization](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md) with different actions and
  multiplicity one still hold for the whole algebra. In
  particular its finite-pd syzygy radius is the d-th root
  of the corresponding radius for T on terminating modules.

One more simple gives connectedness, both opposite finitistic
dimensions zero and Δ=0. All the assertions survive this change.
The proof uses homological degrees. It adds to the matrix
realization a way to keep track of a map between two consecutive
homology groups, then a way to read a whole projective complex
on a short interval of an ordinary module.

## 2. Two maps between consecutive homology groups

We use [the seven vertices](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md) with the
[matrix modifications](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#1-matrices-at-the-two-extra-sources).
Recall the setup. Write T using e∈M_r(B) and a left action
σ:B→M_r(B) with σ(1)=e, so TV=eV^r. Use the triple product
B'=B×B×B with the two actions

    Σ(a,b,c)=(σ(a),σ(c),0),             Τ(a,b,c)=(σ(b),σ(c),0).

The common image of the unit is E=(e,e,0). Their images
of E entrywise agree. Name the three components ∞,1,0.
The directed algebra Γ of global dimension at most two has
a full exact subcategory N(B'-Mod) given by inverting marks,
called local. Write N₀(V)=N(V,0,0). Its three main vertices
are 0,1,2 with two marks z₀,z₁ acting as the identities in
that description. For right projectives P_i=e_i Γ the functor
of tensor with N(B') sends each of these three to B'. It
sends P_{W₊} to E(B')^r, with inclusion given by r₊ followed
by the inverse of the row mark v₊:P₀^r→P_{M₊}.

Add to Γ two independent pairs of arrows

    0 ──α_i→ 1 ──β_i→ 2,               i=1,2,

with relations

    z₁ α_i = β_i z₀ = β_i α_i = 0.

These are the only new relations. The marks still give
exactly the same local diagrams, on the left and the right,
since the new arrows vanish there. All the original lifting
arguments apply. In particular the universal property on
right diagrams used for
[the finite enlargements](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#2-lifts-in-three-degrees)
continues to hold. The global dimension remains at most two.

For a complex Y with local homology a pair gives a natural
map δ_i from H_n(Y) at vertex 0 to H_{n+1}(Y) at vertex 2.
For a cycle x choose h with ∂h=α_i x, then take

    δ_i[x]=[β_i h].

The first equality is possible because α_i acts by zero on
homology. The result is a cycle by β_i α_i=0 and changing
the filling has no effect since β_i acts by zero on homology.
A change of x by a boundary can be accommodated by a change
of h in the image of α_i. These maps commute with complex
maps and hence also with derived maps by using quasi-isomorphisms.
Use z₁ z₀ to identify the two ends on homology.

## 3. One pair creates a map and the other transports it

Let R be the unshifted operation on Γ-complexes of the
[seven-vertex construction](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#3-the-diagram-at-the-first-two-levels),
using the matrix and triple modifications of §2. We now
give the choices for the new arrows. They retain all the
old homology formulas. Recall that R is tensor by a complex
of bimodules projective on the right in degrees [−1,3].
On a local module its homologies are given by

    degree 0       (V,U,W) ↦ (TV,0,TU),
    degree 1       (V,U,W) ↦ (0,TV,TU).                                 (3)

At vertex 0 its right complex is P_{W₊} in each of degrees
0 and 1 with zero differential. At 2 one uses a complex C in
degrees [0,2] and a second copy shifted by one. The copies
can use a common enlarged target C. Under tensor with N(B')
it retracts onto E(B')^r in degree zero. The two links z₁ z₀
give the corresponding isomorphisms after applying the marks.
These links respect the two separate copies, as all old
relations starting at 0 are corrected separately in the two
copies.

Here are details on Y having local homology. Write Z_n for
the B'-module of that homology. Then the two copies at 0
and 2 compute in degree n the two vector spaces

    E Z_n^r,                         E Z_{n−1}^r.                       (4)

For C this follows either by its enlargements from P_{W₊},
whose successive quotients tensor to acyclic complexes on Y,
or by the homology filtration for tensor. For each of the two
separate copies this filtration on Y has just one nonzero
column, so all the degree-zero lifts of maps on localized
projectives act on these spaces by those same maps on Z_n
or Z_{n−1}. In particular the links identify the two ends by
the identities in (4). The whole output has local homology by
the two-column filtration with (3).

Implement a pair α,β by adding at vertex 1 the contractible
cone of the identity of the right complex at 0. Send α into
the bottom copy by the identity, and let β be zero on that
copy, using a chain map from the upper copy to the right
complex at 2. Give the old arrows zero extra components on
this disk, and keep disks for different pairs separate. All
the new relations hold. Under tensor, the induced map δ is
given up to sign by the indicated map on the upper copy,
by using that copy for the filling.

For the first pair use only the map out of the copy originally
in degree zero, into the shifted C, by the initial map
P_{W₊}→C. Thus δ₁ on RY sends the first summand of (4)
isomorphically to the second at the next degree, and kills
the second.

For the second pair we need a chain map P_{W₊}[1]→C
carrying δ₁ of the **input**, compressed by E. Here is an
explicit lift. Take t:P₂^r→C₀ lifting projection to E(B')^r,
as allowed by the finite enlargements. Since t β₁^{⊕r} vanishes
on localized degree-zero homology, we may further arrange

    b:P₁^r→C₁,                  ∂b=t β₁^{⊕r}.

Then x=b α₁^{⊕r}:P₀^r→C₁ is a cycle. Enlarge C once more by
P_{M₊} in degree one and P₀^r in degree two mapping by
(x,−v₊) to C₁⊕P_{M₊}, with zero differential on the new
P_{M₊}. Its quotient by the old C tensors to a contractible
complex on N(B'). The new inclusion y satisfies

    y v₊ ≃ x

as maps from P₀^r[1], by the new differential. Use y r₊ to
give the required map. Indeed, for a cycle w of the input,
choose h with ∂h=α₁^{⊕r}w. In C tensored with the input,

    ∂(b⊗h)=t⊗β₁^{⊕r}h − b⊗α₁^{⊕r}w,

where the formula denotes evaluation by the displayed maps.
Thus x reads the projection of δ₁^{⊕r}. Precomposing by
r₊ and inverting v₊ on homology restricts the input to the
indicated E-part. Projecting the enlarged C onto a minimal
representative preserves every formula. Do this before the
old final strictification at vertex 2.

Use that map in each of the two copies separately for the
second pair. This realizes on both summands of (4), up to
sign, the map obtained by restricting δ₁^{⊕r} to E on the
source and projecting onto E on the target. Thus δ₂ transports
what δ₁ read on Y.

The construction changes no marks or actions in (3). It
also preserves [the radical bound](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#5-the-ordinary-algebra-and-its-radical).
The new minimal complex at 2 has radical differentials.
The only added disks at 1 are on simple right projectives,
and all new arrows out of 0 still have a source made of
simple right projectives. These are precisely the properties
used for the mixed radical products there.

## 4. What endomorphisms can do

Put

    Z(V)=R² N₀(V).

Its homologies are local, in degrees 0,1,2. By (3), at the
main vertex 0 and similarly at 2 the spaces can be written

    degree 0           A
    degree 1           B₁ ⊕ B₂
    degree 2           D.

Each letter here is the vector space T²V. Indeed the two
homologies of R N₀(V) have TV in the first and second
components of B' respectively. Applying E to r copies of
either gives T²V. In (4) at degree 1, use B₁ for the second
summand, B₂ for the first. The maps from §3 are, up to signs,

    δ₁: A → B₁,    B₂ → D,          δ₂: A → B₂,    B₁ → D,

all identities on the displayed spaces and zero otherwise.
For the horizontal maps this uses that E acts by the same e
on the first two components, and δ₁ on R N₀(V) identifies
the two copies of TV. In particular all homologies are
generated from degree zero using these two operations and
the links. Degree zero as a Γ-module is N₀(T²V).

It follows that any map Z(V)→Z(W) in the derived category
which is zero on H₀ is zero on every homology. Indeed it
commutes with both operations. A map of local modules zero
at vertex 0 is zero. A composite of three maps zero on
homology is zero in the derived category by global dimension
two, as in the [calculation with all the residues](2026-12-24-084457-realizing-both-limits-of-an-exact-tensor-operation.md#3-reading-the-systems).
For completeness, map a shifted sum of projectives onto
the homologies of the source. The first map factors through
the cone since maps out of shifted projectives are detected
on homology. The cone has shifted first syzygies for its
homologies. Repeating gives projective homologies at the
second cone, so the third map kills the resulting factor.

There is also a natural isomorphism

    R Z(V) ≃ Z(TV).                                                      (5)

In fact R N₀(V) projects onto N₀(TV) in homology degree zero,
with cone supported in the last two components of B' on
local homology. Two applications of R kill such a cone by
(3). These same arguments work under extension of the field.

## 5. Reading the whole projective complex at one syzygy

Let l=d−2 and b=l+3=d+1. Use the ordinary algebra

    G=Γ × Λ × k,               Λ=H⊗Γ,
    H the radical-square-zero line b→b−1→⋯→0,
    A=G⋉I

of [the seven-vertex construction](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md#5-the-ordinary-algebra-and-its-radical),
with the bimodule complex just built shifted by l. Place
the two-term mark complexes D in degrees l,l+1 as well.
This common translation on the test has no effect on
acyclicity or on the late bounds, which only need fixed
cutoffs. In the Λ block call distance i from b the position
i. On tensoring from the left-module side, the blocks of I
are

    Γ→Λ     S_b⊗Γ,         Λ→Γ     U,      Λ→k     U',      k→k    k.

The line positions of U,U' on the right start at l−1 or
later, since the unshifted operation uses [−1,3]. The
number of simples, radical bound and whole-algebra estimates
in §1 now follow by the [matrix proof](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#2-two-copies-that-disappear-after-two-steps).
In detail the shifted test still forces all high Γ homology
to be local, the two contributions remain (3) at delays d
and d+1, and the inflated inputs have the same table of
homologies. Thus the cover bounds, lower tests and termination
arguments are unchanged. This includes arbitrary modules
for the big dimension.

Take a minimal Γ-projective complex P(V) representing Z(V).
It lives in [0,4], by its homology range and global dimension
two. Define X(V) on Λ, inflated to A, by placing

    P(V)_j at position 6−j,              j=0,…,4,

with the differentials on the line and zero elsewhere. This
is an ordinary module. Its maps are exactly the chain maps,
so taking H₀ and using §4 gives the functor of §1. Choices
of minimal representatives are immaterial up to isomorphism,
and a map induced from V→W in the derived category can be
represented by an actual chain map. For a map in the kernel,
any product with an arrow back has cube null-homotopic by §4.
On a minimal complex a null-homotopic endomorphism has image in
the radical in each degree and is nilpotent. Thus the kernel
is in the radical by the criterion using 1 minus an endomorphism.
In particular a splitting idempotent acting by zero or one on
T²V acts by zero or one on the whole module.

The size of X(V) is the sum of the term sizes. This is at
least |T²V| and at most a constant times |T²V|. Indeed all
homologies have this upper bound by (3) and §4, and minimal
projective terms are bounded by using projective resolutions
of those homologies, or by reduction to the tops and its
homology filtration.

We verify (1) on **minimal** resolutions, giving the positions
in detail. Set F=I⊗ᴸ_G−. On a Γ complex Z(V) we have

    F Z(V)≃S_b ⊠ Z(V),          F² Z(V)≃Z(TV)[l]

by (5) and the vanishing of the mark test. Write P_j=P(T^jV)
for j≥0 and Q_j for the tensor of the minimal line resolution
of S_b with P_j, totalized. This is minimal over Λ. Its terms
in degree a are sums of

    H e_{b−i} ⊠ (P_j)_u,                     i+u=a.

The minimal projective representative of Z(V) inflated to A
has as its reduction modulo I the following G-complex C:

    ⊕_{j≥0} ( P_j[dj] ⊕ Q_j[dj+1] ).                                  (6)

Here is a construction proving this also for the maps needed
at the cut. On the A-induced graded projectives A⊗_G C take
the induced differential plus the A-extension of a map
C→(I⊗_G C)[1]. On the first summand P₀ take zero. On each
subsequent block use a quasi-isomorphism to the image of
the preceding block under F[1]. For Q_j this uses the line
augmentation, and for P_{j+1} it uses (5) and the zero
test component. Choose chain representatives with the shift
signs. They exist by projectivity of the sources. The extra
map kills the ideal part, so the differential squares to
zero. Projection to the inflated P₀ is a quasi-isomorphism,
since the remaining complex over G splits into the cones of
the indicated quasi-isomorphisms. All sums are locally finite.
Minimality follows from minimality over G and I⊆rad A. This
constructs (6) and allows the same choices after starting
with any T^j V.

At degree dj+7 and the next degree only Q_j occurs. Indeed
the preceding Q ends at most at

    d(j−1)+1+b+4 = dj+6,

and P_j ends by dj+4. The next P starts no earlier than
dj+10. At the first of the two degrees the line positions
satisfy i≤6<l−1. Induction thus adds no ideal part there.
Taking the cokernel at this degree gives exactly X(T^j V).
To see the differential explicitly, one takes the cokernel
at total degree 6 of the tensor of the line resolution with
P_j. In each position i the top copy of (P_j)_{6−i} remains.
The radical copy from position i−1 is eliminated by the line
differential from the next total degree, identifying it up
to sign with the image under the P_j differential at i.
There are no more relations, since consecutive differentials
compose to zero. Equivalently this is the cokernel with
components (P_j)_{6−i}, with arrows the differentials up
to signs removable by rescaling. This calculation is away
from both ends of the line.

Above degree two the representative is exact. The successive
cokernels from degree seven onwards are therefore ordinary
minimal syzygies of each other. This proves (1), and the
projective dimension assertions follow from (1) and the
nonvanishing test in that formula.

## 6. Continuity and the extra vertex

We explain why minimality costs no continuity in (2). One can
use the fixed bounded complex constructing R² N₀(V), with
fixed finite projective bimodule replacements where needed.
For example Γ is split of finite global dimension, so the
enveloping algebra has finite global dimension by tensoring
resolutions of simples. The complex then has projective left
terms given by fixed matrices and idempotents on sums of V.
For a direct formula one may instead use functorial free
Γ-covers and the projective second syzygy termwise.
All kernel and image sizes in any finite list of these
operations, including tops, are finite linear combinations
of matrix ranks over B, by writing the conditions as linear
equations and taking differences of solution dimensions.

Embed any such bounded projective complex on a sufficiently
long auxiliary line as in §5, including positions outside
the five of interest, and then restrict to the five positions.
Before minimizing, Hom dimensions from this restriction to
a fixed target are kernel sizes computed by finite linear
equations in the same way, transposing scalar matrices if
necessary. For each simple, the ranks of the differentials
on tops count the disks of its projective to subtract in
each degree. These disks contribute known Hom dimensions
on restriction, also when only one end remains. What is
left is the required X(V). Equivalently one may use the
calculation with minimal representatives in the
[profile transfer](2026-12-24-115155-the-dynamics-of-an-exact-tensor-operation-inside-syzygy-on-finite-pd-limits.md#2-a-map-forward-and-a-test-back).
This proves continuity and linearity, and positivity passes
to closures. Conversely H₀ on the line and the local module
coordinate read the matrix ranks of T²V by finite linear
equations in a quotient. Their dimensions are continuous
linear tests of d_X by the same calculation, or by writing
dimensions of kernels of matrices as Hom from presentations
and transposing with k-duality. This proves (2).

Finally [the extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md) preserves
all old maps, projectives and their radicals, and every
finite-pd module has first syzygy on the old algebra. This
gives all the stated assertions after the addition.
