# Symbolic certificate for the fourth-power obstruction

The [proof note](../../threads/extension-conjecture-proof/notes/2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md)
excludes a homotopy morphism `k[t]/(t^4)->D` inducing a nonzero radical
map, where `D=k<<X,Y>>`, `dY=X^2`. It normalizes a possible morphism and
derives incompatible scalar equations from its A-infinity identities.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_fourth_power_ainfinity_obstruction.py --output data/extension-conjecture-proof/fourth-power-ainfinity-obstruction.json
```

- Engine: SymPy 1.14.0, exact rational symbolic arithmetic.
- Coefficients: rational polynomials in the two unrestricted parameters
  `r,t` and the formal higher-morphism coefficients.
- Objects: suspended bar-coalgebra identities for `k[u]/(u^3)` and the
  minimal Yoneda model of `k[t]/(t^4)`; no ordinary algebra or module
  resolution is implemented by this program.
- Output: `data/extension-conjecture-proof/fourth-power-ainfinity-obstruction.json`.
- Checked identities: square-zero target coderivation in its three
  possible composition arities; all length-four morphism equations;
  the four specified length-six equations; the alternating length-eight
  equation; and the polynomial certificate below.

The length-six equations force `p(r)=3r^2-6r-1=0`. The alternating
length-eight equation forces `(13r+2)/3=0` modulo `p(r)`. Their
incompatibility is certified by

```text
-169(3r^2-6r-1)+(39r-84)(13r+2)=1.
```

The output retains the general length-three solution and every final
identity. There is no parameter sampling or claim based on a search
cutoff. The proof note establishes why these finitely many identities
are necessary for an arbitrary proposed morphism.
