# Three exact tilting-mutation neighborhoods

The computation checks 60 left/right simultaneous-subset mutations at
each of three starting algebras: the audited algebra of dimension 336,
its left tilting replacement at {0,1,2,3} of dimension 336, and its left
tilting replacement at {0} of dimension 1111. No case can be a tilting
endomorphism algebra of dimension below 336.

- Run: 2026-10-19, agent /root.
- Engine: qpa-rust 0.2.1 over Q.
- Conventions: right modules, QPA traversal paths, and Cartan entry
  C_ij=dim Hom(P_j,P_i).
- Input: `data/openai-homological-counterexample-audit/gamma336-verification.json`.
- Input SHA-256: `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
- Output: `data/openai-homological-counterexample-audit/gamma336-mutation-neighborhoods.json`.
- Determinism: all nonempty proper subsets of five vertices, in increasing
  size and lexicographic order, with both directions; no random sampling.

Run from the repository root:

```bash
uv run python experiments/openai-homological-counterexample-audit/check_gamma336_mutation_neighborhoods.py
```

If the input certificate is unavailable, regenerate it with
`uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py`.
Its date and runtime metadata may change its file hash; the checker records
the actual input hash and reconstructs the algebra from its presentation.

Each neighborhood contains 14 Euler matrices with a negative entry and
46 entrywise nonnegative matrices. Respectively 8, 8, and 4 cases have
entry sum below 336; every one of these has a negative entry. The minimum
sum among nonnegative matrices is 336 in all three neighborhoods. These
are necessary-condition exclusions, not certifications that all other
mutations are tilting.

The two starting replacements are separately certified: their minimal
approximation maps are injective, all Hom-complex cohomology in degrees
-1 and 1 vanishes, and H^0 has total dimension 336 and 1111. The code
then uses composition modulo homotopy to compute their next approximation
multiplicities. The output includes all 180 class matrices and Euler
matrices, the approximation paths, runtime version, and checker hash.

The [proof and scope note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-170524-three-tilting-mutation-neighborhoods.md)
explains the minimal approximation formulas and the precise exclusion.
No claim is made about all derived-equivalent algebras or longer mutation
sequences. The data file is local and untracked.
