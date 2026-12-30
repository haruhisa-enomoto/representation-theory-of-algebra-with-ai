# Two traces for bimodules with a common multiplicative basis

Date: 2026-12-27T09:36:06+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let R be a split basic finite-dimensional algebra with complete
primitive vertex idempotents and M an R-bimodule projective on both
sides. Write A,B for the matrices on projective and composition
classes of M⊗_R−. Thus the (i,j)-entries count the dimensions at
the vertex pair (i,j) of M/JM and M/MJ respectively, with J=rad R.

Suppose R has a basis of vertices and a basis of J respecting
both idempotents. Require each product of two basis vectors to
be zero or a scalar multiple of a basis vector. Suppose M has
a single basis respecting idempotents with the following two
descriptions, ignoring nonzero scalar multiples.

* There is a set V of basis elements such that the products a v
  for v∈V and a any composable R-basis element form the M-basis
  without repetitions or zeros.
* There is a set W giving the same basis by all products w a
  on the other side, again with no repetitions or zeros.

**Theorem.** The two traces agree. In fact the matrices have the
same nonzero eigenvalues with multiplicities.

No restriction is placed on tensor growth. The basis hypothesis
is extra structure on the bimodule, and cannot just be assumed
from a presentation of R.

## The matching of loops

In the argument identify basis vectors modulo nonzero multiples.
Products of composable basis vectors of the tensor algebra
N=T_R(M) are again zero or such vectors. Here each tensor power
has left basis description a v₁⋯v_n and right basis description
w₁⋯w_n a with all composable choices. Indeed use the projective
decompositions on each side. To change between descriptions,
start at one end and move a single R factor across one M factor
using the given change of basis. Each step is a bijection of
the indicated basis classes. In particular no cancellation law
for multiplication of paths in R is being assumed.

Let v∈V be diagonal at i. Expand vⁿ in its right description,

    vⁿ = ω_n a_n,       a₀=e_i.

Here ω_n is a word of length n on W. To find a_{n+1} expand
a_n v=w a_{n+1} in M and append w to the word. The sequence
of states a_n stabilizes. Indeed a₁ is a left multiple of a₀,
and whenever a_n=c a_{n−1}, multiplying the previous expansion
by c on the left and re-expanding its first factor gives
a_{n+1}=c' a_n. All these products are nonzero because a_n v
is a left basis vector. A strict change in the state thus
requires a multiplier in J, which happens only finitely often
by nilpotence. Write a for the stable state, at vertex pair
(j,i). We then have

    a v=w a

with w diagonal in W at j. This defines the forward matching.

For every sufficiently large n, comparison of the two expansions
of a vⁿ gives

    (a ω_n) a = wⁿ a.

Write a ω_n=ξ c in the right basis. This is nonzero by the
display, and uniqueness gives ξ=wⁿ and c a=a. The latter equality
forces c to be a vertex, since a radical multiplier cannot fix
a nonzero basis class by nilpotence. Consequently

    wⁿ = a ω_n.

Expand ω_n in the left basis as b_n υ_n. This shows that the
state obtained in the reverse procedure on w at step n is a b_n.
In particular its stable value b is a right multiple of a.
Similarly, the forward stability and a v=w a give a reverse
fixed state a for w, so b is a prefix of a. To see this last
assertion directly write wⁿ=b ξ_n in the left basis for large n.
From wⁿ a=a vⁿ one obtains b(ξ_n a)=a vⁿ. Re-expansion of
ξ_n a in the left basis therefore gives a=b c_n.

Thus b=a b' and a=b c' for basis multipliers b',c'. Either
radical multiplier would contradict nilpotence by substitution.
The states agree and the reverse procedure returns v since
w a=a v. The opposite argument gives the other composite.
This bijects all diagonal V and W elements and proves the
trace identity.

Each tensor power satisfies the same hypotheses by the basis
description above. Its matrices are the corresponding matrix
powers. The traces of all positive powers therefore agree,
which gives the asserted nonzero spectra.
