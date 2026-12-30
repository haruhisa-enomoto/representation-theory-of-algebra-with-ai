# Graded morphisms of two primitive generators and an ordinary perpendicular module

Date: 2026-11-20. Hom-complex computation by /root/endomorphism, ordinary witness by /root/transport, rational replay by /root.

The input algebra over ℚ has three projectives, three arrows between each adjacent pair and four quadratic relations. Its dimension is 14 and its global dimension is two. The verifier reads the defining relations and three differential matrices from the [original QPA computation](../../experiments/cartan-determinant-counterexample/verify_negative_definite_perpendicular.py). The projected generators A,B are the images of the two adjacent arrow complexes for the coefficient vector (2,1,−1), in degrees zero and one, under left mutation through the exceptional complex. [Definitions and evaluation formula](../../threads/cartan-determinant-counterexample/notes/2026-11-20-030631-primitive-generators-of-the-negative-perpendicular.md)

| From, to | Degree 0 | Degree 1 | Degree 2 |
|---|---:|---:|---:|
| A,A or B,B | 1 | 5 | 3 |
| A,B | 9 | 18 | 9 |
| B,A | 0 | 1 | 1 |

Every omitted cohomology group is zero. The scalar Hom differentials use d(f)=d₂f−(−1)ⁱfd₁ for f of degree i. The verifier takes exact kernels, quotients by boundaries and composes cycles on the path basis modulo the four relations. Of the four induced product maps through the exceptional complex, precisely the forward degree-one map has nonzero rank, equal to one. The output includes the unprojected complexes and the dimensions and ranks of all four composition maps.

For the free-group module at G=H=1, the program builds the opposite quiver with arrows 3→2→1, multiplies paths in traversal order and passes transposes of the paper's column matrices as row matrices to QPA's right-module constructor. It checks the dimension vector (2,2,1), invertibility of the first combined arrow and exactness at evaluation dimensions 2→6→4, with ranks 2 and 4. The argument for arbitrary free-group representations is given in the [module construction](../../threads/cartan-determinant-counterexample/notes/2026-11-20-030631-a-free-group-in-the-perpendicular-to-one-primitive-generator.md).

The calculation uses qpa-rust 0.2.1, SymPy 1.14.0 and CPython 3.12.11. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_projected_axis_generators.py > data/cartan-determinant-counterexample/2026-11-20-projected-axis-generators.json

The recorded JSON has SHA-256 329e4d8cdf8a29cd4cb99ca935945e6430ff6565b9c26903e0ae9ce6068cde5d.

## The normal term in Hochschild cohomology

Let M be the exceptional module and N its Serre transform shifted down by two. The second [verifier](../../experiments/cartan-determinant-counterexample/verify_normal_hochschild_perpendicular.py) obtains M by evaluating its resolution, constructs N by reversed transposition, and passes both to QPA over the same rational opposite quiver. QPA gives dim Extⁱ(N,M)=0,6,9 in degrees 0,1,2, using the first syzygy for the final dimension. The rational infinitesimal action of the two arrow-space endomorphisms on the four relations, modulo those relations, has rank 16. The [normal Hochschild triangle](../../threads/cartan-determinant-counterexample/notes/2026-11-20-031055-hochschild-cohomology-and-nonformality-of-every-generator.md) gives the residual dimensions 1,0,10,9 in degrees zero through three. The replay uses the same software versions.

    uv run python experiments/cartan-determinant-counterexample/verify_normal_hochschild_perpendicular.py > data/cartan-determinant-counterexample/2026-11-20-normal-hochschild-perpendicular.json

The recorded JSON has SHA-256 2f6fe4e52f14405f230dc4fbecb34fff61120fb9649b693528ff97adf60eb025.
