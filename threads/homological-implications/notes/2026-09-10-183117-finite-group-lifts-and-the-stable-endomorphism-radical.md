# Finite group lifts and the stable endomorphism radical

Date: 2026-09-10T18:31:17+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full independent exact-text audit by /root/fresh_nakayama_route passes
Scope: finite-dimensional algebras over a field; actual ordinary group actions and modules

## 1. The external construction and its exact assumptions

Let A be a finite-dimensional symmetric k-algebra and let M be an
indecomposable nonprojective finite left module satisfying

    Ext_A^n(M,M)=0 for every n>0.

Put B=End_A(M), and let E be its stable endomorphism algebra, obtained
by quotienting out maps through finite projective A-modules. Assume
E/rad E=k. The projective-factor ideal is proper and lies in rad B:
an invertible map factoring through a projective would make M
projective. Consequently B/rad B=k as well.

Let a finite group G act on A by k-algebra automorphisms, and suppose
M has an ACTUAL compatible action theta_g:

    theta_g(a m)=g(a) theta_g(m),
    theta_g theta_h=theta_(gh).

Thus M is an ordinary module for S=A semidirect G. Existence of such
an action is an extra hypothesis. An abstract action on E, or a
collection of module isomorphisms without the cocycle identity, does
not supply it. Write g.b=theta_g b theta_g^(-1) for the induced
actions on B and E.

The algebra S is Frobenius, hence self-injective. To see this directly,
choose a symmetrizing functional tau on A and set

    lambda(sum_g a_g g)=tau(a_1).

The pairing lambda(xy) pairs the block Ag nondegenerately with
Ag^(-1), by the form (a,b) -> tau(a g(b)). Therefore it is
nondegenerate, with no restriction on the characteristic.
If tau is G-invariant, this functional is symmetrizing: for h=g^(-1),

    tau(a g(b))=tau(b g^(-1)(a)),

and both sides of the trace identity vanish for all other pairs of
group blocks. Without the invariant-functional hypothesis, this
argument asserts self-injectivity, not symmetry.

Restriction of an S-projective is A-projective since S is free as
a left A-module. Hence M remains nonprojective over S. Also
End_S(M)=B^G is split local: an invariant element with nonzero
residue is a unit whose inverse remains invariant, while its
zero-residue ideal is nilpotent. Thus M remains indecomposable.

## 2. Full self-orthogonality decides the modular case

Negron's first-quadrant spectral sequence is

    H^p(G,Ext_A^q(M,M)) => Ext_S^(p+q)(M,M).

The assumed vanishing leaves only q=0. There is no incoming or
outgoing differential, so its edge gives natural isomorphisms

    Ext_S^n(M,M) = H^n(G,B)                 for every n>=0.       (1)

Every conjugation action preserves the residue map B->k and fixes
the scalar section. Thus B=k.1 direct-sum rad B as G-modules, and

    H^n(G,k) is a direct summand of Ext_S^n(M,M).                 (2)

If |G| is invertible in k, averaging kills positive group
cohomology with every coefficient module; M stays fully
self-orthogonal over S.

If char k=p divides |G|, positive H^*(G,k) is nonzero. The explicit
argument in Boundedness claim 106, cited below, even supplies a
nonzero class in degree

    D=2(p-1)|G|/p.

For completeness, restrict the Chern classes of the complex regular
representation to C_p. With h=|G|/p and x the nonnilpotent reduction
of a character's integral degree-two class, the total Chern class
restricts to (1-x^(p-1))^h. Its highest coefficient
(-1)^h x^((p-1)h) is nonzero. Naturality gives a nonzero mod-p
class of G in degree D; extending F_p to k preserves it.
Equation (2) then gives Ext_S^D(M,M) nonzero.

Therefore, for this split local fully self-orthogonal source, an
actual finite group lift is fully self-orthogonal if and only if
|G| is invertible in k. This assertion consumes all the original
positive self-Ext vanishings; it is not the two-row transgression
argument for the old Liu--Schulz example.

## 3. The stable endomorphism algebra of a nonmodular lift

Assume |G| is invertible in k. Let P_A be the projective-factor
ideal in B, and P_S the projective-factor ideal in B^G. Restriction
gives P_S contained in P_A intersect B^G. The reverse inclusion
has a direct finite factorization.

Suppose f in B^G factors as M --a--> P --b--> M for a finite
A-projective P. Define maps through the finite S-projective S tensor_A P:

    i(m)=|G|^(-1) sum_g g tensor a(theta_(g^-1)(m)),
    j(g tensor p)=theta_g(b(p)).

Here the symbol g in the tensor means the corresponding group
element in S. The skew relation makes i A-linear; reindexing
the sum makes it G-equivariant. The formula for j is balanced
over A and gives an S-linear map. Since f is invariant,

    j i(m)=|G|^(-1) sum_g theta_g f theta_(g^-1)(m)=f(m).

Thus P_S=P_A^G. Exactness of invariants yields the actual algebra
isomorphism

    End_st-S(M) = (End_st-A(M))^G = E^G.                         (3)

In particular the lift is a stable brick exactly when

    (rad E)^G=0.                                                (4)

This criterion is meaningful only for an actual action from
section 1. It does not assert that every stable local algebra
admits such an action realizable on A and M.

Even ordinary commuting actions cannot supply a reduction. If
G acts trivially on A, then theta defines an algebra map kG->B.
Its image is semisimple by Maschke's theorem. Its intersection
with rad B is a nilpotent ideal of a semisimple algebra, hence
zero. The image therefore embeds into B/rad B=k and equals k.
All theta_g are scalars. Their conjugation fixes E, so (3)
retains the whole original stable endomorphism algebra.

## 4. Tensor-permutation constructions never remove a nonzero radical

Suppose now rad E is nonzero. Choose alpha in rad B with
nonzero stable class. It is an ordinary nilpotent endomorphism
because rad B is nilpotent.

For any integer r>=1 put

    A_r=A tensor_k ... tensor_k A,
    M_r=M tensor_k ... tensor_k M.

Let G be any subgroup of S_r, acting by the literal permutation
of tensor factors on both A_r and M_r, and set S_r,G=A_r semidirect G.
Character twists of this linearization give the same conjugation
action and do not change the conclusions below.

Tensoring finite-term projective resolutions over k and applying
the ordinary Kunneth theorem gives

    End_(A_r)(M_r)=B tensor_k ... tensor_k B,
    Ext_(A_r)^n(M_r,M_r)=0 for every n>0.                        (5)

The resolutions may be infinite: each fixed total degree has
only finitely many summands, so no infinite-product totalization
is involved. The algebra B tensor^r is split local: the ideal
generated by the r radical factors is nilpotent and its quotient
is k. Thus M_r is indecomposable. Restricting to the first A
factor identifies M_r with a positive finite number of copies
of M, so M_r is not A_r-projective.

The tensor symmetrizing functional tau tensor^r is invariant
under every permutation. Hence S_r,G is symmetric in every
characteristic, by section 1.

Consider the actual endomorphism

    alpha_r=alpha tensor_k ... tensor_k alpha.

It is nonzero, nilpotent and G-invariant. Crucially, its stable
class over A_r is also nonzero. If alpha_r factored through an
A_r-projective, restriction to the first A would make it factor
through an A-projective. For r>1 choose v in M tensor^(r-1)
and a k-linear functional ell with

    ell(alpha tensor^(r-1)(v)) != 0.

Sandwich the restricted factorization between the A-linear maps

    M -> M_r,        m -> m tensor v,
    M_r -> M,        m tensor w -> ell(w)m.

The composite is that nonzero scalar times alpha, contradicting
its nonzero stable class over A. For r=1 this is the original
assumption. This also proves that alpha_r cannot factor through
an S_r,G-projective, since restriction to A_r preserves projectives.

Consequently every one of these actual skew-group modules has
a nonzero nilpotent stable endomorphism. More precisely:

* If |G| is invertible in k, M_r remains an indecomposable
  nonprojective fully self-orthogonal module over the symmetric
  S_r,G, and its stable endomorphism algebra is not a division algebra.
* If char k divides |G|, M_r has a nonzero positive self-Ext over
  S_r,G by (1)--(2), and it still has the nonzero nilpotent stable
  endomorphism alpha_r.

This is a full-hypothesis obstruction to stable-brick extraction
by tensor powers, permutation skew groups and character twists.
It does not rely on the existence of a known nonprojective
fully self-orthogonal example: it applies conditionally to every
such input and keeps its complete self-Ext information.

## 5. What remains unproved

A genuinely new nonmodular action on A and M satisfying (4)
would give an external stable-brick reduction over a self-injective
algebra. An invariant symmetrizing functional would retain symmetry.
The available hypotheses on an arbitrary TC2 witness supply
neither such an action nor such a functional. The tensor-permutation
construction has actual symmetry but fails (4) by section 4.

No general stable-brick reduction, symmetry-to-self-injectivity
equivalence, or resolution of TC2 is asserted. This route does
not invoke internal presilting extraction, already excluded by
HI113, or the cyclic Nakayama completion of HI128, which has its
separate mixed-Tor obstruction.

## 6. Sources and provenance

The local catalog was checked before using skew-group literature.
The load-bearing spectral sequence is Cris Negron, *Spectral
Sequences for the Cohomology Rings of a Smash Product*,
[arXiv:1401.3551v2](https://arxiv.org/abs/1401.3551v2).
The exact local source is `references/items/arxiv/1401.3551v2/source/arxiv-source.tex`,
lines 1888--1911 for the cochain identification and 1919--1942
for the spectral sequence and its proof. These passages were
read in this task. Its group-algebra specialization works in
arbitrary characteristic.

The already source-checked positive group-cohomology calculation
is in `threads/boundedness-counterexample/notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md`,
sections 4--5 and 7. Its Chern-class input is Leonard Evens,
*On the Chern classes of representations of finite groups*,
Transactions of the AMS 115 (1965), 180--193,
DOI 10.1090/S0002-9947-1965-0212099-X. The calculation needed
here is repeated in section 2; no new extraction was performed.

The factorization in section 3 and the nonzero stable tensor
endomorphism in section 4 are supplied explicitly here. No
publication novelty is claimed.

The Nakayama agent independently audited all six sections and the exact
Negron passage at 2026-09-10T18:10:57+09:00. The lead subsequently
read and checked the complete proof and the same source passage.

## Canonical implications

Claim 131 records the exact finite-group criterion and the obstruction
to removing a stable endomorphism radical by tensor permutations.
An actual nonmodular action with no radical invariants remains a
possible external reduction; its existence is not supplied.
