# Every reversible counter runs on the Gorenstein-projectives of a finite-dimensional algebra

Date: 2027-01-01T09:25:04+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The theorem

Take a [total reversible counter system](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md)
with permutation T on configurations x, c registers
and size s(x)=∏(1+x_i). Over every field k there are
a split basic finite-dimensional algebra R, a number
h≥1 and finite left modules M_x with

    Ωʰ M_x ≅ M_{T x}.                                                  (1)

They are absolutely indecomposable nonprojective
**Gorenstein-projectives** and

    dim M_x ≍ s(x)⁶,          β_{jh+i}(M_x) ≍ s(T^j x)⁶                  (2)

for j≥0, 0≤i<h. Here ≍ means two inequalities up to
positive constants independent of x,j,i. We count
indecomposable projectives with multiplicity in the Betti
numbers. All the minimal complete resolutions have polynomial
growth in both directions with an exponent independent
of the configuration.

The modules at different configurations are orthogonal
in stable degree zero. In the singularity category,
**no shift** identifies two marks on different orbits.
On a nonperiodic orbit every mark has vanishing self-Ext
in all sufficiently high degrees, with a common cutoff.
The stable endomorphism algebras have uniformly bounded
dimensions, are local and have residue field k.

For each fixed prime field and system the data R,h
are fixed and x↦M_x is computable over that field.
Extension of scalars to k preserves the conclusions.
The initial choice of finite lifts is existential,
so this is not a small explicit multiplication table.

**Consequences.** Over one fixed algebra of this kind,
periodicity of an input finite Gorenstein-projective
is Σ⁰₁-complete, already on a computable family of
absolutely indecomposable modules as above. On this
family the following tests have the same answer.

* Are the Betti numbers bounded?
* Does the module have infinitely many nonzero
  self-extensions?
* Is some self-extension nonzero beyond the common
  cutoff for the nonperiodic case?

In the negative case the Betti numbers are bounded below
by a positive multiple of (j+1)¹² at **every** resolution
degree j. Over a second fixed algebra there is one fixed
indecomposable Gorenstein-projective N such that membership
of a given indecomposable Gorenstein-projective in its
syzygy orbit is Σ⁰₁-complete. This holds for the two-sided
orbit and for the forward orbit alone. These assertions
use prime-field matrices as input and are uniform across
extensions of the specified prime field.

## 2. Product and successor

Use [the two-sided counter operations](2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md),
proved/agent. Take the tensor product of c copies of
the finite directed dg category there and one copy
of that product at each control state. Write B for
the product algebra of all states. The mark E_x
at a configuration is the exterior tensor of the
corresponding marks supported at its state.

Take the sum over rules of the corresponding exterior
tensor functors, from source to target state. Denote
the sum by F. Both it and its left adjoint G have
perfect bimodules. Exactly one summand acts nontrivially
on each E_x and exactly one adjoint summand acts
nontrivially on each E_{T x}, the matching one. Thus

    F E_x ≅ E_{T x},       G F E_x → E_x  invertible.                  (3)

The second map is the counit because on the matching
summand it is the exterior product of the counits,
and all other terms vanish. In particular applying F
to maps out of E_x into **any** target is an isomorphism
onto maps from F E_x to the transformed target, by
adjunction. The marks are mutually orthogonal in all
degrees. The graded self-maps have bounded dimension
and are supported in degrees [−w,w] for a common w.
They are tensor products of augmented algebras with
nilpotent augmentation ideals and quotient k, so even
the possibly enlarged degree-zero parts are split local.
The total cohomology dimensions are ≍s(x)⁶ in a fixed
range.

Use the [simultaneous line realization](../../auslander-reiten-counterexample/notes/2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md)
of the ARC thread (proved/agent). Shift the vertex projectives
to meet its positivity hypothesis. Choose d so large that
F[d] meets the cell hypothesis there and h=d+1>2w+1.
This gives an ordinary split basic directed algebra Γ
of finite global dimension, an ordinary bimodule L and
a fully faithful I on perfects with right adjoint J,
satisfying for U=L⊗ᴸ_Γ−

    U I ≅ I F[d],          J U ≅ F[d] J

with compatibility on maps as proved there. Write
X_x=I E_x. Therefore

    V X_x ≅ X_{T x}[h],       V=U[1],                                 (4)

and maps out of X_x to arbitrary bounded finite
Γ-complexes are preserved bijectively by V. Indeed
the two comparisons and I⊣J turn this into (3).

All X_x have Γ-projective models in a common range
with total term dimensions O(s(x)⁶). To see this,
use the finite directed bar resolution on the fixed
graded category applied to the explicit marks. Each
term uses finitely many fixed coefficient spaces and
one vertex space of the mark. Its graded size is
O(s(x)⁶) by the construction and the fixed auxiliary.
The shifts and the realization send each cell to
a fixed bounded projective complex. Conversely the
total homology dimension of X_x is at least a fixed
positive multiple of s(x)⁶. Apply J, which recovers
E_x and uses a fixed bounded complex of right
projectives, and bound the result on each cohomology
module before using truncation triangles.

## 3. The ordinary modules and complete resolutions

Put R=Γ⋉L and inflate all the X_x to R, retaining
their notation. We give the details for the uniform
high syzygy used in the theorem. Recall the
[square-zero map calculation](../../auslander-reiten-counterexample/notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md),
§3, proved/agent. For an inflated pair, maps in the
bounded derived category are

    Hom_R(X,Y[t]) = ⊕_{j≥0} Hom_Γ(V^j X,Y[t]).                         (5)

The notation in (5) denotes derived morphisms. The
connecting map Y→VY from the ideal triangle shifts
the index by one and applies V. These facts follow
by resolving the source with the square-zero bar
terms induced from V^j X. Only the internal
differentials survive mapping into an inflation.

In particular RHom_R(X_x,R) has cohomology in a
uniform bounded range. Apply (5) to L→R→Γ→VΓ.
By the map assertion after (4) the connecting map
identifies every summand with the next. The only
remaining term is the index-zero contribution
RHom_Γ(X_x,L), uniformly bounded as in §2.

Let P_x be a bounded-above minimal projective
resolution over R of X_x. For one sufficiently
large fixed b take

    M_x=coker(P_x^{−b−1} → P_x^{−b}).

Choose b beyond the cohomology range of X_x and of
the regular dual just computed, allowing two further
degrees on either side. Then Ext_R^{>0}(M_x,R)=0
by the resolution tail.

There are no projective summands of M_x. In fact
M_x embeds in the radical of P_x^{−b+1} and the
next cokernel has the same positive Ext vanishing.
A projection onto a projective summand would extend
across this embedding, which minimality precludes.

The connecting map

    X_x → V X_x ≅ X_{T x}[h]

has cone (R⊗ᴸ_Γ X_x)[1], with projective range
bounded independently of x. Lift to minimal projective
resolutions and reduce modulo the radical of R. In all
sufficiently low degrees this is an isomorphism term
by term since the reduced differentials vanish and
the cone has no homology there. Hence the chain map
is already termwise an isomorphism there. Enlarging b
once, take cokernels in degree −b−h to obtain (1).

Since T is a permutation, each M_x occurs arbitrarily
far along such a resolution. Splice h-step segments
over the entire two-sided orbit using (1). This gives
an exact complex of projectives, minimal since all
the attaching syzygies are in the radical. All cycles
are syzygies of the M_x and have positive Ext vanishing
into R. The dual complex is therefore exact. This
proves Gorenstein-projectivity without a finiteness
assumption on either regular injective dimension.

## 4. Maps and indecomposability

In the singularity category the objects X_x and
M_x[b] agree by truncation. By the same square-zero
calculation the maps from X_x to X_y[t] there are

    colim_r ⊕_{j≥0} Hom_Γ(V^j X_x, V^r X_y[t]),                        (6)

with indices (j,r) shifting to (j+1,r+1) under V.
Indeed X_y→V^r X_y has perfect cone and maps from
any fixed perfect source to V^r X_y vanish for large r
in any fixed degree by (4), so these maps suffice for
the quotient formula. For a fixed difference j−r
the system is constant up to isomorphism by §2.
Its terms vanish unless

    T^j x=T^r y,             |t+(r−j)h|≤w.

In degree zero only j=r can contribute, and then
only for x=y. The endomorphism algebra identifies
via ordinary inflation with End(E_x), since the
diagonal summand in (5) at j=r=0 maps isomorphically
onto (6). Hence it is nonzero split local of uniformly
bounded dimension. For a nonperiodic x there are
no self-maps for |t|>w.

For Gorenstein-projectives, stable maps and positive
extensions agree with the corresponding singular maps
by the syzygy formula, since syzygy is an equivalence
on their stable category. This also follows by shifting
along the complete resolutions. The nonzero local
endomorphism algebra and absence of projective summands
therefore give indecomposability, also after base change.
This proves all the map assertions.

## 5. Size

Write S=R/rad R=Γ/rad Γ. By (5),

    β_i(M_x)=∑_{j≥0} dim Hom_Γ(X_{T^j x}, S[b+i−jh])                    (7)

for i≥0, using minimality in the tail and splitness.
For i in a fixed finite interval this uses only
bounded j, by the common projective range. Each term
is O(s(x)⁶), since a single step changes s by a factor
between 2^{−c} and 2^c.

Conversely the sum over all degrees of the dimensions
of Hom_Γ(X_y,S[t]) is at least a constant times s(y)⁶.
This sum counts the projective summands of a minimal
bounded model, whose total dimension is at least the
total homology dimension. Fix j so large that every
possibly nonzero degree t for y=T^j x occurs at
i=t+jh−b≥0. Thus a **bounded** initial sum on the
left of (7) is at least a positive constant times
s(x)⁶. Since β_{i+1}≤(dim R) β_i, this gives the
matching lower bound for β₀ and hence for dim M_x.
For 0<i<h use the lower bound at h from (1) and
the same Betti inequality backwards over h−i steps.
This proves (2) by iteration, and applies in both
directions to the spliced complete resolutions.
The polynomial upper bound follows from the last
estimate in the reversible counter theorem.

## 6. Effectivity and the two decisions

Over each prime field all the fixed finite complexes
and actions can be included in one finite program.
Given x, the marks are obtained by the cycle matrices,
tensor products and the fixed functors. Finite directed
resolutions and minimal resolutions through a fixed
cut use only finite linear algebra with the given
split projectives (split off invertible differential
entries on like projectives). Formation of these
resolutions and of the cokernels commutes with field
extension since the split radical does. Thus the
only nonuniform constants here concern the fixed
algebra and functors, independent of the configurations.

Use the periodic system of the reversible counter theorem.
On q_n with n∈W this gives a genuinely periodic module
by (1), with infinitely many nonzero self-extensions
since the stable identity survives. Outside W use
§§4–5 and the two growing clocks. For orbit membership
use its first system and N=M_{q₀}. On W use (1), while
outside W even stable shift equivalence is impossible
by §4. In fact (2) gives the stronger distinction

    liminf_{i→∞} β_i(N)/(1+i)¹² = 0,                                  (8)
    liminf_{i→∞} β_i(M_{q_n})/(1+i)¹² > 0        if n∉W.

Use the successive checkpoint times for the first
assertion. All the lower bounds are uniform in the
resolution degree, with constants allowed to depend
on the input module.

For the matching semidecisions compute syzygies and test
isomorphism. For the two-sided orbit one can also test
forward syzygies of the input against N. Minimal syzygies
of nonprojective indecomposable Gorenstein-projectives
have no projective summands by the same splitting
argument as in §3, so this detects stable isomorphism
as well. Isomorphism of prime-field modules does not
change on extension. Indeed an invertible intertwiner
over an extension makes a determinant polynomial on
the original solution space nonzero. It then has a
nonzero value over a finite extension of the prime
field, where restriction of scalars gives isomorphic
equal multiples of the original modules. Cancel by
Krull–Schmidt. These arguments prove the stated
completeness assertions, with the promised inputs
throughout.
