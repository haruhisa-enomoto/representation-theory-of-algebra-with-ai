# Removing the categorical self-loops does not repair the graded corner

Date: 2026-10-24T03:19:49+09:00
Agent: /root/graded_realization (constructing proof and computation); /root (integration and certificate run)
Status: verified-computationally over F_2, with the characteristic-two
base-change consequence proved/agent. Not independently audited or owner-checked.

## Result

For the fixed 48-dimensional ADR algebra of global dimension four, adjoining
three specific images of radical endomorphisms to its eleven-object simple
syzygy category removes **every self-loop in the categorical radical
quiver**. Nevertheless its graded projective corner still has determinant
polynomial

```text
1 - t^4 + t^5,
```

and therefore infinite global dimension. Thus complete finite simple
resolution data together with the absence of categorical self-loops do not
suffice for the proposed extension of Chen–Guo's realization argument.
The Cartan determinant of the original algebra remains one; this is not a
counterexample to the Cartan determinant conjecture.

The enlarged category contains the old simple syzygy family and the three
specified images. No claim is made that it is closed under all syzygies of
its newly adjoined objects, all images, or all extensions.

## Algebra, modules and conventions

Over k=F_2 put

```text
R = k<x,y>/(x^2,y^3,yx-xy^2),
N = R direct-sum R/J(R)^3 direct-sum R/J(R)^2 direct-sum R/J(R).
```

Use QPA's ADR algebra A=End_R(N)^op, where N consists of right R-modules
and End uses ordinary function composition. All computed modules are right
A-modules. They may equivalently be regarded as left A^op-modules, matching
the repository's convention. Passing to opposites does not change the
determinant or global dimension.

A has dimension 48 and simple projective dimensions 1,2,3,4. Its projectives
have dimension vectors

```text
P0=(6,5,3,1), P1=(5,5,3,1), P2=(4,4,3,1), P3=(2,2,2,1).
```

Let Ki=Omega Si. The old basic generator is

```text
M11 = P0+P1+P2+P3+S0+S1+K1+S2+K2+S3+K3,
K1=(5,4,3,1), K2=(4,4,2,1), K3=(2,2,2,0).
```

Its higher syzygies are exhausted by

```text
Omega S0=P1,  Omega K1=P1,
Omega K2=P2+K1,  Omega K3=P3+K2.
```

The enlarged generator M14 adds the indecomposable images

```text
L1100=(1,1,0,0), L2100=(2,1,0,0), L1010=(1,0,1,0).
```

The first two are images of radical endomorphisms of K2 and the third of K3.
The reproducible selections are zero-based radical-basis indices 2 and 3
for K2 and index 0 for K3 in the QPA construction. Each selected image is
checked against its displayed dimension vector and deduplicated against the
preceding modules. All fourteen endomorphism residue algebras are k.

For either generator M use the category algebra Gamma=End_A(M)^op and let e
select P0,...,P3. QPA's matrix composition is in traversal order, so its
matrix algebra represents this opposite convention. The graded corner is
B=e gr_(rad Gamma)(Gamma)e. The reported matrix has entries

```text
C_ij(t) = sum_r dim_k rad_(add M)^r(Pi,Pj)
                    /rad_(add M)^(r+1)(Pi,Pj) * t^r.
```

Its specialization at one is the transpose of QPA's right-projective-row
Cartan matrix. The script checks this convention explicitly.

## Exact graded change

Let C11(t) and C14(t) be these matrices for the two categories. The complete
calculation gives

```text
C14(t) = (I + (t^4-t^3) E34) C11(t),
```

where E34 has its only nonzero entry in row three, column four, with
one-based indices. The fourth row in both matrices is

```text
(t^5, t^4, t^2, 1).
```

The third row changes from

```text
(t^3+2t^8, t^2+2t^7, 1+2t^5, t^2+t^3)
```

to

```text
(t^3+t^8+t^9, t^2+t^7+t^8, 1+t^5+t^6, t^2+t^4).
```

The other rows are identical. The factor on the left has determinant one,
so both graded determinants are exactly 1-t^4+t^5. Thus the new image
factorizations change the projective-corner filtration, but their net effect
on its graded Cartan matrix is an elementary polynomial row operation.
The full filtration is not unchanged.

Since B is positively graded with semisimple degree-zero algebra, finite
global dimension would give a polynomial/Laurent-polynomial inverse to its
graded Cartan matrix from finite graded simple resolutions. Its determinant
would be a Laurent unit with constant term one, hence the constant one.
The displayed nonconstant determinant certifies infinite global dimension
for both corners.

## Self-loops and radical certification

For each summand X of M, the self-loop count is

```text
dim_k epsilon_X rad(Gamma) epsilon_X
      /epsilon_X rad(Gamma)^2 epsilon_X.
```

In the old order P0,P1,P2,P3,S0,S1,K1,S2,K2,S3,K3 these counts are

```text
(0,0,0,0,0,0,0,0,1,0,1).
```

For all fourteen objects after adjoining the three images they are zero.
This assertion concerns the categorical algebra Gamma and its radical
quiver. It does not assert that the selected projective corner has no loops.

The endomorphism dimensions are 174 and 242. Their radical dimensions are
163 and 228, respectively. In both cases the powers terminate at J^14=0.
For the enlarged category the complete sequence is

```text
242, 228, 202, 171, 140, 109, 83, 61, 42, 27, 17, 9, 4, 1, 0.
```

The radical is assembled by the standard finite Krull–Schmidt formula:
all off-diagonal Hom blocks, and rad End(X) on the diagonal. This is the
same assembly used by QPA's EndOfBasicModuleAsQuiverAlgebra. To see why it
is an ideal, a composite X->Y->X for nonisomorphic indecomposables cannot be
invertible: otherwise X would be a direct summand of the indecomposable Y.
Its diagonal component therefore lies in rad End(X). The quotient is the
product of the fourteen one-dimensional residue division algebras. The
computed nilpotence of the assembled ideal, together with this semisimple
quotient, identifies it with the Jacobson radical. GAP independently checks
the ranks of the supplied vector-space bases as part of the computation;
this is not an independent mathematical proof audit.

The same conclusions hold after extending scalars to any characteristic-two
field. The endomorphism quotients are split copies of F_2, so the modules
remain indecomposable, the radical extends, and its powers and all Hom
spaces commute with scalar extension. The original minimal resolutions
remain minimal and exact. This field extension is a mathematical consequence
of the finite certificate, not a sweep over coefficient fields.

## Source-faithful computation and reproduction

The successful computation uses qpa-rust 0.2.1, GAP 4.11.1, and QPA 1.36.
Both repository preflight profiles passed. No custom algebra or module
engine, library edit, bound-quiver presentation, global radical computation,
or dense global structure-constants conversion is used.

The driver obtains Hom bases, radicals of the small individual endomorphism
rings, embeddings via direct-sum maps, and all matrix representatives through
QPA. GAP then checks the basis ranks and projector identities and computes
successive products with ProductSpace. Peirce-block dimensions use GAP matrix
multiplication and VectorSpace. SymPy performs only integer-polynomial matrix
arithmetic after all algebra operations finish.

The source guarantee is checkable in the installed source tree:

- `<local-path>`,
  EndOfBasicModuleAsQuiverAlgebra, lines 4478–4510 and 4542–4579:
  off-diagonal Hom and diagonal radical assembly, embedding into End(M),
  and radical powers by ProductSpace.
- `/usr/share/gap/lib/algebra.gd`, lines 527–554, and
  `/usr/share/gap/lib/algebra.gi`, lines 2593–2624:
  ProductSpace is the span of products of two algebra subspaces.
- `/usr/share/gap/lib/mat8bit.gi`, lines 277–282 onward:
  ConvertToMatrixRep is the supported finite-field matrix compression.

The reproducible package is
`experiments/cartan-determinant-proof/verify_selective_image_corner.py` and its
adjacent GAP companion `selective_image_radical_powers.g`. The driver
reconstructs both categories, checks the seven original syzygy identities,
and verifies the Cartan specializations, radical termination, self-loop
counts, and the elementary-row identity. It imports no experiment as a
library. Python 3.12.11 and SymPy 1.14.0 were used alongside the backends above.
The finalized package completed successfully in the lead integration run in
60.12 seconds under a 180-second wall guard and 1.5 GiB address-space limit.
This is computational verification, not an independent mathematical audit.

The [computation manifest](../../../results/cartan-determinant-proof/selective-image-graded-corner.md)
gives the complete regeneration commands, output path and hash. It preserves
only the self-contained certificate under data/; matrix exports, the GAP
input and diagnostic log are reproducible scratch intermediates.

## Canonical implications

Claim 73's obstruction survives the specific three-image enlargement even
though every categorical self-loop is removed. Thus loop removal plus the
complete original simple-resolution data does not suffice to extend the
graded-realization theorem. The smaller repair is now decided, superseding
its earlier resource-only handoff. No conclusion is drawn about complete
bounded image/kernel/cokernel closure, all larger finite categories, or CDC
itself. The characteristic-two consequence fixes no field in the campaign.
