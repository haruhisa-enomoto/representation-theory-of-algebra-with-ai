# The one-factor triangular model and its surviving first self-extension

Date: 2026-10-12
Agent: OpenAI coding agent
Status: verified-computationally over Q for the finite construction; proved/agent for the homological deductions

## Outcome and scope

**Neither pair in this package is an ARC counterexample.** The ordinary
triangular algebra has dimension **248**, with a nonprojective
Gorenstein-projective module of dimension **16**, but its first self-extension
has dimension one. The tested cyclic grading cover has dimension **744**, with
a 16-dimensional lifted module, and the same obstruction survives.

At proved/agent level, the ordinary witness has self-Ext zero in
degrees at least two and positive regular Ext zero, but Ext1=Q. It realizes
the earlier one-factor obstruction explicitly; it does not meet the goal's
acceptance criteria. Independent audits remain deferred.

This report assumes familiarity with projective and injective resolutions,
bimodules, stable Hom and triangular algebras. The mathematical construction
uses left modules. Native QPA uses row matrices and traversal-order paths;
left modules are represented over opposites. The field is Q.

## Construction checks

The diagonal core E is the 20-dimensional rational sign-twisted extension.
Its defining relations are given directly in the program. Assign degrees
2,1,1,1 to x,u,t,w and work modulo three. The covering algebras of C^e,
E^e and E^op have dimensions 300,1200,60, respectively.

The program performs the following native operations:

1. Construct the graded regular C-bimodule and its minimal projective
   resolution through degree four. Induce the projective matrices to E^e.
   The degree-three and degree-four induced differentials each have source
   and target dimension 336 and rank 168; their composite is zero.
2. Take the 168-dimensional cokernel and two minimal cosyzygies. The
   injective-envelope dimensions are 336 and 400, leaving dimensions
   168 and 232. Shift the last object internally by -5.
3. Evaluate at the marked simple. The evaluated object has dimension 14.
   Its degree-zero and degree-minus-one stable Hom profiles, by internal
   target shift 0,1,2, are both (1,0,0).
4. Construct the regular bimodule twists with dual scalings 2 and 4.
   Each has a seven-dimensional degree-zero Hom space to the shifted
   object. Choose and normalize a map with nonzero marked evaluation.
5. Add a projective cover of the cokernel to make the two-branch map
   surjective. Its kernel has dimension 208 and is explicitly projective
   on each ordinary E side, with multiplicities (12,8).
6. Evaluate the kernel, obtaining an eight-dimensional module. Normalize
   a map from the marked simple with branch coordinates (1,-1), and form
   its graph cokernel with an eight-dimensional injective. The resulting
   triangular witness has dimension 16 and injective structure map.

The stable cross-Hom dimensions in internal residues 0,1,2 are (2,0,0).
The degree-zero cone comparison has rank one, so the first self-extension
survives in residue zero. These finite calculations feed the comparison
lemma; the program does not construct the full 248-dimensional bound-quiver
quotient and call its native Ext routine directly.

## Reproduction

Program:
`experiments/auslander-reiten-counterexample/materialize_arc_single_factor.py`.

```bash
uv run python tools/research_preflight.py --profile qpa
mkdir -p data/auslander-reiten-counterexample/arc-single-factor
uv run python experiments/auslander-reiten-counterexample/materialize_arc_single_factor.py \
  > data/auslander-reiten-counterexample/arc-single-factor/run.log 2>&1
```

No external data input is required. The complete seed presentation and all
finite choices are in the program. It uses qpa-rust 0.2.1 and exact rational
arithmetic; the version is read at runtime. The recorded run completes in
approximately 2.9 seconds. Guards are 900 seconds and 10 GiB address space.
There is no random sampling. Native QPA owns all algebra, module, resolution,
Hom, kernel, image, quotient and rank operations. Projective maps are assembled
from native generator actions and checked homomorphisms.

Local ignored outputs:

- `data/auslander-reiten-counterexample/arc-single-factor/finite-model.json`:
  the finite graded actions for the connecting and evaluated modules, the
  witness's upper and lower components, its structure and marked maps,
  norm maps, kernel inclusion and defining surjection, dimensions,
  stable-Hom profiles, side-projectivity data and provenance;
- `data/auslander-reiten-counterexample/arc-single-factor/run.log`.

The output records its program hash, invocation, field, package version and
time. Arrow and vertex order is reproduced by the explicit covering-quiver
constructor in the program. Its generated coordinate lists are not an
expanded ordinary bound-quiver presentation.

Scoped Ruff F checks and Python compilation pass. These are maintenance
checks, not independent mathematical verification. No global minimality,
new ARC dimension record, or exclusion of every possible finite group action
is asserted.
