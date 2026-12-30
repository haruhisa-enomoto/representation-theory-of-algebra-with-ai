Date: 2026-07-16T11:36:30+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: hammocks
Related strands: mesh-ladders, common-core-operators, acyclic-branch-interaction

# Hammock evaluation adjointness and the interior coordinate-realization gate

## Outcome

The directed triangular normal form has an exact cross-shore duality on every
projective-source/injective-sink hammock.  Composition gives a perfect pairing

```text
Hom(P_a,M) tensor Hom(M,I_a) -> Hom(P_a,I_a) = k.      (0.1)
```

For any coordinate ideal, quotienting the forward hammock by its marked
factorization subspace is dual to taking the orthogonal annihilator inside the
backward hammock.  Forward bar multiplication is adjoint to backward
precomposition, and these pairings tensor to all square-free exterior
cross-effects with the Koszul signs.

This supplies the desired chain duality on the boundary rows without generic
coefficients and explains the correct use of Ringel--Vossieck's nondegenerate
hammock pairing.  It does not yet prove OP: the orthogonal complement is an
annihilator subfunctor, not automatically the opposite coordinate ideal.
For an interior source its representing object is moreover replaced by an
`Ext^1` functor under AR duality.  The precise remaining theorem is therefore
an **interior coordinate-realization lemma**: after Scheuer's quotient lifts
and the finite AR mesh resolution, the annihilator complex must minimalize to
the backward coordinate complex in the same common-core and kept-set
filtration.

## 1. The perfect projective--injective hammock pairing

Let `P_a` and `I_a` be the indecomposable projective and injective associated
with an ordinary vertex `a`.  Evaluation at `a` gives natural identifications

```text
Hom_A(P_a,M) = M_a,
Hom_A(M,I_a) = D M_a.                                  (1.1)
```

Since a representation-directed algebra has no oriented loop at `a`,
`e_a A e_a=k`, and hence `Hom_A(P_a,I_a)=k`.  Under (1.1), composition is the
ordinary evaluation pairing

```text
<u,v>_M = v u,
Hom(P_a,M) x Hom(M,I_a) -> k,                           (1.2)
```

which is perfect and natural in `M`.

This is also the module-theoretic instance of Ringel--Vossieck, Corollary 5:
for a hammock with source `omega` and sink `omega'`, composition

```text
Hom(omega,x) x Hom(x,omega') -> Hom(omega,omega')=k
```

is nondegenerate for every `x`.  The exact permanent source is

```text
references/derived/text/ringel-vossieck-hammocks.txt:195-215.
```

## 2. Coordinate quotients are dual to hammock annihilators

Fix a coordinate set `E`.  At an object `M`, put

```text
L_E^a(M) = [E](P_a,M) subset Hom(P_a,M),               (2.1)

R_E^a(M)
 = {v in Hom(M,I_a) : v u=0 for every u in L_E^a(M)}. (2.2)
```

Perfectness of (1.2) gives a canonical isomorphism

```text
( Hom(P_a,M)/L_E^a(M) )^* = R_E^a(M).                 (2.3)
```

No basis or boundary-object permutation occurs in (2.3).  The right side is
the orthogonal annihilator of the whole marked factorization space.

The construction is functorial.  For `f:M->N`, postcomposition gives

```text
f_*:Hom(P_a,M)->Hom(P_a,N),
```

and precomposition gives

```text
f^*:Hom(N,I_a)->Hom(M,I_a).
```

They are adjoint because

```text
<f u,v>_N = v f u = <u,v f>_M.                         (2.4)
```

Moreover `f_*L_E^a(M) subset L_E^a(N)`, since `[E]` is an ideal.  Equation
(2.4) therefore implies

```text
f^*R_E^a(N) subset R_E^a(M),                           (2.5)
```

and the induced map on the quotient in (2.3) is the transpose of the
restriction in (2.5).

Thus the forward marked quotient is naturally dual to a backward annihilator
subfunctor.  This is stronger than equality of dimensions and different from
Scheuer's boundary-object isomorphism, whose direct use as coefficients was
refuted in claim 75.

## 3. Bar differentials and surplus kernels are transposed

Let `Y->Z` be any morphism in the hammock.  On unmarked spaces, the two maps

```text
Hom(P_a,Y) -> Hom(P_a,Z),
Hom(Z,I_a) -> Hom(Y,I_a)                               (3.1)
```

are adjoint by (2.4).  After passing to the forward coordinate quotients and
the backward annihilators, they remain adjoint by (2.3)--(2.5).

In particular, for the adjacent directed insertion map from the triangular
normal form,

```text
mu: V_Y tensor Hom(Y,Z) -> V_Z,                        (3.2)
```

the transpose is the backward coaction

```text
mu^*: R_E^a(Z) -> Hom(Y,Z)^* tensor R_E^a(Y).          (3.3)
```

Consequently

```text
(coker mu)^* = ker mu^*,
(ker mu)^*   = coker mu^*.                             (3.4)
```

The forward residual and forward mesh surplus are therefore paired with the
backward annihilator kernel and cokernel in exactly the degrees required by a
two-filtration total complex.  Equations (3.2)--(3.4) are the linear
bar companion which the object-level boundary permutation could not supply.

## 4. Exterior cross-effects preserve the pairing

Suppose labelwise finite-dimensional spaces `V_i,W_i` have perfect pairings.
For every label set `S`, tensor evaluation gives a perfect pairing

```text
(tensor_(i in S) V_i) x (tensor_(i in S) W_i) -> k.    (4.1)
```

Taking the direct sum over `|S|=r` gives a perfect pairing between the two
square-free exterior cross-effects

```text
Cr_r(V) x Cr_r(W) -> k.                                (4.2)
```

Changing the order of `S` changes both sides by the same Koszul determinant
sign.  Hence (4.2) is label-order independent and works in every
characteristic.  Tensoring (2.4) proves that the differentials are graded
adjoints.  Thus all `Cr_r`, including the all-fork `Cr_2` term of claim 74,
are compatible with the boundary hammock duality.

## 5. Why the interior is the substantive obstruction

For a projective source, `D Hom(P_a,-)` is represented by `I_a`, which is why
(1.2) is a perfect Hom--Hom pairing.  For a nonprojective indecomposable `X`,
AR duality instead represents the dual stable hammock by an extension functor
of the form

```text
D stableHom(X,-) = Ext^1(-,tau X).                     (5.1)
```

It is not an ordinary backward coordinate Hom space.  Scheuer's canonical
extension and its pullback supply the quotient lift of claim 89, while the
directed triangular theorem identifies the ambiguity of iterating that lift
with the mesh-surplus kernels.  Therefore (2.3) extends formally to an
annihilator complex through the mesh ladder, but an additional statement is
needed to return to coordinate ideals.

The missing statement can now be isolated as follows.

> **Interior coordinate-realization lemma.**  On every common-core fibre,
> transport the boundary annihilator complex (2.2) through Scheuer's
> pullback/pushout quotient lifts and the finite right/left AR mesh ladders.
> After directed triangular minimalization, the transported complex is
> filtered-chain-isomorphic to the opposite-shore coordinate approximation
> complex.  The isomorphism preserves the coordinate set size and intertwines
> every `Cr_r` pairing.

If this lemma holds, (3.4) and (4.2) provide the two filtered comparison maps;
one must still verify on the total complex that their composites are the
common-core projectors `p` and `q`.  Without coordinate realization, the
annihilator complex could leave the Boolean coordinate family, exactly the
failure mode exposed by the transpose discussion in the absorbed ChatGPT
notes.  Thus the present result is a genuine boundary-chain theorem, not a
claim that the target-strength return has already been proved.

## Proposed ledger changes

1. Record the projective-source/injective-sink evaluation pairing and its
   exact Ringel--Vossieck source as the canonical boundary cross-shore chain
   duality.
2. Record that forward coordinate quotients are dual to backward annihilator
   subfunctors, with bar differentials, surplus kernels/cokernels, and all
   square-free `Cr_r` terms paired as in (2.3)--(4.2).
3. Narrow the open mesh--bar comparison to the interior coordinate-realization
   lemma and the final projector-composite check; do not identify an
   annihilator subfunctor with a coordinate ideal without this proof.
