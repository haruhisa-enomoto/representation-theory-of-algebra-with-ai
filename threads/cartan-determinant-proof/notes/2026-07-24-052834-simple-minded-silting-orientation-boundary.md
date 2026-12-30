# Simple-minded and silting orientation boundary

Date: 2026-07-24T05:28:34+09:00
Agent: codex

## Outcome

Paired simple-minded/silting mutation preserves exactly the unknown Cartan
sign.

Let

```text
M=(M_1,...,M_n),       X=(X_1,...,X_n)
```

be an ordered silting object and its Hom-dual simple-minded collection,
regarded as two bases of the same finite-rank Grothendieck group.  Write

```text
M=X C.
```

For every irreducible paired mutation there is an integral basis-change
matrix `U` with

```text
M'=M U,       X'=X U^(-T),       det U=-1,
C'=U^T C U,                    det C'=det C.            (1)
```

Thus mutation reverses both orientation lines simultaneously.  Connectivity
of the silting exchange graph transports the two orientation torsors with
the same parity and cannot normalize their ratio.

This rules out orientation from mutation connectivity, exchange-matrix sign
coherence, weight/co-t structures, and stability chambers alone.  The
remaining strict t/weight statement -- that the dual silting objects lie in
one finite-length heart as the matched projective covers and generate its
whole derived category -- is equivalent to the original finite-global-
dimension algebra problem.

## The standard pair

Let `A` be split basic and finite dimensional of finite global dimension.
In

```text
D=D^b(mod A)=K^b(proj A),
```

write

```text
P=(P_1,...,P_n),       S=(S_1,...,S_n)
```

for the indecomposable projective covers and matched simples.  They satisfy

```text
Hom_D(P_i,S_j[m]) =
  k   if i=j and m=0,
  0   otherwise.                                       (2)
```

The projectives are a tilting, hence silting, object; the simples are its
simple-minded collection.  The standard bounded co-t structure has coheart
`add(P)`, and the standard bounded t-structure has heart `mod A`.

In the common Grothendieck group,

```text
P=S C(A).                                              (3)
```

If `E_S=(chi(S_i,S_j))`, equations (2)--(3) give

```text
C(A)^T E_S=I,       E_S=C(A)^(-T).                    (4)
```

Koenig--Yang prove the Hom-duality and the correspondences among silting
objects, simple-minded collections, bounded length t-structures, and
bounded co-t-structures at
`references/items/arxiv/1203.5657v2/source/arxiv-source.tex`, lines
250--323, 1412--1498, and 1950--2038.

Equation (4) proves nondegeneracy.  It does not orient the integral
discriminant.

## Paired mutation theorem

Consider an irreducible left mutation at `i` with exchange triangle

```text
M_i -> E -> M_i' -> M_i[1],
E in add(M/M_i).
```

In `K_0`,

```text
[M_i']=[E]-[M_i].
```

If `M'=M U`, every column of `U` except the `i`-th is standard and the
remaining column is

```text
-e_i+sum_(j!=i) a_j e_j,       a_j>=0.
```

Expansion along that column gives

```text
det U=-1.                                              (5)
```

Let the corresponding simple-minded mutation be `X'=X V`.  Koenig--Yang's
correspondence commutes with mutation; see the same source, lines
2111--2265 and 2515--2583.  Hom-duality for the mutated pair says

```text
U^T V=I,
```

so

```text
V=U^(-T),       det V=-1.                             (6)
```

Finally,

```text
M'=M U=X C U=X' V^(-1) C U,
```

and hence

```text
C'=U^T C U.                                           (7)
```

Equations (5)--(7) prove (1).  The right-mutation calculation is identical.
On determinant lines,

```text
omega_(M')=-omega_M,       omega_(X')=-omega_X.
```

The ratio `det C` is therefore a mutation-invariant section of the quotient
of two parallel orientation local systems.  Choosing an orientation at one
vertex or proving exchange-graph connectivity only transports an arbitrary
choice.

## Exact symmetry tests

### Semisimple paired mutation

For

```text
D=D^b(Vect(k)^2),       M=X=(k e_1,k e_2),
```

mutation at the first orthogonal summand replaces both matched objects by
their shifts.  Thus

```text
U=V=diag(-1,1),       C'=U^T I U=I.
```

This is an actual paired bounded-heart/silting mutation which reverses each
individual orientation line.  Swapping the two semisimple factors is also a
duality-preserving symmetric-monoidal equivalence of determinant `-1`.
Therefore neither basis admits a functorial absolute orientation; only the
relative sign is meaningful.

### A negative ordinary heart without smoothness

Let `B` be the radical-square-zero algebra on two vertices with one loop at
vertex `1`, three loops at vertex `2`, and three arrows in each direction.
Then

```text
C(B)=[[2,3],
      [3,4]],       det C(B)=-1.                       (8)
```

Its standard finite-length heart has projective covers, matched simples,
Hom-duality, nonnegative Cartan entries, and a unimodular Cartan map.
Nevertheless `B` has infinite global dimension: the loop makes `S_1` a
direct summand of its first syzygy.  Thus the ordinary heart axioms do not
orient (8); finite global dimension is load-bearing.

### Happel's algebra

For Happel's global-dimension-three algebra,

```text
C_H=[[2,1],
     [3,2]].
```

The triangle

```text
P_2 -> P_1 -> X -> P_2[1]
```

gives the silting, non-tilting object `P_1 direct-sum X`; see
`references/items/arxiv/1903.02849v4/source/`
`proper-connective-dgas_-_journal_revision_2.tex`, lines 1165--1190.  Its
basis change is

```text
U_H=[[1, 1],
     [0,-1]],
```

and (7) gives

```text
U_H^T C_H U_H=
 [[ 2,1],
  [-1,0]],       determinant 1.                        (9)
```

The negative entry in (9) is legal because the mutated silting object is
not the projective generator of its matched heart.  Passing through the
full silting graph preserves the determinant but loses ordinary Cartan
positivity.  The same source records that this perfect category has no
exceptional objects, excluding a universal exceptional-reduction endpoint.

### Smooth proper DG and formal negative tests

Orlov's generalized Green construction realizes every matrix in
`SL_n(Z)` as the Euler matrix of a finite-dimensional split smooth proper
connective DG algebra with semisimple `H^0`; see
`references/items/arxiv/2305.19799v2/source/arxiv-source.tex`, lines
1809--1871.  The DG projectives and semisimple objects form paired
silting/simple-minded bases, but the DG projectives do not lie in the
semisimple heart as its projective covers.  This fills the positive
determinant component without producing an orientation mechanism.

Claim 12's determinant-negative formal model satisfies all lattice,
Hom-duality, and mutation identities, but its augmentation simples are not
perfect and its completed cobar has infinite-dimensional degree-zero
cohomology.  It does not give a smooth proper category with the common
ordinary heart.  Together with (8), these tests isolate the two strict
ordinary-algebra hypotheses rather than proving a sign theorem.

## Why stability and duality do not restore the sign

A simple mutation changes integral central-charge coordinates by the matrix
`V` of determinant `-1`.  Complex orientation cannot detect this sign:

```text
det_R(V)=|det_C(V)|^2=1.
```

Wall crossing and chamber connectivity therefore transport the same paired
orientation local systems.  A general algebra also has duality only after
passing to its opposite; the block comparison `diag(C,C^T)` has determinant
`(det C)^2=1`.  Serre and Grothendieck--Witt refinements similarly pair or
square the two sides.

## Exact surviving statement

The strongest strict categorical formulation left by this audit is:

> Let a smooth proper algebraic category have a bounded finite-length
> t-structure and a matched bounded co-t structure.  Suppose the coheart
> generators lie in the t-heart as the indecomposable projective covers of
> the matched simples, and the realization of the bounded derived category
> of the heart is an equivalence.  Then their transition determinant is
> `+1`.

The heart is modules over the finite-dimensional algebra obtained from its
projective generator, and smooth realization is equivalent to finite global
dimension in this setting.  Conversely, every split finite-dimensional
finite-global-dimension algebra supplies this configuration.  The strict
statement is therefore an equivalent categorical form of the Cartan
determinant conjecture, not a reduction.

The exact matrix tests are reproduced by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  simple-minded-silting-orientation/verify_orientation.py
```

## Canonical implications

- Claim 25 records paired-mutation congruence and its orientation
  consequence.
- Silting-exchange connectivity, co-t/weight bases, and stability chambers
  are removed from the live opportunity list unless supplied with new
  multiplication-sensitive normalization data.
- Tilting mutation remains useful for transporting a sign from an
  independently oriented ordinary endpoint, but no universal endpoint is
  known.
