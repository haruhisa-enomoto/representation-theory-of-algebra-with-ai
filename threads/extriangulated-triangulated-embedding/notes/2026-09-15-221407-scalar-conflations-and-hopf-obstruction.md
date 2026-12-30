# Scalar self-conflations and the exotic–Hopfian test

Date: 2026-09-15T22:14:07+09:00
Agent: Codex

## Outcome

The first general-scope obstruction test of the full-resolution campaign
does not distinguish extriangulated categories from triangulated ones.
We prove the following without a field, finiteness, idempotent-completeness,
or enhancement assumption.

If an extriangulated category contains a conflation

    X --n--> X --n--> X --δ⇢,                                  (1)

where n denotes an integer times the identity, then either X=0 or

    n≡2 mod 4,       4 id_X=0.

Moreover there is an extension θ with s(θ)=[X→0→X] and δ=nθ.
Thus the scalar self-conflation already supplies a zero-middle
self-suspension inside the extriangulated category.

With the local suspension data specified in Section 4, the orthogonality
of exotic and Hopfian objects likewise follows inside an extriangulated
category. These are `proved/agent` route exclusions, not a proof of
triangulated realizability. No novelty is claimed.

## 1. Literature input and the test

Fernando Muro, Stefan Schwede, and Neil Strickland,
*Triangulated categories without models*,
[arXiv:0704.1378v2](https://arxiv.org/abs/0704.1378v2),
Invent. Math. 170 (2007), 231–241, use exotic and Hopfian objects to
separate arbitrary triangulated categories from topological ones.
The versioned source was fetched with the repository helper. In local
`references/items/arxiv/0704.1378v2/source/arxiv-source.tex`, lines
529–610 contain the definitions, the scalar-triangle restriction, and
the orthogonality proof.

An exotic object there has a triangle X→X→X with its first two maps
equal to 2. A Hopfian object A has a morphism η:ΣA→A, annihilated by
2, such that a triangle A --2--> A --i--> C --q--> ΣA satisfies
iηq=2 id_C. Their orthogonality is an identity in arbitrary triangulated
categories, not just an enhancement obstruction. It was therefore a
candidate test for incompatible pieces in an extriangulated category.

The argument below checks that the test is already intrinsic when its
local suspension witnesses are present.

We use Nakaoka–Palu,
[arXiv:1605.05607v4](https://arxiv.org/abs/1605.05607v4), local
`references/items/arxiv/1605.05607v4/source/arxiv-source.tex`:

- lines 1298–1305, the two six-term Hom–E exact sequences;
- lines 1470–1514, Proposition `PropBaer` and its dual;
- lines 2120–2180, the local rotation argument in `PropTriaExt`.

We use the last argument locally, not its global autoequivalence hypothesis.
Section 2 gives the precise local statement needed here.

## 2. Local rotation from one zero-middle conflation

Suppose ω∈E(S,A) realizes A→0→S. Then

    C(W,S) → E(W,A),       h ↦ h*ω

is an isomorphism for every W, by Hom–E exactness. Given a conflation
A --f--> B --g--> C realizing δ, let h:C→S be the unique morphism
with h*ω=δ. Then

    s(f_*ω)=[B --g--> C ---h--> S].                            (2)

Here the second arrow is minus h. This uses no suspension functor on
other objects. To see it, apply the dual Baer diagram to the two
conflations with first object A. As in the cited local rotation proof,
it gives maps e:M→C, e':M→S, m':B→M with

    s(0_*δ)=[0→M --e--> C],
    s(f_*ω)=[B --m'--> M --e'--> S],
    e m'=g,       e*δ+e'*ω=0.

The first equality makes e an isomorphism. The last equality and the
displayed Hom–E isomorphism give e'=-h e. Transporting the second
conflation along e proves (2).

## 3. Scalar self-conflations force a self-suspension and the sign constraint

Assume (1). Composition of its two maps gives n² id_X=0.
The Hom–E sequence at the extension terms gives exactness of

    E(X,X) --n--> E(X,X) --n--> E(X,X).

Since nδ=0, choose θ with nθ=δ. The left and right actions of an
integer on any biadditive functor agree; no extra linearity is being
assumed.

Realize θ by X --a--> B --b--> X. The morphism of extensions
(id_X,n id_X):δ→θ has a realization with middle map u:X→B. Thus

    u n=a,       b u=n²=0.

Weak-kernel exactness gives u=a v for some v∈End(X). Therefore
a(1-vn)=0. Since (vn)²=0, the factor 1-vn is invertible, and a=0.

Hom–E exactness now makes b a split monomorphism: choose r:X→B
with rb=id_B. Since b*θ=0, also b*δ=0. Apply Hom–E exactness to
(1) to obtain v':B→X with n v'=b. Naturality of integer multiplication
then gives

    n id_B=r(n id_X)b=r(n² id_X)v'=0,
    b=(n id_X)v'=v'(n id_B)=0.

Because b is a split monomorphism, B=0. We have proved

    s(θ)=[X→0→X],       δ=nθ.                                (3)

Apply local rotation (2) with ω=θ to (1). Its representing map h is
n id_X, and n_*θ=δ, so

    s(δ)=[X --n--> X ---n--> X].

This and (1) realize the same extension with the same endpoints.
Their middle comparison is an automorphism w with

    w n=n,       (-n)w=n.

Integer multiplication commutes with w. Consequently 2n id_X=0.
Exactness of End(X) --n--> End(X) --n--> End(X) supplies f with
2 id_X=n f. Hence 4 id_X=n²f²=0.

If n is odd, the equations n² id_X=0 and 4 id_X=0 force X=0.
If n is divisible by 4, then n id_X=0 and exactness of the same
Hom sequence forces End(X)=0. Otherwise n≡2 mod 4, as claimed.

This proof strengthens the usefulness of the sign check: an odd-scalar
self-conflation is not a candidate that fails only after embedding.
It is already incompatible with the extriangulated axioms.

## 4. Exotic–Hopfian orthogonality is also intrinsic

Let X admit (1) for n=2. Thus 4 id_X=0 and δ=2θ with the
zero-middle realization (3).

Suppose there are conflations and morphisms

    A → 0 → S --ω⇢,
    A --2--> A --i--> C --β⇢,
    q:C→S,       q*ω=β,
    η:S→A,       2η=0,       iηq=2 id_C.                       (4)

These are the local extriangulated versions of the suspension and
Hopf witnesses. We prove C(X,A)=C(A,X)=0.

For f:X→A, (ET3) completes the square on the first two maps of
(1) and the second conflation in (4), giving g:X→C with

    i f=2g,       g*β=f_*δ=2 f_*θ.

The isomorphism C(X,S)≅E(X,A) induced by ω lets us write
f_*θ=u*ω for a unique u:X→S. It follows that qg=2u, and hence

    i f=2g=iηqg=2iηu=0.

Hom exactness of A --2--> A --i--> C now gives f=2f' for some
f':X→A. The same statement holds for every f', so f is divisible
by 4 and is zero. Thus C(X,A)=0.

For the other direction, rotate the second conflation in (4) twice
using the first one and (2). This gives

    A --i--> C ---q--> S --2ω⇢,
    C ---q--> S ---2--> S --i_*ω⇢.

Negating the middle object in the second sequence identifies it with
C --q--> S --2--> S, with the same extension i_*ω.
In the opposite category, this is a conflation S --2--> S --q--> C.
Together with the opposite zero-middle conflation S→0→A and the
same η, it satisfies precisely (4), with S as its Hopfian object:
the opposite connecting map is i, and the Hopf equation is still iηq=2.
The already-proved direction in the opposite category yields
C(S,X)=0. Finally the two zero-middle conflations give isomorphisms

    C(A,X) ≅ E(S,X) ≅ C(S,X)=0.

This proves both directions without an ambient triangulated category.

## 5. Consequence for the campaign

The exotic–Hopfian separation theorem cannot be used by installing all
of (4), an exotic self-conflation, and a nonzero cross-morphism in an
additive category: those data already violate extriangulated axioms.
Omitting the suspension or Hopf witnesses removes the obstruction unless
a separate argument proves that every triangulated realization supplies
them with the required relations. An arbitrary target need not be
topological, so it does not supply Hopf maps automatically.

The general question is still open. This check also reinforces that a
universal positive construction cannot be required to have a dg or
topological target: triangulated input can itself be nonenhanceable.
No computation was performed and no data files were produced.

## Canonical implications

Record the scalar and Hopf tests as intrinsic exclusions in the live
campaign map. They are not nonembedding certificates and do not change
the universal realization criteria in the claim catalog. Continue with
negative-extension exactness or a genuinely stronger compatibility
requirement of arbitrary triangulated enlargement.
