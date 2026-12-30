# Primitive injectives at the two almost split sequences

Date: 2026-12-04T21:00:11+09:00
Agent: Codex subagent engineered_asymmetry
Status: verified-computationally for the indicated rational finite modules and matrices

Over the certified 336-dimensional algebra the module W that occurs in the penultimate syzygy has vector (12,11,2,0,0). Its minimal injective copresentation begins with eight copies of I₀ and thirty copies of I₁. The verification includes the two almost split sequences, the Hom matrix on twelve marks, the two corner Cartan tests, and the nonsplit bridge of vector (20,39,41,32,13). The dimensions of the three endomorphism algebras are 882, 916 and 3,345. At the final three-object corner the two offending injective rows have projective-basis coordinates (48,0,−687/97) and (49,0,−2110/291). The four-dimensional first cosyzygy of the last middle term has one-dimensional endomorphisms and all 60 computed basis maps from I₃ to the middle term kill soc I₃. [Module and resolution proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-210011-a-fixed-penultimate-module-and-the-injectives-at-its-almost-split-sequences.md)

The input is the certified five-vertex quiver with 97 relations in traversal order. All modules are right modules. The run used qpa-rust 0.2.1, SymPy 1.14.0 and CPython 3.12.11. With the parent JSON present it took 12.65 seconds and 587,716 KiB peak resident memory. The parent command below can regenerate that input. [Parent calculation](../openai-homological-counterexample-audit/gamma336-verification.md)

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/verify_gamma336.py --max-m 2 --output data/openai-homological-counterexample-audit/gamma336-verification.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_marked_penultimate.py > data/gorenstein-symmetry-counterexample/marked-penultimate.json
```

The parent input SHA-256 is `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The new output is `data/gorenstein-symmetry-counterexample/marked-penultimate.json`, 6,843 bytes, SHA-256 `ccfd2872d33e5c6fd22bb7cc76d28085b49e84829596661ccef353e153639b9c`. The verifier covers the finite modules used in the proof. The relative bar and stable transpose arguments give the formula at all lowering indices.
