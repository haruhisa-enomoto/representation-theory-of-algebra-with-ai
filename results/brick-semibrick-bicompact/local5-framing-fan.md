# Local length-five framing: a closed finite-cover certificate

Date: 2026-10-17T10:07:47+09:00
Agent: OpenAI coding assistant
Status: verified-computationally at the finite scope below; mathematical
inferences are proved/agent, not independently audited or owner-checked

## Question and conclusion

Does the proposed thirteen-dimensional local framing at parameter b=2
supply a brick-infinite candidate? No: a finite fan-cover certificate over Q
proves brick-finiteness after extension to an algebraically closed field of
characteristic zero. The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-10-17-100747-length-five-framing-family-and-multiplicity-obstruction.md)
defines the whole family, proves the scalar-extension and finite-cover
inference, and gives infinite stable semibricks in the b=0 and b=1 fibres.
No full conjecture is settled and no universal parameter classification is
inferred from this calculation.

## Exact input and conventions

The computation uses right row-action modules over the opposite of the
paper-left algebra. The QPA quiver is s --a--> r, with loops t,z at r,
and traversal-order relations

    t^5, z^2, z t^2, t z - t^3 - (b-1) z t, a z.

For every tested input the algebra dimension is 13 and its projective
vectors in order (s,r) are (1,5) and (0,7).

At b=2 over Q, the fourteen g-vectors are

    (1,0), (0,1), (-1,0), (0,-1), (1,-1), (3,-2),
    (2,-1), (7,-3), (5,-2), (8,-3), (3,-1), (7,-2),
    (4,-1), (5,-1).

The four stalk complexes are fixed. For each remaining (u,-v), the
differential Q^v -> P^u is a u-by-v path matrix with each entry a linear
combination of a,at,...,at^4. The script deterministically specifies its
integer coefficients with Python Random(20261017), one randrange(101)
per coefficient in row/column/power order and the displayed ray order.
There is exactly one matrix per ray: no sampling loop, retry, or adaptive
choice is part of the verifier. The output explicitly lists the matrices.

## Regeneration and local output

From the repository root run

```sh
uv run python experiments/brick-semibrick-bicompact/verify_local5_framing_fan.py
```

Verifier: [`verify_local5_framing_fan.py`](../../experiments/brick-semibrick-bicompact/verify_local5_framing_fan.py)

Local output, ignored by Git:
`data/brick-semibrick-bicompact/local5-framing-fan.json`.
It can be regenerated from the tracked script without any scratch file or
external certificate. The 2026-10-17 run used qpa-rust 0.2.1 and Python
3.12.11. The QPA preflight succeeded before this computation.

The observed output SHA-256 was
`f42ccc4674e0c4f080077cab92ce798164c94e9b3e4f91d795742d5d88e0d394`.
This identifies this run; the generated timestamp changes on regeneration,
so hash equality is not a mathematical verification requirement.

## Verified finite scope

- The rational b=2 algebra has dimension 13 and the stated projectives.
- The fourteen displayed complexes have the stated g-vectors.
- All fourteen self shifted-Hom dimensions are zero.
- All twenty-eight directed adjacent shifted-Hom dimensions are zero.
- All adjacent determinants are one, and the nonstalk slopes are ordered.
  Together with the four coordinate axes this verifies a full-plane cone
  cover, not a bounded test of integral g-vectors.
- At b=0 and b=1, the lambda=0,1 family modules satisfy their relations over
  Q, F2, and F3. Each of the six two-module fixtures has Hom matrix
  [[1,0],[0,1]]. These finite checks supplement, but do not replace, the
  all-parameter and all-characteristic proofs in the note.

The script uses QPA for all algebra, projective, module, composition, Hom,
and exact span operations. The maintained `lib.two_term_complexes_qpa`
helper computes Hom in the homotopy category as Hom modulo homotopies.
No alternate module-category implementation is used.

## Evidence boundary

The finite cover proves finiteness by the argument in the note. It does not
claim that these particular complexes were separately verified indecomposable,
or that the fourteen displayed cones are an independently enumerated complete
list of basic silting objects. Neither stronger assertion is needed for the
finite-cover argument. The generic characteristic-zero conclusion additionally
uses the recorded openness theorem at its existing proved/agent level.

Exploratory trials at other parameters and finite fields remain scratch and
are not part of this certificate. In particular failed random trials are not
evidence of infinitude. The b=0 and b=1 infinitude statements rely on their
explicit symbolic stable families, not those trial failures.
