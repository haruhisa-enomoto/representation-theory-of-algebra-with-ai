# Free resolutions in the untwisted point-ideal construction

On December 2, 2026, finite_side computed three minimal graded free resolutions over ℚ in the four-periodic projective three-space construction. The [geometric argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-111804-the-fourth-right-kernel-contains-the-missing-line.md) specifies the module maps and proves their relation to the proper right approximations. The 21 linear generators used in the maps come from the kernel of evaluation by the eight traceless 3×3 matrices. The program forms the cubic extension and uses three, six, or nine quadratic or linear functionals as appropriate to the twist. It checks that the maps descend, computes their kernels, and asserts the full shifts of each free resolution. At twist −4 it also checks the zero block of the last differential that gives the three split copies of O(−4).

The output rows below give the degrees in homological order. Exponents are multiplicities.

| Twist | Generators | First relations | Second relations |
| --- | --- | --- | --- |
| −4 | 1^23, 2^16, 3 | 2^16, 3^3, 4^3 | 4^4 |
| −5 | 1^15, 2^15, 3 | 2^10, 4^3 | 5 |
| −6 | 2^15, 3^9 | 4^9 | 6 |

The deterministic calculation ran in Python 3.12.11 with SymPy 1.14.0 and Macaulay2 1.26.06, on Linux x86_64. The local certificate has SHA-256 303c3e308c60ddbe35c8604381c23349e25a3e802bcd11bc49d4a1e4b3dd12d4. From the repository root run

    uv run python experiments/gorenstein-symmetry-counterexample/verify_untwisted_ideal_return.py --output data/gorenstein-symmetry-counterexample/untwisted-ideal-return.json
    uv run python experiments/gorenstein-symmetry-counterexample/verify_untwisted_ideal_return.py --verify data/gorenstein-symmetry-counterexample/untwisted-ideal-return.json

The finite computation concerns the three stated module presentations. The proof of recurrence at every depth uses the displayed direct summand and additivity of minimal approximations.
