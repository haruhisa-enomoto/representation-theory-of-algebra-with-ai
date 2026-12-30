# Claims: odd Ext multiplicities for Auslander--Gorenstein Nakayama algebras

### 1. Odd Ext multiplicity conjecture

Status: proved/literature

Statement: Let `A=KQ/I` be an Auslander--Gorenstein Nakayama algebra in the
split quiver-algebra convention of Klász--Kleinau--Marczinzik, and let `S` be
a simple right `A`-module. Then

```text
dim_K Ext_A^i(S,A) <= 1
```

for every odd integer `i>=1`. More generally, in the Artin-algebra convention
of Shen, the corresponding Ext module is either zero or simple.

Evidence:

- Dawei Shen, *A Serre-type criterion for n-Gorenstein rings and its
  application to Nakayama algebras*, arXiv:2607.17497v1, TeX lines 1349--1458
  (the conjecture and its proof); lines 281--291 (the split-algebra dimension
  consequence)
- Klász--Kleinau--Marczinzik, arXiv:2604.02146v1, TeX lines 1516--1527
  (the original conjecture and its consequence for odd-grade simples)
- [Literature correction and independent direct proof](notes/2026-08-05-143018-literature-resolution-and-direct-proof.md)

Dependencies: Shen's syzygy-filtration comparison and preservation theorem,
as cited in the proof; alternatively, the direct proof in the linked note uses
Ringel's cyclic `psi`--`gamma` inverse and the standard interval coresolution
formula for linear Nakayama algebras
