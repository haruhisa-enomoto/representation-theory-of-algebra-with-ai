# Positive-degree actions on the positive-gap coefficient module

Date: 2026-10-27T21:09:37.965352+09:00
Agent: /root and /root/canonical_engineering; promoted by /root.

Date: 2026-10-27.
Constructing provenance: /root supplied the simultaneous action cocycles;
/root/canonical_engineering developed the full degree-one gauge count and
this proof. Status: `proved/agent`, not independently audited or
owner-checked. No new numerical computation is used.

## Statement and scope

Let F=Q(ξ), and let B and N be the coefficient ring and the
20-dimensional module of
`threads/commutative-auslander-reiten/notes/2026-10-27-203124-positive-initial-betti-gap.md`.
Use the grading and endomorphism description in
`threads/commutative-auslander-reiten/notes/2026-10-27-203658-initial-gap-endomorphisms-and-actions.md`.
In particular N has homogeneous generators f,u₁,u₂,u₃ of degrees
−1,0,0,0, an embedded free submodule Bf, and

    dim N_(−1)=1,  dim N₀=7,  dim N₁=12,
    End_B(N)₀=F id_N ⊕ H,  dim H=4,
    End_B(N)_j=0 for j<0 or j>2.

Write U=N₁ and V=N₀/(Bf)₀; thus dim U=12 and dim V=3.
The image of u₁,u₂,u₃ identifies V with their three-dimensional
span. Every map that kills f and sends the u_j arbitrarily into U
is a degree-one B-endomorphism. The endomorphism algebra is local
with scalar residue F.

Suppose a commutative F-algebra R acts on N by B-endomorphisms,
extending its given B-action. Assume that, after subtracting its
scalar part, every acting endomorphism has strictly positive
internal degree. Equivalently, the degree-zero radical term H_x
vanishes for every x∈R in the decomposition from the cited note.
There is no bound on the number of acting generators or their
relations. Let W⊂V be the span of the V-components of their images
of f.

If dim W is one or two, then

    dim_F Ext¹_R(N,N) ≥ 20.                            (1)

All twenty guaranteed classes can be chosen to split on restriction
to B. The result does not require R to be finite, B-free, or
relative Frobenius. It therefore excludes in particular every
finite B-free commutative coupling in this branch from being an ARC
witness.

The case W=0 is not decided by this argument. If dim W=3, N is
cyclic over R; for finite B-free R it is nonfree and the usual
cyclic-module argument gives nonzero first self-Ext. Thus this note
closes the positive-degree branch with nonzero top generation.

## 1. The coefficient derivation supplied by the action

The scalar quotient of End_B(N) gives an F-algebra homomorphism
χ:R→F. Put J=ker χ. The hypothesis means that, for every x∈R,

    ρ(x)=χ(x) id_N + G_x + S_x,

where G_x has degree one and S_x has degree two. Define

    r(x)=G_x(f) mod (Bf)₀ ∈ V,
    W=span_F r(R).

These are F-linear maps. A product of two positive-degree
endomorphisms has degree at least two, so its value on f has no
component in degree zero. Taking the degree-zero component of
ρ(xy)f consequently gives

    r(xy)=χ(x)r(y)+χ(y)r(x).                            (2)

Thus r is an augmentation derivation with image W. For b∈B,
the nonconstant parts of bf lie in Bf, so r(b)=0. Also r(1)=0.

This uses the given ordinary R-action and its multiplication. It
does not replace R by a freely generated auxiliary algebra or
discard any of its relations.

## 2. Simultaneous action cocycles

For every F-bilinear map

    S:W × (V/W) → U,

define δ_S(x) on the B-generators of N by

    δ_S(x)(f)=0,
    δ_S(x)(u_j)=S(r(x), u_j mod W).                     (3)

The arbitrary-assignment property stated above makes (3) a
well-defined degree-one B-endomorphism. It kills N₁ and (Bf)₀.
Equivalently, on N₀ it is S(r(x),−) applied after the quotient
N₀→V/W. In particular δ_S(b)=0 for every b∈B.

Both compositions with a radical action vanish:

    ρ(y)δ_S(x)=0=δ_S(x)ρ(y)  for y∈J.                  (4)

For the first equality, the image of δ_S(x) lies in U=N₁,
which every positive-degree endomorphism kills. For the second,
check the generators. The image ρ(y)u_j lies in N₁. The image
ρ(y)f has its degree-zero component in the preimage of W and its
remaining component in N₁. Both are killed by δ_S(x).

Combining (2) and (4) gives the ordinary derivation identity

    δ_S(xy)=ρ(x)δ_S(y)+δ_S(x)ρ(y).                      (5)

Consequently the block matrices

             [ρ(x)  δ_S(x)]
    ρ_S(x) = [ 0      ρ(x)]

define an actual R-module structure on N⊕N and an exact sequence

    0 → N → (N⊕N,ρ_S) → N → 0.                       (6)

Every relation of R is satisfied by (5), simultaneously. These
are ordinary self-extensions, not only individual endomorphism
lifts or necessary deformation equations. They split as B-modules
because δ_S vanishes on B.

The linear map S↦δ_S is injective: r(R) spans W, and the classes
of u₁,u₂,u₃ span V/W. If a=dim W, its domain has dimension

    (dim U)·a·(dim V−a)=12a(3−a).                     (7)

For a=1 or a=2, this is 24.

## 3. At most four independent gauges kill these classes

An extension (6) splits over R exactly when its cocycle is an
inner derivation, up to the immaterial sign convention:

    δ_S(x)=[Z,ρ(x)]  for all x∈R                       (8)

for some F-linear endomorphism Z of N. Since δ_S vanishes on B,
(8) forces Z to commute with the coefficient B-action. Thus
Z∈End_B(N), and the known graded End profile gives

    Z=Z₀+Z₁+Z₂,   Z₀=c id_N+H_Z,   H_Z∈H.

There are no negative-degree terms. Each radical acting
endomorphism has degree at least one, so the degree-one component
of the commutator in (8) is precisely

    [Z,ρ(x)]₁=[H_Z,G_x].                              (9)

All scalar terms commute; Z₁ and Z₂ can only contribute to
degree at least two. The cocycle δ_S is entirely of degree one.
Therefore every δ_S that is a coboundary belongs, as a map
R→End_B(N)₁, to the image of the linear map

    H → Hom_F(R,End_B(N)₁),
    H₀ ↦ (x↦[H₀,G_x]).                               (10)

This image has dimension at most four. Possible higher-degree
commutator equations only further restrict (8); they cannot
increase this upper bound. Since S↦δ_S is injective, the kernel
of its class map into Ext¹_R(N,N) has dimension at most four.
Equations (7) and (10) prove the slightly more general estimate

    dim_F Ext¹_R(N,N) ≥ 12a(3−a)−4.

For a=1,2 this is (1).

## 4. The cyclic endpoint and field scope

If W=V, the image of Rf in N/m_BN contains f and all three u_j
classes. Nakayama's lemma over B gives Rf=N. For finite B-free R,
this cyclic module cannot be free over R: its dimension 20 is
not divisible by dim_F B=8, whereas any R-free module is B-free.
After passing to the unique local factor acting on the
indecomposable N, write N=R/I with I nonzero and proper. Applying
Hom_R(−,N) to 0→I→R→N→0 gives

    Ext¹_R(N,N)=Hom_R(I,N) ≠ 0;

the last inequality follows from any nonzero map from the top of
I to the socle of N. Restriction Hom_R(R,N)→Hom_R(I,N) is zero
because I annihilates N.

All assertions in Sections 1–3 are exact over F=Q(ξ), using the
previously established all-parameter End description. They also
persist after every field extension of F. They do not extrapolate
an infinite Ext computation from a rational specialization. No
new QPA calculation, finite search, or independent proof audit is
part of this argument.

The simultaneous self-extensions constructed here are action
deformations with fixed coefficient module N. This is different
from assuming that the nineteen highest coefficient self-Ext
classes extend to every action. That assumption is neither used
nor asserted.
