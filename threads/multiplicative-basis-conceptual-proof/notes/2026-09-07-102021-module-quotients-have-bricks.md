Date: 2026-09-07T10:20:21+09:00
Agent: Codex
Status: proved/agent

# Object-deletion quotients of module categories have bricks

Let `A` be a representation-finite finite-dimensional algebra over an
algebraically closed field `k`. Let `E=ind(mod A)` be a skeleton, with
left-to-right composition. For any subset `S` of its objects, quotient by
the ideal of maps factoring through `add S`, then discard the zero objects.
Write the resulting finite category as `E/S`.

## 1. A brick survives every nonempty deletion

If `E/S` is nonempty, it contains an object `X` with
`End_(E/S)(X)=k`. The same holds after every further object deletion.

Choose a surviving indecomposable `X` of minimum vector-space dimension.
Every radical endomorphism `f` of `X` is noninvertible, so its image has
dimension strictly smaller than `dim X`. Decompose that image into
indecomposables. Each summand has smaller dimension and therefore belongs
to `S`. The factorization through the image shows that `f` vanishes in
`E/S`.

On the other hand, `1_X` does not vanish: if it factored through `add S`,
then `X` would be a direct summand of an object of `add S`, contrary to
Krull–Schmidt and the choice of representatives. Since `End_A(X)` is local
with residue field `k`, the quotient endomorphism ring is exactly `k`.
Further deletion is the same operation with a larger set `S`.

In fact, the proof gives an ordering of all objects, by nondecreasing
dimension, such that every radical endomorphism factors through earlier
objects. This conclusion is intrinsic to the category even though the
proof uses its module realization.

## 2. Its ordinary trace quotient has no radical classes

Let `H` be the category algebra of `E/S`, with one idempotent per surviving
object. Then `HH_0(H)=H/[H,H]` has as a basis the classes of those
idempotents. In particular every radical element has zero ordinary trace
class, in every characteristic.

An off-diagonal map is a commutator with its source idempotent. For a
radical endomorphism `f` of an indecomposable `X`, factor through its image,
and decompose that image as `⊕Y_i`. Write the resulting components as
`p_i:X→Y_i` and `j_i:Y_i→X`. In the trace quotient,

```text
[f] = Σ_i [p_i j_i] = Σ_i [j_i p_i].
```

If `Y_i` is deleted its term is zero. Otherwise `j_i p_i` is a radical
endomorphism of the smaller indecomposable `Y_i`: invertibility would make
`Y_i` a nonzero direct summand of `X`, which their dimensions prohibit.
Induction on dimension makes every term zero. The identity classes are
independent because the semisimple quotient of `H` is the product of one
copy of `k` for each surviving object.

The argument works for every finite full collection of indecomposables
closed under the image summands used in the induction; representation
finiteness supplies such a collection automatically here.

## 3. Use in mesh normalization

Consequently a finite category with no brick cannot be an object-deletion
quotient of `ind(mod A)`. More generally, finding even one further deletion
quotient without a brick disproves such a realization.

This is an additional restriction on periodic mesh categories, beyond
finite dimensionality. It can be applied to a graded mesh category when a
module-category realization of that graded category is supplied. It does
not follow merely by commuting associated grading with object deletion;
no such commutation is asserted here.

The trace assertion concerns ordinary closed paths. Mesh defects run from
`τX` to `X`; when `τX≠X`, their rotation quotient is twisted. Thus Section 2
does not by itself prove that the mesh-correction cokernel vanishes.

## Canonical implications

The realization-specific periodic normalization problem now has a uniform,
elementary necessary condition available for excluding obstruction-bearing
mesh quotients. Neither rays nor cleaving diagrams enter this condition.
