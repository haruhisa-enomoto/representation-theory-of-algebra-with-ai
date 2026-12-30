# Coherent finite block corrections and an actual Rees Tor obstruction

Date: 2026-10-24T06:47:25+09:00
Agent: /root/geometric_orientation (construction); /root (promotion)
Status: proved/agent; not independently audited or owner-checked.
The field is arbitrary. No universal supply of the finite block data is
claimed, and no finite projective dimension over an unknown graded fibre
is assumed.

## 1. Finite complexes of truncated projectives lift coherently

Let R be a Rees algebra finite free over k[t], with t central. All modules
and maps below are graded, with the grading shifts chosen so every
displayed map has degree zero. For each i=0,...,m let

    0 -> P_i^1 --T_i--> P_i^0 -> D_i -> 0          (1)

be an explicitly supplied two-term projective resolution. The map T_i
is injective. The intended case is a finite direct sum of maps t^a on
canonically shifted projectives, with possibly different positive a in
different summands. Thus each D_i is a finite sum of truncated
projective Rees modules.

Suppose actual quotient-module maps

    delta_i:D_i->D_(i-1)

make D_* a bounded complex. There is a completely explicit bounded
projective R-complex Q_* and a quasi-isomorphism Q_*->D_*. In particular,
if D_* is an exact finite resolution of a torsion defect H, then Q_*
is a finite projective R-resolution of H of length at most m+1.

### Construction of the maps

Lift delta_i to

    A_i^0:P_i^0->P_(i-1)^0.

This is possible because P_i^0 is projective. Since delta_i kills the
image of T_i, there is a unique map A_i^1 satisfying

    A_i^0 T_i=T_(i-1) A_i^1.                      (2)

The equation delta_(i-1) delta_i=0 then gives a unique map H_i with

    A_(i-1)^0 A_i^0=T_(i-2) H_i,
    H_i:P_i^0->P_(i-2)^1.                         (3)

The maps H_i are the required correction terms for the failure of the
chosen projective lifts to form a complex. Injectivity of the T maps
forces the further coherence identities

    A_(i-1)^1 A_i^1=H_i T_i,
    A_(i-2)^1 H_i=H_(i-1) A_i^0.                  (4)

For the first, multiply both sides by T_(i-2), use (2)–(3), and cancel
that injective map. For the second, multiply by T_(i-3), use associativity
of the three A^0 maps and (2)–(3), and cancel again. No higher choice of
nullhomotopy is left unresolved here.

Set

    Q_n=P_n^0 direct_sum P_(n-1)^1

and use zero modules and maps outside the range of (1). Its differential is

              [ A_n^0       T_(n-1)  ]
    d_n   =   [                     ].             (5)
              [ -H_n       -A_(n-1)^1]

The four block equations in d_(n-1)d_n=0 are respectively (3), (2), and
the two identities (4). Thus (5) is an actual chain complex, not just a
dimension or Euler-class construction.

### The comparison is a quasi-isomorphism with explicit contraction

Map Q_n to D_n by taking its first component modulo im T_n. Equations
(2)–(3) make this a surjective chain map. Its kernel consists of pairs
`(T_n z,y)` and may be identified with

    P_n^1 direct_sum P_(n-1)^1.

The kernel differential, in these coordinates, is

    (z,y) |-> (A_n^1 z+y, -H_n T_n z-A_(n-1)^1 y).

The degree-plus-one map

    s_n(z,y)=(0,z)

satisfies d s+s d=1 by direct substitution. Hence the comparison kernel
is contractible. This proves the asserted quasi-isomorphism and the
finite projective resolution when H is the only homology of D_*.

The construction also works for arbitrary injective T_i between finite
graded projectives. Powers of t provide the specified torsion-block case.
It is important that D_* be an actual exact R-module complex when used
as a resolution. A k[t]-module decomposition with no compatible R-action
does not meet this hypothesis.

## 2. Attaching the finite resolution gives actual sheared corrections

First consider a filtered source exact sequence

    0 -> Q --d--> P --pi--> M -> 0,

with Q,P canonically filtered projectives and pi strictly surjective.
Write its Rees middle defect as

    H=ker(pi_R)/im(d_R).

Suppose Section 1 constructs a finite projective resolution

    ... -> V_2 --partial_2--> V_1 --partial_1--> V_0 -> H -> 0.

Lift V_0->H to `f:V_0->ker(pi_R)`. Since d_R is injective, there is a
unique map h:V_1->Q_R satisfying

    d_R h=f partial_1.

It automatically satisfies h partial_2=0. The corrected complex is

    ... -> V_2 --partial_2--> V_1
      --(-h,partial_1)--> Q_R direct_sum V_0
      --(d_R,f)--> P_R --pi_R--> M_R -> 0.          (6)

Both neighboring chain equations follow from the displayed identities.
To check exactness at Q_R direct_sum V_0, a relation d_R q+f v=0 gives
v=partial_1 w by passing to H, then q=-h w by injectivity of d_R.
Exactness at V_1 and the earlier terms follows from the resolution of H.
Thus (6) is a finite projective Rees resolution of M_R, and reduction
modulo t is exact because M_R and all successive kernels are
t-torsion-free.

At t=1 the defect H vanishes. The specialized finite V-complex is
therefore an acyclic bounded complex of A-projectives, hence a direct
sum of contractible projective disks. In (6) these disks are coupled to
the original maps by f,h. Splitting the contractible quotient complex
shows that its ordinary source specialization is the old resolution
plus disks, after A-linear coordinate changes. This extends the single
truncated-projective sheared disk to a finite coherent complex of such
corrections.

For a bounded source complex with several Rees homology defects, one
can proceed from the highest nonzero homology downwards. For a finite
projective resolution V of the highest defect H_r, lift V_0 to cycles
in degree r. Lift its successive relations one degree at a time; above
r the old homology vanishes, so each required cycle is a boundary and
projectivity supplies the lift. This constructs an actual chain map
V[r]->C. Its mapping cone kills H_r and preserves the lower homology.
Repeating handles the finite list of original defects. Every correction
remains finite if the finite block resolutions have been supplied.

This is a constructive sufficient hypothesis on the Rees defect modules,
with all coherence maps specified. It does not derive that hypothesis
from ordinary finite global dimension of A.

## 3. A Tor obstruction stronger than ordinary source projective dimension

The bad filtration of the five-dimensional cyclic example gives an
actual obstruction to the missing input, not just a warning about
strictness. Let

    A=k(0 --a--> 1 --b--> 0)/(ab),    c=ba!=0,

with compositions as products. As already constructed, gldim A=2 and
pd_A S_0=1. Give a,b weights one and c weight three. Its Rees algebra R
has k[t]-basis e_0,e_1,alpha,beta,gamma and products

    beta alpha=t gamma,    alpha beta=0,

with all other products of two radical basis elements zero. Let
`B=R/tR` and `E=k e_0 direct_sum k e_1`, considered as a right R-module
by killing t and the radical.

The source resolution of S_0 is

    0 -> Ae_1 --a--> Ae_0 -> S_0 -> 0.

Use generator shift one on Ae_1 and zero on Ae_0. Its Rees differential
sends e_1 to alpha and beta to t gamma. Its middle homology is exactly

    H=(k gamma)/(t gamma) ~= S_0[t]/t,             (7)

in internal degree three. Restricting this module to the constant copy
of A gives S_0, of ordinary projective dimension one. Nevertheless

    pd_R H=infinity.                              (8)

### A general residue-Tor calculation

For a canonical simple lattice E_i=S_i[t], strictly lift its entire
minimal graded B-resolution to a projective R-resolution P_*. This
uses the established filtered lifting construction and does not assume
the resolution is finite. Modulo t it is the original minimal graded
resolution. Therefore its differential becomes zero after tensoring
with E: its reduction modulo t already has image in rad B.

Multiplication by t is a chain map P_*->P_* resolving the injective map
`t:E_i->E_i`. Its mapping cone, with the ordinary internal grading shift,
is a projective R-resolution of the t-killed simple S_i. After tensoring
with E, both the old differentials and multiplication by t are zero.
Consequently, forgetting internal shifts,

    Tor_n^R(E,S_i)
      ~= Tor_n^B(E,S_i) direct_sum Tor_(n-1)^B(E,S_i),             (9)

where Tor_(-1)=0. The displayed vector-space identification may depend
on the chosen strict lift; the nonvanishing and multiplicities do not.

This uses the canonical t-flat simple lattice E_i. It is not an assertion
for an arbitrary central regular quotient lacking such a lift.

### Nonvanishing in the explicit defect

The algebra B has radical square zero and simple syzygies

    Omega_B S_0=S_0 direct_sum S_1,
    Omega_B S_1=S_0.

If F_0=0,F_1=1 are the Fibonacci numbers, the minimal projective
multiplicity vector for S_0 in degree n is

    (F_(n+1), F_n).

Apply (9) to (7). For every n>=1 its R-Tor multiplicity vector is

    (F_(n+2), F_(n+1)),                            (10)

and is nonzero. This proves (8) over every field, without a finite
computation or a further target-resolution assumption.

Every truncated projective Rees module has an R-projective resolution
of length one. Thus any finite exact complex of such modules resolving
H would give finite pd_R H, by Section 1. Equations (8)–(10) exclude
every such finite complex at these fixed weights, with arbitrary block
multiplicities and arbitrary positive truncation exponents. The finite
ordinary A-resolution of S_0 therefore cannot be promoted to the needed
finite Rees defect resolution.

## 4. Effect of the known selective weight change

The obstruction is attached to the chosen Rees algebra. Changing b's
weight from one to two while leaving a=1,c=3 gives the order S with
beta'=b/t^2 and beta'alpha=gamma. Then the same source map, with its
appropriate weights, sends beta' to gamma without the t factor. Defect
(7) vanishes, and the known finite diagonal resolution becomes strict.

Thus (8) does not exclude a successful weight change. It identifies a
real homological requirement for such a change: it must remove or
replace an R-module of infinite projective dimension, not merely bound
its t-exponent or lift its finite ordinary A-resolution.

The source-side sufficient hypothesis obtained here is an actual finite
exact resolution of each Rees defect by truncated projective blocks;
Section 1 supplies its coherent lift and Section 2 the correction maps.
Finite global dimension of A alone does not force that hypothesis for
a fixed filtration, as (7)–(10) prove. A universal method to choose new
weights that produce those finite block certificates remains open.

No computation or data output is used.

## Canonical implications

Claim 94 gives coherent finite-complex corrections and an actual infinite
Rees-projective-dimension obstruction to their required input. This extends
Claim 91 beyond one paired projective defect without assuming the ordinary
source projective dimension supplies the needed block resolution. The
choice of weights making such finite certificates available remains open.
