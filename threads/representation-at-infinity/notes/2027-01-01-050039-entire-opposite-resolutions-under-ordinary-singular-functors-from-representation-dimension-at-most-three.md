# Entire opposite resolutions under ordinary singular functors from representation dimension at most three

Date: 2027-01-01T05:00:39+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let A,B be finite-dimensional algebras over a field k. Use
**right** modules in the ordinary singularity categories
T_A,T_B, and assume A has representation dimension at most
three. Thus there is a finite right module G with A and DA
in add G and Γ=End_A(G) of global dimension at most three,
where D is k-duality. Write C=add G, q_A for the quotient,
and use |−| for k-dimension.

Let F:T_A→T_B be an ordinary k-linear triangle functor.
For each finite right module M use a bounded representative
of F(q_A M) over B and write

    H_n(M,X) = H_n(F(q_A M)⊗ᴸ_B X)

for a finite **left** B-module X. Use homological indexing
and roofs on maps, with values on each fixed finite diagram
taken on a sufficiently high tail in n, uniformly in X.

**Theorem.** There is a fixed b≥0 such that to each X one
can assign a finite left A-module W_X with

    Tor_j^A(−,W_X)|_C ≅ H_{b+j}(−,X)|_C                   (j≥1).         (1)

These are isomorphisms of functors on C. For every fixed
finite right A-module M there is equality of dimensions
on M for all sufficiently large j, uniformly in X. For a
fixed map f between such modules, the rank on Tor_j(f,W_X)
plus that on Tor_{j+1}(f,W_X) equals the corresponding sum
of ranks on H_{b+j}(f,X) and H_{b+j+1}(f,X), again on a
uniform tail.

If the image of F thickly generates, there are c,h with

    |Ω_B^{j+h} X| ≤ c |Ω_A^j W_X|,       |Ω_A^j W_X| ≤ c |Ω_B^j X|      (j≥0),    (2)

using minimal **left** syzygies. This holds also for infinite
resolutions.

The [earlier three-step argument](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md)
gave finite windows, with sums of two consecutive terms and
a cutoff depending on the length. To prove (1) we retain the
maps on page two of its spectral sequence. The cokernel of
one of those maps is projective over the stable endomorphism
algebra. Correcting the representing object by the syzygy of
the corresponding summand gives the needed recurrence.

## 2. Notation and finite tests

Use the setup and rank calculation of §§2–3 of the earlier
three-step argument. We give the details needed for the
strengthening. Suppress X and put

    H^i=H_{−i},             N_i=H^i|_C,

working for sufficiently negative i. Each N_i is a left
Γ-module, by evaluation at G, and N_i(A)=0. A single cutoff
works for all X by the finite multiplication table and the
array convention in that argument. Choose minimal resolutions

    0→h_{E_{i,3}}→h_{E_{i,2}}→h_{E_{i,1}}→h_{E_{i,0}}→N_i→0,           (3)

where h_M=Hom_A(M,−)|_C and all E_{i,p} belong to C. The
notation h_M will also be used for M outside C. With maps
given by Yoneda write

    f_i:E_{i,0}→E_{i,1},              g_i:E_{i,2}→E_{i,3}.

Let Δ be the stable endomorphism algebra of G modulo maps
through projectives. The right Δ-modules s are precisely
the contravariant functors on C with s(A)=0, using finite
values throughout. Put

    T_{p,i}(s)=Tor_p^Γ(s,N_i).

For each fixed finite list of such s and maps between them,
on a common tail we have natural exact sequences

    0 → T_{2,i}(s) → T_{0,i−1}(s) → L_{i−1}(s) → 0,
    0 → L_{i−1}(s) → T_{3,i+1}(s) → T_{1,i}(s) → 0.                  (4)

Indeed the spectral sequence of the earlier argument has
second page T_{p,i}(s) and abutment H^{i−p}(s(A))=0. Use
a fixed finite projective resolution of s, evaluate at A
and take the stupid filtration of that bounded complex of
objects of C. Only columns 0,1,2,3 occur. The arrows from
2 to 0 and 3 to 1 on page two are respectively injective
and surjective. Page three identifies the remaining kernel
and cokernel, giving L. Comparison maps between finitely
many fixed resolutions give the required naturality, since
on page two they induce the Tor maps. All these diagrams
can first be taken in arrays and then evaluated on a common
tail. Below we use only finitely many s, independent of
i and X. Neighbouring indices are always allowed by further
increasing the cutoff.

Write a prime for deletion of projective summands. Applying
(4) to the right simples of Δ gives modules K_{i−1}∈C without
projective summands and isomorphisms

    E_{i−1,0}' ≅ E_{i,2}' ⊕ K_{i−1},
    E_{i+1,3}' ≅ E_{i,1}' ⊕ K_{i−1}.                                 (5)

Indeed all differentials of (3) vanish on simples and the
multiplicities are read by dividing dimensions by those
of the corresponding division algebras. For any fixed s put
r_{p,i}=rank(s(E_{i,p})→s(E_{i,p−1})), where the formula
means the induced map in the tensor complex. As in (7)
of the earlier argument,

    r_{3,i}+r_{3,i+1} = r_{1,i−1}+r_{1,i}.                             (6)

To see it, subtract the dimensions of the two L terms
in (4), computing Tor as term size less the ranks of both
adjacent maps. The term sizes cancel by (5) and the two
ranks at p=2 cancel as well.

## 3. Stable representing objects

The map g_i is surjective by injectivity of h_{g_i} at DA.
Set X_i=coker f_i. By (3) the kernel of the map
h_{E_{i,1}}→h_{E_{i,0}} is h_{X_i}, giving an exact sequence

    0 → h_{E_{i,3}} → h_{E_{i,2}} → h_{X_i} → 0.

In modules this is

    0 → X_i → E_{i,2} → E_{i,3} → 0,

exact also on applying Hom_A(−,G), as follows by evaluation
at DA and at G respectively. In particular the fixed test

    s=Ext¹_A(−,G)|_C

has r_{3,i}=|s(E_{i,3})|. It vanishes on A. Comparing (5)
and (6), using r_{1,i}≤|s(E_{i,1})|, we obtain

    Ext¹_A(K_i,G)=0,              r_{1,i}=|s(E_{i,1})|                  (7)

on a common tail. Thus Ext¹_A(f_i,G) is injective.

Choose a projective cover p_i:P_i→E_{i,1}, and let

    D_i=ker((f_i,p_i):E_{i,0}⊕P_i→E_{i,1}).

By (7) restriction to D_i gives an exact sequence

    0 → h_{E_{i,1}} → h_{E_{i,0}⊕P_i} → h_{D_i} → 0.

The second projection D_i→P_i has cokernel X_i, up to the
identification P_i/p_i^{-1}(im f_i)≅X_i. It is a left
approximation by projectives. Indeed a map D_i→P to a
projective extends over E_{i,0}⊕P_i by this exact sequence.
Its E_{i,0} component factors through f_i by N_i(P)=0
and (3), so its restriction factors through the second
projection. We have proved, writing an underline for
passage to stable Hom,

    Σ D_i ≅ X_i stably,                 N_i ≅ h_under(D_i),              (8)

where Σ is the cokernel of a left approximation by projectives,
equivalently transpose, opposite syzygy and transpose back.
For the second assertion, divide h_{D_i} by the image of
h_{P_i}. The displayed presentation of h_{D_i} identifies
the result with N_i by (3). The approximation property
identifies the image divided out with the maps through
projectives. We also have the exact sequence

    0 → h_{X_i} → h_{P_i} → h_{D_i} → N_i → 0.                         (9)

For the formula for Σ see §1 of the
[opposite functor proof](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md).

## 4. A split injection over the stable endomorphism algebra

For any M write h_under(M)=Hom_under(M,−)|_C. This is the
quotient of h_M by the subfunctor generated by its values
on projectives, so tensor with any right Δ-module s factors
through this quotient. Since h_{D_i} has projective dimension
at most one over Γ and s(P_i)=0, (9) gives naturally

    T_{2,i}(s) ≅ s⊗_Δ h_under(X_i).

Indeed splitting (9) at the image of h_{P_i} first identifies
T_{2,i} with the first Tor against that image. The other
short exact sequence identifies it with s⊗_Γ h_{X_i}.
Also T_{0,i−1}(s)≅s⊗_Δ N_{i−1}.

We show that at one common stage there is an isomorphism
of left Δ-modules

    N_{i−1} ≅ h_under(X_i) ⊕ h_under(K_{i−1}).                          (10)

Test the first arrow of (4) at s=Δ, with left multiplication
by a k-basis. It gives a Δ-linear injection

    α:h_under(X_i)→N_{i−1}.

Write L for its cokernel. Include among the tests each
simple right Δ-module V, an exact sequence

    0→U→P→V→0

with P finite projective, and finite free presentations of
U,P,V, using all indicated maps. Naturality of the first
arrow in (4) identifies it on these tests with s⊗α,
by presentations and right exactness of both tensor functors.
Consequently L_{i−1}(s) identifies with s⊗_Δ L there, including
the map for U→P. But by the second sequence of (4) this map
is injective, since it is a restriction of the map on
T_{3,i+1}, which is injective by the dimension bound three
on the projective resolution (3). Hence Tor₁^Δ(V,L)=0 for
all simples V, proving projectivity of L. Its multiplicities
are exactly those of h_under(K_{i−1}) by (5), using the
dimensions L_{i−1}(V) on simples. This proves (10).
All tests and maps used here are finite in number, even
though the dimensions of the modules in (10) can grow.
If Δ=0 all stable statements hold with zero modules.

## 5. Recovering a recurrence of modules

We give the passage from (10) to a stable isomorphism
carefully since equality of tests on fixed objects would
not by itself give such an isomorphism.

First the minimal projective presentation over Δ of
N_{i−1} is

    h_under(E_{i−1,1}') → h_under(E_{i−1,0}') → N_{i−1} → 0.           (11)

To see this write J=ΓeΓ for the ideal of maps through
projectives, taking G with the projective summands present,
and e their projection. If necessary use all their copies.
Then Δ=Γ/J. In the minimal Γ-presentation let P₀ denote
the projective covering N_{i−1} and R its kernel. Since
eN_{i−1}=0 we have JP₀⊆R. The submodule JP₀ is generated
by copies of Γe. Passing from R to R/JP₀ therefore
preserves the multiplicities in the top at all simples
surviving over Δ. The top of R/JP₀ is supported on just
these simples. This proves (11) by taking covers, with
the arrow induced by the original one. We can take G
basic throughout.

On the other hand a presentation given by (10) and §3 is

    h_under(E_{i,3}') → h_under(E_{i,2}'⊕K_{i−1}) → N_{i−1} → 0,       (12)

with first map induced by g_i and zero on the added part.
The middle term is a projective cover by minimality of
the arrow in (3), or by (5) and (11). The first term
is a cover of the relations plus h_under(K_{i−2}) by
(5) and (11). A surjection from such a projective to
the relation module can be put in the form of the cover
plus a zero map by a change of basis. Indeed lift the
cover through the surjection and the surjection through
the cover. The resulting composite on the cover is an
automorphism by minimality, giving a splitting, and the
map on a complement can be subtracted using the cover.

Projectives over Δ correspond contravariantly to stable
objects in add G. Thus (11)–(12) give an isomorphism
between the following stable arrows, with zero entries
on the extra summands:

    E_{i,2}⊕K_{i−1} → E_{i,3},               by g_i,
    E_{i−1,0} → E_{i−1,1}⊕K_{i−2},           by f_{i−1}.

Take their stable kernel objects, by adjoining covers to
the target maps. These depend only on the stable isomorphism
class of the arrow and respect sums. For an epimorphism
one can just take its ordinary kernel, since the added
cover splits off. See §2 of the
[stable kernel proof](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md).
Consequently

    X_i ⊕ K_{i−1} ≅ D_{i−1} ⊕ Ω K_{i−2}                  stably.        (13)

By (7) and A∈add G we have Σ Ω K_i≅K_i stably. Indeed
Ω K_i→P_{K_i} is a left approximation by projectives by
Ext¹_A(K_i,A)=0. Moreover Hom_under(Ω K_i,G)=0 since
every map to G extends over this same cover by (7). Thus
for the corrected modules

    V_i = D_i ⊕ Ω K_{i−1}

we have on one common tail

    Σ V_i ≅ V_{i−1}                 stably,
    Hom_under(V_i,−)|_C ≅ N_i.                                         (14)

Here the first formula follows from (8) and (13) and the
second from (8). In particular we did not have to assume
that G detects all nonprojectives by first Ext.

## 6. Uniform sizes and other tests

Set Y_n=Tr_A V_{−n}, using minimal transpose. By (14) we
have Ω Y_n≅Y_{n+1} stably. Also

    Tor₁^A(−,Y_n)|_C ≅ Hom_under(V_{−n},−)|_C ≅ H_n(−,X)|_C,

by the stable transpose formula. This proves (1) by taking
W_X=Y_{b+1} for b sufficiently large and shifting on the left
module. The choices in constructing V_i can be made once
at each degree, since the adjacent isomorphisms follow from
their isomorphism classes.

Write v(n)=|H_n(G,X)|. There is a constant C with

    |Y_n| ≤ C (v(n)+v(n+1)),         v(n) ≤ C |Y_n|₀,                  (15)

where |−|₀ deletes projective summands. Indeed minimal
resolution terms through any fixed degree over Γ have
sizes bounded linearly by the size of N_i, by successive
projective covers. This bounds the sizes of the E_{i,p},
of D_i by its kernel description, and of K_{i−1} by (5)
using E_{i−1,0}. Syzygy and transpose have linear bounds
by projective presentations. The reverse bound is the
Tor₁ formula on G.

Every finite right A-module M admits a sequence

    0 → M → G₀ → G₁ → 0,              G₀,G₁∈C.                        (16)

For completeness, h_M has projective dimension at most one
over Γ, since a projective presentation of M over A exhibits
h_M as a second syzygy and Γ has global dimension at most
three. Take its projective resolution and evaluate at DA
and dualize. This gives (16), including the identification
of the map between its C terms. Hence G thickly generates
Dᵇ(mod-A).

Apply the long exact sequences of H and of Tor to (16).
The dimension on M is the sum of a kernel dimension for
G₀→G₁ and a cokernel dimension in the next homological
degree for this same map. They agree by (1), on a common
tail depending on (16). This proves the claimed equality
of dimensions. For any map f:M→M' adjoin a projective
cover of M' and use the resulting kernel sequence. The
sum of adjacent ranks equals the dimension on M in the
lower degree plus that on M' in the next degree less that
on the kernel in the lower degree. The projective summand
contributes zero on a uniform tail. This proves the rank
assertion.

Finally if the image thickly generates, the quantities
v(n) and u(n)=|Ω_B^n X| bound each other by fixed multiples
of sums of finitely many neighbouring translates, uniformly
on a tail. This is the thick generation argument in §2 of
the [array comparison](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays),
using F(q_A G) and the semisimple top of B. Say the translates
range from −t through t. Increase b so b≥t and these bounds
hold for n≥b. For j≥1 the ordinary module Ω_A^j W_X is
isomorphic to Ω_A Y_{b+j}, since a minimal syzygy takes
stable isomorphisms to ordinary isomorphisms. This and
(15) bound |Ω_A^j W_X| by a constant times u(j) by the
one-step syzygy bound, also for j=0 using Y_{b+1}.
Conversely v(b+j+1) is the dimension of Tor_{j+1}(G,W_X)
and hence is at most a constant times |Ω_A^j W_X|.
Apply the bound on u at b+j+1+t and use the one-step bound
on the A side. This proves (2) with h=b+1+t.
