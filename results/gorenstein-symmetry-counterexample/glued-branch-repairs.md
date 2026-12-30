# Primitive resolutions after gluing the branch fibres

The [construction and the exact primitive dimensions](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-092404-the-first-kernel-for-glued-branches.md) concern ordinary algebras over ℚ. The three old projective-injective vertices have projective dimension zero on either side. In the 142- and 221-dimensional algebras precisely one right and one left injective attain dimension four, at different vertices. The 218- and 327-dimensional enlargements have precisely one infinite injective on each side. The three 726-dimensional choices have dimensions four on both sides.

From the repository root run the following commands. Change `--verify` to `--output` to regenerate each file. The first two files also contain the ordinary rational arrow matrices used by both punctual tests.

    e=experiments/gorenstein-symmetry-counterexample
    d=data/gorenstein-symmetry-counterexample
    for m in 3 4; do uv run --with python-flint python "$e/verify_transverse_curves.py" glued --branches "$m" --verify "$d/glued-curve-$m.json"; done
    for i in 0 1 2; do uv run --with python-flint python "$e/verify_transverse_curves.py" glued-shift --branches 3 --shift-branch "$i" --verify "$d/glued-shift-3-$i.json"; done
    for k in -1 1; do uv run --with python-flint python "$e/verify_transverse_curves.py" glued-shift --branches 3 --shift-branch 0 --chord "$k" --verify "$d/glued-chord-$k.json"; done
    uv run --with python-flint python "$e/verify_glued_stalk.py" "$d/glued-curve-3.json" "$d/glued-curve-4.json" --verify "$d/glued-stalk.json"
    uv run --with python-flint python "$e/verify_glued_punctual_additions.py" "$d/glued-curve-3.json" "$d/glued-curve-4.json" --verify "$d/glued-punctual-additions.json"

The stalk replay constructs the local presentation, the generic ranks along all branches, the finite jets determining the complete module, and the two graded Cartan residues. The punctual replay excludes 5,036 three-branch and 6,196 four-branch choices in its first pool, and a further 15,276 choices per branch count in its deep pool. Its JSON lists all eligible modules and subset size bounds. The [unbounded punctual obstruction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-092404-punctual-changes-after-adjoining-the-kernel.md) includes all punctual additions of Loewy length at most three and all curvilinear additions of arbitrary length.

Local exact data in the order used above are glued-curve-3.json, glued-curve-4.json, glued-shift-3-0.json, glued-shift-3-1.json, glued-shift-3-2.json, glued-stalk.json, glued-punctual-additions.json.

Replacing the marked shifted branch by the chord through the next or previous orbit point gives the same primitive dimensions in these two additional 726-dimensional algebras. The two local certificates are glued-chord-1.json and glued-chord--1.json.

For the [height-h jet in phase ±2](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-093849-the-residue-of-a-shifted-point-on-an-orbit-chord.md), the exact coefficient identities over ℚ(h,z) are in deep-phase-chords.json. Reproduce them with `uv run python experiments/gorenstein-symmetry-counterexample/verify_deep_phase_chords.py --verify data/gorenstein-symmetry-counterexample/deep-phase-chords.json`.
