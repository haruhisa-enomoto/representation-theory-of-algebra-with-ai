# Absolute indecomposability of the corrected adjacent-cone module

Date: 2026-10-27. Constructing computation and deduction:
`/root/canonical_engineering`. Root requested the small top-action test.
The module and its original computation are root's construction; the
all-degree cone/adjacent formulas are `/root/dg_realization`'s work.
Status: verified-computationally in the finite scope below, with a
`proved/agent` indecomposability consequence. No independent audit or owner check.

## Result

Let M=M1 be the corrected adjacent-cone specialization over Q and the
recorded 96-dimensional commutative ring R. Then M is absolutely
indecomposable. In fact,

    im[End_R(M) → End_Q(M/rad M)] = Q*I4.              (1)

The End-top kernel has dimension 501, its fifth power is zero, and the
endomorphism algebra has residue field Q. No multiplication table of the
full 502-dimensional endomorphism algebra was constructed.

## Native calculation

The standalone program copies the explicit ring and differential input from
the already frozen adjacent-cone probe; it imports no experiment. It
reconstructs the cokernel M, of dimension 192 and radical layers

    4,30,74,70,14.

The displayed presentation has six free generators. The first native Hom
map has dimensions 1152→1920 and rank 650. Its kernel has dimension 502.
A vector in this kernel specifies the images of the six presentation
generators and annihilates the relations, so it is exactly an R-endomorphism
of M. This kernel calculation uses the presentation alone; no resolution
or higher-Ext calculation is needed here.

The native top projection has target dimension four. The six generator
images span that top. A native linear section expresses a top basis in
terms of those six images. Applying the top projection to the six images
of an endomorphism, and then this section, gives its four-by-four top action.
The image of the entire 502-dimensional kernel under this map has dimension
one, with exact basis

    [[1,0,0,0],
     [0,1,0,0],
     [0,0,1,0],
     [0,0,0,1]].

The certificate saves this basis and its product/identity coordinates, the
native top projection, the top images of the six presentation generators,
and the linear section used. It also saves the complete input ring and
polynomial differential components. A replay reconstructs all of these
objects and compares their exact coordinates.

## Nilpotence and absolute indecomposability

Let J be the kernel in (1), and let m be the radical of R. Every f in J
satisfies f(M) contained in mM. R-linearity then gives

    f(m^i M) contained in m^(i+1) M

for each i>=0. The radical layers above show m^5 M=0. Therefore every product
of five elements of J is zero, so J^5=0. By (1), End_R(M)/J=Q. A nilpotent
ideal lies in the Jacobson radical, and an algebra with field quotient by
that ideal is local. Thus J is exactly the endomorphism radical, of
dimension 502-1=501, and M is indecomposable.

For any field extension F/Q, finite-dimensional Hom base change gives

    End_(R tensor F)(M tensor F) = End_R(M) tensor_Q F.

One may see this directly by expressing Hom as the kernel of the finite
linear relation map used above and using flatness of F over Q. The ideal
J tensor F still has fifth power zero, and the quotient is F. Hence the
endomorphism algebra remains local after every field extension. This proves
absolute indecomposability, including after extension to an algebraic closure.

This closes the proper-direct-summand possibility for M1. The module is
nonprojective: dimension 192 would make a free module over local R have rank
two and top dimension two, whereas M has top dimension four. The recorded
positive first self-Ext therefore belongs to an absolutely indecomposable
nonprojective module. The [grading twist](../../threads/commutative-auslander-reiten/notes/2026-10-27-180647-corrected-cones-and-adjacent-comparisons.md) transports this
conclusion to every nonzero cone parameter over every extension of Q.
At zero, the [coefficient-compatible ladder theorem](../../threads/commutative-auslander-reiten/notes/2026-10-27-172925-adjacent-ladders-and-summand-obstructions.md) excludes all nonprojective ARC summands.
Consequently every direct summand of every module in this one-parameter
family satisfies ARC. This combines the finite certificate at s=1 with
the stated agent proofs; the certificate itself computes only s=1.

## Finite scope and provenance

The exact native scope is Q, both JS parameters 2, adjacent source/target
parameters 1 and 2, the e1 adjacent arrow, and cone parameter 1. The input
construction is preserved in
[the corrected-cone note](../../threads/commutative-auslander-reiten/notes/2026-10-27-180647-corrected-cones-and-adjacent-comparisons.md)
and the [earlier finite package](js-adjacent-corrected-cone.md). Those mathematical
constructions were not audited in this task.

All module and linear operations are native qpa-rust operations. The program
computes an End-cycle kernel and its small image on the top, not the full
endomorphism algebra or an unbounded decomposition. The manifest below records commands, hashes, successful replay and the
corrupted-matrix control.

## Computation manifest

Date: 2026-10-27. Agent: `/root/canonical_engineering`.
Engine: qpa-rust 0.2.1, exact rationals. Current-task qpa preflight passed.
Conventions: native right modules over a commutative quotient; column
presentation matrices; top actions are row-action matrices.

Program [js_adjacent_top_end.py](../../experiments/commutative-auslander-reiten/js_adjacent_top_end.py): 10861 bytes, SHA256
`e244ca9e50d792ba66bdf84df1f5f7ff8f6bca16785e10bed21c8347e2e1a367`.

Certificate `data/commutative-auslander-reiten/js-adjacent-top-end.json`: 8772 bytes, SHA256
`c06fb9200434c1626417289841db8e2a3a5d4ec6c61ce9ee19f4957ed54ee889`.

Generation:

```bash
uv run python experiments/commutative-auslander-reiten/js_adjacent_top_end.py --generate data/commutative-auslander-reiten/js-adjacent-top-end.json
```

Generation exited 0, reported 37.339 seconds, and had empty stderr. It
constructed M of dimension 192 with top four, obtained the 502-dimensional
End-cycle kernel, and computed its top image to be the scalar span of I4.
The image product table and trace-kernel check are included; its trace kernel
is zero. Most runtime constructs the original module, not the small algebra.

Standalone replay:

```bash
uv run python experiments/commutative-auslander-reiten/js_adjacent_top_end.py --verify data/commutative-auslander-reiten/js-adjacent-top-end.json
```

Replay exited 0, reported 36.455 seconds, and had empty stderr. It rebuilds
the ring, module, End-cycle kernel, top projection/section, and full small
image, comparing every mathematical certificate field. It reads no source
file, prior experiment or saved native handle. Backend version is recorded
without a version/hash allowlist gate.

The targeted negative control changes the uA coefficient of the first
constant presentation entry from 1 to 2. Replaying `negative-control.json`
exited 1 with `certificate mismatch: differential_components`, before the
large native cokernel was reconstructed. Logs are
`generate-output.jsonl`, `generate-error.log`, `verify-output.jsonl`,
`verify-error.log`, `negative-output.jsonl`, and `negative-error.log`.

Finite scope: Q, alpha_A=alpha_B=2, source parameter 1, target parameter 2,
e1 adjacent arrow, cone parameter 1. The fifth-power nilpotence of the
End-top kernel and absolute indecomposability are separately proved from
these finite results above. No higher Ext rank or full 502-dimensional
endomorphism multiplication was recomputed.

The local certificate is ignored by Git; the tracked program and this
manifest suffice to regenerate it.
