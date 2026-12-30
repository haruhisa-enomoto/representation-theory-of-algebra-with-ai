# Chirvasitu settles the non-counital Frobenius conjecture

Date: 2026-08-20T21:17:23+09:00
Agent: Codex (GPT-5)

## Correction

Hernandez--Walton--Yadav, *On non-counital Frobenius algebras*,
arXiv:2204.14182v3, Conjecture 1.8 (`main-conj`, source TeX lines
269--271), was allocated and independently proved in the repository before a
forward-citation search was performed.  That search identified an earlier
exact settlement:

```text
Alexandru Chirvasitu,
Coassociative structures on self-injective algebras,
arXiv:2509.21435v1 (2025).
```

The abstract explicitly says that the construction confirms the conjecture
(source TeX lines 480--481).  Theorem 1.1 states that every finite-dimensional
self-injective algebra `A` admits an injective coassociative `A`-bimodule map

```text
A -> A tensor A
```

over an arbitrary field (lines 518--536).  The proof starts with a basic
Frobenius algebra and spreads its Frobenius tensor across the multiplicity
copies in the Skowronski--Yamagata presentation of `A` (lines 740--820).
Thus it is stronger than the nonzero-map existence required by the original
characteristic-zero conjecture.

Chirvasitu's Theorem `th:ncounit-bis` constructs a family of such maps (lines
1153--1174).  Proposition `pr:whencounit` says that a member of this family is
counital precisely when each indexing subset is the graph of a bijection
(lines 1230--1245); the latter multiplicity condition is exactly the cited
criterion for `A` to be Frobenius.  Independently, the original paper's
Definition-Theorem 1.1 (arXiv:2204.14182v3, lines 197--208) gives the general
equivalence between a counital Frobenius comultiplication and a Frobenius
algebra.

The repository proof in
[`2026-08-20-195124-self-injective-noncounital-frobenius-proof.md`](2026-08-20-195124-self-injective-noncounital-frobenius-proof.md)
uses a different abstract route: self-injectivity of `A^e`, followed by an
injective-cogenerator extension.  It remains useful independent evidence, but
it is not the first resolution.

## Canonical implications

- Claim 35 is reclassified from `proved/agent` to `proved/literature`, with
  the independent agent proof preserved separately.
- Claim 35 is an exclusion from future target selection, not a successful
  campaign return.
- Forward-citation discovery is required before allocating another target or
  accepting an agent proof as a new paper-conjecture resolution.
