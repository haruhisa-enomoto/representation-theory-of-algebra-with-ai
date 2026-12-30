# Dual-top tests and higher-Loewy skew exterior seeds

Date: 2026-10-11T11:10:15+09:00
Agent: pi / openai / gpt-6-astra
Status: proved/agent for the arguments; verified-computationally for the
specified rational certificates. Constructing-agent work, not independently
audited or owner-checked.

## 1. Target and outcome

The active target remains an explicit brick-infinite, E-finite algebra over
an algebraically closed field. No such algebra is established here.

This continuation tried three departures from the previous seeds: unequal
cyclic lengths, a genuinely uniserial but nonregular top action, and cyclic
modules of higher Loewy length over skew exterior algebras. It strengthens
two general tests and gives a uniform stable-family quotient for the last
construction in exterior dimension at least four. Two smaller exterior
examples instead have complete finite fan covers and are brick-finite.

We use right modules and the endomorphism-category convention

    e_X Gamma e_Y = Hom_R(X,Y),

with products composing left to right; `+` between modules below denotes
direct sum. Use the opposite if End is defined with ordinary right-to-left
function composition. Projective duality reverses
g-vectors, so E-finiteness is invariant under taking opposites. Module duality
also transports the displayed stable families, with the negative weight.

The field k is algebraically closed unless a rational computation is stated.
The small explicit examples are considered over C. Stability means weight
zero on the module and strictly negative weight on every nonzero proper
submodule. An infinite common-weight stable family excludes E-finiteness by
[brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).

## 2. Unequal lengths do not repair the cyclic Loewy-two construction

**Theorem.** Let R be finite-dimensional and local. Suppose G contains R and
two nonisomorphic nonprojective cyclic modules M,N, both annihilated by
J^2, where J=rad R, and max(dim M,dim N)>=3. Then End_R(G) is E-infinite.
The three-summand corner on R,M,N has either a Kronecker or hereditary
affine-triangle quotient.

This strengthens Claim 134: equality of the two dimensions is unnecessary.
Relabel so that dim M<=dim N and put t=dim N-1>=2. A map M->N nonzero on
top is surjective, hence impossible unless the two modules are isomorphic.
Therefore every such map factors through top M and rad N=soc N, and

    dim Hom(M,N)=t.

Radical endomorphisms of either cyclic module kill its radical and have
image in its radical; for a simple module the radical endomorphism space
is zero. A map N->M can now be surjective, but still sends NJ into MJ.
All maps from M or N to R have image in J, because a surjection to the
indecomposable projective R would split.

Let r be the radical of add(R+M+N). Then

    r^3(M,N)=0.

To check the difference from the equal-length proof, the chain M->N->M->N
has image in NJ after its first map, then in MJ, and the last map kills MJ.
A chain M->R->M->N similarly enters MJ before its last map. Chains with
penultimate object R and another module before it enter J^2 before the
last map, which N kills. Chains through two R's also enter J^2. All remaining
chains contain a radical endomorphism killing the preceding radical image.
This covers all pairs of intermediate objects, including when M is simple.

Fix a cover p:R->N and let W={p f : f:M->R}, in ordinary functional
notation. Compositions through M or N contribute zero to r^2(M,N), so
W=r^2(M,N). The cover spans Irr(R,N): maps through M have image in rad N,
and every map R->N is a scalar multiple of p modulo maps induced by J.
The map f |-> p f kills r^2(M,R), by the length-three vanishing above.

Now apply the same three cases as in the
[earlier quotient construction](2026-10-11-095633-cyclic-endomorphism-seeds-and-top-quotients.md#3-two-cyclic-loewy-two-summands-force-a-stable-family-quotient):

- dim W=0 gives at least two irreducible arrows M->N;
- dim W>=2 gives at least two irreducible arrows M->R;
- dim W=1 allows arrows M->R->N with nonzero composite and a direct arrow
  M->N independent of that composite.

In the last case choose the other M->R irreducibles in the kernel of
composition with p. Killing the other arrows and r^3 then preserves both
the direct arrow and the length-two path. No additional relation kills
that path. Thus the quotient is the seven-dimensional hereditary triangle,
not its zero-relation specialization. The first two cases give Kronecker
quotients after killing the radical square.

Both quotients have the explicit thin stable families in the earlier note.
E-finiteness passes to corners by its Section 2, so adding other summands
does not remove this obstruction. Three mixed-length rational examples
are included in the new closed verifier; the theorem is not inferred from
their finite checks.

## 3. The module-dual top supplies a second independent test

Let L be a nonprojective indecomposable right R-module and write

    H = End_R(L), with left-to-right composition,
    V = L/LJ,
    L* = Hom_R(L,R), a left R-module,
    W = L*/J L*.

Here `(r f)(x)=r f(x)`. The star is the R-module dual, not the field dual
D(L). The algebra H acts on the right of V and on the left of W by
precomposition. Let E_+ and E_- be its image algebras for these actions,
using the opposite for the second action so that W is viewed as a right
E_- module.

**Two-sided top theorem.** There are surjections

    Gamma  -> [ k  V ],          Gamma^op -> [ k  W ],
              [ 0 E_+]                        [ 0 E_-]

where Gamma is the endomorphism algebra of R+L. Consequently, if Gamma is
E-finite, both V and W must be uniserial over their indicated image algebras.
Neither can be a regular k[t]/(t^n) module with n>=4. The same necessary
conditions hold for a larger generator containing R,L, by corner transport.

The first surjection is Claim 135's existing top quotient. For the second,
map the R-corner to k, the opposite H-corner to its image on W, the
Hom(L,R) block onto W, and the Hom(R,L) block to zero. These maps respect
products. In particular a product through R acts on a map g:L->R as

    x |-> g(l) f(x)

for some l in L and f:L->R. Since every such g has image in J, this belongs
to J L* and is zero on W. Products landing in the R-corner have image in J
and are also killed. The remaining products are exactly the scalar and
image-algebra actions. All retained blocks are hit, proving surjectivity.

The stable-family tests for either triangular quotient are those in
[Claim 135's proof](2026-10-11-095633-cyclic-endomorphism-seeds-and-top-quotients.md#4-the-top-action-quotient-for-one-indecomposable-summand).
For a non-uniserial framing module, vary same-dimensional submodules in a
radical layer containing two copies of its unique simple. Framed quotients
are generated by a one-dimensional source and are stable for weight (h,-1),
where h is their target dimension. For a regular truncated-polynomial
framing of length at least four, use the displayed framed k[t]/(t^4) family.
Apply field duality for the second quotient.

### A uniserial nonregular top that fails the dual test

Take the six-dimensional opposite Ringel--Zhang algebra with q=2,

    R=C<x,y,z>/(x^2,y^2,z^2,zy,yx+2xy,xz-zx,yz-zx).

Let L have top basis u1,u2,u3 and radical basis s,w21,w31,w32. Its nonzero
actions are

    u1 x=s;
    u1 y=w21, u2 y=s;
    u1 z=w31, u2 z=w32, u3 z=s.

The image of End_R(L) on top L is the four-dimensional algebra of upper
triangular 3-by-3 matrices with constant diagonal. Indeed the three arrow
kernels force the full flag, and their overlapping images on s equate
the diagonal entries. Conversely every such upper triangular matrix
extends over the radical. The kernel consists of the twelve arbitrary
maps from top to radical and has square zero. Thus L is indecomposable,
and V is uniserial of length three but is not the regular module of E_+.

The dual top is different. Put s_R=xy and t_R=zx. A map L->R is determined
by seven scalars: one map f0 with

    f0(u1)=x, f0(w21)=s_R, f0(w31)=t_R,

and the six maps sending one u_i to either s_R or t_R. All other displayed
basis vectors map to zero. This follows directly from the relations; for
example the three expressions for f(s) force it to vanish. Left multiplication
by J spans exactly the two maps supported on u1 with values s_R,t_R.
Hence dim W=5. Its radical layers under H have dimensions 1,2,2: radical
top-to-socle endomorphisms send the class of f0 onto the four remaining
socle-valued maps, and the upper triangular top action sends the two maps
supported on u3 onto those supported on u2. It is not uniserial.

The resulting 36-dimensional Gamma has a fixed quotient onto the
seven-dimensional algebra B in Section 4. The verifier checks that quotient
and five stable-family samples. This example demonstrates why a nonregular
uniserial top by itself does not evade the construction tests. It does not
rule out arbitrary modules for which both tests pass.

## 4. A uniform quotient for non-normal lines in skew exterior algebras

Let V_0 be a k-vector space of dimension d>=4, let sigma be an invertible
linear map, and extend sigma to the exterior algebra. Define R on the
underlying graded vector space exterior(V_0) by

    u * v = u wedge sigma^r(v),     for homogeneous u of degree r.

This product is associative and R has dimension 2^d. Its radical consists
of positive degrees. Let a be nonzero with sigma(a) not in k a, and put

    N=R/aR,                 Gamma=End_R(R+N).

The right ideal aR is the ordinary exterior subspace a wedge exterior(V_0),
so N has dimension 2^(d-1), simple top, and is nonprojective indecomposable.
It also has simple socle. The top-degree exterior pairing remains
nondegenerate under the twist, so R is Frobenius. Hence both the top of N
and the module-dual top in Section 3 have dimension one. The following
obstruction is therefore not merely an application of those top tests.

**Theorem.** Gamma has a quotient isomorphic to

    B=k(s with loops u,v; a0:s->t)/(u^2,uv,vu,v^2),

of dimension seven. In particular Gamma has infinitely many pairwise
Hom-orthogonal (1,-2)-stable modules of dimension vector (2,1), in the
order (R,N). It is E-infinite. This holds for every sigma and a under the
stated hypotheses, not just diagonal twists or the computed cases.

### Constructing the quotient

Choose a surjection pi:V_0->k^2 killing a and sigma(a); d>=4 guarantees its
existence. For example, for eigenvalues (1,2,3,5) and a=(1,1,1,1), use
pi(v)=(v1-2v2+v3, 3v1-4v2+v4). Write S=k plus k^2 with square-zero radical. The target B is the
triangular algebra with diagonal blocks S,k and off-diagonal module S.
Define the block map as follows:

- End(R) maps onto S by its scalar and degree-one parts, using pi and
  killing degree at least two. Reversing products in the R-corner causes
  no problem because S is commutative.
- End(N) maps to its scalar action on top N.
- Hom(R,N)=N maps onto S by scalar and degree-one parts, again using pi.
  This is well-defined since pi(a)=0.
- Hom(N,R) maps to zero.

For completeness, all endomorphisms of N split into homogeneous components:
N is generated in degree zero with homogeneous relation aR. A degree-one
endomorphism is determined by z in V_0/k a satisfying

    z wedge sigma(a)=0 in exterior^2(V_0/k a).

Since sigma(a) has nonzero image in V_0/k a, this kernel is its span.
Thus pi kills the degree-one part of every radical endomorphism of N;
higher-degree parts are killed automatically. This verifies the right
End(N) action on the off-diagonal block. The R action reduces to ordinary
multiplication of scalar-plus-linear parts in S.

A map N->R has no degree-zero part, and its degree-one value on the
cyclic generator is a multiple of sigma(a), because

    z * a = z wedge sigma(a)=0 in exterior^2(V_0).

Therefore a product through N has scalar part zero and degree-one part
killed by pi in the R-corner. A product through R has positive degree in
End(N) and is killed there. This checks both cross products. Each retained
block is hit, so the map is a surjective algebra homomorphism.

### Stable modules on B

At s take k^2 with basis e0,e1, and at t take k. Set

    e1 u=e0,      e1 v=lambda e0,      e0 a0=1,

with all other arrow actions zero. Every nonzero submodule contains the
one-dimensional t-space. A proper submodule has s-dimension at most one,
so its (1,-2)-weight is negative. These modules are stable. A morphism
commuting with u and a0 must be scalar; the v equation makes it zero
between different parameters. Thus lambda in k supplies the required
infinite stable semibrick. Inflation along the quotient preserves both
submodules and Hom spaces.

The condition sigma(a) not in k a is essential to this argument. For an
invariant line the degree-one endomorphism kernel used above is larger.
No conclusion for all invariant lines is claimed.

## 5. Two smaller higher-Loewy tests are brick-finite

For diagonal sigma with eigenvalues c_i, use the rational presentation

    x_i^2=0,
    x_i x_j + (c_j/c_i) x_j x_i=0       (i<j).

Its scalar extension to C is the algebra in Section 4. For d=3 take
(c_1,c_2,c_3)=(1,2,3), a=x1+x2+x3 and b=x1+2x2+5x3. Both R/aR and R/bR
have radical layers 1,2,1; these are genuinely outside the Loewy-two tests.
The two algebras

    Gamma_2=End_R(R+R/aR),
    Gamma_3=End_R(R+R/aR+R/bR)

have dimensions 19 and 34 respectively. Both are brick-finite over C,
by the following complete finite covers.

For Gamma_2 the ten cyclic vectors

    (1,0),(0,1),(-1,2),(-1,1),(-2,1),(-1,0),
    (0,-1),(1,-2),(1,-1),(2,-1)

specify a cover of R^2 by their consecutive sectors. For Gamma_3 start
with the 48 signed coordinate-order cones: choose three signs and an
ordering of the coordinates, then take the successive signed indicator
vectors of the first one, two and three coordinates. These cones cover
R^3 by sorting absolute coordinate values. Apply the eighteen specified
edge subdivisions in the verifier. Each inserts the primitive positive
sum of the edge rays and replaces every cone containing that edge by
the two smaller cones. Coverage is preserved exactly. The result has
44 rays and 84 simplicial cones.

For every specified ray the negative and positive projective parts give
a two-term presentation. Its differential is a fixed combination of QPA's
ordered Hom basis: reset Random(9217) and use randrange(-100,101) for
each basis coefficient. All self shifted Homs vanish, and all directed
pairwise shifted Homs inside each cover cone vanish. The verifier performs
30 such checks for Gamma_2 and 296 for Gamma_3.

Each independent compatible pair or triple basicifies to a silting object:
its independent g-vectors force the maximum number of indecomposable
summands. The associated silting cone contains the specified cover cone.
A finite collection of silting cones therefore covers the whole real space.
By the fan intersection property there are no other maximal cones, proving
brick-finiteness. The input rays may represent decomposable complexes, so
44 and 84 are not asserted to be counts of indecomposable rays or maximal
g-cones. Standard source inputs are identified in the
[earlier finite-fan note](2026-10-11-081356-skew-extensions-and-finite-presentation-fan-covers.md#source-inputs).

During discovery one nongeneric differential at g=(2,-3,1) had positive
shifted Hom. Other exact differentials in the same format have zero shifted
Hom, and the complete cover includes that vector. No noncoverage conclusion
was drawn from that sampled positive value.

## 6. Canonical implications and remaining boundary

- Strengthen Claim 134 to unequal cyclic lengths, retaining the Loewy-two
  and nonprojectivity hypotheses and the requirement that one dimension is
  at least three.
- Strengthen Claim 135 to test both L/LJ and the top of the module dual
  Hom_R(L,R). This is not a test on D(L).
- Record the skew exterior theorem of Section 4 separately. Its uniform
  seven-dimensional quotient, rather than a bounded sample, excludes all
  d>=4 and all non-invariant defining lines in that construction.
- Keep the 19- and 34-dimensional finite covers in their evidence record,
  not as new catalog milestones. They are brick-finite, not counterexamples.

The [computation record](../../../results/brick-semibrick-bicompact/endomorphism-dual-tops-and-exterior-seeds.md)
contains nine rational presentations, four fixed quotient maps with 120
relation images, 35 fixed modules, 175 ordinary Hom dimensions and 326
shifted-Hom dimensions. No general statement is inferred merely from these
finite computations.

The exact goal is still unmet. Arbitrary higher-Loewy endomorphism summands
and configurations with more interacting vertices remain unclassified.
In particular these tests do not classify three or more distinct cyclic
quotient summands over the three-generator skew exterior algebra. But no
surviving explicit construction here has a proved brick-infinite witness,
and a further finite complete fan cover would only close another finite
case, not advance the required counterexample.
