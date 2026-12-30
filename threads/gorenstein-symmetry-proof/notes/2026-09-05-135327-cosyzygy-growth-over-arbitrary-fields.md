# A Gorenstein-symmetry counterexample has growing cosyzygies over every field

Date: 2026-09-05T13:53:27+09:00
Agent: codex
Status: proved/agent, using standard completion and finite-presentation
facts in commutative algebra. No claim of novelty or of an effective bound.

The dimension-growth conclusion previously obtained by a finite-field
pigeonhole argument holds over arbitrary fields. This removes a field
restriction from that obstruction; it does not prove Gorenstein symmetry.

## 1. Projective dimension is bounded on modules of bounded dimension

**Lemma 1.** For every pair of integers `d>=1`, `e>=0`, there is an
integer `b(d,e)` such that, over every field `k`, every `d`-dimensional
`k`-algebra `A` and every `e`-dimensional `A`-module `M` of finite
projective dimension satisfy `pd_A(M)<=b(d,e)`.

We give the standard geometric argument rather than infer this from a
finite-field enumeration. No effective numerical value is supplied.

### Projectivity in a flat family is an open condition

Let `R` be a commutative Noetherian ring, `Lambda` a finite free
`R`-algebra, and `M` a finitely generated `Lambda`-module that is flat
over `R`. The locus of primes `p` for which the fibre `M(p)` is
projective over `Lambda(p)` is open.

To see this, suppose `M(p)` is projective and pass to the completion
`S` of `R_p`. The algebra `Lambda_S` is complete over `S`. Lift an
idempotent matrix whose image is `M(p)` to obtain a finite projective
`Lambda_S`-module `P` with that residue module. Lift the residue
isomorphism to a map `P->M_S`. Nakayama makes it surjective. Its kernel
is finite, and flatness of `M_S` over `S` makes its reduction modulo
the maximal ideal zero. A second application of Nakayama gives
`P=M_S`.

Projectivity descends from `S` to `R_p` in this situation. Explicitly,
choose a finite free `Lambda_{R_p}`-module mapping onto `M_{R_p}`.
Splitting means that `id_M` lies in the image of the resulting map
between Hom modules. These Hom modules commute with the flat extension
`R_p->S`, because `M` is finitely presented over `Lambda`. The obstruction
class in their cokernel vanishes after the faithfully flat extension,
hence before it. The splitting over `R_p` is specified by finitely many
coefficients and equations, so it spreads to `R_f` for some `f` not in
`p`. All fibres over `D(f)` are projective.

Choose a resolution of `M` by finite free `Lambda`-modules. Its syzygies
are `R`-flat: in each short exact sequence the preceding quotient is
flat, and the middle term is flat. Thus the resolution remains exact
in every fibre. Applying the preceding projectivity argument to the
`q`-th syzygy shows that

```text
U_q={p : pd_{Lambda(p)} M(p)<=q}
```

is open, for every `q>=0`.

### Apply Noetherianity to the universal family

Unital associative algebra structures on a free module of rank `d`,
together with module structures on a free module of rank `e`, are
specified by finitely many structure constants and polynomial
identities over `Z`. They form an affine scheme of finite type over
`Z`, with a universal algebra free of rank `d` and a universal module
free of rank `e`.

On this Noetherian scheme the increasing sequence of opens `U_q`
stabilizes. Equivalently, the open union of all `U_q` is quasi-compact
and is covered by finitely many of them. Its largest required index
is `b(d,e)`. Every pair `(A,M)` over a field is a point of this family
after choosing bases. Projective dimension is invariant under field
extension, so the residue-field formulation applies to that pair.
This proves Lemma 1.

Taking the maximum for `0<=e<=D` gives a bound `b(d,<=D)`. The same
construction with the universal dual regular module also bounds every
finite one-sided self-injective dimension in each fixed algebra
dimension. Stabilization alone gives no algorithm for recognizing the
final index: equality of two consecutive opens need not identify it.

This is the usual representation-scheme argument behind bounded
projective dimensions at fixed algebra and module dimensions. The
argument is included in full; it is not claimed as a new general
boundedness theorem.

## 2. Apply the bound to the canonical cosyzygies

Let `A` be a finite-dimensional algebra over an arbitrary field, and
suppose `id(_A A)=n<infinity`. Work with the minimal injective
coresolution of the right regular module:

```text
0 -> A_A -> J^0 -> J^1 -> ...,
Z_0=A_A,     0 -> Z_i -> J^i -> Z_{i+1} -> 0.
```

Every `J^i` has projective dimension at most `n`, since it lies in
`add(D(A)_A)`. Hence every `Z_i` has finite projective dimension.
More precisely `pd(Z_i)<=n+i-1` for `i>=1`.

If `id(A_A)=infinity`, then

```text
pd(Z_i)>=i   for every i>=1.
```

Indeed, if `pd(Z_i)<i`, dimension shifting in the second variable
along the preceding injective coresolution gives

```text
Ext^1(Z_i,Z_{i-1}) = Ext^i(Z_i,A) = 0.
```

The corresponding short exact sequence splits. Then `Z_{i-1}` is
injective, contrary to infinite injective dimension of `A_A`.

Fix `D`. Lemma 1 bounds the projective dimensions of all modules of
dimension at most `D` which have finite projective dimension. Thus
`dim_k Z_i<=D` implies `i<=b(dim_k A,<=D)`. Consequently

```text
id(A_A)=infinity  ==>  dim_k Z_i tends to infinity.
```

This proves the following stronger version of the finite-field result.

**Theorem 2.** Under `id(_A A)<infinity`, over any field, the following
are equivalent:

1. `id(A_A)<infinity`.
2. The dimensions of the minimal cosyzygies `Z_i` are bounded.
3. The sequence has an infinite subsequence of bounded dimensions.

Here a terminating resolution is continued by zero modules. Moreover,
in the infinite case the dimensions tend to infinity, not merely remain
unbounded. Duality gives the same conclusion for the minimal left
syzygies of `_A D(A)`.

If a minimal cosyzygy sequence repeats a nonzero module, subsequent
cosyzygies repeat as well, since injective envelopes and their cokernels
are unique up to isomorphism. Therefore such a repeat, on the right,
certifies `id(_A A)=infinity`, over any field. Minimality and a nonzero
repeat are essential to this certificate.

## 3. Scope of the field reduction

The specialization proof in
[`2026-08-01-020016`](2026-08-01-020016-gorenstein-symmetry-reduces-to-finite-base-fields.md)
survives the present audit. Its use of flat syzygies and projectivity
generization is valid. A counterexample over any field produces one
over some finite field; a proof for all finite fields proves the general
conjecture. This does not reduce the characteristic to two.

However, unbounded dimensions of the *canonical* cosyzygy witness are
not a feature peculiar to finite fields. Theorem 2 gives that obstruction
also over `C`. The finite-field pigeonhole argument still has separate
content for arbitrary semi-Gorenstein-projective modules, which need
not carry the finite projective dimensions used in this proof.

No dimension bound on the canonical cosyzygies has been obtained from
the one-sided regular-module hypothesis. Their boundedness is still
equivalent to GSC, and the present argument must not be reported as a
smaller unresolved conjecture or as a finite verification of GSC.

## Canonical implications

- Strengthen the cosyzygy dimension criterion and nonzero-repeat
  certificate from finite fields to arbitrary fields.
- Retain the existing finite-field specialization theorem, with its
  characteristic guard.
- Do not select finite fields on the premise that only there must the
  canonical obstruction have growing dimensions.
- No QPA run, machine-readable computation, or `data/` output was
  produced for this proof.
