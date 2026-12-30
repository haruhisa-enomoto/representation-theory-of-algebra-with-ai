# The two one-sided algebras have the same tilted heart at the cut

Date: 2026-12-29T15:53:17+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation and hypotheses of the [preceding note on the
faithful algebras C,C′](2026-12-29-150802-the-faithful-algebras-of-two-successive-lower-chambers.md) of two successive lower chambers. Thus
b=1−e retains the unchanged vertices, T is the changed simple in
the old algebra, and

    S={z : bCz⊂C},         S′={z′ : z′C′b⊂C′}

in the respective germs on the common long labels. We give the
derived equivalence directly for these one-sided algebras, which
may have larger rank than C and C′. For the simple-object count
we adapt the [one-sided rank argument](2026-12-13-070112-extra-rank-and-projective-objects-at-a-one-sided-enlargement.md)
to the single simple T. Here d=Filt T need not be a classical
tilting chamber. Use t,f and θ for the cut and separator in the
old faithful model C, and t′,f′ for their transforms over C′.

## The tilted algebra

The two algebras S,S′ are determined inside the respective simple
targets. For S, the column u:eC→V of the preceding note has a
left inverse over the simple target F of C. Indeed the dual
approximation in left projectives has cokernel supported on T
and becomes a split epimorphism on inducing to F. As uz has
entries in C for z∈eS, this puts S in F. In particular S/C is
the largest submodule of F/C supported at T. The opposite
argument applies to S′.

Use the same column over S. It is monic on eS by its left inverse
over F, and is a left add(bS)-approximation by bS=bC. Hence

    P_S=bS⊕Y_S,         Y_S=coker(u:eS→V⊗_C S)

is classical right tilting as before, and

    End_(Sᵒᵖ)(P_S) = S′.                                      (1)

Indeed on the long labels X its tensor functor is the prescribed
change to X′. The unchanged corner is bCb. A map Y_S→bS gives
a map from the unchanged projectives killing u. Conversely any
element of bS′e supplies exactly such a map by composing with π
on the label spaces, as in the preceding note. A map bS→Y_S
is given by a column into V⊗S. Its evaluations on the labels
are precisely eC′b=eS′b. If the evaluations vanish, the column
is u z for z∈eSb as in the proof for Jb, so gives the zero map
over S. Finally an endomorphism of Y_S lifts to a matrix v on
V⊗S. It belongs to K of the preceding note, and conversely
each v∈K preserves u(eS) because vu=uα(v) with α(v)∈eSe.
It induces zero on Y_S if and only if β(v)=0. For the backward
implication use the expression v=u z on the tail with a row
of entries in eSb. Surjectivity of β gives the last corner
and proves (1).

In particular mod S′ is the backward tilt of mod S at the
Serre subcategory of modules supported on e. This follows from
the same kernel and cokernel tests for P_S⊗ᴸ− as before.

## One common algebra on the changed vertices

With the same K,α,β one has algebra isomorphisms

    eSe / eSbSe ≅ K/(ker α+ker β) ≅ eS′e / eS′bS′e.

Indeed α(ker β)=eSbCe=eSbSe and β(ker α)=eC′bS′e=eS′bS′e.
For the latter equality, when vu=0 the map v factors through
Y_S, so β(v) factors through unchanged summands. Conversely
lift the last map of any product through unchanged summands to
V⊗S, and precompose the first with π to get such a v. Equivalently
the Serre subcategories at e correspond by the shift [−1].

## The common cut

Write t_S,f_S for the inverse images of t,f under restriction to C.
They form a torsion pair since S/C has left support only at T.
Indeed for a C-quotient X→Z in f of an S-module, its kernel L
is S-stable by vanishing of the defect (S/C)⊗_C L→Z. Thus the
whole C torsion sequence is also an S sequence. In particular
the transported separator is strict. Use the opposite assertion
for S′ over C′.

The heart h_S=f_S[1]∗t_S agrees under (1) with
h_(S′)=f′_(S′)[1]∗t′_(S′). To see this, the tilt at the Serre
category on e restricts to the corresponding change of heart
over C, in the following precise sense. The objects of mod S′
inside the derived category of S are those with degree zero
cohomology having no submodule supported on e, degree one
cohomology supported on e, and no other cohomology. The first
condition may be checked over C. A C-submodule supported on e
generates an S-submodule still supported on e, by bS=bC.
These are exactly the two tests for the tilt of C at T.
The resulting C′-action is the prescribed one because the
right approximation on C uses u and the map of algebras
C′⊂S′ is induced by the same lifts. More explicitly, the lifts
from Λ′ implement this action on P_S by extension of scalars,
and it factors through C′ by the faithfulness of the evaluations
in (1). In the tilted category, t′_(S′) consists of the unshifted
members of t_S with no submodule supported on e, and f′_(S′)
of extensions in f_S∗(Filt_S e)[−1], with Filt_S e denoting
the stated Serre category. This gives the equality of hearts.

## Which simples are invisible

Call a simple S-module supported on e invisible when it receives
no map from any sufficiently long positive label. Precisely the
invisible simples are the simple objects of h_S. Furthermore,
among the simples supported on e **exactly one is not invisible**.

First all negative relative simples over S remain negative
relative simples over C by the f-quotient test. Conversely
sufficiently long negative C-labels are relative simples over S.
A fixed negative S-label embeds into every sufficiently long
negative label. Indeed every C-map into a module with no submodule
supported on e is S-linear, by the same defect argument.

A positive S-label not supported on e has no C-submodule
supported on e by bS=bC. It is a positive C-label. In fact take
a shortest nonzero C-submodule in t. This positive C-label is
a quotient of every sufficiently long positive label over C.
Its inclusion therefore has S-stable image by the preceding
linearity test on the composite maps, so gives the whole module.
A positive S-label supported on e is an ordinary S-simple since
every submodule there is in t_S. Also every sufficiently long
positive C-label is positive over S. Thus the two lists of
relative simples over S agree with the original lists on the
tails, with unique actions by the linearity tests.

Every simple in h_S is a positive relative simple or a shifted
negative relative simple, by its two cohomologies followed by
testing submodules or quotients of the appropriate sign. The
negative case is excluded by a proper embedding into a long
negative label with cokernel in t_S. The positive case away
from e is excluded by a proper surjection from a long positive
label with kernel in f_S. Both use the fixed-label tests just
proved. The same surjection excludes any non-invisible simple
supported on e.

For the converse suppose X is a simple S-module supported on
e with a proper nonzero subobject Y in h_S. Then Y lies in t_S
and the ordinary map Y→X is epic with nonzero kernel in f_S.
The module Y has no nonzero submodule supported on e, since
the map would have to be injective on this submodule and would
then split the surjection. Take a shortest nonzero t_S-submodule
P of Y. Its map to X is nonzero and P is a positive C-label by
the preceding argument. Precomposing from long positive labels
shows that X is not invisible.

Write ℓ for the number of simple S-modules supported on e and
r for the number of invisible ones. Then rank S=n−1+ℓ. Indeed
bS=bC preserves the unchanged primitive right projectives and
their distinctness. Any sufficiently late signed tail spans a
subgroup H in K₀(h_S) identifying integrally with K₀(mod C)
by restriction. For this use S contained in a genuine finite stage
of the simple target of C, then apply tail generation and the
isomorphism on composition lattices of that stage.

The signed tail and the invisible simples together filter every
object in h_S. Here and below a negative member of the tail is
shifted by one. For a shorter negative label use its embedding
into a long negative label as above. In h_S this gives the long
shifted label and the positive constituents of the cokernel.
For a shorter positive label outside the invisible list use the
surjection from a long positive label and then the shifted
negative constituents of its kernel. In each case all constituents
other than the label used from the tail have strictly smaller
absolute weight than the original label. The labels outside
the tail have only finitely many such weights. This proves
termination.

Each invisible simple gives an additive multiplicity on h_S,
defined as the maximum number of its occurrences in finite
subobject chains. This is bounded by the weight divided by its
positive weight, and the intersection and image argument gives
additivity as in the one-sided rank calculation. All these
multiplicities vanish on a sufficiently late tail by the same
weight bound. They are independent by evaluation on the invisible
simples. Thus K₀(h_S) is the direct sum of H and the free group
on the invisible simples, proving n+r=n−1+ℓ as desired.

## An integral restriction at the changed vertex

Write X₀ for the sole visible simple on e and X₁,…,X_r for the
invisible ones. Let a_i be the multiplicity of X_i in X₀ in
the heart h_S, and m_i the ordinary k-dimension of X_i. Then

    m₀−Σ_{i≥1} a_i m_i=1.

Indeed lift the ordinary class of T to H by the lattice
isomorphism. This lift has zero coefficients on all unchanged
vertices, by applying b. Writing c for the coefficient at X₀,
the vanishing of the r multiplicities forces the coefficient of
each X_i to be −c a_i. Restrict to C and compare the coefficient
of T. This gives c(m₀−Σ a_i m_i)=1. Moreover θ[X₀]=m₀ θ[T]
is at least Σ a_i θ[X_i]=Σ a_i m_i θ[T] by additivity and
positivity in h_S. This determines the sign. The same X_i and multiplicities
occur on the other side after shifting by −1 and using the
common cut, with visibility there tested by maps from the
corresponding simple into the long negatives.

## Allocation of the approximation terms

Write V_j=e_j C for each unchanged right projective and let c_j
be its multiplicity in the old approximation V⊗C. In S denote
by P_i the indecomposable right projective dual to the vertex of
X_i, including i=0. For each i let c_ij be the multiplicity of
V_j⊗S in the target of the minimal left add(bS)-approximation of
P_i. Then

    Σ_i m_i c_ij ≤ c_j,            Σ_j c_ij>0 for every i.

Indeed eS is the sum of m_i copies of each P_i and possibly
copies of unchanged projectives. The approximation u over S is
monic and minimal approximations split off from it. This gives
both assertions since minimal approximations are additive.
In particular if all the c_j are at most one, each m_i is one,
the nonempty supports of the c_ij are disjoint, and

    a_i=0 for all i≥1.

The last test uses only the integral restriction just proved.
No bound on individual multiplicities was assumed for the
description of the common cut.

## A necessary weight comparison for extra rank

For every invisible X_i there is a negative ordinary simple Z
over C and a positive ordinary simple Z′ over C′ satisfying

    −θ[Z] > m_i θ[T],              θ[Z′] > m_i θ[T].

Indeed the multiplicity function of X_i vanishes on the whole
tail but takes value one on X_i. Each sufficiently long label
is faithful over S after passage to a containing genuine finite
stage. Thus the function must take a negative value on some
ordinary S-simple Y. This is necessarily on the negative side
since every simple lies on one of the two sides. It is supported
away from e in the sense that bY≠0. Its restriction to C has
composition class [Z]+l[T] for one unchanged simple Z and l≥0,
by bS=bC. As Y[1] has multiplicity at least one of X_i in h_S,
one has −θ[Y]>m_i θ[T]. The strict inequality holds since the
filtration also has a signed tail constituent, as is seen on
applying b to the composition class. This proves the inequality and the
negative sign of Z. The second follows on the opposite side
from the common cut. In particular a largest weight at
the changed vertex against either opposite list excludes extra
rank at both one-sided algebras.

For example suppose T is the only positive ordinary simple in
the old algebra. Write [Z′_j]=[Z_j]+c_j[T] for the simple
change in the two adjacent basic hearts. This is the dual of
the projective replacement used above. Since every Z_j is
negative, each positive Z′_j then has θ[Z′_j]<c_j θ[T].
Thus any invisible X_i forces some c_j>m_i. In particular if
the approximation has multiplicities at most one, there is no
extra rank.

## A weight killing exactly the invisible simples

Write w_i for the additive multiplicities on the common cut
and put

    θ* = θ − θ[T] Σ_{i≥1} m_i w_i.

On every object of h_S the value of θ* is nonnegative. It is
zero exactly on objects filtered by the invisible simples, by
the filtration with a sufficiently late tail and the positivity
of θ on those signed constituents. In particular θ* vanishes on
the invisible X_i while θ*[X₀]=θ[T]. On every simple with
bY≠0 in either finite heart it has the same strict sign as θ,
by applying b to its class.

Let Y_j and Y′_j be the two corresponding unchanged-vertex
simples over S and S′. Then

    θ*[Y′_j] = θ*[Y_j] + c_0j θ[T].

Indeed in classes [Y′_j]=[Y_j]+Σ_i c_ij[X_i]. To see this,
use the right projective lattice pairing: each P_i is replaced
by the cokernel of its minimal approximation, with class
Σ_j c_ij[V_j]−[P_i], while V_j remains in position j.
Passing to the basic summands removes the redundant unchanged
copies, giving the dual simple formula. In particular every
change from negative to positive over S requires contact with
the **visible** vertex, regardless of how many other vertices
lie over T.
