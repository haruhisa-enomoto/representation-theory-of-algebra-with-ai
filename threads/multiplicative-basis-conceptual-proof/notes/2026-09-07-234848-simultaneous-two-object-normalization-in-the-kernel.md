Date: 2026-09-07T23:48:48+09:00
Agent: Codex; independent local audit by /root/audit_two_object_return
Status: proved/agent; exactness of the remaining global cocycles is open

# Simultaneous two-object normalization in the restriction kernel

## 1. Statement

Let A0=kP be the categorically graded companion over algebraically
closed k of characteristic two. Fix a residual character chi and
let Res_chi denote ordinary restriction to the direct sum of the
full two-object corners, as in
[the restriction classification](2026-09-07-232918-two-object-restrictions-detect-exactly-critical-corners.md).
Put R=product_x A0(x,x), the full diagonal endomorphism algebra.

Every class in ker Res_chi has a weight-chi representative mu
which is R-relative, retains the exact internal path products of
the cyclic return corners of character chi, and satisfies

```text
mu(a,b)=0 whenever the two composable factors involve
at most two distinct objects.                         (1)
```

Consequently its only remaining values involve three distinct
objects. The statement concerns all rays, including every middle
power, not merely whole Hom generators.

If a:x->y, b:y->z, c:z->x form a triangle on three
distinct objects, then the remaining values obey

```text
a mu(b,c)=mu(a,b)c.                                  (2)
```

This is a simultaneous normalization theorem for the kernel,
not a proof that the kernel vanishes. The remaining cocycle
values on triples of distinct objects still need a global
exactness argument.

## 2. Start with fixed endpoint and cyclic-corner products

Apply [global endpoint normalization](2026-09-07-214352-global-endpoint-normalization-on-primitive-characters.md),
especially Sections 6–7, to the actual polynomial family for the
residual direction, and take its first-order term. This gives a
weight-chi representative vanishing whenever one factor is in R,
with all internal cyclic-corner path products unchanged.

The cocycle identity with an entry in R gives

```text
mu(r a,b)=r mu(a,b),
mu(a,b r)=mu(a,b)r,
mu(a r,b)=mu(a,r b).                                  (3)
```

Thus mu is R-relative. This uses an explicitly constructed
representative, not separability of R. The polynomial changes
preserve ray bimodules and weights, so the first-order product-span
support used in the restriction classification remains available.

Since the chosen class is in ker Res_chi, its restriction to
each two-object corner is an ordinary coboundary. To normalize
these simultaneously, we must verify that the required primitives
can be chosen without changing R or the already fixed internal
cyclic-corner products. Merely choosing arbitrary local isomorphisms
would not justify that compatibility.

## 3. The cyclic Nakayama pairs require no further change

The only case of the local classification whose proof used
arbitrary cyclic path lifts is a pair with whole generators
e:b->x, l:x->b and primitive returns

```text
e l=r,               l e=t,             c_b=c_x=chi.
```

If either local nilpotence length is at least three, the pair
belongs to one of the cyclic return corners already normalized.
Indeed re=et and lr=tl, so the whole connecting Hom spaces
are bitransit. At a vertex of nilpotence length N>=3 their
outgoing length is at least N-1>=2. This is exactly the
return-partner condition in
[the cyclic-corner theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Sections 3–5. Both vertices therefore belong to the same S,
whose full internal path multiplication is already fixed.

If both nilpotence lengths are at most two, the restricted
cocycle is already zero by degree. Every cross-pair input has
degree at least g(r)=g(t), whereas a weight-chi correction
has degree at least 2g(r). Neither local ring has a nonzero
endomorphism in that degree. All endpoint pairs already vanish
by (3). This covers every middle-power slot as well.

Thus the cyclic Nakayama case never requires a new diagonal
generator change in the present global normalization.

## 4. Every other local primitive fixes R

Inspect the remaining cases of the restriction classification.
Every nonzero coboundary restriction is removed by changing one
whole generator e:b->x to

```text
e -> e+epsilon u r e,          epsilon^2=0,            (4)
```

or by its object-swapped version. Here c_b=chi and r e!=0.
More explicitly:

- When the other local ring is k, (4) removes the possible
  nondeep forward coefficient; there is no reverse output.
- When e l=0 and the only reverse return is l r^s e=t,
  it removes together all middle-power slots of total exponent s-1.
- In the length-three return corner it removes the single insertion
  coefficient.
- In the critical length-four corner, a zero ordinary class has
  local coefficients lambda=nu. The same change removes both,
  since their common change is u in characteristic two.

The other cases have zero restricted cocycle and need no change.
This list invokes the complete local proof, including its four-crown
exclusion, rather than dropping unexamined middle powers.

Extend the map h(e)=u r e to A0(b,x) by left multiplication
by u r, and set it to zero on all other Hom spaces and on R.
It is an R-bimodule map: multiplication by r commutes with
the left local ring and with the right endpoint action. Its
weight is chi, and it preserves every ray bimodule. Its
coboundary vanishes on pairs involving R by direct substitution.

Moreover that coboundary restricts to zero on every two-object
corner other than {b,x}. A different corner contains none of
the Hom space on which h is nonzero, and its products remain
inside that full corner. Thus a change for one pair cannot
undo the normalization of another pair.

Choose h=0 whenever the restriction is already zero. In particular
no change is made to a Hom space internal to one of the fixed
cyclic return corners: each of its two-object restrictions already
has its constant internal multiplication. Products entirely inside
such a corner remain unchanged.

## 5. Sum the pairwise changes

There are finitely many unordered pairs. Sum their weight-chi
R-bimodule maps h. The change 1+epsilon h is invertible,
with inverse 1-epsilon h, and its effect on the first-order
cocycle is the sum of the individual coboundaries.

By Section 4 it preserves R-relativity, all endpoint products,
and the full internal cyclic-corner path multiplication. Each
two-object restriction is zero after its own change and unaffected
by the others. This proves (1), with no choices left to glue
on the common diagonal rings.

This argument is first-order. It does not claim a simultaneous
all-orders trivialization of all two-object corners of the original
algebra, or a global multiplicative basis.

## 6. What the cocycle equation still says

For the triangle in Section 1, the normalized Hochschild equation is

```text
a mu(b,c)-mu(ab,c)+mu(a,bc)-mu(a,b)c=0.
```

The second term uses just x,z and the third just x,y.
They vanish by (1), even if the indicated products themselves
are zero. This yields (2).

For triples with four distinct objects, all four terms may
remain. Neither (2) nor R-relativity makes their solution an
ordinary coboundary. Establishing that further global exactness
is a separate step toward restriction injectivity and the full
basis goal.

## 7. Independent audit

The local auditor /root/audit_two_object_return independently checked
the stated lemma against the established normalization and local
classification inputs. It verified both cases of the cyclic Nakayama
argument, the R-bimodule extensions, their disjoint two-object
restrictions, the zero-class condition lambda=nu in the critical
corner, and the triangle identity. It found no gap in this bounded
normalization. It did not establish global exactness or re-audit
the complete upstream proofs. No additional source or computation
enters this argument.

## Canonical implications

Any failure of two-object restriction injectivity can now be
represented by a cocycle supported only on triples of distinct
objects, with fixed endpoint and internal cyclic-corner products.
The local diagonal choices do not present an additional compatibility
obstruction. The remaining problem is global exactness of those
three-object values, not another local normalization step.
