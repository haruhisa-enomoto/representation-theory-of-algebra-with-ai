Date: 2026-09-08T02:19:42+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; general cross products and the full basis theorem remain open

# Rational exactness settles cyclic-action compatibility

## 1. Global first-order conclusion

Let A0=kP be the characteristic-two categorical companion and fix
a residual primitive character chi. Let B_chi be the direct
product of all its cyclic return corners of character chi with
a high root, together with the local endomorphism rings at all
remaining objects. Every ordinary weight-chi Hochschild two-class
has a vertex-normalized representative mu satisfying

```text
mu(b,a)=mu(a,b)=0       (b in B_chi, a in A0).         (1)
```

All internal corner products and endpoint actions remain their exact
graded products. The cocycle identity then makes mu balanced and
linear over B_chi in the usual relative-bar sense. This is an
existence statement for representatives of ordinary classes; it does
not assert injectivity of relative Hochschild cohomology into ordinary
Hochschild cohomology.

The [local two-sided theorem](2026-09-08-013420-uniserial-columns-remove-the-missing-support-gap.md)
had left one scalar equation for each short complete cyclic pair,
coupled to the equalities required by longer bitransit Homs. We
prove simultaneous consistency of all those equations by integral
lifting and rational exactness. No forest assertion about the full
constraint graph is required.

Products of two general cross maps are not normalized by (1).
Compatibility with the separate two-object-kernel representative is
also not asserted here. The full normed-basis theorem remains open.

## 2. Integral representatives with normalized endpoints and interiors

Put R=Z_2 and K=Frac(R). By the
[fixed-algebra integral-lifting theorem](2026-09-08-021617-integral-lifts-over-the-fixed-ray-algebra.md),
each F2-defined weight-chi class is the reduction of a cocycle
mu_R over the fixed A_R=R P. It comes from a free positive
polynomial family over R[t], retaining the categorical grading and
the full ray-weight grading. It is exact after extension to K.
Positive classes over k are scalar combinations of these F2-defined
classes, so it suffices to construct the desired representative for
each of them.

We need the endpoint and internal normalizations over R, not merely
over its residue field. The earlier proofs give them with no
division by two. Here are the precise descent and coefficient facts.

The homogeneous projective path bases of the polynomial family are
free over R[t]. After extension to an algebraic closure of K,
every scalar fibre is a positive deformation of K P and has
its same rays, by the positive-deformation and projective-ray comparison
theorems. Therefore the intrinsic span-product bounds and zero-action
identities used in the earlier normalization proofs hold polynomially
over that field. They hold over R[t] as well, since its
inclusion and the prescribed free basis are injective. This applies
to products with zero span, to zero weak endpoint actions after
the endpoint power choices, and to the permitted ray outputs.

Choose lifts of each endpoint generator and of each whole Hom
generator. Their successive endpoint powers are triangular bases with
leading coefficient one. Expressing maps in these bases and taking
inverses of the triangular changes uses only finite sums and products
over R[t]. Internal cyclic path bases are constructed the same
way; their monomial zero relations either have zero filtered output
space or are among the identities just checked generically.

Take first-order coefficients in t. The endpoint-action restriction
leaves only

```text
f_xy q_y=q_x f_xy+t lambda_xy q_x^2 f_xy mod t^2,    (2)
```

where both endpoint characters are chi and the bitransit Hom has
length at least three. The proof uses integer weight equalities
and primitivity, so remains valid over R. The global endpoint
normalization in
[the endpoint-compatibility note](2026-09-07-214352-global-endpoint-normalization-on-primitive-characters.md)
solves these equations by sums and differences along its fixed
support graphs. Its source and branch argument concerns only P;
it does not divide a scalar. Use these same operations with
lambda_xy in R. Internal arrow changes implement the common
corner changes, as in that proof.

Consequently, after an R-valued first-order change, mu_R has
all endpoint and internal cyclic products fixed. The change respects
its weight and does not affect its rational exactness. The integral
representative now has exactly the correction support required by
the local two-sided theorem.

## 3. The local action calculation over R

The local theorem reduces the actions on H=A0(S,T) to at
most one coefficient theta_ST. Its arguments apply over R to
the fixed path modules R P. Their graded column decompositions
are the same explicit uniserial path bases already established for
P; no general decomposition theorem for arbitrary modules over R
is being assumed. Each available correction is a scalar times
one specified next-cycle basis map. An unavailable correction is
zero by the support identities of Section 2.

The changes of column or row generators solve adjacent-difference
equations on paths. On a full cycle they leave its sum. If
a second endpoint power survives, comparison of its coefficient
forces that sum to vanish. Otherwise one short complete bitransit
cycle may remain. All these comparisons are in free path spaces
and all coefficient changes use sums and differences in R.

For that remaining coefficient the internal-arrow calculation gives

```text
theta_ST -> theta_ST+c_S-c_T,                        (3)
q_x -> q_x+t c_S q_x^2       (x in S).               (4)
```

The same c_S is induced at all vertices in S; at a shorter
local ring the displayed correction may be zero. More generally,
if several internal arrows are changed, c_S is the sum of
their coefficients. The relevant paths traverse one full S cycle,
so (3) depends only on that sum.

For a bitransit Hom of length at least three, keeping its
normalized endpoint actions under (4) requires c_S=c_T. A
longer one-sided Hom does not impose this equality.

Form the full finite constraint multigraph: include an oriented
edge with right side zero for every required longer-bitransit
equality, and an oriented edge with right side -theta_ST for
every remaining short cycle. Keep repeated or oppositely directed
constraints as separate edges. With the incidence operator

```text
(partial c)_(S,T)=c_S-c_T,
```

the problem is precisely partial c=b for a vector b in R^E.

## 4. Rational exactness gives a rational solution

Over K the normalized mu_R is exact. Choose a vertex-normalized
homogeneous first-order coordinate change trivializing it; the split
vertex algebra computes ordinary Hochschild cohomology. Because the products
internal to S are already fixed, the restriction of its cochain
to S is a derivation. On a cyclic arrow a_i its possible
weight-chi value is a scalar s_i times q_i a_i. The induced
change on a full cycle is

```text
q_x -> q_x+t c_S q_x^2,       c_S=sum_i s_i.          (5)
```

This uses one full traversal, with no factor equal to the number
of vertices. The calculation is also valid at low vertices where
q_x^2 vanishes; a high root ensures c_S is detected somewhere.

On a normalized bitransit Hom with q_x^2 f!=0, subtract the
two endpoint identities for this trivializing change. Its coefficient
of that basis vector is c_S-c_T, so c_S=c_T. On each
short cyclic pair the local formula (3), now over K, says
that the same corner numbers remove theta_ST. Cross-generator
changes cannot alter its remaining cycle sum.

Thus the one global trivialization over K supplies a vector
c in K^V with partial c=b for the entire multigraph.
The values on different pairs are compatible because they come
from the same restriction to each internal corner.

## 5. Incidence equations descend without division

For any finite oriented multigraph, including loops and repeated
edges, the incidence image over R is saturated in R^E:

```text
image(partial_K) intersect R^E = image(partial_R).   (6)
```

Choose one root and a spanning tree in each component. Set its
root value to zero, and propagate the required differences along
tree edges. Their right sides lie in R, so all constructed
vertex values lie in R. A K-valued solution differs from these
values by a constant on each component. It therefore verifies
every remaining edge as well. A loop requires right side zero,
which is already forced by the K solution. This proves (6),
with no restriction on the multigraph's cycles.

Apply (6) to Section 4. We obtain one choice of c_S in R
solving every long and short equation. Implement those internal
arrow changes once. On a longer bitransit Hom, rebase powers
with the new common generator q'=q+t c q^2:

```text
(q')^i f=q^i f+t i c q^(i+1) f mod t^2.             (7)
```

This is the required power-rebasing step; omitting it would not
preserve the meaning of endpoint normalization. Now apply the
local cross-space normalizations independently for all ordered pairs
of the chi corners. Their theta values are zero, so every
left and right action on these pairs becomes exact.

For a Hom with only one endpoint in such a corner, the other
part of B_chi is just its local ring. The corresponding one-sided
normalization keeps that endpoint action fixed. Any longer bitransit
Hom with a potentially competing nonlinear change has both endpoints
in chi corners and was already included. One-sided and unequal-power
socle actions introduce no new corner equality. Thus the remaining
one-sided changes are compatible with the normalized pairs.

Reduction modulo two, followed by scalar extension to k, proves
(1) for each residual class and hence for their scalar combinations.
The ordinary cocycle identity with an entry in B_chi proves
the asserted relative linearity and balancing.

## 6. Dependency and scope

The new argument uses the integral-lifting theorem and the already
proved away-from-two positive rigidity only after the fixed algebra
K P has been independently realized with its full module category.
It uses the previous endpoint and local action proofs over R
through the explicit division-free operations above. There is no
circular appeal to a characteristic-two basis or standard-form theorem.

The independent auditor read this exact proof, the integral-lifting
note, and the needed sections of the earlier normalization inputs.
It checked integral support descent, the internal derivation coefficients,
the longer-Hom equality, incidence saturation, power rebasing, and the
remaining one-sided cases. Its requested vertex-normalization clarification
is incorporated in Section 4. It found no invalidating gap at
this scope. It matched the established realization, ray-comparison,
and away-from-two inputs to their needed scope without repeating
their external-source audits. This remains a bounded audit of the
stated normalization, not of a full characteristic-two basis proof.

## Canonical implications

The local short-cycle constraints are now simultaneously solvable.
Every residual class has a representative with both actions of
its full internal cyclic-corner subalgebra fixed. Missing supports
and global internal-generator compatibility are no longer gaps in
this first-order normalization. Products of two general cross maps,
universal detection by the multiplicative middle families, and the
full characteristic-two basis theorem remain open.
