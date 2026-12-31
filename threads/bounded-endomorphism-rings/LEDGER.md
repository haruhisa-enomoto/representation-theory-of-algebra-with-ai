# Thread: bounded endomorphism rings and representation type

Status: resolved (ARS P10 literature & Artin Loewy-length criterion `proved/agent` 2026-12-16)
Active mode: none
Last updated: 2026-12-31T21:44:21+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: none

## Owner direction

Resolve Auslander--Reiten--Smalø open problem `P10` under a suitable field
assumption. The owner authorized a full-resolution campaign and this dedicated
thread on 2026-08-01.

### Campaign mandate

- **Exact target.** Resolve `P10` under any suitable field assumption, as
  authorized by the owner. The initial attack selected finite-dimensional
  `k`-split algebras, but the source audit located a published proof in the
  book's full Artin-algebra scope, which exceeds the requested target.
- **Scope.** Literature discovery, scratch theory, and focused computation were
  authorized. Before the full source was located, a result narrower than the
  selected split scope would have been progress rather than completion.
- **Resolution standard.** A proof must cover every algebra in its stated
  scope and both boundedness alternatives, with the two notions kept distinct.
  A refutation would require a certified algebra and a proof of the required
  uniform bound over all of its indecomposables.
- **Resource and authority limits.** The campaign did not authorize paper
  editing or expansion to another conjecture.
- **Return conditions.** Return on exact resolution, an owner dependency, a
  precise obstruction, or clearly diminishing expected value.

Claims 1–2 resolve the book’s composition-length question. Claims 3–4 give the individual-index and Loewy-length strengthenings for all Artin algebras at agent level.

## Conventions

- In Claim 1, `R` is a commutative Artin ring, `Lambda` is an Artin
  `R`-algebra, and modules are finitely generated left modules.
- In Claims 3–4, `A` is an Artin algebra and modules are finite left modules. For the split case, `k` is a field and `A` is finite-dimensional over `k`.
- `A` is *`k`-split* when the division rings attached to its simple modules are
  `k`; equivalently, the basic algebra Morita equivalent to `A` has semisimple
  quotient a finite product of copies of `k`.
- For an indecomposable `X`, write `E_X = End_A(X)` and `J_X = rad(E_X)`.
  The ring `E_X` is local by Fitting's lemma.
- The regular-module length means either left or right composition length.
  Claim 1 gives the same lower bound on both sides.
- This is distinct from the *endolength* of `X`, namely the length of `X` over
  `End_A(X)^op`.

## Current theory map

**Composition length (ARS P10).** Smalø--Venås, *Archiv der Mathematik* 70 (1998), 182--186,
prove that an Artin algebra is representation-infinite exactly when the
self-module lengths of its indecomposable endomorphism rings are unbounded.
They explicitly identify the theorem as an answer to the book's p. 412
question. Since

`length_End(E) E <= length_R E`

for an endomorphism ring `E` over the central Artin ground ring `R`, their
theorem also settles the ground-ring-length alternative.

**Split-field strengthening.** Bongartz's representation-embedding theorem
gives, for every representation-infinite finite-dimensional `k`-split algebra
`A`, a representation embedding

`H: mod k[T] -> mod A`

induced, after basic Morita reduction, by a bimodule free of positive finite
rank over `k[T]`. Apply `H` to `U_n = k[T]/(T^n)`. Multiplication by `T` on
`U_n` has nilpotency index exactly `n`, and freeness makes the induced map on
endomorphisms injective. Thus `H(U_n)` is indecomposable and its local
endomorphism ring contains a radical element of nilpotency index `n`.

Consequently both `dim_k End_A(H(U_n))` and the left/right regular-module
length of this endomorphism ring are at least `n`. This independently proves
the split case and strengthens the full theorem there by controlling
nilpotency indices.

**Loewy length.** The [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) and [individual nilpotence argument](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012729-prescribed-individual-nilpotence.md) give every index on infinitely many classes in infinite type. The [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md)
in Tang's separate proof is now [repaired for the constant connections
used there](notes/2026-12-31-214421-the-first-family-after-deletion-in-rectangular-problems-and-connections.md), at proved/agent level. The same
calculation gives central endolength progressions and generic existence
over perfect fields for rectangular problems with the ordering in Claim 5. The [Galois-descent proof](notes/2026-09-06-090457-endomorphism-loewy-lengths-under-galois-descent.md) is independent for separable semisimple quotients over fields.

For finite-dimensional algebras over any field, [BTII Claim 17](../brauer-thrall-ii-simpler-proof/CLAIMS.md#17-simultaneous-progressions-with-prescribed-jordan-blocks-over-fields) now supplies a [literature proof](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences) of the conclusions of Claims 3–4 in that scope. All the Jordan blocks can have the prescribed size. The Artin-algebra scope remains proved/agent.

## Durable claims

See [Claims 1–5](CLAIMS.md).

## Current opportunities

- The general assertion about idempotent deletion in the earlier proof remains unresolved.
