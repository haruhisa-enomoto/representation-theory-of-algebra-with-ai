# A singular radical limit excludes all sufficiently large finite-field caps

Date: 2026-10-24T04:18:44+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

## Statement

Let A be a split basic finite-dimensional algebra over F_q. For the full
category C_N of indecomposables of dimension at most N, let B_N be the
radical-graded corner on the original A-projectives. Let B_infinity be
the corresponding corner formed with the radical of the whole module
category. These are the algebras defined in the
[low-degree limit note](2026-10-24-032233-capped-radical-limit-and-tor-obstruction.md).

If B_N has finite global dimension for an unbounded set of caps N, then
B_infinity has finite global dimension. Equivalently, if B_infinity has
infinite global dimension, every sufficiently large B_N has infinite
global dimension.

Unlike the earlier fixed-bound Tor test, this conclusion allows the finite
global dimensions of the corners to vary with N. It does not require
transporting any original resolution. No example of finite-global-dimension
A with singular B_infinity is established by this note, and no converse
is asserted.

## The finite-field bound

Put D=dim_Fq A. Every B_N has dimension D. On a fixed D-dimensional vector
space over F_q there are only finitely many multiplication tables, namely
at most q^(D^3) bilinear multiplications. Imposing associativity and a unit
only reduces this number. Consequently the set of finite global dimensions
of D-dimensional F_q-algebras has a finite maximum; denote it by G(D,q).
This set is nonempty, since the product F_q^D is such an algebra and has
global dimension zero.

Only existence of this bound is used. This argument does not provide a
method to compute the maximum, a numerical bound, or a decision algorithm
for finite global dimension.

## Proof by one finite-degree Tor group

The degree-zero algebra of every corner is S=F_q^n. The earlier limit note
proves that, for every internal-degree cutoff m, the components and products
of B_N through degree m agree with those of B_infinity once N is large
enough. Its proof also identifies the entire internal-degree-m normalized
bar complex for Tor(S,S). Therefore, for all sufficiently large N,

```text
Tor_i^(B_N)(S,S)_m = Tor_i^(B_infinity)(S,S)_m
```

for every homological degree i. This uses the earlier constructing-agent
result with its recorded provenance, not an independent audit of it.

Suppose B_infinity has infinite global dimension. Its minimal projective
resolution of S does not terminate. Tensoring a minimal resolution with
S kills its differentials, so Tor_(G(D,q)+1)^(B_infinity)(S,S) is nonzero.
Choose an internal degree m in which this group is nonzero. Fixed-degree
stabilization makes the same group nonzero for every sufficiently large
B_N. Hence each such B_N has global dimension greater than G(D,q).
By the definition of G(D,q), that global dimension must be infinite.

This proves the assertion. The hypothesis that A itself has finite global
dimension is not needed for this implication, although it is the relevant
case in the CDC campaign.

The same reasoning can be phrased without choosing the maximum: an infinite
sequence of D-dimensional corners over F_q has a subsequence with one fixed
ungraded algebra isomorphism type. If that type has finite global dimension
g, its Tor_(g+1) vanishes in every grading, so the low-degree limit has
vanishing Tor_(g+1) as well.

## Scope and next discriminator

The ordinary Cartan matrix of B_infinity is C(A/I), where
I=rad_modA^infinity(P,P), with the appropriate opposite convention. Its
dimension may be smaller than D. Thus this argument does not replace the
Cartan-preserving corners B_N by a limit with the same Cartan matrix.

A finite-global-dimension A with singular B_infinity would now refute
eventual success of full dimension caps themselves, rather than just
uniform-shift strictness or preservation of original module labels. It
would still leave arbitrary finite enlargements and other constructions
available. Finding or excluding such a singular limit is a separate
mathematical problem; it is not supplied by the finite-table argument.

No computation or data output is used here.

## Canonical implications

The ambient radical limit is a necessary finite-global-dimension test for
unbounded success of full dimension caps over a fixed finite field, even
when no global-dimension bound is prescribed for the successful corners.
The unrestricted CDC goal remains open and active.

The [bounded construction pass](2026-10-24-042501-a-hereditary-radical-limit-and-an-unresolved-depth-table.md)
found a hereditary limit for a cyclic seven-dimensional algebra and left
the Auslander-algebra depth question unresolved. It does not supply the
singular-limit hypothesis of the theorem.
