# Visible negative actions are already associative

Date: 2026-09-16T02:21:50+09:00
Agent: Codex

## Outcome and scope

The compatible visible-action bifunctor M from the
[global-action argument](2026-09-15-223342-global-negative-actions.md)
automatically satisfies both alternating associativity identities with E.
This holds over Ab for every essentially small extriangulated category,
without Hom-finiteness or enough projectives or injectives.

Consequently C, E, and M extend to an associative category with all
integer shifts, preserving degrees zero, one, and minus one. In the
Hom-finite k-linear setting, the known global-action theorem also makes
the connecting maps onto all required degree-zero Hom kernels.
This is stronger than compatibility of actions alone, but it is not a
triangulated realization: negative-term exactness can still fail.

For a proposed repair by invisible morphisms, we give a precise
necessary and sufficient test for extending these pairings associatively.
Its input is the proposed bimodule extension; it neither constructs that
extension nor supplies its required exactness. These statements are
`proved/agent`, not owner-checked.

## 1. Pairings and notation

For n∈M(B,C), write

    α_n:E(-,B)→C(-,C),       β_n:E(C,-)→C(B,-).

The defining compatibility says

    α_n(e)^*ζ=β_n(ζ)_*e,                                    (1)

for e∈E(A,B) and ζ∈E(C,W). Treat E as degree +1
and M as degree −1. The two evaluation pairings are

    n e=α_n(e)∈C(A,C),
    ζ n=β_n(ζ)∈C(B,W).

They are balanced bimodule maps, by naturality and by the definition
of the two actions on M. The degree-zero actions are the ordinary
bimodule actions. Throughout, products are written with the later
map on the left; shifts in a typed product are implicit.

Equation (1) is precisely the E–M–E associativity identity. The
point to prove is the other identity, involving two negative factors.

## 2. The M–E–M identity is forced by visible compatibility

Take n∈M(B,C), e∈E(A,B), and n'∈M(D,A).
Both (n e)n' and n(e n') belong to M(D,C).
We compare their two visible components.

For ξ∈E(Z,D), the α-components are

    α_{(ne)n'}(ξ)=α_n(e) α_{n'}(ξ),
    α_{n(en')}(ξ)=α_n(β_{n'}(e)_*ξ).

Compatibility (1) for n' gives

    β_{n'}(e)_*ξ=α_{n'}(ξ)^*e.

Naturality of α_n identifies these two expressions. For
ζ∈E(C,W), the β-components are

    β_{(ne)n'}(ζ)=β_{n'}(α_n(e)^*ζ),
    β_{n(en')}(ζ)=β_n(ζ) β_{n'}(e).

Now use (1) for n and naturality of β_{n'}.
Both components agree, and an element of M is its pair of
components. Therefore

    (n e)n'=n(e n').                                       (2)

No exactness or finiteness enters this proof. More generally it
works for an additive category and any biadditive E, with M
defined by (1). Every subbimodule M₀⊆M inherits the same identity:
the products in (2) are its degree-zero bimodule actions and
therefore remain in M₀.

## 3. Integer shifts without collapsing the initial degrees

Apply the tensor normal-form lemma in Section 1 of the
[higher-negative note](2026-09-15-225617-higher-negative-generators.md).
Both alternating contraction identities are now verified. It gives
a Z-graded category G with

    G⁰=C,       G^r=E⊗_C⋯⊗_C E          for r>0,
    G^{-r}=M⊗_C⋯⊗_C M                  for r>0.              (3)

The products contract adjacent opposite-sign factors using the two
evaluation pairings. Disjoint contractions commute; overlapping
contractions agree by (1) and (2). Thus reduction to a pure-sign
tensor word is well-defined. In particular no relations collapse
C, E, or M. The proof works with tensor products of additive
bimodules over Ab, without flatness assumptions.

Take formal objects A[r] and put

    Hom(A[r],B[s])=G^{s-r}(A,B).

After adjoining finite biproducts, the operation A[r]↦A[r+1]
is an additive autoequivalence. The degree-zero copies of C are
full, and Hom(A[0],B[1]) is exactly E(A,B).

Now assume C is Hom-finite and k-linear over a field.
The global-action theorem proves that for every conflation
A --f--> B --g--> C realizing δ, the two connecting maps

    M(X,C)→C(X,A),       n↦δ n,
    M(A,Y)→C(C,Y),       n↦n δ

cover respectively ker(f∘-) and ker(-∘g). Thus the first-shift
model also passes the required exactness at degree-zero Hom terms.

It need not pass exactness at its M terms. In the family D_R,
the visible bifunctor has a nonzero kernel at M(X,Q) which the
preceding M(X,X) map does not cover; see the
[invisible-repair note](2026-09-15-224754-invisible-negative-repair.md),
Section 2. Hence (3) is not a general triangle construction.

There is also a useful terminal property. Any bimodule N equipped
with the two balanced evaluations into C and satisfying E–N–E
associativity maps naturally to M by its visible components.
If N also satisfies N–E–N associativity, this map preserves both
pairings and both bimodule actions. Its kernel consists exactly of
the morphisms invisible to every extension in both directions.
The map need not be onto M; its image can be a proper M₀.

## 4. Invisible annihilation is already a first-shift condition

Define ideals A and B of C as follows:

- A is generated by maps a:U→V killed by some inflation
  i:V→V', so ia=0.
- B is generated by maps b:U→V killing some deflation
  d:U'→U, so bd=0.

Suppose N has balanced evaluations, both alternating associativity
identities, and connecting maps covering the degree-zero Hom kernels
as in Section 3. Put K=ker(N→M). Then

    K:(C/A)ᵒᵖ×(C/B)→Ab.                                  (4)

In other words A annihilates its first argument and B its second.

Here is a proof using only the first-shift data. If ia=0,
complete i to a conflation V→V'→W with class δ∈E(W,V).
The kernel-covering property gives n'∈N(U,W) with δ n'=a.
For k∈K(V,Y), associativity and invisibility give

    k a=k(δ n')=(k δ)n'=0.

Dually, if bd=0, complete d to a conflation Z→U'→U
with class ε∈E(U,Z). Write b=n ε by kernel covering.
For k∈K(X,U),

    b k=(n ε)k=n(ε k)=0.

Bifunctoriality extends this to the generated ideals. No higher
negative groups, cones, or ambient triangulated category were used.
Thus (4), previously proved for actual ambient realizations, is
already necessary for any associative first-shift repair with the
required degree-zero coverage.

## 5. An explicit associativity obstruction for a proposed repair

Fix a subbimodule M₀⊆M, and a pointwise exact sequence of
additive bimodules

    0→K→N --π--> M₀→0,                                    (5)

where K satisfies (4). Give N its two evaluations by composing
π with those of M₀. There is a canonical bimodule map

    D_N:M₀⊗_C E⊗_C M₀→K,                                 (6)

defined on typed elements m,e,m' by choosing lifts n,n' and setting

    D_N(m,e,m')=(n e)n'−n(e n').                            (7)

First, (7) lands in K: its image in M₀ is zero by Section 2.
Second, it is independent of the two lifts. To see this, note that
every visible product m e is in B, and every e m' is in A.
Indeed, if e is realized by an inflation followed by a deflation,
naturality makes the former product kill that deflation and the
latter be killed by that inflation. Replacing n by n+k changes
(7) by −k(e n'), which is zero by (4); replacing n' by n'+k'
changes it by (n e)k', also zero. Bilinearity, balancing, and
outer bimodule naturality follow from those of the pairings and
actions. These facts define (6) without a natural or additive
choice of lifts.

The following equivalence is exact:

    N defines an associative first-shift category with the given
    evaluations if and only if D_N=0.                      (8)

The E–N–E identity already holds because it holds after applying
π and its value is in E. All associativity identities involving
a degree-zero map are balancedness or bimodule functoriality.
The only remaining identity is N–E–N, which is precisely (7).
If it vanishes, the tensor construction also adjoins all integer
shifts while preserving C, E, and this chosen N.

Thus a nonzero D_N rules out a proposed N as the negative
morphisms induced by any triangulated realization. It does not
rule out the original C: a different extension (5), a different
visible image M₀, or both might work. Even D_N=0 does not
establish negative exactness or the possibility of cone completion.

The obstruction depends only on the equivalence class of (5) and
is additive in that class. More precisely it gives a homomorphism

    Ext¹_bimod(C)(M₀,K)
        → Hom_bimod(C)(M₀⊗_C E⊗_C M₀,K).                 (9)

Here Ext¹ denotes equivalence classes of bimodule extensions with
their Baer sum. To verify additivity, form the fiber product of
two extensions over M₀. Formula (7) there has value
(D_{N₁},D_{N₂}) in K⊕K. Pushing out along addition
K⊕K→K, which constructs their Baer sum, gives D_{N₁}+D_{N₂}.
For a split extension the degree-zero products act trivially on K
by (4), so its obstruction is zero. Equivalence of extensions
preserves (7). These observations prove (9); in the k-linear
setting it is k-linear by the analogous scalar pushout.
Thus, for fixed M₀ and K, the associative extension classes
are exactly the kernel of this explicit homomorphism. Negative
exactness imposes additional conditions on representatives of
those classes and has not been inferred from this kernel test.

## 6. What this changes in the general attack

The route now separates into three distinct questions.

First, find a visible image M₀ which covers every required
degree-zero kernel. In the Hom-finite setting M itself does so,
and its associative first-shift structure is automatic.

Second, construct a bimodule extension (5) with the required
negative exactness, the intrinsic annihilation (4), and D_N=0.
The D_R repair verifies that such an extension sometimes must be
nonsplit. A split extra summand cannot fix failed exactness of M.
There is no proof here that this second step always succeeds.

Third, after that repair, impose higher exactness and adjoin cones
without changing C or E. Even a valid associative negative first
structure may need new degree-minus-two morphisms, as the earlier
D_R test proves. The tensor normal form establishes preservation
only before these further relations are imposed.

The focused literature check located the already available
Gorsky–Nakaoka–Palu papers
[arXiv:2103.12482v1](https://arxiv.org/abs/2103.12482v1) and
[arXiv:2303.07134v2](https://arxiv.org/abs/2303.07134v2).
The latter explicitly distinguishes universal balanced extensions
from the one-sided constructions (local
`source/MutationExtricats.tex`, lines 4177–4250) and gives
conditional constructions, not the general repair asserted nowhere
above (lines 4140–4146). The results of this note are direct
algebraic arguments; no novelty claim is made.

## Canonical implications

Strengthen the global-action claim by including associative integer
shift completion, keeping negative exactness explicitly open. Use
(6)–(8) as the algebraic test for a proposed invisible repair and
(4) as its intrinsic coefficient restriction. Do not treat a failure
for one N as a counterexample for C. No computation or data files
were produced, and the unrestricted realization goal remains open.
