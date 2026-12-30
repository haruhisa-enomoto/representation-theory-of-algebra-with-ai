# Two-sided boundary transfer and tensor annihilation

Date: 2026-11-11T07:06:27+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field k, and let
(T,F) be a bicompact torsion pair in finite-dimensional right A-modules.
Write d_k=Hom_k(-,k). Assume

```text
A in F,             d_k A in T,
G = sum of all canonical lower and upper labels is faithful.
```

Set R=End_A(G), B=End_R(G)^op and C=B/A. Here C is an A-bimodule
quotient; A need not be an ideal of B, and C is not being treated as a
quotient algebra. The [tilted transfer theorem](2026-11-11-062743-tilted-boundary-transfer-and-the-cokernel-obstruction.md)
supplies a functorially finite torsion pair (T_B,F_B) over B with the same
labels. Its HRS heart restricts exactly into the finite-length part of
H=F*T[-1]. That theorem is used at its recorded agent-proof status.

**Theorem.** One has

```text
C_A in T,           d_k(_A C) in F,
X tensor_A C = 0 for every X in T,
Hom_A(C,Y) = 0 for every Y in F.
```

In particular C tensor_A C=0. For X in T the natural map
X -> X tensor_A B is epic, and its target restricts from T_B. For Y in F,
evaluation Hom_A(B,Y) -> Y is monic, and its domain restricts from F_B.
The shifted target and the unshifted domain, respectively, have finite
length in H. These are statements about ordinary module epimorphisms and
monomorphisms; they need not be epimorphisms and monomorphisms in H.

Restriction is full on both T_B and F_B. More precisely, every A-linear
map X -> Y between B-modules is B-linear if X belongs to T_B or Y belongs
to F_B. Fullness on all of mod B is not asserted.

**Tor criterion.** If Tor_1^A(C,C)=0, then (T,F) is functorially finite.
More generally, putting W=thick(G) in D^b(mod A), one has

```text
(T,F) functorially finite <=> Tor_1^A(C,C) belongs to W.       (1)
```

Every Tor_i^A(C,C) with i>=2 already belongs to W. The remaining degree-one
condition is not automatic: the type-A6 example below has C tensor_A C=0
and dim Tor_1^A(C,C)=8. Thus neither ordinary tensor annihilation nor
vanishing in degrees at least two settles Asai.

## 1. Apply the transfer on both sides

The one-sided theorem gives C_A in T. Over A^op, use the torsion pair
(d_k F,d_k T). Its upper and lower labels are the duals of the original
lower and upper labels, respectively. The assumption d_k A in T says
that the regular A^op-module belongs to its torsion-free class. Its boundary
is faithful and its double centralizer is B^op. Applying the same theorem
there gives _A C in d_k F, or equivalently d_k(_A C) in F.

For X in T, finite-dimensional tensor-Hom duality gives

```text
d_k(X tensor_A C) = Hom_A(X,d_k(_A C)) = 0.
```

The Hom assertion follows directly from C_A in T. Taking X=C proves
C tensor_A C=0, with the right A-action from the first copy and left
A-action from the second copy.

These hypotheses lose no hypothetical counterexample after taking one
minimal first in rank and then in algebra dimension over the fixed field.
The faithful reduction of Claim 77 forces A in F; applying that reduction
to the opposite pair forces d_k A in T. Otherwise a proper quotient gives
a smaller counterexample. Claim 89 similarly forces the boundary sum to
be faithful. This uses the quotient reductions, not the weaker statements
that T has no projective and F has no injective.

## 2. Induction, coinduction, and fullness

Tensoring 0 -> A -> B -> C -> 0 on the left with X in T gives the
epimorphism eta_X:X -> X tensor_A B. Its target, restricted to A, is a
quotient of X and therefore belongs to T. Since restriction identifies the
B-torsion sequence with the A-torsion sequence, it belongs to T_B before
restriction. The transfer theorem gives finite H-length after shifting.

For Y in F, applying Hom_A(-,Y) to the same sequence shows that evaluation
epsilon_Y:Hom_A(B,Y) -> Y is monic: its kernel is Hom_A(C,Y)=0. The
coinduced module restricts to a submodule of Y, so it belongs to F_B and
has finite H-length. The right B-action on coinduction is
(f b)(b')=f(bb').

If X is already a B-module in T_B, eta_X has the action retraction
X tensor_A B -> X. Since eta_X is epic, both maps are inverse
isomorphisms. Tensor-restriction adjunction now gives
Hom_A(X,Y)=Hom_B(X,Y) for any B-module Y.

If Y is already a B-module in F_B, epsilon_Y has the action section
y |-> (b |-> yb). Since epsilon_Y is monic, these maps are inverse
isomorphisms. Restriction-coinduction adjunction gives the analogous
equality for every B-module X. In particular restriction is full on each
torsion half separately. The earlier failure of fullness from an F_B-object
to a T_B-object is consistent with this statement.

## 3. A finite descent to the adjoint kernels

Write t and f for the original torsion radical and torsion-free quotient.
For X in T put K=ker eta_X and Z=X tensor_A B. The ordinary exact sequence
0 -> K -> X -> Z -> 0 gives the H-exact sequence

```text
0 -> tK[-1] -> X[-1] -> Z[-1] -> fK -> 0.                 (2)
```

The object Z[-1] has finite H-length, hence so does its quotient fK.
It follows that X[-1] has finite H-length exactly when tK[-1] does.
If Z is nonzero, then dim tK < dim X.

Dually, for Y in F put Q=coker epsilon_Y and V=Hom_A(B,Y). The H-exact
sequence is

```text
0 -> tQ[-1] -> V -> Y -> fQ -> 0.                       (3)
```

Here V and tQ[-1] have finite H-length. Thus Y has finite H-length
exactly when fQ does, and dim fQ < dim Y whenever V is nonzero.

Consequently an infinite-length torsion object can be reduced in finitely
many dimension-decreasing steps to a nonzero X in T with
X tensor_A B=0 and X[-1] still of infinite H-length. The dual process
reaches a nonzero Y in F with Hom_A(B,Y)=0 and infinite H-length.
Starting from C and d_k(_A C), respectively, bounds the dimensions of
these residual objects by dim C. The dual of the transfer criterion
ensures that both starting objects have infinite H-length if the pair is
not functorially finite.

This is a terminating reduction to two adjoint kernels, not a proof that
those kernels vanish or contain only finite-length heart objects.

## 4. The precise Tor comparison

The map A tensor_A B -> B tensor_A B induced by A -> B is b |-> 1 tensor b.
Multiplication B tensor_A B -> B splits it. The Tor sequence in the first
variable therefore gives

```text
Tor_i^A(B,B) = Tor_i^A(C,B),                  i>=1.
```

The Tor sequence in the second variable then gives

```text
Tor_i^A(C,C) = Tor_i^A(B,B),                  i>=2,
0 -> Tor_1^A(B,B) -> Tor_1^A(C,C) -> C
  -> C tensor_A B -> 0.                                  (4)
```

All equalities mean natural isomorphisms of A-bimodules; the right B-action
on Tor_i^A(B,B) supplies the required right B-module structure. Each of
these Tor groups is finite-dimensional in each degree. Restricted
B-modules belong to W, because G_B is tilting, B has finite global
dimension, and restriction sends G_B to G_A. Thus all the terms in (4)
other than Tor_1(C,C) and C belong to W. Splitting (4) into two short exact
sequences proves

```text
Tor_1^A(C,C) in W <=> C in W.
```

The thick subcategory W is also the subcategory of bounded objects whose
H-cohomology objects all have finite length. Indeed the finite-length
objects of H form a Serre subcategory, their simples are the boundary
labels with the stated shifts, and bounded truncations reconstruct an
object from its cohomology. Since C is in T, membership C in W is exactly
finite H-length of C[-1]. The transfer criterion now proves (1).

In particular, if Tor_1(C,C)=0, (4) identifies C with C tensor_A B.
It then has a B-module structure whose restriction is torsion, so C[-1]
has finite H-length. This proves the sufficient Tor criterion directly.
No finite global dimension assumption on A was used. When A has infinite
global dimension, the degreewise assertions above do not claim that an
unbounded Tor complex belongs to a bounded thick subcategory.

## 5. Nonzero Tor in the fixed type-A6 example

Use the algebra, labels and matrix-unit description of B in the
[cokernel example](2026-11-11-064650-the-boundary-cokernel-needs-both-labels.md).
There

```text
C_A = [1,3]^3 direct-sum S3,
dim_vector C_A = (0,3,3,4,0,0).
```

Grouping the same matrix units by their row, instead of their column,
gives

```text
dim_vector (_A C) = (3,3,3,1,0,0),
d_k(_A C) = [0,3] direct-sum [0,2]^2.                    (5)
```

To verify (5) over every field, the left actions of a and b on the quotient
are isomorphisms between the three-dimensional spaces, and the left action
of c is surjective onto the one-dimensional space at vertex 3. For a, the
four-dimensional image in row 1 meets A in k a; the L-components of e1
and b exclude them from that image. For b, its four-dimensional image
meets A in k b; the H0 entries of e1 and a exclude them. For c, its
two-dimensional H0 image in row 3 meets A in k c; the K-components of
e3 and d exclude them. Dualizing gives the indicated interval decomposition.

The module in (5) belongs to F, so Hom_A(C,d_k(_A C))=0. The hereditary
Euler form on the two displayed dimension vectors is 22-30=-8. Therefore

```text
C tensor_A C = 0,
dim Tor_1^A(C,C) = dim Ext^1_A(C,d_k(_A C)) = 8,
Tor_i^A(C,C) = 0 for i>=2.
```

The [fixed verifier](../../../experiments/brick-semibrick-bicompact/verify_boundary_cokernel.py)
now constructs the left quotient as well, checks (5), and computes the
Hom and Ext dimensions over GF(5). Tensor-Ext duality supplies the tensor
and Tor dimensions; no separate module-operation implementation is used.
The [manifest](../../../results/brick-semibrick-bicompact/boundary-cokernel.md)
records this extension of the certificate.

## Canonical implications

Claim 179 gains the two-sided tensor annihilation, the fullness assertions
on the two torsion halves, and the sufficient Tor criterion. The exact
degree-one condition (1) and the adjoint-kernel descent describe further
forms of the remaining obstruction. Neither has been eliminated, and no
full network target is settled.
