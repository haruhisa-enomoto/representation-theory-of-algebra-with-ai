Date: 2026-07-16T14:52:03+09:00
Agent: codex
Type: counterexample
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: hammocks, one-point-extension, mesh-ladders

# Liftability tensors compress to old arrows, but tensorwise coordinate transport already fails on hereditary D4

## Outcome

The apparent `A`-costable-versus-`B`-costable obstruction in the first old
liftability term is spurious.  For a source one-point extension

```text
A=B[M],                 q left-adjoint i left-adjoint r left-adjoint g,
```

both liftability tensors have direct arrow-image descriptions in `mod B`:

```text
L_Q(X)=im Hom_B(X, rY -> C),
L_S(X)=im Hom_B(K -> qY, X).                            (0.1)
```

The Q arrow is always epic.  If an old base can complete the S joint-kernel
condition, the S arrow must be monic.  Hence every *feasible* old/hammock
interface is encoded by a short exact sequence in the smaller module
category, with no Ext descent ambiguity.

This does not close coordinate realization.  In fact, literal
tensor-by-tensor transport to an opposite arrow-image functor is false even
for a hereditary `D4` algebra.  The fixed construction below produces

```text
L_Q=rad_B(-,I_1),
```

but its pointwise dual `D L_Q` is not a subfunctor of any covariant
representable `Hom_B(N,-)`.  Every S liftability tensor is such a subfunctor,
so no S tensor can realize `D L_Q`.  The dual instead has the genuine
length-two minimal coordinate resolution

```text
0 -> Hom_B(I_0 direct-sum I_2,-)
  -> Hom_B(I_1,-)
  -> Hom_B(P_1,-)
  -> D rad_B(-,I_1) -> 0.                              (0.2)
```

Thus the active route must transport and totalize complete Iyama/Nakayama
characteristics, allowing the extra end-wall terms in (0.2) to cancel across
packet targets.  Matching individual Yoneda kernels is a false strengthening
of OP.  This is an indecomposable-number-free structural pivot; `A3/D4` is
used only as a minimal real certificate.

## 1. Adjunction compression of the Q tensor

Use the triple model

```text
Y=(V,N,phi),              phi:V tensor M -> N,
iX=(0,X,0),               rY=N,
qY=coker(phi).
```

Fix a selected hammock set `T` and a target `Y`.  Put

```text
W=tr_T(Y),                C=Y/W,
```

and assume `C` is old, so the trace sequence is

```text
xi: 0 -> W -> Y -> iC -> 0.                            (1.1)
```

The Q liftability tensor from the preceding note was

```text
L_Q(X)=im(Hom_A(iX,Y) -> Hom_A(iX,iC)).                (1.2)
```

Naturality of `i left-adjoint r` identifies (1.2) with

```text
L_Q(X)=im(Hom_B(X,rY) -> Hom_B(X,C)).                  (1.3)
```

Restriction is exact, so (1.1) becomes

```text
0 -> rW -> rY ->[beta] C -> 0.                         (1.4)
```

Consequently `L_Q=im Hom_B(-,beta)`.  Equivalently, its Yoneda connecting
kernel has descended all the way to the representable image of the old
epimorphism `beta`; no comparison of stable quotients is needed.

This also explains the earlier inward-`A3` mixed clause precisely.  After
deleting the simple injective `3`, the old algebra has indecomposables
`{1,2,5}` and AR sequence

```text
0 -> 1 -> 2 -> 5 -> 0.                                 (1.5)
```

For target `4` and hammock state `T={0,3}`, restriction of the trace sequence
is (1.5).  Thus

```text
L_Q(2)=k,             L_Q(5)=0.                        (1.6)
```

The old state `{2,5}` therefore completes the epimorphism to `4`, while
`{5}` does not.  This recovers the clause `{old 2,hammock 0}->hammock 4`
without a support-only shadow.

## 2. Adjunction compression of the S tensor

Now put

```text
K=intersection_(f:Y->add T) ker f
```

and assume `K` is old.  From

```text
zeta: 0 -> iK ->[j] Y -> Z -> 0                       (2.1)
```

the S liftability tensor is

```text
L_S(X)=im(Hom_A(Y,iX) -> Hom_A(iK,iX)).                (2.2)
```

Naturality of `q left-adjoint i` turns (2.2) into

```text
L_S(X)=im(Hom_B(qY,X) ->[Hom_B(qj,X)] Hom_B(K,X)).     (2.3)
```

Write

```text
alpha=qj:K -> qY.                                      (2.4)
```

Every element of (2.3) annihilates `ker alpha`.  Hence the coevaluation map
from `K` using any collection of S-liftable maps also annihilates
`ker alpha`.  If an old base makes that coevaluation monic, necessarily

```text
ker alpha=0.                                           (2.5)
```

Since `q` is right exact, (2.5) upgrades the right-exact image of (2.1) to

```text
0 -> K ->[alpha] qY -> qZ -> 0.                        (2.6)
```

Thus every feasible S interface is `L_S=im Hom_B(alpha,-)` for an old
monomorphism.  In triples, `ker alpha=K intersection im(phi_Y)`, making the
extra obstruction completely explicit.

Equations (1.3) and (2.3) correct the active formulation: the individual
tensors are already old coordinate-arrow images.  What is not automatic is
that pointwise duality takes one arrow image to an arrow image of the other
handedness.

## 3. A hereditary D4 realization of the obstruction

Let

```text
B=k(0 -> 1 <- 2)
```

in the right-module convention.  Denote the ordinary projectives and
injectives by `P_0,P_1,P_2` and `I_0,I_1,I_2`.  The central projective `P_1`
is simple, and the AR sequence ending at the central injective is

```text
eta: 0 -> P_1 ->[a] P_0 direct-sum P_2 ->[b] I_1 -> 0. (3.1)
```

Form the one-point extension

```text
A=B[P_1].                                               (3.2)
```

Its ordinary quiver is the inward `D4` quiver obtained by adjoining a third
source pointing to vertex `1`; hence `A` is hereditary and
representation-directed.  In the triple model set

```text
P_s=(k,P_1,id),
Y=(k,P_0 direct-sum P_2,a).                             (3.3)
```

The dimension vector of `Y` is the highest `D4` root `(1;1,2,1)`, so `Y` is
indecomposable, and (3.1) gives

```text
0 -> P_s -> Y -> iI_1 -> 0.                            (3.4)
```

Since `Hom_A(P_s,Y)=Y_s=k`, the first map in (3.4) is the entire trace of
the singleton hammock state `T={P_s}`.  Its Q liftability functor is therefore

```text
L_Q(X)=im Hom_B(X,b)=rad_B(X,I_1),                     (3.5)
```

because `b` is right almost split.

The fixed Hom matrix, ordered
`(P_0,P_1,P_2,I_0,I_1,I_2)`, is

```text
H = [1 0 0 1 1 0]
    [1 1 1 0 1 0]
    [0 0 1 0 1 1]
    [0 0 0 1 0 0]
    [0 0 0 1 1 1]
    [0 0 0 0 0 1].                                    (3.6)
```

Directed Schurity gives `rad End(I_1)=0`, so (3.5) has profile

```text
(dim L_Q(X))_X=(1,1,1,0,0,0).                         (3.7)
```

## 4. The pointwise dual is not any S tensor

Evaluation at the central vertex gives the perfect natural pairing

```text
Hom_B(X,I_1) x Hom_B(P_1,X) -> k.                      (4.1)
```

The annihilator of `rad_B(X,I_1)` consists exactly of maps `P_1->X`
factoring through the socle inclusion `u:P_1->I_1`.  Therefore

```text
D rad_B(-,I_1)
  = coker(Hom_B(I_1,-) ->[Hom_B(u,-)] Hom_B(P_1,-)).   (4.2)
```

Its profile is again (3.7): it is nonzero at `P_1` and zero at `I_1`.

Suppose it embedded into a representable `Hom_B(N,-)`.  At `P_1`, a nonzero
element of `Hom_B(N,P_1)` must be a split epimorphism: (3.6) shows that
`P_1` is the only indecomposable mapping nontrivially to `P_1`.  Naturality
along the nonzero map `u:P_1->I_1` would send this split epimorphism to the
nonzero composite `N->P_1->I_1`.  But the source functor has value zero at
`I_1`, a contradiction.  Hence

```text
D rad_B(-,I_1) is not a subfunctor of any Hom_B(N,-).  (4.3)
```

Every S liftability functor (2.3) is the image, hence a subfunctor, of the
representable `Hom_B(K,-)`.  Equations (3.5) and (4.3) prove that pointwise
dualization of a genuine Q liftability tensor need not be any S liftability
tensor.

There is an equivalent homological certificate.  Complete `u` to the
injective characteristic

```text
0 -> P_1 -> I_1 -> I_0 direct-sum I_2 -> 0.            (4.4)
```

Applying the contravariant first-variable representables to (4.4) gives the
minimal resolution (0.2).  All maps are radical and the left term is nonzero,
so `D rad_B(-,I_1)` has projective dimension exactly two over the covariant
Auslander functor category.  An image subfunctor of a projective
representable has projective dimension at most one because an Auslander
algebra has global dimension at most two.  This proves (4.3) again and
identifies the precise missing terms: the two old injective end walls
`I_0,I_2`.

The permanent numerical certificate and re-verifier are

```text
data/op-invariance/liftability_tensor_d4_obstruction.json
results/op-invariance/liftability_tensor_d4_obstruction.md
experiments/op-invariance/liftability_tensor_d4_obstruction.py
```

with the exact command recorded in the result file.

## 5. Scheuer's formula confirms the correct old/ambient translation rule

Scheuer's Proposition 2.1, checked visually on the newly permanent page

```text
references/derived/pages/
  the-canonical-decomposition-of-the-poset-of-a-hammock_p3.png,
```

states for restriction `R_e`, induction `F_e^A`, and coinduction `G_e^A`

```text
F_e^A tau^-_(eAe) X = tau^-_A G_e^A X,
G_e^A tau_(eAe) X  = tau_A F_e^A X.                    (5.1)
```

For source deletion, induction is the old inclusion.  Thus an ambient
translate of an old module is generally **coinduced**, not the same old
translate.  Formula (5.1) agrees with the wall analysis, but Sections 1--2
show that the liftability kernels themselves should first be compressed by
the two elementary adjunctions.  AR translation is needed only when rotating
the resulting old arrow complex; at that stage (0.2) proves that the entire
characteristic, not one translated object, is indispensable.

## 6. Consequence for the campaign

The proposed one-interior-object discriminator splits into a true and a false
part:

1. **True:** every Q/S Yoneda kernel at the source wall is an old arrow-image
   functor, and feasibility makes the arrows epi/mono as in (1.4)/(2.6).
2. **False:** the pointwise dual or AR rotation of one such tensor need not be
   an opposite arrow-image tensor.  Hereditary `D4` already forces a
   length-two resolution.

The viable replacement is therefore a complex-level statement.  Attach to
each selected packet state the complete minimal coordinate resolution of the
dual arrow-image functor, obtained by running the finite Iyama characteristic
to the old injective wall (and dually to the projective wall).  Totalize these
resolutions before cancellation, retaining selected-coordinate provenance.
Only the totalized complex can plausibly identify with the opposite packet
complex and preserve the graded number of selected objects.  This is exactly
where the end-wall terms in (0.2) can compensate; deleting them would repeat
the false tensorwise claim.

Correctness status:

- the adjunction-compression formulas and feasibility criterion are
  `proved/agent`;
- the hereditary `D4` tensorwise no-go and its minimal resolution are
  `proved/agent`, with a permanent exact certificate;
- Scheuer's functorial identities are `proved/literature` in the stated
  conventions;
- complex-level totalized coordinate transport and graded cancellation remain
  open.

## Proposed ledger changes

1. Refine claim 98: Q/S liftability tensors are old arrow-image functors
   (1.3)/(2.3); feasible S clauses force the old arrow to be monic.
2. Refute tensor-by-tensor coordinate realization, citing the hereditary
   `D4` construction (3.2)--(4.4).  Replace that active discriminator by
   totalized transport of complete Iyama characteristics.
3. Record the minimal old-wall correction (0.2): the first real obstruction
   has projective dimension two and requires both injective end-wall terms.
4. Retain `A3` only as the exact mixed-clause control and `D4` only as the
   no-go certificate; do not turn this into a size census.
