Date: 2026-09-08T06:51:13+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the mixed-action case remains open

# One-sided successors admit integral derivation lifts

## 1. A vanishing theorem

Let A_R=R P be the fixed normed categorical companion over R=Z_2,
and let F=F2. Fix a positive primitive character chi in the
integer ray-weight lattice. Set

```text
Y={x:c_x=chi},       q=sum_(x in Y) q_x.             (1)
```

For a nonidentity ray r, each of qr and rq is
zero or its unique chi-successor r^+. Every available chi-successor is
one of these first endpoint actions. This is the endpoint-chain and
primitivity argument in Section 4 of
[the unequal-action proof](2026-09-08-033956-unequal-endpoint-actions-contain-positive-obstructions.md).

Assume that no nonidentity ray has both actions nonzero. Then every
vertex-normalized weight-chi derivation of A_F lifts to an actual such
derivation of A_R. Consequently

```text
HH^2(A_F)_chi=0.                                    (2)
```

More precisely, the complete integral presentation for these derivations
becomes a graph-difference presentation after changing signs of selected
variables. It is free abelian. This treats all zero and nonzero
products, rather than just the partial derivation equations.

The hypothesis is equivalent to the conjunction of:

1. q_x^2=0 for all x in Y;
2. no Hom between distinct objects of Y is bitransit of dimension
   at least two with character chi at both endpoints.

One-sided chi-shiftable Homs between different objects of Y are allowed.
In particular (2) holds when |Y|≤1 and its possible generator
squares to zero.

## 2. The successor types

Label a chi-shiftable nonidentity ray r by L if qr=r^+≠0
and by R if rq=r^+≠0. The hypothesis makes these labels
mutually exclusive and exhaustive. Use a variable d_r for its coefficient
in a normalized cochain:

```text
D(r)=d_r r^+.                                      (3)
```

Unshiftable nonidentity rays and the split vertex identities have value
zero. Identity rays are deliberately excluded from the variables: 1_x
may have successor q_x, but a normalized derivation fixes 1_x.

We determine every equation for (3) to be a derivation. The
argument is integral and uses only the normed product table and
the endpoint realization of successors. It does not use a contour
classification or a first-insertion theorem.

## 3. Nonzero products give differences within one type

Let r,s be composable nonidentity rays, with rs=t≠0. First
suppose t has type L. Then qrs≠0, so qr≠0: r
has type L and

```text
r^+ s=qrs=t^+.                                     (4)
```

The other shifted term rs^+ is zero. Indeed, if it survived
and s had type R, it would be rsq=tq, contradicting
that t is L-only. If s had type L, it would
be r q_y s at the middle object y. Nonvanishing would give
r q_y≠0, contrary to r being L-only. These exhaust the
possibilities for s^+.

Thus the sole derivation equation at this pair is

```text
d_t-d_r=0,       with both variables of type L.      (5)
```

The dual argument for type R gives d_t-d_s=0, with both
variables of type R. If t is unshiftable, every shifted-input product
is zero: any nonzero one would itself be a chi-successor of
t by its endpoints and weight. Hence that pair gives no
equation. Identity-factor products give tautologies, and products of positive-
degree rays cannot be identities. Local nonidentity factors are already
covered by the same argument.

## 4. Zero products join the opposite types

Now suppose rs=0. A type-L shift of r gives qrs=0,
and a type-R shift of s gives rsq=0, so outside
shifts cannot contribute.

If r^+s survives, r must have type R. Its value is
r q_y s at the middle object. This implies q_y s≠0,
so s is chi-shiftable of type L, and rs^+ is the
same nonzero ray. The symmetric argument starts with a surviving rs^+.
Consequently the only possible nonzero equation at a zero pair is

```text
d_r+d_s=0,       r of type R, s of type L.          (6)
```

Otherwise both terms vanish and there is no equation. In particular
there are no one-variable constraints hidden among the zero products.

Replace d_r by -c_r for all type-R rays, and by c_r
for all type-L rays. Equations (5), their duals, and (6)
all become differences of two c variables. Let H be the
free abelian group on the shiftable nonidentity rays modulo these graph
differences. It is free abelian on the connected components of the
graph of equalities. The above exhaustive calculation identifies normalized
weight-chi derivations over R and F with Hom(H,R) and Hom(H,F).

There is an explicit lift: choose one integral lift of the
common coefficient modulo two on each connected component, assign it to
all its c variables, and then restore the negative signs at
the type-R variables. Every derivation equation is satisfied integrally.
No division or choice of a contour ordering is required.

The surjective Bockstein in
[the integral obstruction theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md)
has kernel exactly the reductions of actual integral derivations. The
surjectivity just proved therefore forces its target HH^2(A_R)_chi to
vanish. Reduction identifies that target with HH^2(A_F)_chi, proving
(2). The same vanishing holds after scalar extension to the original
algebraically closed field of characteristic two, by base change of the
finite homogeneous Hochschild cochain complex.

## 5. The structural meaning of the hypothesis

If q_x^2≠0 for an x in Y, the nonidentity ray q_x
has both endpoint actions nonzero, contrary to the hypothesis. Thus
all these generators must square to zero.

Under this square-zero condition, every chi-shiftable nonidentity ray is
the whole generator of a length-two Hom controlled by an endpoint
in Y. A ray with both actions nonzero must join distinct
objects of Y: no nonidentity local ray is shiftable. Its two
actions agree, so its whole Hom is bitransit and has length
two. Conversely every such bitransit Hom supplies a ray with both
actions. This proves the equivalence stated in Section 1.

The theorem therefore excludes a low-nilpotence residual character supported
at just one object. More generally it excludes any such character
whose distinct supporting objects have no bitransit length-two Hom between
them, even if one-sided cross Homs are present.

Together with the central-q vanishing of the unequal-action proof, it
also gives a general necessary condition for a residual character:
there must be both a nonidentity ray with two surviving endpoint
actions and one with just one surviving action. Indeed, if no
two-sided ray exists this note applies. If no one-sided ray exists,
q commutes with every nonidentity ray, and it commutes with the
vertex identities automatically; the earlier central-q theorem applies.

In the square-zero case the required two-sided ray is an actual
bitransit Hom between distinct supporting objects. In the general case
it may instead be a local ray q_x with q_x^2≠0. Neither
alternative by itself supplies the nondeep return and surviving extreme
insertion required by the return-chain detector.

## 6. Audit and remaining scope

The bounded independent audit checked the classification of nonzero-product
equations, absence of singleton zero-product equations, all identity and local-
factor cases, the sign change and free graph presentation, and the
hypothesis equivalence. It also checked the Bockstein implication and the
distinction between actual and partial derivation lifting. The exact-text audit
passed as well, including the combined necessary condition with the cited
central-q theorem and scalar extension. The proof needs
no new finite-type diagram, source theorem, or computation.

This is a vanishing result in a specified geometric case, rather
than only an equivalent reformulation. The mixed-action case remains open.
In particular no general contour-row saturation or universal return-chain
occurrence is asserted, and the full characteristic-two normed-basis goal
remains open.
