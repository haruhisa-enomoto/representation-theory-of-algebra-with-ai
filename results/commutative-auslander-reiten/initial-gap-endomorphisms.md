# Endomorphisms of the initial-gap presentation at parameter one

Date: 2026-10-27T20:36:58+09:00
Agent: /root/canonical_engineering; promoted and executed by /root.
Status: `verified-computationally`, with the exact finite scope below.

The [End/action proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-203658-initial-gap-endomorphisms-and-actions.md)
uses this rational calculation to certify an injective cross-composition
map over Q(a) by a polynomial nonzero-minor argument. This calculation
uses a=1. It does not certify all-degree regular-target Ext vanishing at
that rational value; that assertion is proved only over Q(a) in the
separate construction.

From the repository root:

```text
uv run python experiments/commutative-auslander-reiten/initial_gap_endomorphisms.py --generate data/commutative-auslander-reiten/initial-gap-endomorphisms.json
uv run python experiments/commutative-auslander-reiten/initial_gap_endomorphisms.py --verify data/commutative-auslander-reiten/initial-gap-endomorphisms.json
```

The backend is qpa-rust 0.2.1 over Q. The QPA preflight passed.
Presentation matrices act on columns; native calculations use right
modules over the commutative coefficient algebra. Every quotient,
cokernel, radical, socle, kernel, image, endomorphism product and rank
is computed by native QPA. Python specifies the deterministic inputs
and records the certificate. No random sampling or floating-point
arithmetic is used.

The exact finite results are:

| Quantity | Value |
|---|---:|
| Coefficient algebra dimension | 8 |
| Module dimension | 20 |
| Radical layers | (4,13,3) |
| Socle dimension | 12 |
| End dimensions in degrees 0,1,2 | (5,43,12) |
| End in negative degrees | 0 |
| Image of End on the module top | 4 |
| Relation-row rank | 9 |
| Relation-plus-product-row rank | 21 |
| Cross-composition quotient rank | 12 |

The certificate contains the ring and module presentations, conventions,
homogeneous bases, generator images for all homogeneous endomorphisms,
the top-action basis, the degree-zero products and their products with
degree-one maps, and the complete relation/product matrices. The verifier
reconstructs the specified finite objects and compares every mathematical
field. It records the engine version without using a version allowlist.

The promoted generator and replay both completed with exit zero, reporting
approximately 0.63 and 0.61 seconds respectively. Changing the first
coefficient of the first cross-product row from zero to one in a scratch
copy was rejected with exit one and `certificate mismatch: cross_composition`.

The local ignored output is:

```text
data/commutative-auslander-reiten/initial-gap-endomorphisms.json
Bytes: 137292
SHA-256: d415b0bef18906285eab8ba3b414ecb416b5549403eb37b8942aa262c9e95edc
```

All inputs needed for regeneration are in the standalone program. The
generic-field deduction is limited to the polynomial rank argument in
the linked proof. The new action constraints do not establish nonrigidity
under every additional commutative action.
