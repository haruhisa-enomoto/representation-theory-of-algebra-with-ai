# Composition factors and finite Galois descent: finite verification

Date: 2026-09-06T09:04:57+09:00
Agent: codex

All checks passed. These calculations support the
[Galois descent proof](../../threads/auslander-reiten-smalo-book-problems/notes/2026-09-06-090317-composition-factors-and-galois-descent.md);
they do not replace its general argument.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-smalo-book-problems/composition_factor_descent.py
```

Engine: QPA Rust Python bindings, qpa-rust 0.1.0.
Polynomial enumeration: SymPy 1.14.0.
Fields: F_2 and F_4, with QPA's Conway generator omega satisfying
omega^2=omega+1. Modules use right actions on row vectors, and paths are
multiplied in traversal order. The theorem is stated for left modules;
the same descent proof works on either side.

Machine-readable output:
data/auslander-reiten-smalo-book-problems/composition-factor-descent.json.

The exact scopes are:

| Calculation | Scope and result |
|---|---|
| Irreducible-polynomial Kronecker modules | All monic irreducible F_2 polynomials in degrees 1--6: counts 2,1,2,3,6,9, totaling 23. QPA certifies indecomposability, endomorphism dimension r, and zero endomorphism radical. |
| Equal-composition comparisons | All 56 unordered pairs within these degrees are nonisomorphic; the degree-r composition vector is (r,r). |
| F_4 Jordan families | Four parameters 0,1,omega,omega^2 and Jordan lengths 1--3: twelve indecomposable modules. All 18 same-length original pairs are nonisomorphic. |
| Displayed F_2 restrictions | Every restriction is isotypic. Parameters 0,1 give multiplicity 2; omega,omega^2 give multiplicity 1. All 18 restricted pair comparisons agree exactly with the Galois orbit rule. |
| Endomorphisms after restriction | For the basic summand, endomorphism dimension is er and radical dimension e(r-1), where e=1 for 0,1 and e=2 for omega,omega^2. |
| Converse boundary | The two indecomposable projectives over the radical-square-zero oriented two-cycle have composition vector (1,1) and are nonisomorphic. |

The twelve restrictions are given by explicit block presentations in the
basis (1,omega). QPA computes every decomposition, isomorphism and
endomorphism invariant. There is no replacement implementation of these
module operations. Finite-field polynomial irreducibility and the Gauss
count are checked by SymPy.

No broader search was run. The program is a finite verification of the
listed examples, not an implementation that constructs a splitting field
or Bongartz embedding for an arbitrary algebra.
