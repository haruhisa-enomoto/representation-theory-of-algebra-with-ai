# Stable Rees height and persistent higher torsion

Date: 2026-10-24T04:53:29+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
No universal finite repair theorem is established.

## 1. A stronger invariant of the filtered projective tail

Let A be a finite-dimensional algebra over a field k, and let F be a
finite multiplicative descending filtration with `F^0 A=A` and
`F^1 A=rad A`. Put

    R=sum_p F^p A t^(-p) subset A[t,t^(-1)],
    B=R/(t)=gr_F A.

The variable t is central and has degree -1 if x t^(-p) has degree p.
R is finite free over k[t], and `R[t^(-1)]=A[t,t^(-1)]`.
All Rees modules below arise from finite compatible filtered A-modules,
and all projective factorizations allow finite sums and grading shifts.

For such a Rees lattice L, define its stable Rees height by

    h_R(L)=min{r>=0 : t^r id_L factors through
                         a finite graded projective R-module}.       (1)

If the set is empty its height is infinity. The map t^r id has degree
-r; the two maps in the factorization have total degree -r. This is a
property of the filtered module, not just of its underlying A-module.

The following theorem makes (1) a concrete candidate for a repair
invariant, and also identifies its present limitation.

**Theorem.** Suppose the underlying A-module of L is projective.

1. The height h_R(L) is finite. It is zero exactly when L is graded
   R-projective, equivalently when L/tL is graded B-projective.
2. For any strict filtered projective cover, with Rees sequence

       0 -> L' --j--> P --pi--> L -> 0,

   h_R(L) is the least nonnegative filtration loss of an ordinary
   A-linear section of pi. It is also the least r annihilating the
   extension class of this sequence by t^r.
3. Its next syzygy satisfies `h_R(L')<=h_R(L)`.
4. If h_R(L)=r, then t^r annihilates `Ext_R^n(L,Y)` for every n>=1 and
   every R-module Y. The same exponent works for all subsequent
   syzygies of L.

For graded Ext, the annihilation includes the corresponding internal
degree shift. Forgetting gradings gives the same annihilation assertion.

## 2. Proof of the height theorem

Localizing a strict Rees sequence at t gives a sequence of graded
`A[t,t^(-1)]`-modules. Because the underlying A-module K is projective,
`L[t^(-1)]=K[t,t^(-1)]` is graded projective. Choose a homogeneous
splitting after localization. L is finitely generated, so multiplying
that splitting by a sufficiently large power t^r clears all denominators.
It becomes a homogeneous map s:L->P with

    pi s=t^r id_L.                                (2)

This proves finite height. Alternatively, an ordinary A-linear splitting
has bounded filtration loss simply because the two filtrations are finite;
its Rees version is (2).

If t^r id_L factors through any finite graded projective Q, the map Q->L
lifts through pi. Hence (2) exists for this particular projective cover.
Conversely (2) is itself a projective factorization. Thus the minimum is
independent of the chosen strict projective cover.

On specializing t=1, the map s in (2) becomes an A-linear section.
Homogeneity says precisely that its filtration loss is at most r:

    s_A(G^p K) subset F_P^(p-r) P_A for every p.     (3)

Conversely an A-section satisfying (3) yields (2) by multiplying its Rees
map by t^r. This proves the filtration-loss description. By the pullback
description of Ext^1, (2) exists exactly when t^r annihilates the extension
class of `0->L'->P->L->0`, proving the extension-class description.

For monotonicity, set

    u=t^r id_P-s pi.

Its image lies in ker pi=im j. Thus u=jv for a unique homogeneous map
v:P->L'. Restricting to L' gives

    v j=t^r id_(L').                              (4)

Equation (4) factors t^r id_(L') through P and proves
`h_R(L')<=r`. This is a complementary-projector argument, with no
assumption on global dimension of R.

Height zero means that id_L factors through a finite projective, hence L
is a direct summand of that projective. Conversely a projective has height
zero. If L is graded projective, L/tL is B-projective. Conversely, if
L/tL is graded B-projective, lift its projective cover by homogeneous
generators as in the filtered lifting lemma. This gives a strict
epimorphism P->L that is an isomorphism modulo t. Finite separated
filtrations imply that the underlying map is an isomorphism, with
filtered inverse. Thus L is graded projective. This proves part 1.

Finally Ext is contravariant in its first argument. Precomposition with
t^r id_L gives its t^r action; a factorization through a projective
makes this map zero on all positive Ext groups. Monotonicity gives the
same exponent for every subsequent syzygy. This proves part 4.

## 3. One exponent controls an entire infinite tail

Now assume `gldim A=d<infinity`, and lift a minimal graded B-resolution
of a simple by the [strict lifting construction](2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md):

    0 -> L_(n+1) -> P_n -> L_n -> 0.

The underlying A-module of L_n is projective for every n>=d. Therefore
the heights on the tail are finite nonnegative integers and satisfy

    h_R(L_d)>=h_R(L_(d+1))>=h_R(L_(d+2))>=... .      (5)

If the B-simple has infinite projective dimension, none of these heights
is zero. Consequently (5) eventually stabilizes at some positive integer.
This is a precise obstruction to treating nonincrease as termination.

In fact put r=h_R(L_d). Simultaneously for every n>=d, every j>=1, and
every target Y, one has

    t^r Ext_R^j(L_n,Y)=0.                          (6)

Thus a uniform bound on the Rees torsion exponent, even for all higher
extension groups of the entire tail and all test modules, does not imply
finite projective dimension. This is stronger than merely saying that
each individual obstruction module is t-primary torsion of finite length.

The singular fourteen-object corner of Claim 73 supplies a realized
instance: its source has finite global dimension, while its corner has
the infinite syzygy system recorded in
[2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md](2026-10-24-042529-a-fibonacci-syzygy-system-and-its-missing-source-image.md).
Those source computations are used with their existing provenance,
without an independent audit. The theorem supplies a finite exponent r
and a positive stationary tail height there; its numerical value is not
computed or asserted here. The subsequent fifteen-object repair ends
that tail, but its existence alone does not show a general height-lowering
operation.

## 4. What survives coherent change of the Rees algebra

There is a useful positive compatibility statement. Suppose R subset S
are graded k[t]-algebras finite free over k[t], with the same localization
at t. This includes the Rees inclusions induced by increasing a finite
categorical radical filtration. For a Rees lattice L, form the
torsion-free extension

    L^S=(S tensor_R L)/(its t-primary torsion).

Then

    h_S(L^S)<=h_R(L).                              (7)

Proof. Tensor a factorization `t^r id_L=g f` through an R-projective P
with S. The module `S tensor_R P` is S-projective and t-torsion-free.
Therefore the tensored first map kills all t-primary torsion of
`S tensor_R L` and descends to L^S. Compose the second map with the
quotient onto L^S. Their composite is t^r id_(L^S), proving (7).

This argument does not require S to be flat over R. That is useful for
the height comparison but also marks its limitation: tensoring an entire
resolution need not preserve its exactness. The torsion-free extensions
of the old kernels are not automatically the kernels of the new corner's
projective resolution. A repair argument must supply this compatibility,
or specify new kernels and compare their heights separately.

Even when that compatibility holds, (7) gives only nonincrease. A
well-founded height argument would need a strict decrease whenever a
selected nonzero tail obstruction is repaired, without introducing a
new obstruction of equal or greater height elsewhere. Neither finite
global dimension of A nor the finiteness of an ordinary module pool
provides that assertion.

## 5. The remaining discriminator

The height is stronger than underlying projective dimension, dimensions,
entry-image membership, or the existence of ordinary splittings: it is
the exact t-adic exponent needed to split the relevant extension class.
It also has a proved behavior under syzygy and under coherent torsion-free
Rees extension. Nevertheless its positive stationary tails show that
boundedness and nonincrease alone cannot close the route.

A concrete next theorem would have to do two things for a finite
enlargement: identify the new relevant Rees lattices from the old ones,
and strictly reduce a finite collection of their positive heights (or
another finite refinement of the stationary height layer). Merely
annihilating the extension groups by a fixed power of t, even uniformly
in all degrees as in (6), is already automatic and supplies no termination.

The [stretching theorem](2026-10-24-045329-stretching-kills-height-but-transfers-exactness-defects.md)
strengthens this limitation: all heights in a finite collection can be
made zero without improving the corner's global dimension, by transferring
the exactness defect to earlier sequences. Together the two notes establish
Claim 83. No universal compatible repair is proved.

All arguments above are constructed directly. No computation or data output is used.
