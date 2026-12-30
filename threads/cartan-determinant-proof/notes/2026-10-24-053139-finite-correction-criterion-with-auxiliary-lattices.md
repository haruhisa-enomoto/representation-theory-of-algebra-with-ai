# A finite correction criterion with auxiliary lattices

Date: 2026-10-24T05:31:39+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent; not independently audited or owner-checked.
This is a sufficient finite certificate, not a universal construction.

## 1. Why the labels must extend beyond the simples

The ordered-original-simple criterion in the [selective-repair note](2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md) forces its
first simple to have projective dimension at most one. The canonical
Happel Cartan matrix `[[2,3],[1,2]]` has inverse-Cartan diagonal (2,2),
which prevents either simple of a split Cartan-preserving
finite-global-dimension replacement from having projective dimension at
most one. The exact argument and the supplied all-field provenance are
recorded in [that scope barrier](2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md#scope-barrier-an-order-on-only-the-original-simples-cannot-be-universal).

An order on auxiliary modules does not force a simple into the first
position. It can instead begin with a nonsimple module of projective
dimension one and resolve all simples later. The following criterion
makes that distinction precise while retaining finite source data.

## 2. Data and hypotheses

Let R subset S be Rees orders for finite multiplicative filtrations
F subset G on the same finite-dimensional algebra A, with
`F^1 A=G^1 A=rad A`. Work with left modules; the right-module version
follows by taking opposites. The field is arbitrary.

Choose an ordered finite list of source Rees lattices

    L_1,...,L_m,

and for each supply a strict finite projective presentation beginning

    0 -> K_alpha -> P_alpha -> L_alpha -> 0,        (1)

where P_alpha is a finite sum of canonically filtered shifted projectives.
These are source presentations, not resolutions asserted for a new
special-fibre module. Define

    X_alpha=(S tensor_R L_alpha)/T_t(S tensor_R L_alpha),
    U_alpha=(S tensor_R K_alpha)/T_t(S tensor_R K_alpha),
    T_alpha=T_t(S tensor_R L_alpha).

Require the following explicit finite certificates:

1. U_alpha has a finite graded S-module filtration with quotients that
   are graded S-projectives or shifts of X_beta for beta<alpha.
2. T_alpha has a finite graded S-module filtration with quotients
   `X_beta/t^r X_beta`, up to shifts, for beta<alpha and positive r.
3. Every canonical simple Rees lattice E_i=S_i[t] is isomorphic, up to
   shift, to one of the X_alpha.

Known projective X_beta may be included at the start of the list. Their
truncations in condition 2 are therefore allowed without first resolving
the composition factors of a projective special-fibre module.

No indecomposability assumption is needed. Direct-sum decompositions of
the X_alpha may be used in supplying these filtrations. Conditions 1–2
are module-filtration assertions with actual maps, not just equalities
of dimension vectors or Grothendieck classes.

## 3. Conclusion and proof

Under these hypotheses, B_S=S/tS has finite global dimension.

For each alpha, torsion-free basechange of (1) gives the exact sequence

    0 -> U_alpha -> Z_alpha -> T_alpha -> 0,        (2)

where `Z_alpha=ker(S tensor_R P_alpha -> X_alpha)`. This is the [exact basechange-defect formula](2026-10-24-045329-stretching-kills-height-but-transfers-exactness-defects.md). In
particular Z_alpha is the actual new kernel; it is not assumed to be
one of the X_beta.

Inductively suppose the earlier X_beta have finite projective dimension
over S. Condition 1 gives finite projective dimension for U_alpha by
extension devissage. Each X_beta is t-torsion-free, so

    0 -> X_beta --t^r--> X_beta
      -> X_beta/t^r X_beta -> 0

is exact. Every factor allowed by condition 2 therefore has projective
dimension at most `pd_S X_beta+1`. Devissage gives finite projective
dimension for T_alpha. Sequence (2), followed by

    0 -> Z_alpha -> S tensor_R P_alpha -> X_alpha -> 0,

proves the inductive claim for X_alpha.

One can read explicit bounds from the supplied filtrations:

    a_alpha=1+max({0}
          union {a_beta: X_beta is a factor of U_alpha}
          union {a_beta+1: X_beta/t^r X_beta is a factor of T_alpha}).

For a certified projective X_alpha one may instead take a_alpha=0.
Then `pd_S X_alpha<=a_alpha`.

Condition 3 now gives finite S-projective resolutions of every E_i.
Reducing them modulo t remains exact, because E_i is t-torsion-free and
`0->S --t--> S->B_S->0` is a right S-projective resolution of B_S.
Thus all B_S-simples have finite projective dimension, as required.

The target new kernels are controlled through the explicit submodule
U_alpha and finite torsion quotient T_alpha in (2). This is the content
of the certificate; it does not presuppose their projective resolutions.

## 4. The Happel Cartan obstruction does not apply to this certificate

Use the all-field right-module path data supplied by `/root` and retained
in the companion note, rather than independently auditing that example.
Happel A_3 has a quadratic path-length grading and

    M=bA,       0 -> P2 -> P1 -> M -> 0,
    rad P2=M,   rad P1 ~= S2 direct_sum P2.

Take R=S for the Rees algebra of its path-length filtration. Use the
right-module version of the criterion and order the three lattices as

    M first,    E_2 second,    E_1 third.

With the natural grading shifts, their source kernel data are

    K_M=P2<2>,
    K_(E_2)=M,
    K_(E_1)=E_2<1> direct_sum P2<1>.

All torsion defects vanish because R=S. The first kernel is projective,
the second is the earlier auxiliary lattice, and the third has a
filtration by an earlier simple lattice and a projective. The criterion
gives respective bounds 1,2,3, agreeing with the supplied resolutions.

Neither simple occupies the first position; its role is taken by the
nonsimple M. Hence the inverse-Cartan diagonal (2,2) does not contradict
this certificate. This is a scope test with the already graded algebra,
not a new Rees repair or a new proof of the Happel example.

Canonical provenance: Section 4 of
[2026-07-24-031018-two-matrix-centralizer-boundary.md](2026-07-24-031018-two-matrix-centralizer-boundary.md)
records the algebra and Cartan matrix. `/root` supplied the all-field
path-resolution argument on 2026-10-24; it is used with that constructing
provenance and has not been independently audited here.

## 5. What remains a construction problem

The new flexibility escapes the particular ordered-simple obstruction.
It does not produce the required auxiliary lattices or the filtrations
in conditions 1–2 for arbitrary A. Choosing all actual target syzygies
after assuming that their resolutions terminate would simply repackage
the desired conclusion; that is not an existence argument.

For this to become a repair method, the finite auxiliary list and its
filtration certificates must be obtained from known source data and the
chosen Rees inclusion. The torsion factors may now be nonsimple blocks
`X_beta/t^r X_beta`, so their internal composition-factor cycles need
not force cycles in the correction order. This is the additional
mathematical room provided by the criterion, rather than a claim that
such an order is universally available.

No computation or data output is used.
