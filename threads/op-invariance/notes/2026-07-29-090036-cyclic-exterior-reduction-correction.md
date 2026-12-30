# Correction: degree-one reversal does not imply signed exterior reversal

Date: 2026-07-29T09:00:36+09:00
Agent: Codex
Type: correction
Strand: covering and cyclic 0-Hecke transfer
Campaign: universal OP resolution

## Corrected conclusion

The degree-one trace-reversal package in
`2026-07-27-225335-trace-reduction-and-kernel-chain-duality.md` does not
prove the signed virtual-character identity required by the cyclic covering
reduction.  Consequently the OP conclusions formerly attached to the exact
six-graph degree-one kernel chains are withdrawn.  The cyclic covering
identity remains open.

The degree-one results themselves remain valid: the intertwiners and kernel
chains prove reversal invariance for products of

```text
B_s^(1)=E_s+qU_s.
```

The invalid step was the identification of two different exterior
constructions.

## The two constructions

For a period `s_1...s_n`, the recurrence enumerator of claims 18--19 uses,
in degree `k`,

```text
T_sep^(k)
 = product_i (Lambda^k E_(s_i) + q Lambda^k U_(s_i)).
```

This is label-separated: at each occurrence one chooses either the omit map
`E_s` or the select map `U_s`, and the same choice acts on every vector in
the wedge.

By contrast, Brauer--Nesbitt applied to the degree-one representation
controls ordinary exterior powers of

```text
T_1 = product_i (E_(s_i)+qU_(s_i)),
```

namely `Lambda^k T_1`.  Exterior power is functorial but not additive:

```text
Lambda^k(E_s+qU_s)
 != Lambda^k E_s + q Lambda^k U_s
```

in general.  The left side also contains mixed wedge terms in which `E_s`
acts on some factors and `U_s` on others.  Therefore equality of the
degree-one trace functions implies equality of the ordinary characteristic
polynomials of `T_1`, but says nothing formal about `T_sep^(k)`.

## Exact canonical witness

On the canonical 16-state affine-`A2` reduced-word automaton, take the word
`012` and `k=2`.  Exact polynomial arithmetic gives

```text
tr Lambda^2((E_2+qU_2)(E_1+qU_1)(E_0+qU_0)) = -q^6,

tr (Lambda^2 E_2+q Lambda^2 U_2)
   (Lambda^2 E_1+q Lambda^2 U_1)
   (Lambda^2 E_0+q Lambda^2 U_0)             = -q^3.
```

The verifier reconstructs the transition table from the affine-`A2`
small-root recursion and checks both polynomials:

```text
uv run python experiments/op-invariance/cyclic_exterior_reduction_audit.py
```

The machine-readable certificate is
`data/op-invariance/cyclic_exterior_reduction_audit.json`, and the compact
result is `results/op-invariance/cyclic_exterior_reduction_audit.md`.

Both label-separated degree-two traces happen to be `-q^3` for `012` and
`210`; hence this witness does not refute cyclic reversal.  It refutes only
the claimed reduction from degree one.

## Surviving evidence and corrected target

Claim 19 remains proved: every label-separated positive exterior degree is
itself a 0-Hecke representation, and the cyclic OP count is their alternating
virtual character on a straight carrier and its inverse.  The exact bounded
six-graph surveys remain computational evidence for reversal in every
exterior degree and at cycle-type level.

The correct cyclic target is therefore a duality of the full signed
exterior/Fock transfer

```text
direct-sum_(k>=1) (-1)^(k+1)
  (Lambda^k E_s + q Lambda^k U_s),
```

or a weaker argument proving its supertrace inversion invariance on straight
elements.  The degree-one pair-transport theory is a prototype, not a
reduction.

## Canonical implications

- Claim 20 now records only the valid degree-one theorem and the exterior
  mismatch.
- Claims 21--25 of the pre-curation catalog are retained only through the
  consolidated degree-one prototype; they carry no cyclic OP consequence.
- The exact six-graph degree-one closures no longer assert an OP theorem.
- The cyclic covering opportunity now targets signed exterior/Fock
  self-duality directly.
