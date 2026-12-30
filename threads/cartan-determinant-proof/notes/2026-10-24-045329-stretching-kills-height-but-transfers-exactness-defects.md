# Stretching kills stable height but transfers the exactness defect

Date: 2026-10-24T04:53:29+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent; not independently audited or owner-checked.

## 1. A whole-projector height-killing lemma

Work over any field k. Let A be a finite-dimensional algebra with a finite
multiplicative descending filtration F satisfying
`F^0 A=A` and `F^1 A=J=rad A`. Write

    R=R_F(A),    B=gr_F A.

Let L be the Rees module of a finite filtered A-module `(K,G)`, and suppose
the underlying A-module K is projective. The stable height h_R(L) is
defined in the [companion note](2026-10-24-045329-stable-rees-height-and-persistent-higher-torsion.md)
by projective factorization of t^r id_L.

For a positive integer m, define the stretched filtration

    F_m^p A=F^(ceil(p/m)) A,

with F^p A=A for p<=0, and put `R_m=R_(F_m)(A)`. Multiplicativity follows
from `ceil(p/m)+ceil(q/m)>=ceil((p+q)/m)`. There is an inclusion R subset R_m
inside A[t,t^(-1)], and both have the same localization at t.

Theorem. For all sufficiently large m,

    L^(m)=(R_m tensor_R L)/(its t-primary torsion)

is a finite graded projective R_m-module. In particular h_(R_m)(L^(m))=0.
One m works simultaneously for any finite family of such L.

Nevertheless

    gr_(F_m) A = B with every internal degree multiplied by m.        (1)

Thus this operation kills any finite collection of positive heights
without changing the underlying algebra B or its global dimension.
The theorem does not require the original L to have minimal positive
height, nor does it use a bound on the dimension of K.

## 2. Construction of the filtered projector

Choose a strict filtered epimorphism

    pi:P=direct_sum_j (A e_(i_j),F)<s_j> -> (K,G).

Its Rees version is a graded epimorphism P_R->L. Although K is
A-projective, its ordinary splitting need not be filtered. We choose an
ordinary splitting with one useful extra property on semisimple tops.

Give P/JP and K/JK their quotient filtrations. The induced map

    pi_bar:P/JP -> K/JK

is strictly surjective, because
`pi(F_P^p P+JP)=G^p K+JK`. Finite filtered modules over the semisimple
algebra A/J admit filtered splittings: choose complements successively
in their finite filtration flags. Choose a filtration-preserving section
sigma_bar of pi_bar.

Since K is A-projective, lift the composite
`K->K/JK --sigma_bar--> P/JP` to an A-map sigma_0:K->P.
The endomorphism pi sigma_0 is the identity modulo JK and is therefore
invertible. Replace sigma_0 by

    sigma=sigma_0 (pi sigma_0)^(-1).

Then pi sigma=id_K and sigma still induces sigma_bar on tops. Put

    E=sigma pi in End_A(P).

It is an idempotent, and its induced map on P/JP preserves the quotient
filtration. In the displayed shifted decomposition of P, consider the
entry E_ij from the j-th summand to the i-th. If `s_j>s_i`, its induced
map on tops must be zero: a top generator in filtration degree s_j
cannot map to a nonzero top component in the shallower degree s_i.
Consequently

    im E_ij subset J A e_(i_i) whenever s_j>s_i.     (2)

Take

    m>=max(1, max_(i,j)(s_j-s_i)).                  (3)

For `1<=r<=m`, the stretched filtration has `F_m^r A=J`. Hence (2)
implies

    E_ij(e_(i_j)) belongs to F_m^(s_j-s_i) A e_(i_i)

for every entry; when s_j<=s_i the assertion is automatic. Multiplicativity
now shows that the whole matrix E preserves the shifted F_m filtration
on P. Therefore E defines an idempotent endomorphism of the graded
projective

    P_m=R_m tensor_R P_R.

Its image E P_m is a graded R_m-projective. This is a whole-matrix
construction: it retains the relative positions of all summands and
uses the semisimple-top compatibility of the projector, rather than
only the ordinary images of its entries.

## 3. Identification with torsion-free basechange

Tensor pi with R_m and quotient its target by t-primary torsion. This
gives a graded epimorphism

    pi_m:P_m -> L^(m).

After inverting t, the identity pi_m E=pi_m holds because pi E=pi.
Its target is t-torsion-free, so this identity already holds before
localization. Thus pi_m restricts to an epimorphism

    E P_m -> L^(m).

It is an isomorphism after inverting t, since pi identifies the image
of the projector with K. Its kernel is consequently t-primary torsion.
But E P_m is t-torsion-free as a summand of the projective P_m, so the
kernel is zero. Therefore `E P_m ~= L^(m)`, proving the theorem.

For finitely many lattices, take the maximum of the bounds (3) from
their covers. Formula (1) follows directly: F_m changes only at the
indices p=mr, and its quotient there is F^r A/F^(r+1) A. Products have
the same structure constants as before.

## 4. The exact defect transferred into an earlier sequence

Let R subset S be finite free graded k[t]-algebras with common
t-localization, and start with a strict Rees sequence

    0 -> L' -> P -> L -> 0,

where P is finite graded R-projective and L,L' are t-torsion-free.
For any module M write T_t(M) for its t-primary torsion. Set

    N'=(S tensor_R L')/T_t(S tensor_R L'),
    N =(S tensor_R L )/T_t(S tensor_R L ),
    P_S=S tensor_R P,
    Z=ker(P_S->N).

Then there is a natural exact sequence

    0 -> N' -> Z -> T_t(S tensor_R L) -> 0.         (4)

In particular the torsion-free basechanged complex

    0 -> N' -> P_S -> N -> 0

has middle homology exactly `T_t(S tensor_R L)`. It is exact if and only
if S tensor_R L has no t-primary torsion.

Proof. The tensor sequence is right exact, so the cokernel of
`S tensor_R L' -> P_S` is `S tensor_R L`. Its first kernel is t-primary
torsion, since the original sequence becomes unchanged and exact upon
inverting t. Conversely every t-primary torsion element of
`S tensor_R L'` maps to zero in the t-torsion-free module P_S. Thus the
first kernel is exactly `T_t(S tensor_R L')`, and N' injects into P_S.
The quotient P_S/N' is `S tensor_R L`. The preimage of its torsion
submodule is precisely Z, which proves (4).

Equation (4) specifies the defect rather than merely noting that tensor
product may fail to preserve exactness. It is the obstruction that a
height-killing repair has to avoid at all relevant earlier quotients.

## 5. Consequence for a proposed finite termination invariant

Suppose A has finite global dimension d and B has an infinite simple
resolution. Lift that resolution to strict Rees sequences using the
[filtered lifting theorem](2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md).
Every underlying kernel from step d onward is A-projective.

For any finite list of those tail kernels, the theorem produces a
stretching R subset R_m that makes all of their torsion-free basechanges
projective at once. Their stable heights drop to zero. Yet the new
special fibre is the same B with a regrading, so its infinite resolution
persists. Thus even a finite collection of genuine strict height drops
does not supply a decreasing termination invariant unless exactness of
the earlier sequences is controlled at the same time.

For example, take the first ordinary-projective kernel L_d. If every
sequence from the simple through L_d remained exact after torsion-free
basechange, its projectivity would give a finite projective resolution
of that simple over R_m, and reduction modulo t would give one over
B with the regrading. This is impossible. Therefore at least one of the
earlier quotients L_n, n<d, must satisfy

    T_t(R_m tensor_R L_n) != 0.                    (5)

Here the initial torsion-free basechange is indeed the same simple Rees
lattice: the natural epimorphism `R_m tensor_R S_i[t] -> S_i[t]` becomes
an isomorphism after inverting t, and its target is t-torsion-free, so
its kernel is precisely the t-primary torsion. Reduction modulo t of
an exact sequence of these lattices remains exact because its quotient
has no t-torsion.

The known singular corner from Claim 73 supplies a realized instance
with finite-global-dimension source; its constructing/computational
provenance is used only for this existence assertion and is not audited
here.

This provides a concrete criterion for a successful selective extension:
it must both reduce the relevant positive stable height and preserve
torsion-freeness of the basechanges of the earlier quotients needed by
the resolution. The projector theorem handles the first demand in a
particularly strong way; (4) shows exactly why it does not handle the
second. No universal extension accomplishing both has been constructed.

This does not assert that stretched filtrations are intrinsic radical
filtrations of finite full module categories. It concerns the broader
Cartan-preserving filtered-algebra route. In a categorical repair one
would additionally have to realize the new filtration by the allowed
finite category.

No computation or data output is used.
