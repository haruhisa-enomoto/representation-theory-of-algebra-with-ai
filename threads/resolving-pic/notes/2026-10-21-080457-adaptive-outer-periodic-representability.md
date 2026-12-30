# An adaptive outer bridge for a finite periodic cotorsion pair

Date: 2026-10-21T08:04:57+09:00
Agent: `/root/ar_boundary`.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: arbitrary Artin algebras. The main construction is in finite
modules. Section 7 identifies the canonical all-modules extension
using the established finite-pair extension theorem.

Provenance: the adaptive cone correction and the necessary-and-sufficient
restricted representability criterion were constructed by
`/root/ar_boundary`. The internal reflection theorem and its bounded-source
lemma are inputs from claim 37, not independently audited. The four-cycle
dual rescue cited in Section 6 is a separate construction of
`/root/tensor_goodness`, used only to specialize the criterion and prove
that it is strictly more general than the earlier vanishing condition.

## 1. Setup and the finite internal condition

Let (C,V) be a complete hereditary cotorsion pair in mod A, with
core add T. Let G be the rank-four periodic extension of A, so that
mod G=C_2(mod A). Put

    K=K_2(V),       Ac=Ac_2(V),       Dper=K/Ac.

Let U be a thick subcategory of Dper, and let R=R_U be the
corresponding rotation-stable coresolving class between Psi(V)
and dw(V). Write L=left-perp_1 R in mod G.

Assume the established finite internal conditions:

1. U is reflective in Dper;
2. every object of N=left-perp U has a finite representative Q
   whose terms lie in add T and such that

       Hom_K(Q,Z[j])=0       (Z in Ac, all j).           (1)

Claim 37 then gives a finite special R-preenvelope of every object
B in dw(V):

    0 -> B -> R_B -> N_B -> 0,                          (2)

where N_B is a finite complex with terms in add T and belongs to L.
This fact supplies the internal approximation throughout the proof.

Choose the fixed finite outer sequences from the ambient simple
A-modules S:

    0 -> S -> V_S -> C_S -> 0,
    0 -> C_S -> T_S -> M_S -> 0.

Here V_S lies in V, C_S and M_S lie in C, and T_S lies in add T.
Take minimal choices if the canonical test is desired, but the
adaptive theorem does not need minimality. Let

    B_S=(V_S -> T_S),       Q_S=(C_S -> T_S),

folded from the displayed two-term complexes. There is an exact
sequence of periodic modules

    0 -> S_0(S) --a_S--> B_S --p_S--> Q_S -> 0.          (3)

The terms of B_S lie in V and those of Q_S lie in C.
Rotation supplies the other parity of the simple. The old sufficient
condition U contained in U_M says that all the functors
Hom_K2(Mod A)(Q_S,-) vanish on U. The new criterion allows them
to be represented by nonzero objects there.

## 2. The adaptive cone test

For each simple S require a finite periodic complex K_S with
terms in add T, and an actual chain map

    q_S:Q_S -> K_S,

such that

    Hom_K2(Mod A)(Cone(q_S),R'[j])=0
    for every R' in R and both parities j.              (4)

Equivalently, precomposition with q_S induces isomorphisms

    Hom_K2(K_S,R'[j]) -> Hom_K2(Q_S,R'[j])               (5)

for every R' in R and both parities. The two statements are
equivalent by the long exact Hom sequence of the cone triangle.

No orthogonality hypothesis on K_S is hidden in this test. It is
in fact a consequence of (4). The bounded-source lemma of claim 37
gives Hom_K2(Q_S,Ac[j])=0. Since Ac is contained in R, (5) then
gives

    Hom_K2(K_S,Ac[j])=0.                                (6)

Thus every K_S satisfying the test also has the localization
property (6). The elementary test itself requires only (4).

The complex Cone(q_S) has terms in C. For any finite complex F
with terms in C and R' in R, the componentwise extension formula
from claim 37 reads

    Ext_G^n(F,R')=Hom_K2(F,Sigma^n R')       (n>0).      (7)

Accordingly (4) says exactly that Cone(q_S), and either of its
shifts, belongs to L. It is a finite condition on the number of
source objects and proposed corrections; it still quantifies
over R. No general finite algorithm for verifying (4) is claimed.

## 3. Constructing the simple envelopes from the cone test

Define

    B'_S=Cone(q_S p_S)[-1],
    E'_S=Cone(q_S)[-1].                                 (8)

There is an exact sequence of periodic modules

    0 -> S_0(S) -> B'_S -> E'_S -> 0.                  (9)

Here is the chain-level verification, which also fixes the role
of the cone shift. In the cochain convention,
Cone(f)[-1]^i=K_S^(i-1) direct-sum B_S^i, with differential
matrix

    [ -d_K   -f ]
    [   0    d_B ].

The injection of S_0(S) has components (0,a_S). It is a chain
map because q_S p_S a_S=0. Quotienting the B_S-component by
a_S(S_0(S)) replaces B_S by Q_S and f by q_S, giving precisely
the second complex in (8). This proves (9).

The terms of B'_S belong to V, since they are sums of terms of
B_S and K_S. The terms of E'_S belong to C, and E'_S belongs to
L by (4) and (7). Apply the internal approximation (2) to B'_S:

    0 -> B'_S -> R'_S -> N'_S -> 0.

Compose with the monomorphism in (9). Its cokernel L'_S fits into

    0 -> E'_S -> L'_S -> N'_S -> 0.

Both endpoints belong to L, so L'_S belongs to L. Thus

    0 -> S_0(S) -> R'_S -> L'_S -> 0                   (10)

is a finite special R-preenvelope of the stalk simple. Rotating
gives one for the other parity. These are all the simple G-modules.

The finite hereditary horseshoe from claim 37 now constructs a
finite special R-preenvelope of every G-module, using a composition
series. Its pushout construction on projective presentations gives
special L-precovers. Therefore (L,R) is a complete hereditary pair
in finite G-modules. Its core is the contractible complexes on add T,
by the established disk and rotation argument for the interval.

This construction changes the outer middle term before taking its
internal reflection. Corrections whose new cokernel already lies
in L would not suffice to change the old obstruction: in an exact
sequence 0->Q->E->N->0 with N in L, the long exact sequence gives
Ext_G^1(E,R')=Ext_G^1(Q,R') for every R' in R, since
Ext_G^1(N,R')=Ext_G^2(N,R')=0. The correction (8) instead represents
the possibly nonzero outer Hom functor by K_S and takes its cone.

## 4. Necessity and the exact finite outer criterion

Suppose conversely that R is the right class of a finite complete
hereditary pair. Every object of L has components in C. Indeed R
contains all disks on V, and disk Ext adjunction applied to
Ext_G^1(L,R)=0 gives Ext_A^1(L^i,V)=0 for each component.

Take a finite special R-preenvelope of Q_S:

    0 -> Q_S --q_S--> K_S -> L_S -> 0,
    K_S in R, L_S in L.                                (11)

The terms of both Q_S and L_S belong to C; hence the terms of
K_S belong to C. They also belong to V, because K_S lies in R.
Thus every term of K_S lies in add T, as required in Section 2.

For R' in R, apply Hom_A(-,R'^i) in each component of (11).
The resulting sequences are exact, since the terms of L_S are
in C. They assemble into an exact sequence of total Hom complexes

    0 -> Hom^bullet(L_S,R') -> Hom^bullet(K_S,R')
                               -> Hom^bullet(Q_S,R') -> 0.

The first complex is acyclic: by (7), rotation-stability of R
and L_S in L make both its cohomology groups zero. Consequently
q_S induces (5), proving the cone test (4).

**Adaptive outer theorem.** Under the finite internal conditions
in Section 1, the following statements are equivalent:

1. R_U is the right class of a complete hereditary pair in mod G;
2. every fixed outer Q_S admits a finite core-term correction
   q_S satisfying the cone test (4);
3. every Q_S admits a finite special R_U-preenvelope.

In statement 3, the middle term automatically has all its terms
in add T. The implications 1->3->2 were just proved; Section 3
proves 2->1. Thus checking special approximations only for this
finite list of outer complexes is sufficient once the internal
reflection data are available.

Together with the necessary internal conditions from claim 37,
this is a necessary-and-sufficient finite-source criterion for
completeness of the specified interval class R_U. It does not
assert that some U satisfying the criterion always exists.

## 5. Equivalent restricted representability, with actual chain maps

For a simple S define the covariant cohomological functor

    h_S(Y)=Hom_K2(Mod A)(Q_S,Y),       Y in K_2(V).

The bounded-source lemma makes h_S and its shift vanish on Ac.
The long exact Hom sequence therefore makes h_S invert every
localization morphism whose cone belongs to Ac. It consequently
descends to a cohomological functor on Dper, with the same values
on representatives. This descent concerns the external functor;
Q_S need not itself be an object of K_2(V).

The cone test is equivalent to this representability statement:

    h_S restricted to U is represented by an object K_S in U
    which has a finite add T-term representative satisfying (6).    (12)

For precision, the representing functor in (12) is
Hom_U(K_S,-), and the natural isomorphism must be an isomorphism
of functors on all of U. Shift-stability of U then also supplies
the other parity. Merely representing h_S on some finite set of
objects is not the condition.

First assume (12). Yoneda on U identifies the given natural
isomorphism Hom_U(K_S,-)->h_S|_U with an element of h_S(K_S).
Because h_S descended with its original values,

    h_S(K_S)=Hom_K2(Mod A)(Q_S,K_S).

Choose an actual chain map q_S representing that homotopy class.
Condition (6) identifies Hom_K2(K_S,Y) with Hom_Dper(K_S,Y)
for every Y in K_2(V): localization is fully faithful on maps out
of K_S. If Y belongs to R_U its image lies in U, where Yoneda
gives exactly the isomorphism (5). The same holds for either
shift of Y. Thus the chosen actual chain map satisfies (4).
This explains both the required localization hypothesis and why
Yoneda produces a usable chain map, rather than only a derived roof.

Conversely suppose a correction q_S satisfies (4). We already
deduced (6), so K_S is a valid finite representative for maps out
of its image in Dper. It need not initially lie in U. Reflect it:

    N_S -> K_S -> U_S -> Sigma N_S.

Choose the finite add T-term representative for N_S from the
internal condition. Its map to K_S lifts to a chain map by (1).
The cone gives a finite add T-term representative K'_S of U_S.
Both the source and K_S satisfy orthogonality to Ac, so K'_S
also satisfies (6). The reflection property identifies

    Hom_U(K'_S,Y) ~= Hom_Dper(K_S,Y)       (Y in U).

Equation (5) identifies the latter functor with h_S|_U. This
proves (12). Alternatively, once completeness follows from
Section 3, the special preenvelope (11) supplies such a
representative directly.

The original condition U contained in U_M is exactly the special
case where all these restricted functors are zero. It is recovered
by taking K_S=0 and q_S=0. The adaptive criterion permits nonzero
representing objects in the right component U; it does not force
those objects into the left component N.

This differs from the earlier individual-test representability
conditions. It asserts neither a left adjoint to Hom_A(M,-) on V
nor representability of each cohomological test on the whole
periodic category. Only the restriction to the chosen U is
represented, and its representative is a periodic complex with
core terms rather than a core module. At the successful injective
endpoint over the dual numbers, U=0 makes these restricted
functors represented by zero. This is compatible with the earlier
nonrepresentability of H^0 Hom_A(k,-) on all of K_2(proj A).

## 6. Formal specialization to the four-cycle dual rescue

Use the separate [coinduced rescue](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md) constructed by
`/root/tensor_goodness` at proved/agent status.
Sections 4--5 of that note supply the finite pair, interval
containment and large density used here. Its later adaptive-bridge
discussion is not an input to this proof.
For the oriented four-cycle modulo paths of length four, its failure
pair is

    C=add(A,S_1,M_2,S_3,M_4),
    V=add(A,U_1,U_3),       T=A.

Here U_i is the length-two module with top i and M_i the length-three
module with top i. The minimal canonical class is Psi(V), so U_M=0.
The dual rescue uses f=e_2+e_4 and H=fGf and constructs a finite
complete hereditary pair with right class

    R_new=add(proj G union coind_H^G(mod H)).            (13)

It establishes Psi(V) contained in R_new contained in dw(V),
core proj G, and actual large density. In particular R_new contains
the stalks on U_1 and U_3. These have nonzero ordinary homology,
so their images in Dper are nonzero. Thus its component U_new
is nonzero and cannot satisfy U_new contained in U_M=0.

Apply the necessity construction (11) to this finite pair and each
fixed outer Q_S. Its middle term K_S lies in R_new and has terms
in add A; its cokernel lies in the left class. Sections 4--5 give
the adaptive cone test and restricted representing objects. No
explicit matrix choice for those finite special envelopes is
needed for this specialization. At least one representing functor
is nonzero, because otherwise U_new would be contained in U_M.

Therefore the adaptive criterion is strictly more general than
the earlier vanishing condition, even for this fixed finite-type
base pair and within its original periodic interval. This section
uses the rescue theorem as an input; it does not reprove or audit
its coinduction, interval or density arguments.

## 7. The identified all-modules extension

The main cone and representability criterion is finite. Once it
holds, let (L,R) be the finite pair constructed above. Apply the
established Krause--Solberg large-extension theorem to this pair
over G. If X_*->G/rad G is a finite special L-precover, then the
identified large right class is

    Rhat=Ind R=X_*^perp_1                         in Mod G.         (14)

Together with its left orthogonal it is a complete hereditary
pair, and its core is the contractible complexes on Add T. This
identifies a particular all-modules class, not just the existence
of some large extension. The module X_* is finite and is obtainable
by the finite projective-pushout and horseshoe constructions.

There is also an explicit uniform filtration generator. Let R_*
be the finite direct sum of the middle terms in (10) and their
rotations, and let ell be the Loewy length of G. Their finite
cokernels are orthogonal in every positive Ext degree to R, hence
to Ind R: their projective resolutions have finite terms, so Ext
commutes with filtered colimits. Arbitrary sums of these envelopes
handle semisimple modules. The hereditary horseshoe applied to the
Loewy filtration constructs, for every module X, a special
preenvelope whose middle term is an extension of at most ell
objects in Add R_*. For X in Rhat that preenvelope splits.
Consequently

    Rhat=summand-closure Filt_ell(Add R_*).              (15)

Equations (14)--(15) give actual finite right-class density for
this large extension. They do not identify an independently
prescribed large class with Rhat without further evidence. In
particular the adaptive construction need not recover the old
canonical large class of claim 37, since its finite restriction
can already differ, as in Section 6.


## Evidence

The [internal reflection and bounded-source results](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md)
and [periodic interval](2026-10-21-060823-periodic-derived-interval-and-endpoint-rigidity.md)
are established inputs. The all-modules statements use the
[finite-pair extension theorem](2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md)
and [uniform filtration theorem](2026-10-21-055121-uniform-loewy-filtrations-for-large-pairs.md).

## Canonical implications

Claim 37's internal condition together with restricted representability
is necessary and sufficient for finite completeness of the specified
interval class. The previous vanishing condition is a strict special
case, by the [four-cycle rescue](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md). This identifies the remaining
existence problem for a suitable component; it does not prove universal
ascent or resolving PIC. The large class in Section 7 is explicitly the
canonical extension of the constructed finite pair.
