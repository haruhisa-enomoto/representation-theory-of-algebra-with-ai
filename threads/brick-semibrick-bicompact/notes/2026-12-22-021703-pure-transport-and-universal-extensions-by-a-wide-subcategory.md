# Pure transport and universal extensions by a wide subcategory

Date: 2026-12-22T02:17:03+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field k. Fix a maximal proper wide
interval I=[u,s] of corank at least two, W=s∩u^⊥ and t∈I.
For t we use Gen t and t^⊥ in all modules, the large HRS heart
H_t and the localization

    q_t : H_t → Q_I = Ind(h_t/S_I(t))

of the [simple lifting theorem](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
Write B_s(t) for the [category with pure subquotients](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md).
Its objects M are modules with M[1] in H_t, every heart
subquotient a shift with all the induced sequences pure in
Mod A, and all simple subquotients the shifts of infinite
almost torsion modules with finite annihilator s.

## Equivalence

For t varying in I, the categories B_s(t) are canonically
equivalent. More precisely M↦q_t(M[1]) identifies them with
the **same** full subcategory of Q_I, closed under all its
subobjects and quotients. On modules the exact equivalences
are as follows.

* From s to t take the Gen R_t radical, where
  R_t={}^⊥(W∩t^⊥)∩mod A.
* From t to s take the universal extension G(M) of M by
  Ind W. It is characterized by an exact sequence

      0 → M → G(M) → D(M) → 0,    D(M)∈Ind W,

  such that the boundary is a natural isomorphism

      Hom_A(Y,D(M)) → Ext¹_A(Y,M)        for all Y∈Ind W.      (1)

Thus the [transport of the simple types](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
is the restriction of an equivalence on a hereditary
Grothendieck category. It carries arbitrary pure filtrations
by the simples to such filtrations. For a fixed object the
two displayed functors use ordinary radicals and extensions
only.

## Subobjects modulo a Serre subcategory

We use two observations for an exact localization q with
kernel L. An object with no nonzero subquotient in L has
exactly the same subobjects as its image. Indeed subobjects
lift, and for two lifts their quotients by their intersection
are killed. Hom between two such objects is unchanged by the
fraction description. Also, if qU=qV as subobjects of qX,
it is enough that U have no nonzero quotient in L and X/U
have no nonzero subobject in L to deduce U=V. Certainly
U/(U∩V) and then V/U are killed.

By the simple lifting theorem every M[1] in our shifted
category has no nonzero subquotient in ker q_t. Indeed
every nonzero subquotient has a simple subquotient and the
simple types in the definition all survive. Thus q_t is
fully faithful on this category with subquotient-closed image.

Here is a convenient form of the second observation. Suppose
we have assigned an object Z(M) in another heart with the
same localization to each M in the category. Suppose the
assignment is exact, intertwines the two quotient functors,
and Z(M) has neither a nonzero subobject nor a nonzero quotient
in the new kernel. Every subobject of Z(M) is then obtained
from the original category. In fact take its image under the
quotient, lift to a subobject of M, and use exactness and the
second observation to identify the two lifts. All subquotients
are consequently obtained, with all inclusions, quotients
and induced exact sequences.

## The radical functor

Write ρ for the Gen R_t radical. This sends pure short exact
sequences to pure short exact sequences. In fact it commutes
with filtered colimits. It is the sum of the images from
members of R_t, which are finitely presented. Equivalently
the radical in a colimit is the colimit of the radicals by
exactness of filtered colimits, closure of the torsion class
and the finite tests on the free side. Pure sequences are
filtered colimits of split ones and ρ is additive.

Take N∈B_s(s). Then N∈s^⊥. We claim N/ρN∈Gen s.
Let F be the s-free quotient of N/ρN and L the kernel of
N→F. We have L∈s^⊥ by inclusion and F∈s^⊥ by construction.
Consequently L⊆N is a heart subobject after shifting at s,
hence pure. Every map from a finite member of R_t to F lifts
to N and is zero after composition to F, since it lands in
ρN. But F∈B_s(s) and every simple in that group receives a
nonzero map from some finite member of R_t by the
[noncontainment argument (1)](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
If F≠0, lift through a simple subquotient of F by purity,
a contradiction. Thus N/ρN∈Gen s.
Also N/ρN∈t^⊥ since t⊆R_t, so N/ρN∈Ind W.

The sequence ρN⊆N gives a shifted subobject in H_t whose
quotient is killed by q_t. Moreover q_t(N[1]) identifies
with q_s(N[1]) by taking the shifts of the finite submodules
in s^⊥ and passing to the colimit. We have

    Hom_{H_t}(Ind S_I(t),N[1]) = 0,
    Hom_{H_t}((ρN)[1],Ind S_I(t)) = 0.                         (2)

For the first vanishing, maps from shifts of objects of W
vanish by N∈s^⊥. For T∈W∩t it suffices that Ext¹_A(T,N)=0.
This holds since T lies in the kernel at s and N[1] has no
kernel subquotient there. These two shapes generate the
small Serre category by extensions and we can take colimits
of sources. The second vanishing follows from generation by
R_t and the two shapes in the kernel at t, exactly as in
the simple lifting theorem.

Apply the subobject observation to Z(N)=(ρN)[1]. Exactness
on the given category follows from preservation of pure
sequences. All the induced short exact sequences are pure
and all subquotients shifted. Simple types go to the prescribed
ones by simple lifting. Thus ρN belongs to B_s(t).

## The universal extension

The following construction works on the entire class s^⊥.
For M there, the contravariant k-linear functor

    Y ↦ Ext¹_A(Y,M)       on W

is left exact since Hom_A(W,M)=0. It is represented on W by
an object D(M) of Ind W. One can either use the left-exact
description of Ind, or evaluate on a projective generator
of the finite algebra model and use finite presentations
to recover the functor. The same formula holds on Ind W.
Indeed every object there is the directed union of its finite
W-submodules. Extensions restrict to a compatible system on
them. Conversely representatives on the finite pieces with
compatible classes have unique transition maps over inclusions
fixing M, since the relevant Hom spaces to M vanish. Thus
they glue by filtered colimits, with uniqueness for the same
reason. This proves representability on the whole category.

Take the extension corresponding to the identity of D(M).
The construction is functorial by naturality and the uniqueness
just noted. The long exact sequence gives

    Hom_A(Ind W,G(M)) = Ext¹_A(Ind W,G(M)) = 0.                (3)

For the Ext assertion the induced map to Ext¹_A(Y,D(M))
is injective by (1). In any extension of Y by G(M) the
middle term modulo M belongs to Ind W, by extension closure.
The identity of D(M) extends to a retraction from that
middle term modulo M, by applying (1) to the extension by M.
Thus the image in Ext¹_A(Y,D(M)) is zero. Here extension
closure of Ind W follows also from Ind W=(Gen s)∩u^⊥.
We have G(M)∈u^⊥ by extensions. It belongs to s^⊥ by (3)
and the ordinary u-decompositions in s.

Both D and G commute with filtered colimits on s^⊥. For D
test by the finite projective generator of W, using ordinary
Ext¹ from a finite module. For G use the defining exact
sequences. In particular G preserves pure short exact sequences
in s^⊥. For detail, such sequences are filtered colimits of
finite split sequences **in that class**. For a pure sequence
M′→M→M″ take finite submodules U⊆M′, V⊆M″ and a lift
V→M of the inclusion. The corresponding split sequence has
middle term the sum of U and the lifted V inside M. These
sequences are directed by inclusion. On enlarging V, choose
a new lift and add the differences on the earlier finite
submodules to U. The unions give the original sequence.
Additivity and commutation with these colimits prove purity
after applying G.

Now M∈B_s(t) belongs to s^⊥ by the finite submodule test.
We have D(M)∈t^⊥. Indeed (1) gives zero Hom from each
T∈t∩W because T lies in ker q_t and M[1] has no subquotient
there. This tests t^⊥ in Ind W by restriction to finite
W-submodules. Thus M[1]⊆G(M)[1] in H_t with quotient killed
by q_t. At s the shifted G(M) has neither subobjects nor
quotients in the kernel, by (3) and the fact that this kernel
is Ind W in degree zero. Its image under q_s again agrees with
q_t(M[1]). The subobject observation and preservation of pure
exactness show that G(M) belongs to B_s(s).

The two full images in Q_I now coincide. Full faithfulness
proves that the functors are quasi-inverse, with all the
stated subquotient and exactness properties.
