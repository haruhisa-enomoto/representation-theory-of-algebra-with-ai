# The grade of a quotient counts how many degrees lift to modules

Date: 2026-12-24T12:20:38+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a finite version of an infinite complement construction.
It gives an interpretation of the first nonzero regular Ext.
It also gives ordinary algebras on which **all** the nonpositive
silting complexes of any given algebra occur as tilting modules
with the same fixed summand.

We use cohomological degrees, so that [1] moves degree zero to
degree −1. All algebras are finite dimensional over a field and
all modules are finite. We indicate sides explicitly.

## 1. The setting and the criterion

Let A have complementary idempotents e,f with eAf=0. Write

    C=eAe=A/AfA,         P=fA,          Q=eA.

In particular C as a right A-module is Q. Put

    ℰ = {right A-modules M | pd M<∞,  Ext_A^{>0}(M,P)=0},
    L M=M ⊗ᴸ_A C,                   g=grade(_A C).

Here g is the least j≥0 with Ext^j_A(_A C,_A A) nonzero,
or ∞. Write ℰ_n for the restriction to pd≤n. Take ℰ/[P] to
mean quotienting maps by those factoring through add P.
Write K_C[a,b] for the full subcategory of the homotopy
category of bounded finite projective right C-complexes
with representatives in [a,b], and K_C[≤0] for their union
over intervals [−n,0].

**Theorem.**

1. L embeds ℰ/[P] fully faithfully in K_C[≤0] and induces
   isomorphisms

       Extⁱ_A(M,N) ≃ Hom(L M,L N[i])                (i>0, M,N∈ℰ).       (1)

   For M outside add P its projective dimension equals the
   least n with L M in K_C[−n,0]. The image is closed under
   summands and extensions, and triangles on these objects
   are realized by short exact sequences up to isomorphism.
2. The following are equivalent for each n≥0.

   * g≥n.
   * L induces an equivalence ℰ_n/[P] ≃ K_C[−n,0].
   * C[0], C[1], …, C[n] are all in the image.
   * There is a sequence of monomorphisms given by minimal
     left add P approximations, starting on Q and continuing
     on successive cokernels, for at least n steps.

   In particular the same assertions for all degrees hold
   exactly when P is Wakamatsu tilting. If C≠0 this P is
   projective and is not tilting.
3. Omit repetitions of isomorphic summands. For every n≤g,
   adding the fixed summands of P gives a bijection

       presilting complexes in K_C[−n,0]
         ↔ finite-pd self-orthogonal modules containing P of pd≤n.

   Under it silting complexes correspond exactly to classical
   tilting modules. The bijections respect vanishing of positive
   maps between different objects in the indicated order too.
4. Every finite-dimensional C occurs with g=∞ over the given
   field. In that case the bijections apply to **every** bounded
   nonpositive complex with the indicated vanishing. C itself
   need satisfy no homological conjecture or extra conditions.

Here presilting means vanishing of maps to all positive shifts
of oneself and silting adds generation of the perfect category
as a thick subcategory. A tilting module has finite pd and
zero positive self-Ext and admits a finite coresolution of
the regular module in its additive closure. The Wakamatsu
condition used for the projective P is an infinite such
coresolution, possibly terminating, exact on applying
Hom(−,P) as well.

**Background.** The positive map formula fits the silting
reduction of Iyama and Yang, used in the
[calculation for adjacent Wakamatsu mutations](../../homological-implications/notes/2026-09-09-224608-adjacent-wakamatsu-mutations-and-the-surviving-summand.md#1-the-actual-regular-tail-and-its-quotient).
See also the [classical complement implications](../../homological-implications/notes/2026-07-21-040114-expanded-map-and-source-audit.md#2-complement-and-co-gorenstein-branches)
and [the transfer for completable Wakamatsu modules](../../homological-implications/notes/2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md).
Here the quotient is ordinary because of eAf=0, and we give
direct proofs, including the finite cutoff.

## 2. Which maps survive

For a bounded projective right complex R use the termwise
split sequence

    0 → R f → R → R ⊗_A C → 0.                                        (2)

Indeed Af=fAf and AfA=Af. For projectives the first term
is in add P, the last in add Q, and the last can be viewed
as a C-complex or by inflation as an A-complex. In particular
L is the projection in (2) and gives the identity on
inflated perfect C-complexes.

For N in ℰ use its minimal resolution R in nonpositive
degrees. There are no positive maps from M in ℰ into R f,
by the defining vanishing on P and filtration by terms.
Every map M→R f factors through the term in degree zero,
since the quotient by this term is built out of strictly
positive shifts of P. Hence applying maps from M to (2) and
using tensor adjunction gives (1) as well as

    Hom(L M,L N) ≃ Hom_A(M,N)/[P].

For the degree-zero kernel, maps factoring through P clearly
vanish, and the term at zero suffices by the preceding argument.

A minimal projective resolution stays minimal on taking
the last complex in (2), since radical maps remain radical
after reduction. If M has positive finite pd, no nonzero
summand in add P is possible in its last projective term.
Projection onto such a summand could not extend back across
a radical map, contrary to the top Ext vanishing into P.
Thus the last degree is preserved. The degree-zero assertion
is immediate on projectives. This proves the dimension
statement and detects exactly add P as kernel on objects.

After deleting add P summands, the ideal of maps through P
is in the radical by Krull-Schmidt. Isomorphisms therefore
lift, and indecomposables stay indecomposable with nonzero
image. Decomposing a preimage into indecomposables and using
Krull-Schmidt also proves closure under summands. Finally
(1) in degree one lifts any connecting map to an extension
of modules. The middle term belongs to ℰ by the exact Ext
sequence and finite projective dimensions. Its image gives
the required triangle. These arguments also apply within a
fixed pd bound since extensions preserve that bound.

## 3. The exact cutoff

Take a minimal left projective resolution

    ⋯ → R₂ → R₁ → R₀=Ae → _A C → 0.

Here R₀→C is a cover. Its kernel is fAe, and all positive
terms lie in add Af, since e kills the kernel and eAf=0.
If g≥n, dualizing into A gives an exact sequence

    0 → Q → R₁* → ⋯ → R_n* → M_n → 0,                                  (3)

where * is Hom into A, M₀=Q and each M_j is the corresponding
cokernel. Every short step

    0 → M_{j−1} → R_j* → M_j → 0

remains exact under Hom(−,P). In fact the resulting calculation
on the projectives in (3) is precisely the f-part of the
left resolution, with f C=0. Equivalently this proves
Ext^{>0}(M_j,P)=0 for every j≤n, and then the assertion
follows from first Ext. Since the positive R_j* lie in add P
these are left approximations. They are minimal. For instance,
dualizing the first map gives a cover onto fAe. At the next
steps one obtains covers onto the successive kernels in the
left resolution. Equivalently, a redundant summand at R_j*
would split off from M_j, and the same cover calculation
excludes it. More explicitly, Hom(M_{j−1},P) is the kernel of
fR_{j−1}→fR_{j−2} for j≥2 and fAe for j=1. The maps onto
these kernels are projective covers over fAf since all the
positive projectives are in add Af and the differentials
among them are radical. Hom(−,P) is a duality on add P.
This proves minimality.

In particular M_j has no summand in add P, and L M_j=C[j].
Finite complexes of projectives in [−n,0] are built by
extensions from summands of sums of C[0],…,C[n], by the
filtration retaining the higher degrees first. Part 1 thus
proves the equivalence when g≥n. It also proves that just
having the listed shifts in the image suffices for density.

Conversely suppose all these shifts have representatives in ℰ.
Start with M₀=Q. Lift the triangle with ends C[j−1], C[j] and
middle zero using (1), successively. This gives short exact
steps with middle terms P_j in add P, and the steps are exact
under Hom(−,P) because M_j belongs to ℰ. The same conclusion
holds if one is given n monic left approximations, since each
step is then exact under Hom(−,P) by definition.

Dualizing the spliced sequence gives the first n steps of
a left projective resolution of C. To see this, in positive
positions Hom(P_j,Q)=0 by eAf=0, so Hom(P_j,A)=Hom(P_j,P).
At the start the remaining quotient of Hom(Q,A)=Ae is
Ae/fAe=C. Thus the dual is exact through the required degrees
by the Hom(−,P) calculation. Bidualizing recovers the original
sequence on these projectives, giving grade at least n.

For all n simultaneously the minimal resolution in (3) gives
a single infinite coresolution, and adding the identity on P
starts it at A. Conversely a Wakamatsu coresolution starting
at A gives the same dual calculation with quotient A/Af=C.
This proves the assertion on P. If C≠0, L kills P but
not A, so P is not tilting.

## 4. Generation and existence

For M in ℰ, self-orthogonality of P⊕M is precisely the
presilting condition on L M by (1). The analogous assertion
for two such modules is the same formula. For generation,
(2) shows that P and M generate all perfects iff L M
generates the perfects over C. Indeed the inflation of L M
is in thick(P,M), and A is obtained from P and the inflated
C. The reverse implication follows on applying L.

For clarity, if a finite-pd self-orthogonal module T generates
all perfects, it gives an ordinary tilting module. The
realization of bounded complexes in add T is fully faithful
on homotopy classes. This holds first on their terms with
all shifts by self-orthogonality and then on all complexes
by the finite filtrations. Its image is thick by splitting
idempotents in bounded homotopy categories of projectives
over End(T), or by passing to minimal complexes. Thus A has
a minimal representative in add T. Applying Hom(−,T) turns
it into a minimal projective complex with cohomology only in
degree zero since A is projective. It has no positive terms
by minimality, so the initial representative has no negative
terms. Its degree-zero cohomology A therefore gives the
required coresolution.

Finally take an algebra K with a one-dimensional injective
simple S of infinite grade, obtained over every field from
[the two orders of reading a cycle](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md). Write
S=D(e₀K) with e₀ primitive, so e₀K=k e₀ and S is the left
quotient by the complementary ideal. For the prescribed C
put

    A=K⊗ₖ C,                    e=e₀⊗1,           f=1−e.

Then eAf=0 and the left quotient is S⊠C. The tensor of a
projective resolution of S with C gives

    RHom_A(S⊠C,A) ≃ RHom_K(S,K) ⊗ₖ C = 0.

This gives the asserted unbounded range. In particular every
finite list of bounded silting complexes over C occurs after
one common shift into nonpositive degrees. The construction
also transports any failure of a presilting completion among
nonpositive complexes to the corresponding failure of an
ordinary tilting completion containing P, and conversely.

## 5. One complement in each degree

For C=k and eA one-dimensional, the indecomposable complements
to the basic version of P are precisely the M_j of (3),
0≤j≤g, with no upper bound for infinite g. Indeed each M_j
is indecomposable by minimality and §2, with pd j. The
complex k[j] generates, so it gives a complement. Conversely
any indecomposable complement gives an indecomposable complex
over k, hence some k[j]. If j>g we must exclude this even
though §3 used all the earlier shifts.

For that point, the minimal right resolution has after L
only Q at degree −j. All other terms lie in add P by
minimality. Its dual is a partial resolution of _A k
exact in the same range as in §3. Indeed the positive
Ext into P vanishes and Hom(P,Q)=0, exactly the two
conditions used in the converse there. Thus g≥j. This also
classifies every indecomposable in ℰ outside add P in this case.

The same reasoning works with C any nonzero local algebra
for **complements**. A minimal complex over C with terms
at two different extreme degrees has a positive self-map.
Take any map from the bottom degree to the top with a
unit entry. It gives a chain map to the shift by the
difference and cannot be null-homotopic since all homotopies
give radical entries there. Thus an indecomposable presilting
complex must be C[j]. Its one lift outside add P exists
precisely up to the same cutoff, by the preceding resolution
argument with _A C. This last statement uses that Q is the
single indecomposable projective outside add P, since eAe
is local and eAf=0.

For C=k one moreover has, for i>0 and the allowed indices,

    Extⁱ_A(M_m,M_n) = k if m=n+i, and zero otherwise.

Nonzero products along consecutive steps remain nonzero by
(1). When g=∞ these indecomposable tilting complements satisfy
Ω M_{j+1}≃M_j at every step, beginning at the simple projective
Q. The projective Wakamatsu module P then gives at once
failures of tilting-complement finiteness, Wakamatsu tilting
and finite little finitistic dimension on the right. The
simple S gives the failures of Strong Nakayama, Generalized
Nakayama and Auslander–Reiten on the left.
