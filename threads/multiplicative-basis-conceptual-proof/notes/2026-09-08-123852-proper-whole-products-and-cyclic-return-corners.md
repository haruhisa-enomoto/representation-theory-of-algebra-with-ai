Date: 2026-09-08T12:38:52+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; general higher-power indicator coverage remains open

# Proper whole products and cyclic return corners

## 1. Setting and conclusions

Let A0=kP be an actual categorical companion over an algebraically closed
field, in any characteristic. Fix a positive primitive ray-weight character
chi. Write q_x for a local generator with character chi, N_x for
its nilpotence index, and S_x for its cyclic return corner when N_x≥3.
Types L,R,B describe the nonzero left, right, or both chi-actions, as
in the product-mask theorem. Composition is left to right.

A whole ray is the generator of its entire endpoint Hom bimodule; at
a local Hom its whole generator is the identity. A proper ray is a
deeper endpoint layer. Except for those local whole generators, the maps
below are nonidentity.

We prove four restrictions.

1. Every proper chi-shiftable one-sided ray has depth one in a
   three-dimensional Hom controlled by a root with N_x=3.
2. If r:x→y and s:y→z are whole B rays and rs is nonzero,
   proper, and chi-shiftable, then rs=q_x f=f q_z for the whole
   generator f of A0(x,z). At least one of r,s has a primitive
   reverse. For x=z this says rs=q_x.
3. If r:x→y is whole L and s:y→z is whole R, and rs is
   nonzero, proper, and chi-shiftable, its type is B. Either x=z, in which case
   N_x=4 and rs=q_x² is an external nondeep return; or x≠z and
   x,z lie in the same high cyclic return corner S_x, while y lies
   outside it.
4. If f:x→z is whole B and s:z→y is whole L, with fs
   nonzero, proper, and chi-shiftable, then N_x=3, z belongs to S_x,
   and fs=q_x r for a whole L ray r in a Hom of dimension three.
   The assertion for a whole R map followed by a whole B map is dual.

The B outputs in parts 2–3 make their outer roots high automatically.
The four product types BB, LR, BL, and RB exhaust proper chi-shiftable
products of whole nonidentity rays. These conclusions concern whole inputs;
they do not settle the nonzero-product equation group at higher powers.

## 2. The depth of a proper one-sided ray

Let t be a proper L ray controlled at x and admitting a chi-successor.
Write t=q_x^j r, with r whole L and j≥1. The successor gives
q_x^(j+1)r≠0, so the whole Hom has dimension at least j+2≥3.
If N_x≥4, the
[universal one-sided bound](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md),
Section 2, with the six-point argument it cites, would give dimension
at most two. Thus N_x=3. The Hom is cyclic at x and has dimension
at most N_x, so j=1 and its dimension is exactly three. The opposite
category gives the R case.

This is a consequence of the existing uniform bound and endpoint chains.
No new nilpotence exclusion is being imported.

We will also use the depth-preservation lemma in Section 4 of
[the external-chain theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md).
For r h=t with r,t of type L, their depths agree; the incoming
statement is dual. Indeed a proper-to-whole product is impossible by
endpoint multiplication. If the output is proper, the preceding paragraph
forces local length three, exactly the hypothesis of that lemma. If
both are whole their depths are zero. This use does not assume that
two-sided cross Homs are absent.

Consequently, when two whole rays have proper shiftable product, an L
output cannot have a first input of type L. The product masks therefore
force its inputs to be B,L. Dually an R output requires R,B.
A B output requires B,B or L,R. These are the four claimed product
types. In particular a proper shiftable LR output must be B; the masks
alone would not give this conclusion.

## 3. Two whole B factors add at most one local power

Suppose rs=q_x^j f=f q_z^j is proper and chi-shiftable, with j≥1.
If x=z, the nonzero reverse product of the whole B factors invokes
the [primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Section 3, directly: rs=q_x and sr=q_y. This proves the local case.

Suppose x≠z. Then f is whole B, and the surviving successor
q_x^(j+1)f=f q_z^(j+1) implies N_x,N_z≥j+2≥3.

If r has a primitive reverse u, then r u=q_x. The product u f
is nonzero, since r u f=q_x f≠0. Full weights give

```text
weight(s)=weight(u f)+(j-1)chi.
```

For j≥2 this puts the actual ray u f below the whole generator s,
which is impossible. Hence j=1; nonzero cancellation then gives s=u f.
This proves the claim whenever r returns.

Otherwise r has no nonzero reverse product, by the whole B return
theorem. Its target y lies outside S_x. If z belonged to S_x,
choose the whole complementary ray g:z→x with f g=q_x. Then

```text
r(s g)=q_x^(j+1)≠0,
```

contradicting the absence of a reverse product for r. Thus z lies
outside S_x as well. The
[external outgoing chain](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md),
Section 2, compares r and f.

An equality r a=f would give weight(a)=weight(s)-j chi, below the whole
s. Therefore f a=r for a homogeneous ray a:z→y. The ray a is
whole: it is a segment of a path representing the whole chi-shiftable
r, so the [whole-segment theorem](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
Section 4, applies without its later square-zero hypothesis.

Cancellation in f(a s)=f q_z^j gives a s=q_z^j. This local output is
chi-shiftable, since q_z^(j+1)≠0. Its type is B; with s B, the
product masks force a B as well. Apply the primitive-return theorem
to the whole B ray a and its whole reverse s. It gives

```text
a s=q_z,      s a=q_y.
```

Thus j=1 and s has a primitive reverse. In the first case r is
internal to S_x; in this case s is internal to S_z. The argument
does not assert that both factors must have primitive returns.

## 4. Proper LR outputs cannot join distinct cyclic corners

Let r:x→y be whole L and s:y→z whole R, with nonzero proper
chi-shiftable output of type B. If x=z, then q_x r s≠0 is already an
external nondeep return, since r is L. The
[nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md)
gives N_x=4, rs=q_x², and cross Homs of dimension two.

Assume x≠z, and write rs=q_x^j f=f q_z^j, j≥1, with f whole
B. Again N_x,N_z≥j+2≥3. Suppose z lies outside S_x. Since r is
L, y lies outside S_x too, and the external chain compares r,f.

If r a=f, weight(a)=weight(s)-j chi lies below the whole s, impossible.
Thus f a=r. Whole-segment extraction makes a whole, and the masks for
the B-times-L output make a L. Cancellation gives

```text
a s=q_z^j,       q_z a s=q_z^(j+1)≠0.              (1)
```

Here y lies outside S_z because a is L. Equation (1) is an
external nondeep return at z. The
[exclusion at such a base](2026-09-08-080150-nondeep-return-bases-have-no-external-two-sided-homs.md)
forbids every external B Hom incident to z.

But f:x→z is precisely such a Hom. The high cyclic corners are
disjoint or equal, by Section 5 of the primitive-return theorem; from
z outside S_x it follows that x lies outside S_z. This contradiction
proves z belongs to S_x. The intermediate y remains outside, since r
is L. This proves part 3.

This proof retains the next-power nonvanishing required by the nondeep
return theorem. It does not apply that theorem merely to a nonzero
deep return.

## 5. Proper B-times-L outputs require internal transport

Suppose f:x→z is whole B, s:z→y whole L, and

```text
f s=q_x^j r
```

is proper and chi-shiftable, with r whole L. Section 2 already gives
N_x=3, j=1, and dim A0(x,y)=3. Suppose z lies outside S_x. The
target y of r is outside S_x because r is L, so the external
chain compares f,r.

If f a=r, cancellation in

```text
f s=q_x f a=f q_z a
```

gives s=q_z a. This is a proper endpoint layer, contrary to s whole.
If r a=f, then r(a s)=q_x r≠0. The local ray a s at y
has full weight chi, so primitivity makes it q_y. This gives
r q_y=q_x r≠0, contradicting r being L. Both comparisons are excluded.
Consequently z lies inside S_x. The dual statement follows in the
opposite category.

## 6. The remaining internal excursions

The proper products in Sections 3 and 5 arise through maps internal
to one cyclic return corner. Section 4 confines every remaining nonlocal
proper LR product of type B to a path leaving one such corner and reentering it.
This reduces the geometry of the higher-power problem, but does not yet
normalize those excursions or their overlaps.

In particular, let rs=q_x^j f be the internal-corner output of Section
4, and choose a primitive reverse g of f. Postcomposition gives
r(sg)=q_x^(j+1)≠0. Its next power q_x^(j+2) may vanish. Thus this
return need not be nondeep, and the existing detector cannot be invoked
from that equation alone. This is the remaining boundary of the proposed
return-chain route, not a proved reduction to a detecting base.

## 7. Dependencies and audit

The proof uses endpoint chains, product masks, the universal one-sided
Hom bound, whole-segment extraction, primitive returns and their high cyclic
corners, the external Hom chain, and the exclusion of external B Homs
at a nondeep-return base. Their exact sources are cited above. It adds
no diagram shape, generated factorization list, computation, or literature
input. The nondeep-return theorem retains its previously declared explicit
local-diagram cost; no global normalization theorem is imported.

The independent auditor checked the two external-chain arguments, every
nonzero cancellation, whole-factor extraction, the high-corner membership
inferences, the N=3 depth restriction, and the local-output case for
two B factors. It checked that Section 4 retains its required surviving
next power, and that Section 6 does not silently assume one. The
conclusions are bounded to the products and hypotheses stated here.
The assembled-text check identified a missing justification for the type of
the proper LR output. Section 2 supplies it using the existing
depth-preservation lemma; it is not inferred from the product masks alone.

## Canonical implications

Proper shiftable products of whole rays now have explicit restrictions
on their depth and cyclic-corner positions. These supply a reduction for
the remaining higher-power analysis. Indicator coverage in that general
case, and the full characteristic-two normed-basis theorem, remain open.
