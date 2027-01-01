# The possible little finitistic dimensions in all characteristics at radical cube zero

Date: 2027-01-01T07:42:02+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Exact possibilities

Let f assign a nonnegative integer to zero and to each
positive prime. Put m=f(0). The following conditions are
necessary and sufficient for f to give the little left
finitistic dimension of the field specializations of a
single free finite-rank integral algebra with radical
cube zero over every field.

* If m=0 then f(p)=0 outside finitely many primes.
* If m≥1 then f(p) belongs to {m,m+1} outside finitely
  many primes, and the primes with f(p)=m+1 form a
  computably enumerable set.

The finitely many exceptions can have arbitrary
nonnegative values. The table can be taken connected
with split semisimple quotient and both right finitistic
dimensions zero over every field. The big left dimension
can be kept uniformly finite throughout.

Thus for m>0 a single table can encode an arbitrary
halting set by the choice between m and m+1, even
though a jump by two can occur at only finitely many
primes. For m=0 even a jump by one is restricted to
finitely many primes.

We give first the necessity argument, which works also
in parameter families. Then we give a simultaneous
construction of the little and big dimensions in any
one fixed pair of adjacent positive values. Finally
we handle the finite exceptions including zero.

## 2. Constructible tests within one

For any polynomial table over C=ℤ[t₁,…,t_d] and fixed
n the following tests are effectively constructible on
Spec C. On extension to an algebraically closed field,
is there a module of pd exactly n killed by the square
of the radical, respectively finite or arbitrary?

Here is the uniformity argument for the algorithms in
[the one-unit calculation](2027-01-01-062358-computing-both-finitistic-dimensions-within-one-when-the-radical-cube-vanishes.md),
proved/agent. Use a split basic algebra after choosing
the radical, matrix quotient, lifted idempotents and
a basic corner by finite data. These choices have
bounded size in the table dimension, as do the required
projective covers through step n+2. Indeed each kernel
has dimension at most that of the preceding projective
term and each cover costs at most a factor dim A.
Choosing bases and checking the matrix equalities
therefore reduce to finitely many first-order tests.
The resulting bipartite quivers and the sizes of the
linear matrices in §1 of that argument are bounded as
well. In §3 the replacement procedure decreases a sum
of squared dimensions and the trace quotients decrease
a dimension, so these finite steps are uniformly
bounded. In §4 there are finitely many integer sign
patterns, with a rational feasibility test independent
of the field for each. All flags, submodules, Hom and
Ext conditions used there have bounded matrix sizes.
Thus the whole argument in either size class uses
finitely many first-order tests, uniformly in the
specialization. Quantifier elimination over algebraically
closed fields gives the assertion. None of these tests
asserts a bound on a finite module witnessing the
unrestricted pd condition.

At radical cube zero let d₀ be the supremum of finite
pd on finite modules killed by the radical square.
The test for pd exactly n is d₀≥n since taking
syzygies stays within this class. One has

    d₀ ≤ f ≤ d₀+1

by the same syzygy argument. The little dimension is
finite by [Green and Zimmermann-Huisgen](https://doi.org/10.1007/BF02571358).
For the present claim on Spec ℤ apply constructibility
at n=d₀(0)+1 and, if positive, d₀(0). It follows that
d₀(p)=d₀(0) at all but finitely many primes. We may
use algebraic closures since [field extension preserves
f and B](2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md#2-necessity-and-field-extensions),
at proved/agent status, and starting over a prime
field preserves the radical on extension.

The same field-extension argument proves that {f≥n}
is an enumerable union of constructible sets for fixed
n, by listing the finite witnesses. A constructible
set containing zero in Spec ℤ contains all but finitely
many primes. Thus f(p)≥m for almost all p, and the
upper bound f(p)≤m+1 there follows from d₀. For m=0
the right socle test in [the pd-two proof](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
is itself constructible, so f(p)=0 for almost all p.
For m>0 the primes with f(p)≥m+1 are enumerable, giving
the stated exact set up to finitely many changes.
This proves necessity.

## 3. A fixed pair of adjacent values

Use any C as in §2. Let U⊆V in Spec C with U and
the complement of V enumerable unions of constructible
tests. For each m≥1 a single free table can realize

    f = m + 1_U,                   B = m + 1_V                           (1)

with radical cube zero, split basic connected, and
both right dimensions zero. All these constructions
are effective from the two enumerations.

For m=1 take the [three-simple pd-two construction](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
applied to the algebra H₁ of [the positive classification,
§2](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#2-input-algebras-deciding-an-indexed-pair-of-tests)
with the two tests constant in the index. These are
proved/agent. Denote the result by A. Recall that it
has an unconditional module of pd one with last map
Ae₂→Ae₁ by b₀. On the indicated locus, pd two is
attained by a resolution with successive vertices
0,1,2. Each nonzero term here may have arbitrary
multiplicity according to the size class.

For m≥2 set N=m−1. Use the table G at s=0 and
module M from [the exact-jump construction](2027-01-01-074018-exact-jumps-of-finite-finitistic-dimensions-with-radical-cube-zero.md),
proved/agent. Thus M is finite, killed by the radical
square and of pd N, and both left dimensions of G
are N. Use the triangular algebra

    E = (     A        0  )
        ( M⊗S₁ʳ      G  ),

where S₁ʳ is the right simple at vertex 1 of A.
It is connected split basic with radical cube zero.
The right socle test on the opposite side still gives
zero there. Indeed the left socle witnesses for A
in its square-zero ideal are killed by S₁ʳ, and
the left socle at G is unchanged. All terms are
free in the specified integral coordinates.

For clarity we compute the effect of this connection.
Inflating a G-module to E preserves pd by its vertex
projectives. For an inflated A-module Y of finite pd,
write j(Y) for the highest degree with a projective
at vertex 1 in its minimal resolution, using −∞ if
absent. Then

    pd_E Y = max{pd_A Y, 1+N+j(Y)}.                                    (2)

Indeed inducing its minimal resolution to E gives
a complex projecting onto the original complex with
kernel M⊗S₁ʳ tensored with that resolution. The
latter complex is a sum of shifts of copies of M
with zero differentials since S₁ʳ annihilates the
radical. To resolve the inflated Y use the cone
of a projective resolution of the kernel mapping
to the induced terms. It remains minimal. The maps
into the induced terms have image in their radical,
going from the G vertices to the connecting ideal,
and all internal differentials are minimal. This
proves (2), also for arbitrary terms.

On an arbitrary finite-pd E-module restriction to A
preserves projectives, so the A-part has finite pd.
The quotient by the G-part is its inflation. This
has finite pd by (2), whence the G-part has finite
pd as well and contributes at most N. Thus it
suffices to use (2) on all finite-pd A-modules.

In either size class, if pd two is absent on A
then j(Y)≤0. Indeed the degree-one multiplicity at
vertex 1 is identified with the degree-two multiplicity
at 2 in §2 of the pd-two proof. The b₀ witness gives
j=0. When pd two is present one has j(Y)≤1, with
equality for the displayed resolution of length two.
Formula (2) now gives exactly (1).

## 4. All characteristics

If m≥1 discard for the moment finitely many exceptional
primes. Apply §3 with U the specified enumerable set
of positive primes giving m+1 outside the exceptions,
and V the whole base. Interpret U as a union of closed
points. Thus (1) realizes f outside the exceptions.
At all exceptional primes we can turn this block off
as follows.

Write the fixed split basic basis as the idempotents
and the radical basis. Multiply all radical products
by the product of the exceptional primes. This remains
associative and away from those primes gives isomorphic
algebras by scaling the radical. Equivalently one may
use the general scaling formula in [the full
classification, §8](2027-01-01-073036-exact-specialization-of-both-finitistic-dimensions-including-zero.md#8-radical-powers-and-the-inequation).
At an exceptional prime the radical now has square zero.
Every vertex has a radical position starting there and
one ending there, by the disk construction and, when
present, the table G. Thus both left and right
finitistic dimensions vanish there.

For each exceptional prime p with required value N>0
use a separate copy of the exact-jump table at s=p.
It gives both left values N at p and zero elsewhere.
For m=0 use only these latter blocks, one per prime
with nonzero value. This already realizes all prescribed
functions by products.

To make the result connected, add a single vertex
carrying K=k[x,y]/(x,y)², using these same formulas
over ℤ. Connect each block to K by a square-zero
bimodule S⊗D, with S the simple at K and D as
follows. From the first block of §3 use the disk D_a
on A, extended by projection to A, with arrow action
pulled back by scaling. From each exact-jump block
use one of its D modules from §3 of that construction,
pulled back from its Γ quotient. At s≠0 the pullback
is from the full matrix algebra. These right modules
are free in the stated bases and killed by the radical
square on every fibre. New products preserve radical
cube zero. The left socle witnesses for each block
are killed by D since they can be taken in the
square-zero ideals, or in the radical at scaling zero.
Thus the two right dimensions remain zero.

A minimal finite-length left resolution restricts to
such a resolution at each original block. A last
positive term at K is impossible since multiplication
on the right by radical entries kills the loop x,
also in the new incoming bimodules. This proves the
left upper bounds. The lower witnesses still work
by induction to the enlarged algebra. On the chosen
witness resolutions in §3, D_a gives exact disks
in positive degrees since on restricting back to A
one recovers the original resolutions. On the
exact-jump witness its own D has zero positive
homology by §5 of that proof. Thus the induced
complexes have no positive homology and remain
minimal. In the all-zero case take K alone.
This proves the stated connected realization.
