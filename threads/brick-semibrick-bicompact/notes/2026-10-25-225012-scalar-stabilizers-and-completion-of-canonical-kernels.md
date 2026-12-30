# Scalar stabilizers and completion of canonical kernels

Date: 2026-10-25T22:50:12+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Use the finite left-module notation of
[the fixed tilting framing](2026-10-25-205924-minimal-quotient-profiles-and-a-fixed-tilting-framing.md).
Thus V is a classical tilting A-module, Gamma=End_A(V)^op, and

    H=Hom_A(V,-): T -> Y,
    E=Ext_A^1(V,-): F -> X

are the tilting equivalences. Assume D_k A belongs to T. Let S_i be
all the ordinary A-simples in F, put W_i=E(S_i), and write W for
their direct sum. Work over an algebraically closed field, in arbitrary
characteristic. The pair (X,Y) is a torsion pair. In the application
of Claim 156, Y has finitely many bricks and X is brick-discrete.

The canonical approximation condition gives a presentation with an
actual scalar stabilizer at every brick. It also gives a fully faithful
completion of the kernel. These facts identify a remaining obstruction
by explicit multiplicities and cross-extension groups. They do not bound
that obstruction or prove finite-size uniqueness.

## 1. The framing semibrick generates X as a torsion class

One has

    X=T_Gamma(W),       Y=W^perp.                       (1)

For the nontrivial inclusion, take B in F and induct on dim B. Let
S=soc B, let Q=B/S, and take the torsion sequence

    0 -> tQ -> Q -> fQ -> 0

for (T,F). Let B' be the inverse image of tQ in B. Then B' belongs
to F and B'/S belongs to T, so E(B') is a quotient of E(S), a sum
of the W_i. Also

    0 -> E(B') -> E(B) -> E(fQ) -> 0

is exact. The last term belongs to T_Gamma(W) by induction, since
dim fQ<dim B. This proves E(B) belongs to that torsion class. The
opposite inclusion follows because W belongs to X. Taking right
perpendiculars proves the second equality in (1). In particular W
is a left-finite semibrick: its generated torsion class is functorially
finite.

## 2. Canonical quotients and their scalar stabilizers

Write W_m=direct-sum_i W_i^{m_i}. Consider exact sequences

    0 -> K --j--> W_m --p--> M -> 0                    (2)

with K in Y such that p is a right add(W)-approximation. This is
the [intrinsic full-socle condition](2026-10-25-221733-canonical-evaluations-and-infinite-kernel-types.md#1-the-evaluation-condition-in-the-tilting-model).
It gives

    Hom_Gamma(W_i,M)=k^{m_i}.                          (3)

For two such presentations, every map M -> M' lifts uniquely to a
map W_m -> W_m'. Existence follows from the approximation property
of p'; uniqueness follows from Hom(W_m,K')=0. Consequently

    Hom_Gamma(M,M')
      = {g in Hom_Gamma(W_m,W_m') : g(K) subset K'}.   (4)

This identification respects composition. There is no quotient by an
ideal of maps vanishing on M in (4).

Since the W_i form a semibrick,

    G_m=Aut_Gamma(W_m)=product_i GL_(m_i)(k).

Its orbits on canonical kernels classify their quotient modules.
At a brick quotient its stabilizer is exactly the common scalar
subgroup, and the orbit dimension is

    sum_i m_i^2-1.                                    (5)

For a fixed dimension vector kappa of K, these kernels form an open
locus P_(m,kappa) in Gr_Gamma(kappa,W_m). The condition K in Y is
Hom(W,K)=0, which is open. Under that condition, Hom(W_i,W_m) injects
into Hom(W_i,M), so (3) is the open minimum-dimension condition.
The brick locus is open as well.

The parameter space is still a module-submodule Grassmannian. Scalar
stabilizers do not supply its component dimensions or make its module
equations disappear.

## 3. Relation to the injective-envelope presentation

For I_i=I_A(S_i), retain the fixed sequences

    0 -> L_i=H(I_i) -> U_i=H(I_i/S_i) -> W_i -> 0.

The [earlier Grassmannian model](2026-10-25-215015-reversible-tilting-kernels-and-the-stabilizer-quotient.md)
uses submodules K_tilde of U_m, disjoint from L_m, with U_m/K_tilde
in Y. Projection to W_m maps that locus Omega_(m,kappa) onto
P_(m,kappa).

For a canonical K subset W_m, its inverse image in U_m is an
extension of K by L_m. It splits because K belongs to Y and L_m is
Ext-injective in Y. The lifts K_tilde are exactly the images of its
sections, an affine space under Hom_Gamma(K,L_m).

Every such lift has quotient Z=U_m/K_tilde in Y. To see this, let
B=Tor_1(V,M). The sequence 0 -> L_m -> Z -> M -> 0 gives

    0 -> Tor_1(V,Z) -> B -> I_m.

On S_m=soc B, the last map is the original socle inclusion S_m -> I_m,
by naturality from the fixed sequence for U_m. The socle is essential
in B, so B -> I_m is injective. Thus Tor_1(V,Z)=0, as required.

Writing Q=V tensor K=B/soc B, the fibre dimension is

    dim Hom_Gamma(K,L_m)=dim Hom_A(Q,I_m)
      =sum_i m_i(dim e_i B-m_i).                      (6)

It is constant for fixed m and kappa: the tilting Euler map determines
the dimension vector of Q from kappa. Locally, the sections solve
linear equations of constant rank, so this projection is a Zariski
locally trivial affine-space bundle with the associated relative Hom
vector bundle.

The kernel of Aut_A(I_m) -> Aut_A(S_m) acts transitively on every
fibre. Indeed two reconstructed embeddings B -> I_m that agree on
S_m differ by an automorphism of I_m fixing S_m: extend the isomorphism
between their images using injectivity, and use the essential socle
to see that the extension is invertible. The kernel group is
1+rad End_A(I_m), and the quotient is G_m. Subtracting (6) from the
earlier brick orbit dimension sum_i m_i dim e_i B-1 gives exactly (5).

Thus the earlier larger stabilizer and the present scalar stabilizer
describe different presentations, related by this explicit bundle.

## 4. The fixed-kernel dimension equation

Fix the isomorphism type of K in Y and put

    h_i=dim Hom_Gamma(K,W_i),       h(K)=dim End_Gamma(K).

The monomorphisms K -> W_m with canonical brick cokernel form an open
subset of the vector space Hom_Gamma(K,W_m). If nonempty, this open
subset is irreducible. Its acting group is Aut(K) x G_m, and (4)
identifies its stabilizer algebra with End(M)=k. Therefore every
orbit has dimension

    h(K)+sum_i m_i^2-1.

If X is brick-discrete, there are finitely many possible M of the fixed
dimension vector, and each gives one such orbit. A finite union of
orbits of this dimension can fill the open subset only if

    h(K)+sum_i m_i^2-sum_i m_i h_i=1.                 (7)

In fact there is then exactly one brick orbit: an irreducible open
set has only one dense orbit, and the boundary of that orbit cannot
contain another orbit of the same dimension.

More generally, if a canonical brick presentation exists and

    sum_i m_i h_i-h(K)-sum_i m_i^2+1>0,               (8)

the same open subset has infinitely many quotient isomorphism classes
in X. Their images under Tor_1(V,-) are infinitely many A-bricks in
bounded dimension, contradicting U(A). Negative excess cannot contain
a canonical brick at all, by the orbit-dimension inequality. Thus
(7) is an exact necessary condition in the current proof goal, not
a sufficient condition for a brick presentation to exist.

## 5. Completion by all maps from K to W

First observe that if M is a quotient of W_m, every nonzero map
M -> W_i splits: its composite W_m -> W_i is a nonzero map from
a semisimple object of add(W) to one of its simple objects, and has
a section in add(W). In particular, a brick quotient M not isomorphic
to any W_i has

    Hom(M,W)=0.                                       (9)

For such an M in (2), its components K -> W_i are linearly independent.
Indeed Hom(M,W_i)=0 makes Hom(W_m,W_i) -> Hom(K,W_i) injective.
Consequently

    m_i<=h_i,       a_i=h_i-m_i>=0.                   (10)

Use all maps K -> W_i to form the universal left approximation

    j_h: K -> W_h,
    W_h=direct-sum_i W_i tensor_k Hom(K,W_i)^*.

After choosing bases extending the components of j, this map is
(j,j_a):K -> W_m+W_a. It is monic, and its cokernel N(K) fits into

    0 -> W_a -> N(K) -> M -> 0.                       (11)

The epimorphism W_h -> N(K) is again a canonical right approximation.
Here is a proof that uses the full-socle condition. Applying Tor to
(2), to the presentation of N(K), and to (11) gives modules B,C in F
and exact sequences

    0 -> S_m -> B -> Q -> 0,
    0 -> S_h -> C -> Q -> 0,
    0 -> S_a -> C -> B -> 0,

where soc B=S_m. Every simple submodule of C maps into soc B. Its
inverse image is S_h, because the two quotients are the same Q.
Hence soc C=S_h. The full-socle criterion from Section 2 proves
the asserted approximation property. The universal left approximation
also gives Hom(N(K),W)=0.

Let C_W be the full subcategory of Y consisting of kernels admitting
a canonical presentation. A quotient may have summands in add(W),
but removing those summands from its canonical presentation does not
change the kernel, and leaves a quotient satisfying (9). Thus the
construction applies to every K in C_W. It is coordinate-free in the
displayed tensor-dual form and defines an additive functor

    N: C_W -> X.                                      (12)

This functor is fully faithful. A map K -> K' extends to W_h -> W_h'
by the left approximation property; the extension is unique because
Hom(N(K),W_h')=0. Conversely a map N(K) -> N(K') lifts uniquely to
W_h -> W_h' by the right approximation property and Hom(W_h,K')=0,
and restricts to K -> K'. These operations are inverse. In particular

    End(N(K)) isomorphic to End(K).                   (13)

No exactness on arbitrary short exact sequences is asserted for (12).
Since C_W is a full subcategory of the brick-finite class Y, its image
under (12) has only finitely many bricks. It can still have infinitely
many nonbrick indecomposable objects.

## 6. The remaining excess and its homological meaning

For a canonical brick quotient other than the W_i, (7) and (10) give

    dim End(K)-1=sum_i m_i a_i.                        (14)

If every a_i is zero, M=N(K), so (13) makes K a brick in Y. There
are only finitely many such K, and hence only finitely many such M.
More generally, kernels from any fixed finite isomorphism list give
only finitely many selected bricks: m_i<=h_i gives finitely many
vectors, and Section 4 gives at most one brick for each vector.

The excess has an exact extension-theoretic description. Applying
Hom(-,W_i) to (2) and using (9) gives

    a_i=dim ker[Ext_Gamma^1(M,W_i)
                 -> Ext_Gamma^1(W_m,W_i)].            (15)

Under the tilting equivalence this is

    a_i=dim ker[Ext_A^1(B,S_i)
                 -> Ext_A^1(soc B,S_i)],              (16)

where the arrow is restriction along soc B -> B. Thus the remaining
case has cross-extension classes which become zero on the full socle.
Openness of B does not itself make these cross-extension groups or
the kernels in (16) vanish.

The selected infinite family would have to use infinitely many kernel
isomorphism types and nonzero excess. The completion in (12) controls
their endomorphism rings and gives (14), but neither bounds the excess
nor bounds the sizes of the kernels. A positive value in (8) for an
actually realized canonical brick would contradict U; (7) alone does
not establish realizability at any other multiplicity vector.

## Canonical implications

Strengthen Claim 156 with the scalar-stabilizer kernel presentation
and its exact fixed-kernel dimension equation. Replace the blanket
scalar-stabilizer caution in ACTIVE.md by the distinction between the
two presentations. Keep the full completion, the zero-excess finite
case, and the remaining cross-extension kernel (16) in the route map.
These are proved/agent reductions, not a resolution. No computation,
data/ artifact, manuscript edit, or independent audit was performed.
