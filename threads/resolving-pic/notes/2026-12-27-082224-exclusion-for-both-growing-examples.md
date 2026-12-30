# The entire growing family and the finite semisimple factorization

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use either algebra A of the [growing construction](2026-12-26-185644-growing-crossed-marks.md),
finite left modules over any field and X=X₁⊕X₂. Set

    E = {Y : Ext_A^n(Y,X)=0 for n≫0}.

**Theorem.** A contravariantly finite resolving C contained in E
has only modules of finite projective dimension. In particular
there is no such C containing any sufficiently high syzygy of
either mark, or either mark itself. The two marks cannot occur
together in the right class of a nontrivial complete pair with
an infinite-pd member of its left class. The thick class E is
not contravariantly finite.

We use the [two-Tor criterion](2026-12-27-082224-two-tor-groups-for-the-growing-marks.md) and the complexes
in the [eventual syzygy decomposition](2026-12-27-082224-syzygy-tails-for-the-growing-marks.md). The new
point is to pass from the decomposition on objects to one on
all maps on the finite list of repeated syzygies.

## Maps that vanish on high homology

Take bounded below A-projective resolutions P,P' of objects of E
or finite sums of shifts of such resolutions, and their reductions
C₀=B⊗_A P, C₀'=B⊗_A P'. Use Hom_∞ as in the decomposition note.
We claim that an element in degree-zero cohomology of Hom_∞(P,P')
is zero if its reduction induces zero maps on all sufficiently
high homology groups.

By full faithfulness in the decomposition note it suffices to
work between the reductions, and then between their projective
models over B. Write T_n,T'_n for their homology terms and
R(n),R'(n) for the rows, which resolve T_n,T'_n in lengths
at most three. All high homology terms are sums of marks.
The differentials on each side preserve the row index or
increase it by two. Filter the Hom complex on the tail by
target row index minus source row index, retaining differences
at least l at step l. This filtration is finite in every
cochain degree since each row has length at most three.
In degree d the cohomology of its l-th graded piece is

    (∏_n Ext_B^{l+d}(T_n,T'_{n+l})) / (⊕_n Ext_B^{l+d}(T_n,T'_{n+l})).

Indeed the maps in that graded piece only see ordinary differentials
of the two resolutions. Products, direct sums and quotient by
finite support give the formula. Only internal degrees l+d=0,3
can be nonzero.

In total degree zero the two possible filtration positions are
l=0,3. The latter is killed by the two-step differential from
degree −1 at l=1. To see this, write a class there as a list
of maps h_n:T_n→T'_{n+1}. Its differential has components

    ± ξ'_{n+1} h_n  ± (h_{n+2})_* ξ_n
               in Ext³_B(T_n,T'_{n+3}),

by the two added row differentials of the models. The signs
do not matter here. There is no one-step differential. The
second term as a function of h_{n+2} is an isomorphism by
[the third truncation identity](2026-12-27-082224-two-tor-groups-for-the-growing-marks.md) and universal
evaluation of η for any sum of marks in the target. Thus an
arbitrary high list of outputs is obtained by choosing the
first two h entries and solving successively for h_{n+2}.
This proves surjectivity.

The l=0 position records the high homology maps. More explicitly,
negative differences in degree zero have vanishing graded
cohomology and can be removed from a cocycle by homotopy starting
with the smallest such difference. On a cocycle with no negative
differences the diagonal components give maps of the individual
row resolutions. They act on homology by exactly the induced
maps on the whole complex since in homological degree n its
homology is represented by R₀(n), with no terms from higher
rows in that degree. This proves the claim.

## From the finite list to uniform powers

By the syzygy decomposition, a module Y in E with at least one
of T₁(Y),T₂(Y) nonzero has high syzygies containing high syzygies
of a mark as summands. The recurrence

    Ωⁿ⁺² X_i ≅ ⊕_j (Ωⁿ X_j)^{Dᵢⱼ},     D=[[2,1],[1,2]]

then supplies high syzygies of both marks, since all coefficients
are positive. If both T₁ and T₂ vanish, the decomposition
shows Y has finite projective dimension. Thus if C contains
any infinite-pd module, choose a large a so that

    L=add(A ⊕ Ωᵃ X ⊕ Ωᵃ⁺¹ X)

lies in C and is closed under Ω. Every module of C has some
syzygy in L.

Let U run over a finite list of additive generators for L.
Take a common index N so that the identification in the tail
decomposition compares a resolution of U with that of

    T_N(U)[N] ⊕ T_{N+1}(U)[N+1].

In the tail category we can choose isomorphisms inducing the
identities on high homology under the recurrence identifications.
Indeed the models in the decomposition note use precisely
these identifications on their rows. Use unsigned translations
of the differentials throughout. For any map f:U→U' the comparison
square with the map induced by T_N(f),T_{N+1}(f) commutes on
the tail. The recurrence is natural, so the difference induces
zero on high homology and the preceding claim applies.

Take finite k-bases of the spaces of maps between the objects
on the list. All the comparison maps, their inverses and the
homotopies for the two compositions and the finitely many
squares are defined above a common index. At a single large
degree d, passing to syzygies gives stable isomorphisms

    Ωᵈ U ≅ Ωᵈ⁻ᴺ T_N(U) ⊕ Ωᵈ⁻ᴺ⁻¹ T_{N+1}(U).

Indeed a chain homotopy valid around this degree changes the
induced map on the cokernel of the next differential by a map
through a projective. Taking d large puts both sides in C.
The isomorphisms are natural on the list by the finite-basis
choice, so on additive and summand closure as well. The functor
of the two Tor terms takes values in add X × add X, a product
of four finite-dimensional vector space categories, and kills
maps through projectives. Thus Ωᵈ on the stable image of L
factors through this finite semisimple category.

The [semisimple power criterion](2026-12-27-082224-a-finite-semisimple-factor-of-syzygy.md), using its
eventual-list version, gives counting for C.

## The contradiction

Each functional

    χ_i(Y)=Σ_{r≥0}(−1)ʳ dim Ext_A^r(Y,X_i)

is additive on C by eventual vanishing and the long exact
sequence. Their difference vanishes on projectives since the
marks have equal composition vectors. But on Ωᵃ X₁ its value is
(−1)ᵃ by their mutually orthogonal scalar Hom and vanishing
positive extensions. The ambient Cartan determinant is nonzero
in both versions, so the projective classes already have
rational rank s(A) even in the ambient group. This contradicts
counting and the exact rank theorem for C. It proves the
theorem.
