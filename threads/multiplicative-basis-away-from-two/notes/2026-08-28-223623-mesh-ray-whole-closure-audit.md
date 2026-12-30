# Whole-closure audit of the mesh--ray comparison

Date: 2026-08-28T22:36:23+09:00
Agent: codex
Status: closure audit passed; theorem remains proved/agent

## Scope

This audit rereads the continuous proof in
[Mesh--ray comparison and mesh standardness](2026-08-28-222952-mesh-ray-comparison-and-standardness.md)
against the exact campaign mandate.  It checks hypotheses, orientation,
dependency closure, and the boundary between ordinary algebra radical and
categorical radical.  It does not upgrade the result to owner-checked.

## Interface audit

| Interface | Possible failure | Check | Verdict |
|---|---|---|---|
| Mesh to associated graded | Higher relations might survive beyond meshes | The finite ladder gives the same radical-layer cokernel sequence as decomposition by the last mesh arrow; degree zero and one start the induction | Passed |
| Completion | An oriented AR cycle might create formal infinite morphisms | Degreewise comparison with nilpotent `gr_J C` forces all sufficiently high mesh degrees to vanish, so direct product equals direct sum | Passed |
| Ray filtration | Two projective rays might occur in one categorical degree | Endpoint subbimodules are uniserial, and every proper descent multiplies by an endpoint radical, raising categorical depth | Passed |
| Path representative | A ray might be only a sum of irreducible paths | The one-dimensional projective endpoint layer forces one summand path to have that ray as its highest term | Passed |
| Repeated AR arrow | A path may use one arrow several times with incompatible representatives | Choose one global representative; changing any occurrence alters a length-`p` composite only in degree `p+1`, so both segment rays persist | Passed |
| Zero-lift lemma | A global well-behaved functor or cover might be hidden | The construction has vertices `X[i]`, `0≤i≤n`, and defines only the next layer by taking cokernels of ordinary source maps; it asserts no faithfulness | Passed |
| Polarization | The constructed cokernel may satisfy a different mesh scalar | Rescale each new sink component by the inverse prescribed mesh coefficient | Passed |
| Grade multiplication | Strict excess might not make the concatenated path mesh-zero | Mesh reconstruction is faithful degree by degree, so zero initial composite is exactly zero of that mesh path | Passed |
| Zero ray products | Associated graded multiplication might retain a deeper term | In `B=kP`, a zero ray product is literally zero, not merely deeper | Passed |
| Realization | A `τ`-category need not be abelian | The endomorphism algebra is proved Auslander: graded simple resolutions give global dimension two, and graded boundary extension gives dominant dimension two | Passed |
| Projective corner | Auslander reconstruction could recover an opposite algebra | The theorem fixes right modules `P_x=e_xB`, so `Hom(P_x,P_y)=e_yBe_x=B(x,y)`; after realization Yoneda uses this full category directly | Passed |
| Final transport | `A≅k ray(A)` might not preserve AR data | Algebra isomorphism induces an equivalence of module categories preserving projectives and almost split sequences | Passed |

## Assumption audit

- Algebraic closedness is used for scalar vertex division rings and the
  standard absence of multiple arrows in a representation-finite AR quiver.
- Characteristic is not used in the comparison theorem for `B=kP`.
  `char(k)≠2` enters only through Claim 9 when an arbitrary basic algebra `A`
  is replaced by its ray linearization.
- Finiteness is used for nilpotence of the categorical radical, termination of
  depth corrections, an additive generator, and finite Auslander
  reconstruction.
- Claim 1 is used only on projective endpoint Hom spaces.  No uniseriality is
  asserted for arbitrary module Hom spaces.
- The standard textbook no-multiple-arrows fact is used exactly in the finite
  layered lift; no classification or covering consequence is imported with
  it.

## Boundary examples

1. For `B=k`, the proof reduces to one object and degree zero.
2. For `B=k[ε]/(ε²)`, the projective radical map `ε` has categorical grade
   two and is represented by the surviving return path `P→S→P`.  This rules
   out accidental use of the ordinary algebra-radical filtration.
3. For `B=k[t]/(t^m)`, the return path represents `t`, its powers have
   additive even grades, and the terminal mesh gives `t^m=0`.  The argument
   therefore tolerates oriented AR cycles and does not depend on a length
   function on the original AR quiver.

## Excluded-input audit

No step cites as a conclusion the Bretscher--Gabriel standard-form theorem,
BGRS standardness, Bongartz--Gabriel covering reconstruction, universal-cover
descent, or equivariant cohomology.  Iyama's local primary texts are regression
sources for the ladder and realization mechanisms, but the exact finite
arguments are included in the current notes.

## Verdict

All five required campaign interfaces are present:

1. right-module and projective-corner conventions;
2. the exact mesh kernel in every radical degree;
3. literal ray multiplication in the projective corner;
4. finite realization of the graded category from that corner; and
5. transport from Claim 9 to the original algebra away from characteristic
   two.

The campaign target passes this closure audit at `proved/agent` level.
