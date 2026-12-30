# An ordinary inverse-Serre coefficient and its central-arrow test

Date: 2026-10-10T08:53:56.684864+09:00
Agent: /root/regular_ext_construction
Status: proved/agent for the construction and reductions below; the final
central-arrow calculation is recorded separately with its bounded scope.

This changes the ordinary coefficient from DA to

```
H=Ext²_A(DA,A).
```

It supplies the actual ordinary bimodule and a finite presentation of the
space of possible coupling arrows. The completed rational calculation
shows that this ordinary central-arrow space is zero; it supplies no
counit witness.

## 1. The bimodule really is an inverse Serre kernel up to shift

The recorded nine-pair rational certificate gives Hom_A(DA,A)=0 and
Ext¹_A(DA,A)=0. Since A has global dimension at most2, its inverse-Serre
kernel has one cohomology bimodule:

```
RHom_A(DA,A) ≅ H[−2],       H⊗_A^L− ≅ S_A^−1[2].     (1)
```

The identification holds as an A-A bimodule, because the cohomology
truncation is made in the bimodule derived category. It is not a
replacement of an action by its dimension vector. The left and right
actions on H are the induced actions on Ext².

There is also a finite ordinary presentation retaining both actions. In
traversal convention let a_i:1→2 (1≤i≤4), b_j:2→3 (1≤j≤5), and write the
seven original relations as

```
r_h=Σ_(i,j) c_(h,j,i) a_i b_j.
```

Adjoin reverse bimodule generators z_h:3→1. The A-bimodule H is generated
by them, subject to the nine bimodule relations

```
Σ_(h,j) c_(h,j,i) b_j z_h=0        (each i),
Σ_(h,i) c_(h,j,i) z_h a_i=0        (each j).             (2)
```

To derive this, use the normalized relative bar resolution over
R=k e1⊕k e2⊕k e3. There are no composable triples of radical paths, so
its third term vanishes. Contract the degree-one slots for the thirteen
length-two basis paths against their degree-two decompositions. The
remaining minimal bimodule resolution has three vertex generators,
nine arrow generators and seven relation generators. Its last
differential is the ordinary noncommutative derivative of r_h. Dualizing
over A^e gives (2) as the cokernel presentation of the top cohomology of
the inverse dualizing complex. The latter is the inverse-Serre kernel in
(1). A choice of opposite-algebra convention transposes the display but
does not discard either action.

Its total dimension is1531. For example, in the paper-left convention
put

```
C=[[1,0,0],[4,1,0],[13,5,1]].
```

The projective dimension columns are those of C and the injective columns
are those of C^t. The nine Hom/Ext¹ vanishings make the nine Ext²
dimensions the Euler matrix

```
C C^(−t) C = [[76,31,7],[243,100,23],[696,288,67]],
```

whose entries sum to1531. A switch to opposite module conventions may
transpose the corner indexing; this total is unchanged.

## 2. The arrow direction that escapes the previous vanishing

Use r:P_A→P, q=r^R, and s=S_P as in the companion chart note. Set

```
a_H=rS_A^−1[2],       q_H=a_H^R=S_A q[−2].
```

Then

```
a_H q=s^−1[2],       r q_H=U2 s^−1[−2],
a_H q_H=Id,          rq=Id.
```

Both cross composites displayed first are conservative, using the existing
U2 theorem. Hence if a proposed A/H diagram splits as
g_V r⊕g_W a_H with V,W nonzero, the same direct-summand proof as in the
companion note makes its actual counit cone conservative.

The reverse mixed mapping complex vanishes:

```
RHom(a_H,r)=RHom(q,S_A q[−2])=DHH_*(P)[−2]=0.
```

The forward complex RHom(r,a_H) is not covered by this argument. A
concrete ordinary arrow in that direction is a bimodule map A→H, i.e.
a central element of H. Section4 computes this ordinary space to be
zero. This does not assert that the entire enhanced forward complex
vanishes. End_(A^e)(H)=k, since (1) is invertible in the derived bimodule
category up to shift. Thus no unexplained larger coefficient algebra is
being introduced at a single H vertex.

## 3. A finite QPA presentation for the exact central-arrow question

Let T=A⋉H, with H²=0. Its ordinary bound quiver has the sixteen arrows
a_i,b_j,z_h, and the following relations:

1. the seven original r_h;
2. the nine relations (2);
3. z_h a_i b_j z_t=0 for all h,t,i,j.

Every path with two reverse arrows contains a relation of the third type.
The resulting algebra is exactly the square-zero extension by the
bimodule presented in (2), and therefore has dimension25+1531=1556.
The third family contains980 monomial relations; the whole presentation
has996 relations. The primitive corner decomposition and products specify
the bimodule without allocating its full endomorphism algebra.

Since Z(A)=k,

```
Z(T)=k⊕Hom_(A^e)(A,H).                                (3)
```

Indeed a central element projects to a scalar in A; subtracting that
scalar leaves h∈H, and it is central exactly when it commutes with A,
because H²=0. A positive result must preserve the resulting central
element as an actual map A→H; a dimension alone is not an evaluated
counit or a periodic witness.

## 4. The small presented map space

The bimodule presentation can be used without constructing its full
cokernel module. Let d:P1→P0 be its projective presentation over A^e.
For each pair(i,j), form the vector-space quotient
Q_(i,j)=coker(d_(i,j)). On the diagonal cover define

```
δ: ⊕_i e_i P0 e_i → ⊕_(a:i→j) Q_(i,j),
δ((x_i))_a = class(x_i a − a x_j).
```

Then

```
Hom_(A^e)(A,H) = ker(δ) / im(⊕_i d_(i,i)).           (4)
```

Indeed an element of H commuting with the primitive idempotents is
represented on this diagonal cover; commuting with each generating
arrow is exactly δ=0. Changing the representative adds the displayed
diagonal relation image, which lies in ker(δ) because d is a bimodule
map. Thus(4) preserves actual central representatives as finite cover
vectors, rather than just giving a dimension formula.

Here dimP0=2394 and dimP1=930. The diagonal cover has dimension322 and
the diagonal relation image has dimension79, leaving the predicted
243-dimensional diagonal part of H. The centrality target has four
copies of the(1,2) corner and five copies of the(2,3) corner. All these
quotients and kernels can be computed as QPA maps of vector spaces,
without transporting the full H module's arrow actions.

The exact cornerwise test of(4) completed over Q: δ has kernel dimension79, exactly the rank of the diagonal relation image. Thus Hom_(A^e)(A,H)=0. The [computation manifest](../../../results/gorenstein-symmetry-counterexample/inverse-serre-presented-centrality.md) preserves the standalone program, frozen output, input hashes, conventions and finite scope. Earlier full-module allocations stopped at their guards and are not evidence for this result. The [ordinary A/H chart](2026-10-10-085356-ordinary-regular-inverse-serre-arrow-chart-exclusion.md) is consequently excluded.

## Inputs

- Original A25 relation table and conventions: the standalone canonical
  `experiments/gorenstein-symmetry-counterexample/a25_injective_projective.py`,
  from Liu–Shen arXiv2609.27191v1, draft5.tex lines167–298.
- Nine-pair Hom/Ext¹ input:
  `results/gorenstein-symmetry-counterexample/a25-injective-projective.md`.
- U2 and the adjoint conventions:
  `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
- Enhanced cross-arrow and counit-summand argument:
  [ordinary regular/Serre diagrams](2026-10-10-083941-ordinary-regular-serre-arrow-diagrams-in-the-block-crossing.md).

The new construction is the explicitly presented1531-dimensional
ordinary inverse-Serre bimodule and its central-arrow test. No GSC
counterexample or finite regular dimension follows at this stage.

## Canonical implications

Claim71 excludes the ordinary A/H vertex chart, retaining arbitrary ordinary arrows and relations. General coupled coefficients and enhanced inverse-Serre mapping complexes remain open. No one-sided finite regular injective dimension is established.
