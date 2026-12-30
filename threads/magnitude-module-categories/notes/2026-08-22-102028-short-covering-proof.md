# A two-lemma covering proof of the magnitude conjecture

Date: 2026-08-22T10:33:21+09:00
Agent: Codex (GPT-5.6)

## Result and proof architecture

Let `A=kQ/I` be a representation-finite bound path algebra over an
algebraically closed field, and let `n=rank(A)`. Then

```text
chi(A-mod) >= n,
```

with equality if and only if `A` is special biserial.

The proof has three ingredients.

1. Deleting one simple from a representation-directed algebra has
   nonnegative cost.  The cost is the sum of the intrinsic width of its
   composition hammock and a boundary-repair term.
2. The universal mesh cover is directed.  Residual finiteness transfers the
   directed deletion inequality to the standard form of any
   representation-finite algebra by averaging finitely many local deletion
   costs.
3. Equality makes every lifted simple hammock thin.  Therefore every
   indecomposable module in the universal cover is multiplicity-free, which
   forces the original algebra to be special biserial.

The point of this note is to keep those three ideas visible.  In particular,
the several boundary claims in the discovery record are consolidated into
Lemma 1, and the covering argument is stated through finite locality rather
than an artificial numerical radius.

Put

```text
S(A)=chi(A-mod)-rank(A).
```

If the Auslander--Reiten quiver has `N` vertices, `A_1` arrows and `E`
meshes, then `E=N-rank(A)` and the source paper's formula gives

```text
S(A)=2E-A_1.                                             (1)
```

## The proof, assuming two lemmas

We use the following two statements, proved below.

**Directed deletion.**  If `D` is representation-directed, `e` is
primitive, and `H_e` is the simple composition hammock, then

```text
S(D)-S(D/DeD)=epsilon(H_e)+c_e-r_e,
epsilon(H_e)>=0,                  c_e>=r_e.               (D)
```

Here `c_e,r_e` are the new arrows and meshes created by the quotient.
Moreover, `epsilon(H_e)=0` exactly when the simple composition multiplicity
is one throughout `H_e`.

**Finite-local covering average.**  If `Abar` is standard and
representation-finite and `e` is primitive, there are finite
representation-directed algebras `D_j`, primitive `e_j`, and `m>0` such
that

```text
S(Abar)-S(Abar/Abar e Abar)
  = (1/m) sum_j (S(D_j)-S(D_j/D_j e_j D_j)).             (C)
```

Now argue by induction on the rank, starting from the zero algebra.  It is
enough to treat a connected algebra `A`.  Its standard form `Abar` has the
same Auslander--Reiten translation quiver, hence the same rank, surplus, and
maximum `beta` of nonprojective middle summands.  For any primitive `e`, put
`B=Abar/Abar e Abar`.  Statements (D) and (C), followed by induction, give

```text
S(A)=S(Abar)>=S(B)>=0.
```

Suppose equality holds.  Then `S(B)=0` and every summand in (C) is zero.
For the first lift `x` of `e`, (D) forces
`epsilon(H_x)=0`; hence every indecomposable universal-cover module
containing the simple at `x` has multiplicity one at `x` (the finite window
in (C) contains the entire finite hammock `H_x`).  The idempotent and its
lift were arbitrary, so every indecomposable module in the universal cover
is multiplicity-free.

Every finite convex subcategory of the universal cover therefore has only
multiplicity-free indecomposables, and is biserial by
Pogorzały--Skowroński, Proposition 1, hence special biserial in finite type.
Each lifted almost-split mesh, together with the finite factorization
neighbourhood that keeps it almost split and preserves the projectivity flags
of its terms, lies in such a subcategory.  It consequently has at most two
nonprojective middle summands.  Covering preserves arrow multiplicities, so
`beta(A)<=2`; the
Skowroński--Waschbüsch criterion quoted as Proposition `lem:WW`(i) in the
source paper makes `A` special biserial.  The converse is the source paper's
Theorem `thm:SpecialBiserial`.  This proves the theorem.

## Proof of the directed-deletion lemma

Passing to the opposite algebra changes none of the relevant counts, so use
right modules.  Let `D` be representation-directed and
representation-finite, let `E(a)` be simple, and put

```text
B=D/De_aD.
```

Let `H=H_a` be the full composition hammock of the indecomposables containing
`E(a)`, and let `c_a,r_a` count, with multiplicity, the new arrows and new
meshes in `B-mod`.  We prove (D).

### The count and the intrinsic term

Put

```text
Q=(D-mod)/[B-mod],               phi=1-theta+tau,
d_X=[X:E(a)].
```

This is a finite strict tau-category.  Iyama's radical-layer recurrence
reconstructs its Hom matrix as `phi^(-1)`, while `d=Q(P(a),-)` is its
faithful additive function.  The von Hohne root estimate gives value one on
the projective and injective tau-boundary.

The following elementary consequence of Iyama IV replaces the hammock
length theorem.  If `N_H,A_H,p_H` are the numbers of objects, arrows, and
tau-projectives of `Q`, and `L` is its source-to-sink length, then

```text
A_H=2N_H-L-2,                L>=p_H-1.                   (4)
```

For the first identity, the bipartite graph between two consecutive levels
is a tree.  This follows inductively from the mesh translation: remove the
injective boundary leaves, translate the remaining tree, and attach the
projective boundary leaves.  For the inequality, Iyama's `mod_sp`
realization identifies the `p_H-1` non-source projective boundary objects
with the incidence category of a finite poset `T`.  A linear extension of
`T` gives a nonzero radical chain of length `|T|=p_H-1` from the source to
the sink.

If some `d_X>1`, the poset has width at least three: two chains give two
simultaneously split filtrations and hence only one-dimensional
indecomposables.  Three incomparable elements give one extra radical step
through the standard three-line configuration in `k^2`.  Consequently
equality in (4) holds exactly when `d` is identically one.  Thus

```text
epsilon(H):=2N_H-A_H-p_H-1=L-(p_H-1)>=0.                (5)
```

Let `x_a` be the number of Auslander--Reiten arrows crossing between `H`
and its complement.  Deleting `E(a)` removes `N_H` vertices, changes the
number of meshes by `N_H-1`, and changes the number of arrows by
`A_H+x_a-c_a`.  Therefore (1) gives

```text
S(D)-S(B)=epsilon(H)+(p_H-1+c_a-x_a).                   (6)
```

The internal meshes of `H` are its `N_H-p_H` nonprojective vertices.  An
entering arrow `M->Y` is assigned to the mesh from `M` to `tau_D^-(M)`;
thinness at the projective hammock boundary makes this a bijection onto the
meshes starting outside and ending in `H`.  Dually, leaving arrows biject
with meshes starting in `H` and ending outside.  Counting the remaining old
meshes in `D-mod` and all meshes in `B-mod` gives

```text
r_a=x_a-(p_H-1).                                        (7)
```

Equations (6)--(7) prove the identity in (D).  Conceptually, `p_H-1` is the number of free
boundary slots of the hammock; every boundary crossing beyond those slots
is a new quotient mesh.

### Boundary compensation

It remains to explain why every new quotient mesh can be assigned a distinct
new quotient arrow.  We use the two adjoints to `B-mod -> D-mod`: the
maximal `B`-quotient `L(-)` and maximal `B`-submodule `R(-)`.  Iyama's
rejective-subcategory formula says that applying these adjoints to an
ambient source or sink map gives the minimal relative map; equivalently,
the relative source complex is the adjoint image of the ambient source
complex in the split Grothendieck group.  Hence a new `B`-mesh

```text
0 -> M -> U -> N -> 0                                   (8)
```

has two boundary markers

```text
p=tau_D^-(M),                  q=tau_D(N)                (9)
```

in `H`, with `N=L(p)` and `M=R(q)`.  The marker `p` is projective in `H`
and `q` is injective in `H`.

Iyama's `mod_sp` realization identifies `Q` with the subspace
representations of a finite poset.  If `p` and `q` are paired boundary
objects, then `p` evaluates one subspace and `q` corepresents the
corresponding quotient.  Since `E(a)` has one-dimensional total space,

```text
Hom_D(p,E(a)) != 0        iff        Hom_D(E(a),q) = 0.    (10)
```

Call the mesh *plus* when the left side is nonzero and *minus* otherwise.
We prove the required arrow statement directly from the rejection
resolution.

Assume first that the mesh is plus.  Write the ambient almost-split sequence
ending at `N` as

```text
0 -> q -> V_0 direct-sum Y -> N -> 0,                    (11)
```

where `V_0` is a `B`-module and `Y` is the unique middle summand containing
`E(a)`; additivity gives `[Y:E(a)]=1`.  The right rejection adjoint

```text
R(X)={x in X | xDe_aD=0}
```

turns the ambient sink map into the minimal `B`-sink map.  Thus every
indecomposable summand of `R(Y)` contributes a new irreducible arrow ending
at `N`.

By (10), `Hom_D(E(a),q)=0`.  Applying `Hom_D(E(a),-)` to (11) gives
`Hom_D(E(a),Y)=0`.  Put `R=R(Y)` and `T=Y/R`.  Then `R` is nonzero because
the nonzero socle of `Y` contains no copy of `E(a)` and hence lies in
`B-mod`.  Also `T` is nonzero and has no nonzero `B`-submodule: the inverse
image of such a submodule would be an extension of two `B`-modules and
would contradict the maximality of `R`.  Therefore `E(a)` occurs in
`soc T`, and the connecting map for `0->R->Y->T->0` is injective:

```text
0 != Hom_D(E(a),T) -> Ext_D^1(E(a),R).                   (12)
```

Some indecomposable summand `Z` of `R` has nonzero `Ext_D^1(E(a),Z)`.
It supplies a new arrow `Z->N`, and Auslander--Reiten duality gives

```text
D Ext_D^1(E(a),Z)
   = stable-Hom_D(tau_D^-(Z),E(a)) != 0.                 (13)
```

Hence the projective boundary marker `tau_D^-(Z)` is itself plus.  This is
the side-preservation statement, obtained from one connecting map rather
than a canonical hammock decomposition.

If the original mesh is minus, (10) gives `Hom_D(E(a),q)!=0`.  Apply the
plus argument to the dual mesh over `D^op`; its projective marker is `Dq`.
Dualizing the resulting new incoming arrow gives a new arrow

```text
M -> Z'.                                                 (14)
```

Distinct plus meshes have distinct targets, and distinct minus meshes have
distinct sources.  Moreover, the source of the selected arrow for a plus
mesh has a plus marker by (13), whereas the selected arrow for a minus mesh
starts at `M`, whose marker `p` is minus.  The relative source construction
gives a unique marker to the source of a new arrow, so the two collections
are disjoint.  They define an injection

```text
{new B-meshes} -> {new B-arrows}.
```

Consequently `c_a>=r_a`, completing the proof of Lemma 1.

The full connecting-map argument, including the extension-closure check and
its relation to Iyama's radical-layer proof, is recorded in
[`2026-08-22-143723-iyama-ext-boundary-injection.md`](2026-08-22-143723-iyama-ext-boundary-injection.md).
The Iyama inputs are the minimal rejection resolution of II, Lemma 6.3.1,
the resulting Nakayama pair in Remark 6.3.3, and the `mod_sp` realization in
IV.  Neither Ringel--Vossieck hammock theory, Scheuer's canonical
decomposition, nor the one-point-extension formula is used.

## Proof of the finite-local covering-average lemma

Let `Abar` be connected, standard and representation-finite, and let `e` be
primitive.  We prove (C).

### Proof

Write `C` for the universal mesh cover of `Abar` and `G` for its fundamental
group.  Bongartz--Gabriel and Bretscher--Gabriel give

```text
Abar=C/G;
```

`C` is locally representation-finite, its Auslander--Reiten quiver is the
universal cover of the Auslander--Reiten quiver of `Abar`, and that quiver
has a height function strictly increasing along arrows.  Thus `C-mod` is
directed.  The group `G` is free and therefore residually finite.

The only locality fact needed is finite deletion control.  For an object
`x`, the indecomposables nonzero at `x` form a finite set `H_x`.  Starting
with `H_x`, take three successive two-sided Hom-neighbourhoods.  Each is
finite: a module mapping to or from a fixed finite set is nonzero at an
object in the finite union of its supports, and local representation-
finiteness leaves only finitely many such indecomposables.

All changed ambient source/sink terms lie in the first neighbourhood.
Indecomposable summands created by the rejection adjoints lie in the second,
because they have a nonzero inclusion or quotient map to one of those terms.
Every possible middle object of a factorization between affected maps lies
in the third.  Thus this finite package determines all changed vertices,
arrows, meshes, and projectivity flags.  Its supports lie in a finite convex
object subcategory `D` of `C`, and the local change is exactly

```text
S(D)-S(D/De_xD).                                        (L)
```

The same package works in every intermediate quotient obtained by killing
other object orbits.  Its module category is a full exact subcategory of
`C-mod`, so earlier deletions only remove members of the package or change
which adjoint summands occur; they introduce no module outside its third
Hom-neighbourhood.

Choose a lift `x` of `e`.  Residual finiteness gives a finite-index normal
subgroup `N<=G` such that distinct `N`-translates of all neighbourhoods just
described are disjoint and have no morphisms between their required Hom
closures.  Put `m=[G:N]` and enumerate the `m` lifts of `e` in `C/N`.  Delete
them successively.  At the `j`-th step, finite locality identifies the
change with (L) for a finite convex subcategory `D_j` of the corresponding
directed quotient of `C`.  Hence every `D_j` is representation-directed.

```text
C/N  -------- delete the m lifts of e -------->  (C/(Gx))/N
 |                                                   |
 | degree m                                          | degree m
 v                                                   v
Abar ---------------- delete e ------------------> Abar/Abar e Abar
```

Finally, the local density

```text
s(v)=2*[v is nonprojective]-indeg(v)
```

satisfies `S=sum_v s(v)`.  Gabriel's covering theorem preserves
almost-split sequences and arrow multiplicities, so counts in `C/N` and in
the quotient after all `m` deletions are `m` times the corresponding counts
in `C/G` and `C/(Gx)/G`.  Telescoping the `m` local changes and dividing by
`m` gives (C).

The finite-control proof, including the factorization guard and uniformity
under earlier orbit deletions, is written out in
[`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md).

The covering inputs are Bongartz--Gabriel, Proposition 1.6 and Theorem 2.9
(the height function and realization of the universal translation-quiver
cover; derivatives lines 478--502 and 1394--1408), Bretscher--Gabriel 3.1
(standard form and the same Auslander--Reiten quiver; derivative lines
892--899 and 944--960), Gabriel 3.6--3.7 (push-down preserves almost-split
sequences and the Auslander--Reiten-quiver quotient; derivative lines
902--1120 and 1184--1247), and Bretscher--Gabriel Lemma 2.7 (finite convex
enlargement; lines 711--737).

## Scope guards and conceptual audit

- The covering argument proves primitive-deletion monotonicity for the
  **standard form**.  It does not claim that a nonstandard characteristic-two
  presentation and its primitive quotient are covered by the same orbit.
  The standard-form comparison in the main proof is exactly what induction
  and the equality argument require.
- No canonical hammock-side decomposition is used.  The complementary
  Nakayama evaluations (10) and the connecting map (12) replace it.
- The role of residual finiteness is only to separate a finite neighbourhood
  controlling one deletion.  No asserted universal numerical radius is used.
- The directed proof is most naturally read as

  ```text
  deletion cost = hammock width + boundary repair.
  ```

  Iyama's thin-peak realization makes the first term nonnegative; the
  rejection resolution and one `Ext^1` connecting map inject new quotient
  meshes into new quotient arrows and make the second term nonnegative.

## Canonical implications

- Claim 21 remains `proved/agent`, now with this note as its shortest complete
  proof record.
- Claims 3, 5, 9 and 20 remain useful audited components, but the main
  proof can cite Lemmas 1--2 here rather than replay their discovery order.
- The owner-check focus is reduced to the compact boundary-compensation
  paragraph in Lemma 1 and the finite-locality paragraph in Lemma 2.
