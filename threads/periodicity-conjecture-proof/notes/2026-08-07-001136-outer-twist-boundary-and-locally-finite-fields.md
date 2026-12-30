# Outer-twist boundary and the locally finite field case

Date: 2026-08-07T00:11:36+09:00
Agent: codex

## Exact target

Let `A` be a finite-dimensional algebra over a field `k`. The standard
Periodicity Conjecture asks whether

```text
Omega_{A^e}^n(A) ~= _1 A_phi
```

for some `n>0` and `phi in Aut_k(A)` forces
`Omega_{A^e}^p(A) ~= A` for some `p>0`.
Chan--Darpö--Iyama--Marczinzik, arXiv:2012.11927v4, TeX lines 589--604,
give the exact arbitrary-field definitions and show that the missing
conclusion is equivalent to `[phi]` having finite order in `Out_k(A)`.
Under separability of `A/rad A`, lines 650--667 identify twisted periodicity
with periodicity of all simples.

The universal target remains open. This note records one complete field case
and the exact failure of the standard proof mechanisms examined in the first
campaign stratum.

## Locally finite fields

### Theorem

If `k` is algebraic over a finite field, then every finite-dimensional
twisted-periodic `k`-algebra is periodic.

### Proof

Choose an associated twist `phi in Aut_k(A)`. Fix a `k`-basis of the
finite-dimensional vector space `A`, and let `M` be the matrix of `phi` in
that basis. The finitely many entries of `M` lie in a common finite subfield
`k_0` of `k`, because `k` is algebraic over a finite field. Thus

```text
M in GL_dim(A)(k_0).
```

The latter group is finite, so `M^r=1` for some `r>0`. Hence `phi^r=id_A`
as a `k`-algebra automorphism. In particular `[phi]` has finite order in
`Out_k(A)`, and the cited outer-twist criterion gives periodicity of `A`.

This includes finite fields and their algebraic closures. Green--Snashall--
Solberg--Zacharia, arXiv:1412.4953v1, TeX lines 839--874, record the finite-
field case; the matrix argument above supplies the algebraic-extension
upgrade.

## Why stable functoriality does not remove the twist

The equivalence

```text
Omega^n ~= phi^* on stmod A
```

places the twist in a stable Picard-type group, but the kernel of passage
from ordinary outer automorphisms to stable functors can contain
infinite-order elements. Ivanov--Volkov, arXiv:1212.2619v3, TeX lines
325--347, prove that every automorphism inner modulo the socle is stably
inner. For example, over characteristic zero,

```text
R=k[t]/(t^3),          psi(t)=t+t^2
```

is inner modulo the socle and therefore stably inner, while
`psi^m(t)=t+m t^2`; since `R` is commutative, `psi` has infinite order in
`Out_k(R)=Aut_k(R)`. Thus even stable natural isomorphism with the identity
does not force ordinary outer torsion. A proof of Periodicity must use the
fact that the particular twist is the **actual bimodule syzygy**, not only
its induced stable functor.

## Why the open-orbit geometry does not close the target

Dugas, arXiv:1203.2408v1, TeX lines 218--230, applies the open-orbit theorem
to the regular bimodule. Openness would turn bounded bimodule complexity
into recurrence and hence periodicity, but it fails already for the periodic
algebra `k[x]/(x^2)`: the twists `x |-> c x` give a one-parameter family of
pairwise nonisomorphic bimodules in the same irreducible component as the
regular bimodule. Dugas's surviving degeneration statement prevents a
proper degeneration *to* `A`; it does not force recurrence of the infinite
twist orbit.

Consequently a geometric proof needs an invariant that cuts the twist orbit
to a finite set. Bounded dimension and orbit-component finiteness alone do
not do this.

## Why the Hochschild/Fg route is equivalent-strength here

For a twisted-periodic algebra, an ordinary positive-degree nonnilpotent
Hochschild class would close the target by the Green--Snashall--Solberg--
Zacharia criterion (arXiv:1412.4953v1, TeX lines 809--867). The periodicity
operator itself instead has twisted coefficients: its `m`-th power lands in
the coefficient bimodule `_1 A_(phi^m)`. It becomes an ordinary Hochschild
periodicity class exactly when `[phi]^m=1`.

Haugland--Sandøy, arXiv:2503.14098v1, TeX lines 717--719, make the boundary
explicit: on the twisted-periodic stratum, `Fg` holds if and only if the
algebra is periodic. Therefore merely proposing to prove `Fg`, to centralize
the common simple periodicity element, or to lift it through the
characteristic map does not reduce the problem unless one supplies new input
that already controls the twist monodromy.

## Precise remaining mechanism

After the reductions above, the remaining genuinely new proof direction is
to use the full finite-dimensional Koszul duality data. Periodicity of the
simples makes their Yoneda algebra bounded in each degree and periodic up to
an automorphism. The finite-dimensional algebra `A` is recovered only after
retaining the complete minimal `A_infinity` structure. A successful theorem
would have to show that finite-dimensionality of the completed Koszul dual
forces this monodromy to be torsion.

Ordinary Yoneda multiplication, stable functoriality, module-variety
geometry, and `Fg` do not currently provide that theorem. Pursuing it would
be a new minimal-`A_infinity` orientation problem rather than a continuation
of any standard Periodicity argument.

## Canonical implications

- The Periodicity Conjecture holds over every field algebraic over a finite
  field.
- Stable innerness, objectwise periodicity, and bounded bimodule complexity
  must not be upgraded to finite ordinary outer order.
- The open-orbit and `Fg` routes stop exactly at the same outer-torsion
  obstruction. Any resumption should attack the full `A_infinity` monodromy
  mechanism or introduce genuinely different structure.
