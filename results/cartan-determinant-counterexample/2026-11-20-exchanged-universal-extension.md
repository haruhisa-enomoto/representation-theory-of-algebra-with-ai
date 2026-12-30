# The 26-summand exchanged universal extension

Date: 2026-11-20. Construction and replay by /root/transport, run by /root with CPython 3.12.11 and SymPy 1.14.0.

The [module and incidence calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-20-050007-an-exchanged-universal-extension-and-exponential-simple-tor.md) gives the Hom dimensions over GF(16). The deterministic arithmetic replay evaluates those formulas on the 26 listed summands, checks invariance of all entries and computes the two sector matrices using sums and differences on each orbit. The ordinary, invariant and anti-invariant ranks are 26, 23 and 3. Their determinants are +1, −1 and −1. In the order of the three moving pairs in the program the anti-invariant rows are (−1,0,0), (0,1,0), (−1,0,1). The arithmetic replay takes the proved module incidence table as its input.

    uv run python experiments/cartan-determinant-counterexample/exchanged_universal_extension.py > data/cartan-determinant-counterexample/2026-11-20-exchanged-universal-extension.txt

The output SHA-256 is `94489f0b2fa8aa9f96aa5bdd3cc21e243a9671bb6d16a81cda62c893e246faf3`.
