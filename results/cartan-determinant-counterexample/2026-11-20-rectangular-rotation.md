# Numerical order of an exceptional-window rotation

Date: 2026-11-20. Numerical construction by /root/endomorphism, replay by /root.

The input is the Euler form of the two-vertex Dynkin quiver in simple coordinates, with rows (1,−1) and (0,1). In its fourth tensor power the program exchanges the first two positions and applies the shifted Serre isometry in each position. It applies the polarization and then left mutation, giving the mutation matrix times the polarization matrix on column vectors. [Categorical construction](../../threads/cartan-determinant-counterexample/notes/2026-11-20-023731-two-object-shifts-obstruct-periodicity-of-a-rectangular-rotation.md)

The two-object window has a fourteen-dimensional perpendicular over ℚ. Its rotation has exact order 24 and characteristic polynomial (t−1)³(t+1)(t⁴+1)(t²+t+1)³. Its twelfth power has positive Euler determinant on both rational eigenspaces, of dimensions ten and four. In the equal-factor threefold tensor window, the difference between the cube of the rotation and the identity has rank one and square zero. These are numerical computations. The two different categorical shifts in the fourth tensor power are obtained separately from evaluation triangles in the linked note.

The program uses exact rational matrix operations in SymPy 1.14.0 on CPython 3.12.11. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_rectangular_rotation.py > data/cartan-determinant-counterexample/2026-11-20-rectangular-rotation.json

The local output has SHA-256 25c0b9d88ecc6103c9b74754493d7bec8402e6391bfdcb38fbe468426ccaa584.
