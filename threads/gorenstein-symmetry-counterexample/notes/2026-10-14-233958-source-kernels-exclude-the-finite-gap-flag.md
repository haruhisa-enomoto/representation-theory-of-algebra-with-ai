# Source kernels exclude the finite-gap flag

Date: 2026-10-14T23:39:58+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: ordinary flags over a finite-dimensional symmetric algebra. The
degree-478 candidate has infinite right augmentation projective dimension
and infinite LEFT regular injective dimension. Its right regular injective
dimension is not decided here.

## 1. The source-kernel statement

Let S be a finite-dimensional symmetric algebra over k. Let M be a nonzero
finite RIGHT S-module with no projective direct summand, and use its
injective-envelope sequence

    0 → M --i→ J --π→ C → 0.

Let e be any idempotent. Write P=eS⊕J and T=eS⊕C. Use the ordinary flag

    B=[[S,0],[M,k]],
    Y_flag=(J,k,i),  U=(eS,0)⊕Y_flag,
    A=End_B(U).                                           (1)

with composition multiplication and new vertex f. For any right S-module
Y, define the right A-module

    H(Y)=Hom_B(U,(Y,0))=Hom_S(T,Y).                         (2)

Its action is the actual action induced by quotienting P by M. We do not
need that action's image to be the full scalar-stable quotient G from the
[nonsplit-quotient note](2026-10-14-214521-the-actual-nonsplit-quotient-and-two-flag-resolution-modules.md).

For every Y which embeds in an object of add(P), we have

    pd(H(Y)_A)<∞  ==>  Y is S-projective,
    H(Y)_A projective  iff  Y∈add(eS).                    (3)

There is no self-orthogonality assumption on M. The proof constructs
projective presentations whose kernels are again modules of the form (2).

In particular I=H(M) always has infinite right A-projective dimension.
The unitizer's two finite projective dimensions cannot both occur, for
ANY e. Moreover

    Me≠0  ==>  id(_A A)=∞.                               (4)

Under the additional next-envelope hypothesis

    I_S(C)∈add(eS),                                      (5)

finite pd in (3) is equivalent to Y∈add(eS), and the right augmentation
simple has the dichotomy

    pd((k_ε)_A)=1   if J∈add(eS),
    pd((k_ε)_A)=∞   otherwise.

Neither conclusion determines id(A_A).

## 2. Detection inside source projectives

Since M has no projective summand, its essential inclusion in J has
image in rad J. Indeed, a nonzero projection of M onto the simple top
of an indecomposable summand Q of J would give a surjection M→Q,
splitting a projective summand off M. Therefore

    top C = top J ≅ soc J,                                (6)

where the last isomorphism uses symmetry of S. The module C is also
projective-free: a projective summand of C would lift to a summand of J
disjoint from its essential submodule M.

Every simple type in soc P occurs in top T. Hence, for every nonzero
submodule Z of an object of add(P),

    H(Z)≠0.                                              (7)

To prove this, choose a simple submodule L of Z. It is a quotient of T,
so T→L→Z is a nonzero map. This detection statement is only asserted
for submodules of add(P), not for all S-modules.

When (5) holds, every map from C through an S-projective factors through
add(eS). Its first map
C→Q extends along C→I_S(C), since Q is injective. Thus

    P_S(C,Y)=[add(eS)](C,Y)                              (8)

for every Y. Here P_S denotes maps factoring through S-projectives.

## 3. A minimal cover has another source kernel

Fix Y⊂P' with P'∈add(P). Take the minimal projective cover of H(Y).
Every projective belongs to add Hom_B(U,U), so the cover is induced,
by projective Yoneda, by a map

    d:U_0=(Q,0)⊕Y_flag^t → (Y,0),   Q∈add(eS).

Its source component is d_S:Q⊕J^t→Y and its new-vertex component is
zero. Put K=ker d_S. The B-kernel is

    K_flag=(K,k^t,i^t),

where i^t lands in the J^t components. Left exactness gives the kernel
of the projective cover as Hom_B(U,K_flag).

Every B-map Y_flag→K_flag has ZERO new-vertex component. Indeed, its
composite into U_0 belongs to the radical of the projective
Hom_B(U,U_0), since it is in the kernel of a minimal cover. A nonzero
new-vertex component would give an endomorphism of a Y_flag summand
whose scalar on M is nonzero. Such an endomorphism is a unit: an
endomorphism of J annihilating the essential submodule M lies in
rad End_S(J), so a nonzero scalar plus such an endomorphism is invertible.
This contradicts membership in that projective radical.

Thus all maps Y_flag→K_flag factor on their source component through C.
Maps from old summands have no new-vertex component either. These
identifications commute with precomposition by A and give the ACTUAL
minimal projective presentation

    0 → H(K) → Hom_B(U,U_0) → H(Y) → 0,                  (9)

where K⊂Q⊕J^t∈add(P). No next-envelope hypothesis is used in (9).

Surjectivity of the cover also says that im d_S contains the images of
every map from eS or C to Y: each such map is a component of a map
U→(Y,0) and factors through d. It does not say that d_S is onto Y.
The cover and its kernel use the actual flag multiplication throughout.

## 4. Termination forces a source projective

First suppose H(Y) is projective. The action of A on T has nonzero kernel

    I=Hom_S(T,M),       eI=0,       fI=I.

Indeed an endomorphism inducing zero on P/M has image in M. A nonzero
scalar restriction to M would split M off the projective P, which is
impossible. It therefore kills M and factors through T, as asserted.
Nonzeroness also follows directly from (6): some top simple of C embeds
in soc M. Every H(Y) annihilates I, whereas (fA)I=I≠0. Consequently
H(Y), if projective, belongs to add(eA). It is therefore isomorphic to
H(Q_0) for some Q_0∈add(eS).

Maps H(Q_0)→H(Y) are induced by source maps Q_0→Y, by the ordinary
projective Yoneda identification at the retained vertices. Let q_0
induce this isomorphism. Its kernel has H-value zero and is a submodule
of Q_0, so (7) makes q_0 injective. It splits over S because Q_0 is
injective. Its complement in Y has H-value zero and embeds in add(P),
so (7) kills the complement. Hence Y≅Q_0∈add(eS).

Now prove the first assertion of (3) by induction on finite pd H(Y).
If this value is positive, (9) makes H(K) have smaller finite projective
dimension. By induction K is S-projective, hence S-injective, and the
inclusion K→Q⊕J^t splits. Its quotient

    W=im d_S

is S-projective and hence S-injective. The inclusion W⊂Y also splits.
By surjectivity of the cover, W contains the images of EVERY map from
eS or C to Y. Therefore its complement in Y has H-value zero. Again (7) makes
that complement zero. Thus Y=W is S-projective.

This completes the induction proving finite pd H(Y) implies that Y is
S-projective. Taking Y=M proves pd(I_A)=∞.

If (5) also holds, every map C→a projective Y factors through add(eS),
by (8). Thus H(Y) is generated by old projectives and its minimal cover
has t=0. In the finite-pd situation above, the surjection d_S is then
Q→Y with Q∈add(eS), and it splits. This gives Y∈add(eS), the claimed
stronger conclusion under (5).

The augmentation sequence is

    0 → H(J) → fA → k_ε → 0.                             (10)

Under (5), apply the strengthened conclusion to J. If J is retained,
H(J) is projective and the sequence has length one; the augmentation is
nonprojective since I is a nonzero
submodule of its projective-cover kernel. If J is not retained, H(J)
has infinite projective dimension. This proves the augmentation dichotomy.

## 5. The intended finite regular side is infinite

For Q∈add(eS), symmetric trace duality identifies the right injective
corresponding to the retained right projective H(Q) with

    Hom_S(P,Q).

More explicitly, its left-projective dual is Hom_S(Q,P), and the trace
pairing between these two Hom spaces is perfect and natural in the
actual A-action. Restricting maps to M gives the exact sequence

    0 → H(Q) → Hom_S(P,Q)
      → (k_ε)^(dim_k Hom_S(M,Q)) → 0.                    (11)

Surjectivity uses injectivity of Q. The action on the last term is
scalar because every element of A acts on M through ε.

If Me≠0, symmetry gives Hom_S(M,eS)=D(Me)≠0. Hence for some retained
projective Q the last multiplicity in (11) is positive. If id(_A A)
were finite, that right injective would have finite projective dimension;
(11) would force pd((k_ε)_A)<∞.

The [unitizer identification and trace-kernel criterion](2026-10-14-063036-unitized-annihilators-and-a-specified-proper-flag-candidate.md),
with its [generation-free extension](2026-10-14-113757-controlled-tachikawa-coefficients-and-projective-free-bounds.md),
then force finite pd of X=Hom_S(P,M). Restriction to M gives the actual
right A-module sequence

    0 → I → X → (k_ε)^a → 0,
    a=dim_k P_S(M,M).                                   (12)

The image consists of projective-factor endomorphisms: any factor
through an S-projective extends across M→J. This sequence would force
finite pd I, contradicting Section 4. Hence (4) holds without (5).

The same reasoning with (12) proves that finite pd of k_ε and X cannot
occur together for any e, whether or not Me is zero. The latter case
does not itself force left regular infinity; the existing invisible-
coefficient theorem still controls that case.

## 6. Consequences for the actual source family

For the [degree-478 candidate](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md),
M=Ω_S^(-478)N is projective-free, as are positive minimal cosyzygies over
a self-injective algebra. The retained source resolutions give

    I_S(C)=J_479∈add(eS),
    J_478 has 160 omitted copies of p_-S,
    (soc M)e≠0.

Thus every hypothesis above holds, with the ACTUAL padded coefficient
and source. In the two-module interface of the preceding note,

    V=H(p_-S),      I=H(M),

both modules embed into the scope of (3). Neither source p_-S nor M
belongs to add(eS). Consequently

    pd(V_A)=pd(I_A)=pd((k_ε)_A)=∞,
    id(_A A)=∞.                                         (13)

The Euler coefficient 205441, equality of the Cartan lattices, and the
absence of an augmentation loop remain valid. They do not imply any
finite resolution and do not obstruct the source-kernel proof.

The augmentation dichotomy applies uniformly to the recorded fixed-source
flags in degrees n≡1 modulo 3: J_n has an omitted lower p-type while
J_(n+1) is retained, independently of projective coefficient additions.
The broader finite-gap obstruction applies to EVERY positive cosyzygy
flag, including n≡0 modulo 3, since its M_n is projective-free. With
the recorded retention, M_n e≠0, so their left regular dimension is
infinite. Changing the coefficient additions or increasing n cannot
repair that intended side.

## Canonical implications

The degree-478 algebra is no longer a candidate for the finite-left
unitizer strategy: its augmentation, V, I, and left regular dimension
are infinite. Its right regular dimension remains open; no claim of two
infinite regular dimensions is made here. The finite-gap mechanism is
closed for all projective-free-source flags, not merely for n≡1 modulo 3.
The broader dg and corrected-counit routes are unaffected. A flag-based
continuation would need to address the opposite regular dimension, or
change the source/flag construction beyond the theorem's hypotheses.

The proof is structural, uses no QPA calculation, and produces no data/
files. It does not independently audit the inherited source construction.
