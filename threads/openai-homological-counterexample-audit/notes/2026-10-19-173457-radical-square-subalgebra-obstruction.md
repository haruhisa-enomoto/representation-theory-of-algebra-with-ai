# The original family fails on every proper subalgebra containing the radical square

Date: 2026-10-19T17:34:57+09:00
Agent: /root

Status: `proved/agent`, using the exact finite profile calculation below.
The computation is `verified-computationally` over Q. This is constructing-
agent work, not independently audited or owner-checked. No smaller
little-FDC counterexample is established.

## Statement and scope

Let A be the audited 336-dimensional algebra over Q in the right-module
convention, let J=rad A, and let N_m be its original family with
pd_A N_m=4+2m. If B is a proper unital Q-subalgebra of A, with the same
identity and with J² contained in B, then

```text
pd_B (N_m restricted to B) = infinity       for every m>=0.
```

In particular this holds for every unital 335-dimensional subalgebra of
A: each such subalgebra contains J², as proved below. The conclusion
concerns the restricted original family. It does not bound findim B,
exclude other module families on B, or exclude all smaller algebras.

The canonical path grading has Hilbert coefficients
(5,28,70,100,85,40,8), so dim J²=303. The proper subalgebras covered
here have dimensions from 304 through 335. They include arbitrary
arrow subspaces and arbitrary identifications of the five primitive
idempotents, provided the whole radical square is retained.

## Classification needed for the calculation

Write A=S direct_sum J, where S is the span of its primitive
idempotents e_0,...,e_4 and S is isomorphic to Q^5. The image of B in
A/J is the algebra of functions constant on the blocks of a partition
pi of {0,...,4}. Indeed every unital subalgebra of Q^5 has this form:
its coordinate characters determine the blocks, and polynomial
interpolation separates any two distinct characters.

The nilpotent ideal B intersect J is rad B. Lift the block idempotents
of B/rad B to orthogonal idempotents f_b in B, and write
E_b=sum_(i in block b)e_i. The element

```text
u = sum_b f_b E_b
```

is congruent to 1 modulo J and is therefore invertible. Moreover
f_b u=u E_b. Conjugating by u makes B contain the standard block
idempotents E_b. Inner conjugation preserves J² and transports the
restriction of any A-module to an isomorphic module for the conjugate
subalgebra. It therefore preserves the projective dimension at issue.

After this conjugation, let S_pi be the span of the E_b. Since J² is
contained in B and J=A_1 direct_sum J², the subalgebra has the form

```text
B = S_pi direct_sum W direct_sum J²,
```

where W is an S_pi-bimodule subspace of the original degree-one arrow
space A_1. Conversely every such W defines a subalgebra, because
products of two elements of J lie in J². The components E_a W E_b
are arbitrary subspaces of E_a A_1 E_b; they need not be spanned by
individual original arrows.

Consequently a partition and the dimensions of these subspaces determine
the graded Cartan matrix, although they need not determine the algebra
up to isomorphism. This finite numerical classification is sufficient
for the necessary-condition obstruction.

## Graded Cartan obstruction

Let C_A(z) count canonical paths by length and endpoints, with entry
ij counting paths from i to j. The Hilbert row of N_0 is

```text
h(z) = (z^4, 4z^3, 6z^2, 4z, 1),
```

and the Hilbert row of N_m is (m+1)h(z).

For a partition pi, let F have one row per block, with entry 1 in
the columns belonging to that block. Put n_a=|block a|. If r_ab is
the codimension of E_a W E_b inside E_a A_1 E_b, then

```text
C_B(z) = F C_A(z) F^tr - diag(n_a-1) - z(r_ab),
h_B(z) = h(z) F^tr.
```

The diagonal correction merges the degree-zero idempotents. The last
term removes the chosen arrow-space dimensions. These formulas are
independent of the directions of the subspaces W. They also give
C_B(0)=I.

Finite ungraded projective dimension for a graded module implies that
its graded minimal projective resolution terminates. Hence its Euler
row must be a Laurent-polynomial row. For N_m restricted to B, that
row is

```text
(m+1) q_B(z),       q_B(z)=h_B(z) C_B(z)^(-1).
```

The matrix C_B(0)=I implies that q_B is regular at zero. It also
implies that its formal power-series coefficients are integers,
because C_B and h_B have integer coefficients. Thus if q_B is a
Laurent polynomial over Q, it is in fact a polynomial with integer
coefficients. Whenever C_B(2) is invertible, a nonintegral coordinate
of h_B(2) C_B(2)^(-1) disproves that possibility.

For any profiles not excluded by this evaluation, the checker computes
q_B(z) exactly and verifies that at least one reduced denominator is
nonconstant and not a monomial. A nonzero constant multiplier m+1
cannot remove such a denominator. This proves the all-m scope without
testing individual module parameters.

## Complete profile calculation

There are 52 partitions. Within each one, every r_ab runs from zero
through dim E_a A_1 E_b. The sole profile giving A itself is omitted.
The [checker](../../../experiments/openai-homological-counterexample-audit/check_gamma336_subalgebra_restrictions.py)
reconstructs A with QPA, extracts C_A(z) from its actual canonical
basis, and exhausts the following profile sets:

| Number of partition blocks | Proper profiles |
| ---: | ---: |
| 5 | 104975 |
| 4 | 563760 |
| 3 | 409304 |
| 2 | 21529 |
| 1 | 29 |
| Total | 1099597 |

Exactly five profiles require the full polynomial calculation after
the integer-evaluation filter. All five fail it. Every other profile
already has a nonintegral evaluation coordinate. The five exceptional
profiles and their exact rational Euler rows are preserved in the
machine-readable output. This covers all subspace directions through
the displayed Hilbert formulas, rather than sampling subspaces.

As smaller explicit checks, the program also verifies all 51 proper
subalgebras containing J and the eight arrow-space hyperplane families.
For a missing downward arrow-space dimension at i+1 -> i, coordinate
i+1 of the Euler row is

```text
(-1)^(i+1) z^(3-i) / (1+2z²+12z^4+24z^6+16z^8).
```

For a missing return-arrow-space dimension at i -> i+1, coordinate i
is

```text
(-1)^i z^(4-i) / (1+5z²+20z^4+40z^6+40z^8+16z^10).
```

These formulas apply to every hyperplane in the respective
five-dimensional or two-dimensional arrow space.

## Why every codimension-one subalgebra is covered

Suppose dim B=335. If B contains J, it already contains J². Otherwise
B+J=A and B/rad B is Q^5. Conjugate B so that it contains S, using
the idempotent argument above. Then W=B intersect J is a codimension-
one S-bimodule subspace of J.

If W+J²=J, the images of W generate J/J². Since J is nilpotent,
S together with W generates all of A: successive substitutions give
J contained in the algebra generated by S,W plus J^n for every n,
and the last term eventually vanishes. This contradicts B being proper.
Therefore W+J² is proper in J. As W has codimension one, J² is
contained in W. Conjugating back preserves this ideal, proving the
asserted inclusion in the original B.

## Canonical implications

The original family cannot yield a smaller example by restriction to
any proper subalgebra containing the radical square, including every
335-dimensional unital subalgebra. A restriction-based search using
that family must omit part of J². Alternatively it must change the
module family. Neither option is excluded by this result.

The [computation manifest](../../../results/openai-homological-counterexample-audit/gamma336-subalgebra-restrictions.md)
records the input and regeneration command. The best established
counterexample dimension remains 336.
