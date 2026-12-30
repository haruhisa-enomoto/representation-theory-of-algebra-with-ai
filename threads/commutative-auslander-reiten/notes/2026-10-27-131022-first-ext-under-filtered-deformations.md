# First extensions surviving positive filtered deformations

Date: 2026-10-27 13:10:22 JST
Agent: /root; packaged by /root/dg_realization

Constructing proof: `/root`. Packaged by `/root/dg_realization` at the
constructing agent's request. Numerical inputs: `/root/canonical_engineering`.
The proof is `proved/agent`, without independent audit or owner checking.
The ranks have the finite computational scope stated below.

## A general lower bound

Let A be a finite-dimensional connected positively graded k-algebra, and
let M be a nonzero finite graded A-module. Shift its grading so that M is
supported in degrees 0 through w, where w≥3. Write

    E^n_j = Ext_A^n(M,M) of internal degree j.

Let (B,N) be any filtered algebra/module pair with associated graded pair
(A,M), using descending weight filtrations. Equivalently, after choosing
vector-space splittings, the multiplication and action differ from those
of (A,M) by terms strictly increasing weight. The unit is preserved. Then

    dim Ext_B^1(N,N)
      ≥ max(0, dim E^1_(w−2) − sum_(j≤w−3) dim E^0_j + 1).

The sum is finite because M is finite-dimensional. This statement does not
assume that B itself is graded, commutative or Gorenstein.

### Normalized bar cochains and their filtration

Choose the vector-space splitting B=k·1⊕B_+. Here B_+ has positive
weights and is its nilpotent augmentation ideal. The normalized bar
resolution of N has free B-module terms

    B tensor B_+^(tensor n) tensor N.

Applying Hom_B(−,N) identifies its cochains with

    C^n = Hom_k(B_+^(tensor n) tensor N,N).

Filter C^n by internal degree: a map of internal degree j sends an input
of total weight d to weight d+j; the descending filtration F^j consists
of maps whose nonzero homogeneous components have internal degree at
least j. The bar differential is a sum d0+d1+d2+..., where d0 is the
graded bar differential of (A,M), and dr raises internal degree by r.
This follows term by term: the bar differential uses only multiplication
in B and the action on N, whose corrections strictly increase weight.

Every normalized algebra input has weight at least one, and the smallest
module-input weight is zero. Since the output module has largest weight w,

    C^n_j=0 whenever j>w−n.

For each fixed cohomological degree, C^n is finite-dimensional and its
filtration has finitely many nonzero steps, both above and below. The
filtered-complex spectral sequence therefore has

    E1^(n,j)=Ext_A^n(M,M)_j,
    d_r:E_r^(n,j)→E_r^(n+1,j+r),      r≥1,

and converges to the associated graded of Ext_B^n(N,N). There is no
completion or infinite-filtration hypothesis hidden here. For a fixed
cohomological degree n, the filtrations on C^(n−1), C^n and C^(n+1)
are finite. Thus the successive descriptions of cycles and boundaries
stabilize and yield precisely the induced finite filtration on H^n(C).
The bounds need not be uniform as n tends to infinity.

### Which differentials can kill the chosen piece

Consider E1^(1,w−2). Every outgoing differential would land in

    E_r^(2,w−2+r),

whose internal degree is at least w−1. That space is already zero on E1,
because C^2 has internal degree at most w−2. There are no outgoing
differentials on any page.

An incoming differential must come from

    E_r^(0,w−2−r),

so only endomorphisms in internal degrees j≤w−3 can contribute. The total
loss of dimension is bounded by the sum of their initial dimensions.
One dimension must be excluded from this bound: the identity of M has
degree zero, lifts to the identity of N, and is a permanent nonzero cycle.
It cannot be hit from negative cohomological degree. Since w≥3, degree
zero is included among the possible source degrees. Hence the possible
loss is at most

    sum_(j≤w−3) dim End_A(M)_j − 1.

Subtract this from dim E1^(1,w−2), truncate at zero, and use convergence.
This proves the displayed inequality.

## The 58-dimensional canonical cover and its 61-dimensional module

Let R58 and X61 be the quartic canonical-cover pair in

    threads/commutative-auslander-reiten/notes/
      2026-10-27-122659-modules-along-the-canonical-cover.md.

The algebra's positive weights have Hilbert function (1,14,28,14,1).
The module is the cokernel of the recorded degree-three socle map on
U31 tensor k[epsilon]/(epsilon²), and its Hilbert function is

    H_X=2+27t+29t²+3t³.

The following finite native-QPA inputs were supplied by
`/root/canonical_engineering`, not recomputed for this note:

    internal degree j:       −3  −2  −1   0   1   2   3
    dim End_R(X)_j:           0   0   0   1  41  55   6

The degree-+1 module 1-cochains have dimension 2114. Their cocycle equation
map has rank 1176, hence kernel dimension 938. The degree-+1 changes of
module basis have image rank 883. The native calculation also verifies
that this image lies in the cocycle kernel. Consequently

    dim Ext_R^1(X,X)_1=938−883=55.

Apply the lemma with w=3. The relevant endomorphism degrees are j≤0;
the only nonzero such component is k·id_X in degree zero. Thus

    dim Ext_B^1(N,N) ≥ 55−1+1 = 55

for every positive filtered deformation (B,N) of this associated graded
pair. More directly, the 55 classes have no possible outgoing differential,
and every possible incoming source is either zero or the permanent
identity. All 55 survive.

This excludes rigidity throughout the entire paired deformation family
with this associated graded pair. It includes all 560 cubic canonical
directions, every one of the 938 linear correction parameters for a fixed
direction, and arbitrary further corrections of higher positive weight.
It does not exclude modules with another associated graded module or
deformations outside this weight filtration.

The coupled-lift calculation is nevertheless constructive: its rank 1176
is full, so every cubic ring direction does lift to X through an exact
polynomial action. The explicitly selected lift of the nontrivial
`(x1²x2)*` ring direction has first self-Ext dimension 90 at t=1. The new
uniform bound explains why changing the lift parameters cannot achieve
rigidity. It is not inferred merely from that one value of 90.

## Numerical provenance

The [mixed module computation](../../../results/commutative-auslander-reiten/mixed-canonical-module.md) supplies the full-input certificate and standalone generator/verifier. All finite ranks are over GF(2), using qpa-rust 0.2.1, and persist under field extension. The native replay and corrupted identity-action control are documented there. No independent mathematical audit was performed.

The [mixed canonical construction](2026-10-27-130220-mixed-canonical-extensions.md) establishes the nonzero ring tangents separately. This theorem does not trivialize that ring family: it excludes the chosen associated graded module.
