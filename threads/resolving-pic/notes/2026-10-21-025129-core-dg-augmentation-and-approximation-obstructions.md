# Core dg augmentations and the obstruction to bounded retractions

Date: 2026-10-21T02:51:29+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent for the constructions and consequences below.
Not independently audited or owner-checked. The bounded-target vanishing
theorem is taken from the existing canonical note, with its original
provenance /root/ar_boundary. No self-injective or general Artin PIC
resolution is claimed.

## Setup and scope

Let `A` be a self-injective Artin algebra, and let

    S = stable mod A.

All modules are finite left modules unless an unbounded derived target
is explicitly indicated. Let `J` be a nonzero object of `S` such that

    Hom_S(J,J[r])=0                 for every r>0.

Thus `J` is a presilting stable object. The application is the stable
image of the nonprojective relative injective core of a complete
hereditary cotorsion pair `(C,V)` in finite modules.

The dg construction, the non-admissibility theorem, and the generator
tail statements have self-injective Artin scope. Identification with the
finite module heart uses the established finite-dimensional-over-a-field
scope of that theorem.

Write

    B = End_S(J).

This is a nonzero Artin algebra over the same commutative Artinian base.

## An augmentation exists without a formality hypothesis

Use the usual dg enhancement of `S` by complete projective resolutions.
Its dg Hom complexes have cohomology

    H^r RHom_S(X,Y) = Hom_S(X,Y[r]).

Let `E_0=RHom_S(J,J)`. Its positive cohomology vanishes. The good
nonpositive truncation

    E^r = E_0^r for r<0,
    E^0 = ker(d:E_0^0 -> E_0^1),
    E^r = 0 for r>0

is a dg subalgebra, and `E -> E_0` is a quasi-isomorphism.
There is a dg algebra augmentation

    E -> H^0(E)=B.

This augmentation is available whether or not `E` is formal.
No section `B -> E`, and no vanishing of negative cohomology, is used.

The enhancement and the augmentation give two exact functors:

    Psi_J(X) = RHom_S(J,X) tensor_E^L B
       : S -> D(Mod-B),

    Phi_J(X) = B tensor_E^L RHom_S(X,J)
       : S^op -> D(B-Mod).

The first dg Hom is a right `E`-module by precomposition, and the
second a left `E`-module by postcomposition. Restriction along
`E -> E_0` is understood. In both cases,

    Psi_J(J) = B,          Phi_J(J) = B.

Here `Mod-B` and `B-Mod` allow arbitrary modules. Boundedness or
finite-dimensionality of all the cohomology of these derived tensor
products is not being assumed.

Their restrictions to `thick_S(J)` take values in perfect complexes
over the corresponding side of `B`. Indeed, a perfect complex is
obtained from the regular module by finite cones, shifts and summands,
and both functors preserve those operations. In particular

    Psi_J : thick_S(J) -> K^b(proj-B)

is a nonzero exact functor. This also follows from dg Morita theory
and `per E -> per B`, but the elementary thick-closure argument
already proves the assertion needed here.

## The core-generated category cannot admit a retraction

**Theorem.** The nonzero triangulated subcategory `thick_S(J)` is
neither contravariantly finite nor covariantly finite in `S`.
Its inclusion has neither an exact right adjoint nor an exact left
adjoint.

To prove this, first recall why either approximation property would
give the corresponding adjoint for a thick subcategory `L` of a
Hom-finite Krull--Schmidt triangulated category.

For contravariant finiteness, choose a minimal right `L`-approximation
`L_X -> X` and complete it to a triangle. The triangulated Wakamatsu
lemma, using extension closure of `L`, puts the third term in
`L^perp`. Since `L` is closed under shifts, its Hom to that third
term and to its shift is zero. The map `L_X -> X` is consequently
a universal map from `L`, rather than merely an approximation:

    Hom(L',L_X) -> Hom(L',X)

is an isomorphism for every `L'` in `L`. These universal maps give
a right adjoint. The covariant argument is dual. Adjoints of
triangulated inclusions commute with shifts and are exact.

If the inclusion `thick_S(J) -> S` had either adjoint `R`, compose
it with the preceding augmentation functor and the usual inclusion:

    S -> thick_S(J) -> K^b(proj-B) -> D^b(mod-B).

This is an exact functor to a category with a bounded t-structure.
It sends `J` to `B`, since an adjoint composed with a fully faithful
inclusion is the identity on `thick_S(J)`.

The existing bounded-target vanishing theorem says that every such
functor from `stable mod A` is zero. This contradicts `B != 0`.
It proves the theorem.

The input is
[bounded targets and heart realizations](2026-10-21-005957-bounded-targets-and-heart-realizations.md),
first theorem, proved by /root/ar_boundary. Its proof uses only the
finite set of ambient simples, their composition series, and the
fact that every stable shift is again represented by a finite module.
It has the full self-injective Artin scope used here.

In particular `thick_S(J)` is a proper subcategory of `S`.
This is stronger than saying that a particular construction of an
adjoint is unavailable: either one-sided approximation property
for this triangulated subcategory is impossible if `J` is nonzero.

This statement concerns `thick_S(J)`. It does not contradict
approximation finiteness of the original resolving category `C`,
whose stable image is generally much larger than `thick_S(J)`
and need not be triangulated.

## What the augmentation does on the resolving category

Now suppose `(C,V)` is a complete hereditary cotorsion pair in finite
`A`-modules, with core `add T`, and let `J` be the stable image of
its nonprojective core summands.

For `X` in `C`, relative injectivity and dimension shifting give

    H^r RHom_S(X,J)=0              for r>0.

Since `E` is nonpositive, derived tensor with `B=H^0(E)` preserves
the upper cohomological bound zero. Moreover the usual connective
tensor formula gives

    Phi_J(X) belongs to D^{<=0}(B-Mod),
    H^0 Phi_J(X) = Hom_S(X,J).

For completeness, one can obtain these statements by taking a
semifree resolution of a nonpositive-cohomology `E`-module with
generators in nonpositive degrees. Tensoring with the discrete
module `B` preserves that upper bound. Alternatively, use the
triangle from the degree-minus-one truncation to the module and
its degree-zero cohomology: the first term still has upper bound
minus one after tensoring, while degree zero of the last tensor
product is

    B tensor_{H^0(E)} H^0(M)=H^0(M).

Over a field, the canonical finite-heart formula therefore gives

    H^0 Phi_J(X)
      = Hom_H(H^0(X),I),          I=H^0(J),

for every `X` in `C`.

Thus the desired degree-zero heart functor does have a genuine
derived extension on the ambient stable category, in this
contravariant form. The problem is its target: it is naturally
unbounded, rather than a bounded realization or retraction.

## The tails on finite extension generators are forced

Choose finite extension generators `G_C,G_V` of the two classes,
in the established sense

    C = add Filt(G_C),           V = add Filt(G_V).

The arguments below only need that every object of each class is
a summand of an object with a finite filtration by its specified
generator. They do not require a uniform bound on filtration length.

**Proposition.**

1. `Phi_J(G_C)` is bounded above by zero and is unbounded below.
2. `Phi_J(G_V)` is unbounded above.
3. If `G` is the sum of the ambient simple modules, then both
   `Phi_J(G)` and `Psi_J(G)` have nonzero cohomology in every
   integer degree.

For (1), the upper bound was just proved. If `Phi_J(G_C)` were
bounded below by some integer `a`, then extension closure of
`D^{>=a}` and preservation of summands would put every
`Phi_J(X)`, `X` in `C`, in `D^{>=a}`.

But `C` is resolving and contains the core, so it contains every
ambient syzygy of a representative of `J`. Stable syzygy is `[-1]`,
and the functor is contravariant. Hence

    Phi_J(Omega^n J)=Phi_J(J[-n])=B[n].

The object on the right has nonzero cohomology in degree `-n`.
These degrees have no common lower bound, giving the contradiction.

For (2), the coresolving class `V` contains every ambient cosyzygy
of the core, since `A` is self-injective. Thus

    Phi_J(Omega^{-n} J)=Phi_J(J[n])=B[-n].

If `Phi_J(G_V)` were bounded above, all objects built by the
specified extensions would have the same upper bound. The displayed
complexes have nonzero cohomology in degrees `n`, a contradiction.

For (3), fix an integer `q`. A stable shift of `J` is represented
by a finite module. Its image under either functor is a shift of
`B`, and one can choose the shift so that its degree-`q` cohomology
is nonzero. This finite module has a composition series by the
ambient simple modules. If degree-`q` cohomology of the image of
every ambient simple were zero, the long exact cohomology sequences
would make it zero for that module too. This is impossible.
At least one simple therefore contributes in degree `q`, and hence
the image of `G` has nonzero cohomology in that degree. This works
for every `q`, for both the covariant and contravariant functor.

These are statements about the actual derived base-change functors,
not just about the original stable Hom groups. Negative-degree
endomorphism information can be killed by the augmentation while
the all-degree tails at the ambient generator necessarily survive.

## Higher products and finite Nakayama orbits

There are two different steps that should not be conflated.

First, the dg augmentation `E -> H^0(E)` already exists. Higher
`A_infinity` products do not obstruct its existence. Consequently
they do not obstruct the two exact functors constructed above.

Second, a section in the opposite direction, a fully faithful
realization of the ordinary heart, or a finite retraction from the
whole stable category is substantially stronger. Nonzero negative
cohomology already prevents a realization sending the ordinary
regular module to `J` from being fully faithful: the ordinary
regular module has no nonzero shifted self-maps, whereas `J`
can have negative shifted self-maps. Even formality of the dg
algebra would not remove nonzero negative cohomology. And the
non-admissibility theorem above rules out either adjoint inclusion
of `thick_S(J)` even if those negative self-maps happen to vanish.

A finite Nakayama orbit of `J` provides equivalences between its
translated dg corners. It does not change the tail arguments:
the resolving and coresolving classes still contain all the
syzygies and cosyzygies used in the proof. If a power of Nakayama
preserves the whole pair, it transports these unbounded images
rather than making them bounded.

Using the direct sum of the Nakayama orbit of `J` does not silently
improve the augmentation. Its cross-extension groups need not
vanish in positive degrees. Therefore its dg endomorphism algebra
need not be nonpositive, even though every individual core corner
is nonpositive. An augmentation from that whole dg algebra to its
degree-zero cohomology is not supplied by the present argument.

Thus the precise missing transfer is not merely a choice of a
formal dg model. A nonzero core would force the bounded weight-type
functor on `thick_S(J)` to resist every finite adjoint extension to
the ambient stable category, and would force the available global
dg functors to have the unbounded tails described above.

## The separate higher-AR suggestion

Suppose additionally that `nu^m(C)=C`. The identity

    tau_A^m = Omega^{2m} nu^m

indeed gives `tau_A^m(C)` contained in `C`.

This does not supply an ordinary AR conflation in `C` with first
term `tau_A Z`: the intermediate objects `tau_A^i Z` for
`0<i<m` may still lie outside `C`. Splicing `m` ambient AR
conflations would require control of those objects and middle
terms. Nor is the usual higher AR translation the same expression:
its module formula is

    tau_d = DTr Omega^{d-1} = Omega^{d+1} nu,

with one Nakayama factor, rather than `nu^m`. No replacement for
the missing intermediate inclusions is constructed here.

## The approximation obstruction occurs at both finite generators

The preceding non-admissibility theorem can be strengthened to a
pointwise statement. Write `L=thick_S(J)`. For an arbitrary object
`X` of `S`,

    X has a right L-approximation
      iff RHom_S(J,X) is perfect as a right dg E-module;

    X has a left L-approximation
      iff RHom_S(X,J) is perfect as a left dg E-module.

To prove the first necessity, take a minimal right approximation
`L_X -> X`. The same triangulated Wakamatsu argument used above
makes it a universal morphism: the cone is in `L^perp`, and
shift closure gives

    Hom_S(L',L_X) = Hom_S(L',X)             for every L' in L.

In particular `RHom_S(J,L_X) -> RHom_S(J,X)` is a
quasi-isomorphism, with perfect source.

Conversely, derived Yoneda identifies `L` with `per E`. It also
gives, for `L'` in `L` and arbitrary `X`,

    Hom_S(L',X)
      = Hom_D(E)(RHom_S(J,L'),RHom_S(J,X)).

The formula holds for shifts of `J` and extends through cones and
summands in `L'`. A perfect module `RHom_S(J,X)` is represented by
some `L_X` in `L`; its representing isomorphism therefore lifts
to a map `L_X -> X`. Its cone is orthogonal to all shifts of `J`,
hence to `L`. Thus it is universal. The left criterion follows
by the same argument with the contravariant derived Yoneda functor.

In particular,

    right approximability of X implies Psi_J(X) is perfect over B;
    left approximability of X implies Phi_J(X) is perfect over B.

Boundedness of the augmented complex alone is not asserted
sufficient. The classes of right- and left-approximable objects
are thick, since the criteria describe inverse images of the
perfect dg modules under exact functors.

The finite extension generators have all four forced tails:

    Psi_J(G_C) is unbounded above,
    Phi_J(G_C) is unbounded below,
    Psi_J(G_V) is unbounded below,
    Phi_J(G_V) is unbounded above.

The two `Phi_J` statements were proved above. The `Psi_J`
statements follow in exactly the same way from

    Psi_J(J[-n])=B[-n],       Psi_J(J[n])=B[n].

The first source belongs to the stable image of `C`, the second
to that of `V`. Any common upper bound on `Psi_J(G_C)` would
propagate through its finite extensions to all of `C`, contrary
to the nonzero degree-`n` cohomology of `B[-n]`. The dual lower
bound argument applies to `Psi_J(G_V)`.

Moreover `Psi_J(G_V)` is bounded above by zero, because
`Ext_A^{>0}(J,G_V)=0` and tensor along the nonpositive
augmentation preserves that upper bound.

**Pointwise theorem.** If the stable core `J` is nonzero, neither
`G_C` nor `G_V` admits either a right or a left `thick_S(J)`-
approximation.

Indeed a right approximation would make its `Psi_J` image
perfect, contradicting the corresponding tail. A left approximation
would make its `Phi_J` image perfect, contradicting the other tail.
The earlier all-degree computation also gives both failures for
the ambient simple generator `G`, without identifying which
individual simple fails.

This theorem retains self-injective Artin scope and does not use
the finite-heart theorem or a Nakayama-periodicity hypothesis.

## Finite core correction preserves an explicit obstruction

For `V_0` in `V`, a special right `C`-approximation has the form

    0 -> V_1 -> T_0 -> V_0 -> 0,

with `V_1` in `V` and `T_0` in the core: the middle term belongs
to `C`, and extension closure also puts it in `V`. Repetition
gives `0 -> V_{n+1} -> T_n -> V_n -> 0`.

Similarly, enough relative injectives give core coresolutions

    0 -> C_n -> T_n -> C_{n+1} -> 0

for `C_0` in `C`. Their finite truncations produce objects in
`L` and maps in the desired direction. The remaining tail would
have to be orthogonal to every shift of `J`, in the appropriate
variable, to give a universal thick-core approximation. The
hereditary pair supplies only positive Ext vanishing.

Applying the augmentation functors gives triangles

    Psi_J(V_{n+1}) -> Psi_J(T_n) -> Psi_J(V_n)
       -> Psi_J(V_{n+1})[1],

    Phi_J(C_{n+1}) -> Phi_J(T_n) -> Phi_J(C_n)
       -> Phi_J(C_{n+1})[1].

The middle terms are finite projective `B`-modules concentrated
in degree zero. Ambient projective summands of `T_n` have vanished
in the stable category. Therefore, for `q<=-1`,

    H^q Psi_J(V_{n+1}) = H^{q-1} Psi_J(V_n),
    H^q Phi_J(C_{n+1}) = H^{q-1} Phi_J(C_n).

Starting from `V_0=G_V`, every `Psi_J(V_n)` thus retains an
unbounded negative tail. Starting from `C_0=G_C`, every
`Phi_J(C_n)` retains an unbounded negative tail. No finite stage
of either correction tower can make its remainder invisible to
the derived Yoneda functor. These conclusions hold for every
choice of the displayed core approximations.

There is also an elementary orientation obstruction to composing
the two types of approximation. A special precover `C_X -> X`
and a core inflation `C_X -> T_0` give two maps with the same
source. If the latter has cokernel `C_1`, extending the first
map to `T_0 -> X` requires its obstruction in
`Ext_A^1(C_1,X)` to vanish. This is guaranteed when `X` belongs
to `V`, recovering the core precovers just considered. Even there,
the negative-tail calculation prevents their finite iteration
from yielding a thick-core approximation at `G_V`.

Thus finite extension generation does not finish the proposed
transfer by reducing it to successful approximations of finitely
many generators: those very generators fail both approximation
tests whenever the stable core is nonzero.

## Outcome

The new concrete statements are the dg augmentation functors,
their forced tails after base change, and the impossibility of
either one-sided approximation property for `thick_S(J)` when
`J` is a nonzero presilting stable object. For a complete pair,
both one-sided approximations already fail at each of its two
finite extension generators. The natural finite core correction
towers preserve explicit unbounded tails.

They sharpen the obstruction to a bounded retraction but do not
produce one. Finite Nakayama orbits, finite extension generators,
and the ordinary degree-zero heart algebra have not removed that
obstruction. Resolving PIC remains open in the stated campaign.

## Canonical implications

Claim 17 gains the non-approximability of thick(J) for every nonzero
presilting stable object over a self-injective Artin algebra. For the
core of a finite complete pair, both one-sided approximations already
fail at each finite extension generator. The augmented dg functors
exist but retain unbounded tails; they do not give a bounded retraction.
