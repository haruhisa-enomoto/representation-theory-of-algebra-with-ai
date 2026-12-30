# Selective higher cells preserve an eventual counit but not compactness

Date: 2026-10-10T09:57:28+09:00
Agent: /root/cotilting_construction; eventual-counit direction by /root.
Constructing agent: `/root/cotilting_construction`.
Status: proved/agent; not independently audited or owner-checked.
Root identified the essential distinction between failure of the full
counit and failure of an eventual counit, prompting this continuation.

## 1. Result and relation to the preceding construction

Use the actual smooth connective source S, reset f, and the finite
perfect-cell extension B=S_N constructed in
[the finite cross-cell repair note](2026-10-10-095728-selective-higher-cells-and-the-shifted-counit-kernel.md).
Write g=f_N:B -> B and i:S -> B. The construction retains gi=if,
with coherent dg representatives when necessary. Let

    F=S_f tensor_S^L -,       F_B=B_g tensor_B^L -.

Their actual right adjoints on unbounded derived categories are
restriction along f and g. The old counit of F is invertible, by the
inherited construction. The new source was obtained by killing

    K_j=q_j H^-1(S)e_(j+1),        j=0,...,N,

using finitely many perfect bimodule cells P_j[2]. The attaching maps
P_j[1] -> S represent the inclusions of the K_j. In particular P_j is
a retract of finitely many copies of S q_j tensor_Q e_(j+1) S;
the idempotents here are derived idempotent summands, not assumed
central chain elements.

NEW CONCLUSIONS:

1. The ACTUAL new counit epsilon_B satisfies

       F_B^a(epsilon_B) is invertible for every a>=N+1.          (1)

2. Res_g(B) is nevertheless noncompact. Thus the right adjoint does
   not preserve Perf(B).

The previous note's nonzero kernel proves only that exponent zero
fails. It does not exclude(1), which is established here by an actual
comparison of the counit maps.

## 2. One-sided disappearance of the relative cells

Put l=N+1. For a>=l and j<=N one has

    H^0(g^a)(q_j)=psi^a(q_j)=0.

Extension on the left therefore kills the perfect idempotent summand
B q_j, and hence

    B_(g^a) tensor_S^L P_j = 0.                     (2)

This uses the left support of P_j. It is stronger than merely saying
that its degree-zero cohomology is killed: the transported idempotent
is zero in H^0 of the endomorphism algebra, so the corresponding
perfect summand itself is zero.

Consider the natural right-action map

    mu_a:B_(g^a) tensor_S^L B -> B_(g^a).            (3)

It is a map of left B, right B bimodules. The tensor-algebra filtration
of the relative cell extension B/S has successive graded terms formed
from nonempty words in P_j[2]. After tensoring on the left by B_(g^a),
each such word is zero by(2), already at its first new cell. Thus the
unit inclusion

    B_(g^a) -> B_(g^a) tensor_S^L B

is a quasi-isomorphism of underlying complexes. Its composite with
the action map(3) is the identity, so(3) is a quasi-isomorphism.
The filtration is exhaustive; derived tensor and homotopy colimits
commute, so no finite word-length bound is assumed. The attaching
differential lowers word length and is retained throughout.

Consequently, for every left B-module Y, the actual change-of-rings
map is invertible:

    B_(g^a) tensor_S^L Y -> B_(g^a) tensor_B^L Y,     a>=l.       (4)

Indeed the left side is
(B_(g^a) tensor_S^L B) tensor_B^L Y, and(3) applies. Statements(3)
and(4) hold for the chosen maps, not just for isomorphism classes of
objects.

## 3. Comparison of the actual counits

The kernel of F_B^a epsilon_B is the actual multiplication map

    B_(g^(a+1)) tensor_B^L {}_g B -> B_(g^a).        (5)

At chain level its formula is b tensor c |-> b g^a(c), interpreted
with derived resolutions. If a>=l, use(4) at a+1 to replace the
middle tensor in(5) by tensor over S. Because gi=if, its source becomes

    B tensor_S^L
      (S_(f^(a+1)) tensor_S^L {}_f S)
      tensor_S^L B.

The old ACTUAL counit, after application of F^a, is the isomorphism

    S_(f^(a+1)) tensor_S^L {}_f S -> S_(f^a).

Base change on the two outer sides gives an isomorphism onto

    B tensor_S^L S_(f^a) tensor_S^L B
      = B_(g^a) tensor_S^L B.

Finally apply(3) at a. The resulting composite is exactly(5):
on the displayed representatives it sends

    b tensor u tensor v tensor c
       |-> b u f^a(v) g^a(c),

which is the actual multiplication map under the preceding tensor
identifications. Every comparison is an isomorphism, proving(1).

The proof is reusable. For a finite perfect-cell extension B/S and
compatible endomorphisms f,g, it suffices that the old actual counit
be invertible and that a power of g kill every attaching bimodule
on its LEFT. No statement about transport of a source adjoint into
a selected subcategory is used.

## 4. The next cross module still prevents compact restriction

Put R=H^0(B)=H^0(S), T=H^-1(S), e=e_1, and

    L_N=K_0 direct_sum ... direct_sum K_N,
    T'=H^-1(B)=T/L_N.

As established in the companion construction, the induced map

    alpha_N:eT'e -> T'

is surjective, with kernel K_(N+1) before the specified reset
transport of the outer actions. Also q_0 T'e=0, because exactly
K_0=q_0Te was included in L_N.

Restrict the ACTUAL unit g:B -> Res_g(B) to the perfect summand Be:

    u:Be -> Res_g(B).

On H^0 this is an isomorphism, using psi:eR -> R. On H^-1 it is a
surjection, and its kernel is the ordinary left R-module K_(N+1).
Let D=Cone(u). The long exact sequence gives

    H^i(D)=0 for i>-2,
    H^-2(D) ->> K_(N+1).                            (6)

Only the surjection in(6) is needed; lower homology introduced by the
cell attachment is not being discarded.

The left R-module K_(N+1) is not finitely generated. In the original
inverse-pair source this follows from the direct R^e summand of T:
its (q_(N+1),e_(N+2)) component is

    q_(N+1)R tensor_Q R e_(N+2),

an infinite direct sum of copies of the nonzero left q_(N+1)R-module.
More generally, non-finite-generation of K_0 transports to every K_j
under the inherited isomorphisms K_(j+1) -> K_j. The separate
free-group-base note supplies another source of that non-finite-
generation, without inverse cells.

If Res_g(B) were compact, D would be compact. Base change along B -> R
would then be perfect over the ordinary ring R. Connectivity and(6)
give its top cohomology

    H^-2(R tensor_B^L D)=H^-2(D).

The highest nonzero cohomology of a perfect ordinary-ring complex is
finitely generated: split off its acyclic top projective terms and
express this cohomology as a cokernel of a map between finite
projectives. By(6), K_(N+1) would be finitely generated, a
contradiction. Hence Res_g(B) is noncompact.

Thus the finite repair produces a genuine eventual counit while
moving, rather than removing, the compactness obstruction. This is
the decisive boundary of this selective family; exponent-zero
counit failure by itself was not decisive.

## 5. What remains possible

A larger interacting cell package might include all K_j in a larger
finitely generated image, alter the next unit-cone homology, and retain
an eventual counit. The present proof does not rule it out. The
left-cell mortality criterion of Section3 is one complete sufficient
condition for retaining that counit, but it is not asserted necessary.

Finite packages supported only on a bounded list of the q_j cannot
kill all the subsequent components. A nonselective package must
therefore change the support or couple the other homology components;
the existence of such a package with compact restriction remains open.

The statements concern this source adjunction on unbounded derived
categories. No finite ordinary host adjunction or GSC counterexample
is asserted. No computation or data artifact was needed.

## Canonical implications

Claim77 includes finite selective higher-cell constructions with an actual eventual counit but noncompact restriction. This is a source-level construction, not an asymmetric finite-host adjunction.
