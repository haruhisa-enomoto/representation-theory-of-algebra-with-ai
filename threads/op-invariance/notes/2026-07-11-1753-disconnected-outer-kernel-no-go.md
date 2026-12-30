Date: 2026-07-11 17:53 JST
Agent: codex
Type: proof

# Disconnected outer automorphisms: two connected-kernel theorems and the torsion wall

## Outcome

This is the DISCONNECTED OUTER / NON-DIAGRAM COMPONENT route of the approved
OP campaign.  It does not run another fold census.  The route closes the
non-diagram Galois possibility in two substantial finite-type classes.

1. If `B=kQ/I` is split basic, representation-finite, and monomial, then the
   kernel of

   ```text
   Aut(B) -> Sym(Q_0)
   ```

   is connected.  More precisely, after fixing the primitive idempotents, the
   automorphism group is an arrow-scaling torus times a connected unipotent
   path-substitution group.  Consequently

   ```text
   pi_0 Aut(B) = Aut_diag(Q,I).                       (0.1)
   ```

   This includes every representation-finite string algebra.
2. The same connected-kernel conclusion holds for every triangular schurian
   representation-finite algebra.  Here there is no path-substitution group;
   the vertex-fixing group is diagonal.  Its possible finite components are
   exactly torsion characters of the integral first homology of the schurian
   category, and Bretscher--Gabriel's freeness theorem excludes that torsion in
   finite representation type.
3. Over finite fields, the monomial exact sequence is split and Lang--Steinberg
   kills the connected factor in every twisted component.  Hence every Galois
   form in this class is cohomologous to a literal bound-quiver diagram form.

The torsion danger is real outside the hypotheses.  A five-vertex binomial
double-bypass algebra below has a genuine vertex-fixing `mu_2` component in
odd characteristic.  It also has a hereditary affine `A~_2` quotient, so it is
representation-infinite.  Thus there is no finite-type non-diagram action to
feed into the descent engine on this route.

## 1. General component reduction

Let `k` be algebraically closed and let `B` be split basic and
representation-finite.  Write `J=rad B`.  The arrow-space obstruction from
`2026-07-11-1723-arrow-space-relation-mixing-no-go.md` gives

```text
dim_k e_j(J/J^2)e_i <= 1                              (1.1)
```

for every ordered pair `(i,j)`.

The group `Aut(B)` acts on the isomorphism classes of simple modules, hence on
`Q_0`.  Put

```text
K = ker(Aut(B) -> Sym(Q_0)).                          (1.2)
```

Two elementary facts reduce the connectedness of `K` to automorphisms fixing
the primitive idempotents pointwise.

- `Inn(B)` is connected.  Indeed, `B^x` maps onto
  `(B/J)^x=(G_m)^{Q_0}` with connected kernel `1+J`, and `Inn(B)` is its
  algebraic-group image.
- If `phi in K`, then the ordered primitive systems `(phi(e_i))` and `(e_i)`
  are conjugate by a unit.  Thus, after an inner conjugacy, `phi(e_i)=e_i` for
  every `i`.

If

```text
H={phi in Aut(B): phi(e_i)=e_i for all i},            (1.3)
```

then `K=Inn(B)H`.  Therefore it is enough to prove that `H` is connected.

## 2. The monomial contraction theorem

### Theorem 2.1

Let `B=kQ/I` be a split basic representation-finite monomial algebra over an
algebraically closed field.  Then

```text
H = U semidirect T_Q,
T_Q = (G_m)^{Q_1},                                   (2.1)
```

where `U` is connected and unipotent.  In particular `K` is connected, and

```text
1 -> K -> Aut(B) -> Aut_diag(Q,I) -> 1               (2.2)
```

is a split exact sequence.  Hence (0.1) holds in every characteristic.

### Proof

By (1.1), there is at most one arrow with each ordered pair of endpoints.  If
`phi in H`, then for each arrow `a`

```text
phi(a)=lambda_a a
       + sum_{p parallel a, length(p)>=2} c_(a,p) p,
lambda_a != 0.                                       (2.3)
```

The map taking `phi` to `(lambda_a)` is a split morphism

```text
H -> T_Q.                                             (2.4)
```

It is onto because every arrow scaling preserves a monomial ideal.  Its kernel
`U` acts upper unitriangularly in a path-length basis, hence is unipotent.

The point that also settles positive characteristic is that `U` is connected,
not merely unipotent.  For `t!=0`, let

```text
delta_t(e_i)=e_i,       delta_t(a)=t a.
```

The monomial ideal is path-length homogeneous, so `delta_t` is an
automorphism.  Conjugating (2.3) gives

```text
delta_t phi delta_t^(-1)(a)
 =lambda_a a + sum_p c_(a,p)t^(length(p)-1)p.         (2.5)
```

Formula (2.5) extends regularly to `t=0`; its value there is the diagonal
automorphism `a |-> lambda_a a`.  Thus every point of `H` lies on an affine
line inside `H` meeting the connected torus `T_Q`.  If `phi in U`, the same
line ends at the identity and stays inside `U`.  Hence both `H` and `U` are
connected.

Section 1 now makes `K` connected.  The permutation induced by an arbitrary
automorphism preserves the monomial zero paths: this follows by passing to the
path-length associated graded algebra.  Conversely, every permutation of the
bound quiver preserving the monomial ideal lifts by sending each arrow to the
corresponding arrow.  These lifts split (2.2). ∎

### Corollary 2.2 (representation-finite string algebras)

For a representation-finite string algebra, every disconnected automorphism
component contains a literal permutation of its bound string quiver.  An
automorphism fixing the string diagram, including any allowed higher-path
substitution, lies in `Aut(B)^0` and therefore fixes every indecomposable
isomorphism class.

## 3. Finite-field forms are diagram forms in the monomial class

### Theorem 3.1

Let `B_0` be a split basic representation-finite monomial algebra over
`k=GF(q)`, let `E/k` be a finite extension with group `G`, and put
`B=E tensor_k B_0`.  If `Delta=Aut_diag(Q,I)`, then the split sequence (2.2)
induces a bijection of nonabelian cohomology sets

```text
H^1(G,Aut_E(B))  ->  H^1(G,Delta).                   (3.1)
```

Consequently every semilinear Galois action on `B` is conjugate to a pure
diagram action.

### Proof

The section `Delta -> Aut(B)` gives surjectivity.  Fix a diagram cocycle
`d`.  Its fiber is the first cohomology of the connected kernel `K` twisted by
`d`.  The twist is again a connected algebraic group over the finite fixed
field.  Lang--Steinberg gives trivial first cohomology for it, so the fiber is
a singleton. ∎

For a cyclic extension this has a concrete formulation.  If the semilinear
generator is

```text
cF = u d F,        u in K,
```

then twisted Lang supplies `h in K` with

```text
h(cF)h^(-1)=dF.                                      (3.2)
```

Thus relation/path mixing in the connected kernel never creates a new finite
field form beyond a diagram fold in the monomial/string class.

## 4. The triangular schurian theorem and the torsion diagnostic

### Theorem 4.1

Let `B` be a split basic triangular schurian representation-finite algebra
over an algebraically closed field.  Then the simple-fixing kernel `K` in
(1.2) is connected.  Therefore

```text
pi_0 Aut(B) -> Sym(Q_0)                               (4.1)
```

is injective: every disconnected component induces a nontrivial actual
permutation of the Gabriel diagram.

### Proof

Schurian means `dim e_jBe_i<=1` for all `(i,j)`.  Hence an element of `H`
has no higher-path mixing at all: it scales each nonzero morphism line.  On
arrows it has the form `a |-> lambda_a a`.  For every pair of nonzero
parallel paths `p,q`, preservation of the relation hyperplane is precisely

```text
product_{a in p} lambda_a
 = product_{a in q} lambda_a.                        (4.2)
```

Thus `H` is the diagonalizable group of multiplicative closed one-cochains.
Because the quiver is triangular, `e_iBe_i=k`; hence an inner automorphism in
`H` is conjugation by a diagonal unit.  These inner diagonal automorphisms are
exactly the exact one-cochains, and

```text
H/(inner diagonal)
 = H^1(B,k^x)
 = Hom(H_1(B,Z),k^x).                                (4.3)
```

Bretscher--Gabriel prove that `H_1(B,Z)` is free abelian when `B` is locally
representation-finite with directed, interval-finite quiver.  In the finite
triangular case these hypotheses hold.  Therefore the right side of (4.3) is
a torus, as is the group of exact cochains.  Hence `H` is connected, and
Section 1 makes `K` connected. ∎

The exact published input checked here is O. Bretscher and P. Gabriel,
*The standard form of a representation-finite algebra*, Bull. Soc. Math.
France 111 (1983), 21--40.  Their closed-cochain/exact-cochain description is
in

```text
references/derived/text/bretscher-gabriel-standard-form-p10-18.txt
lines 79--92,
```

and their integral freeness theorem and finite-object proof are at lines
123--185.  The fundamental-group character formulation is also stated at
lines 338--354.  These statements match the directed, schurian,
representation-finite scope used above; the new automorphism-component
deduction is the argument of Theorem 4.1.

### Relation-lattice form of the obstruction

Write `v(p) in Z^{Q_1}` for the arrow-incidence vector of a path and let

```text
L=<v(p)-v(q): p,q are nonzero parallel paths>.        (4.4)
```

Equations (4.2) say that the diagonal group annihilates `L`.  After quotienting
by vertex coboundaries, its component group is the character group of the
torsion in `H_1(B,Z)`.  Equivalently, disconnected arrow scaling occurs
exactly when the contour lattice is not saturated.  Theorem 4.1 says that
this cannot happen in triangular schurian finite representation type.

This pinpoints why binomial relations were the only plausible escape from the
monomial contraction: equations among path weights can have a nonsaturated
integer exponent lattice even though every individual arrow space is
one-dimensional.

## 5. Torsion is real, but the minimal cage is representation-infinite

The following five-vertex algebra is the smallest direct parity mechanism
found in the structural search.  Its quiver is

```text
0 -a-> 1 -c-> 2 -d-> 3 -e-> 4,
0 -x----------------> 2,
2 -y----------------> 4,                             (5.1)
```

where the last two arrows are the two shortcuts, and its relations are

```text
x y   = a c d e,
x d e = a c y.                                       (5.2)
```

Let the scalings of `ac` and `de` be `A` and `D`.  A general vertex-fixing
automorphism must have

```text
x |-> u x+v ac,       ac |-> A ac,
y |-> p y+q de,       de |-> D de,                   (5.3)
```

with `u,p,A,D` nonzero.  Reducing the images of (5.2) modulo (5.2) gives

```text
up+vq=AD,       uq+vp=0,
vD=Aq,          uD=Ap.                               (5.4)
```

In characteristic different from two, (5.4) implies

```text
v=q=0,
u/A=p/D=epsilon,       epsilon^2=1.                  (5.5)
```

Thus the simple-fixing automorphism group really has two components.  The
nonidentity one contains the order-two non-diagram automorphism

```text
x |-> -x,       y |-> -y,                            (5.6)
```

fixing every vertex and every other arrow.  In relation-lattice coordinates,
if `r=lambda_x/lambda_(ac)` and
`s=lambda_y/lambda_(de)`, the two relations say

```text
rs=1,       r=s,
```

so `r^2=1`: this is exactly the nonsaturated index-two lattice generated by
`(1,1)` and `(1,-1)`.

These two components do not merge after allowing inner conjugacy.  An inner
automorphism which fixes every primitive idempotent is conjugation by a
diagonal unit (the quiver is acyclic), and such a conjugation has `r=s=1`.
Since the whole inner automorphism group is connected, the sign in (5.5) is
also the component invariant in the full simple-fixing kernel.

But (5.1)--(5.2) is not representation-finite.  Quotient by the idempotents
at vertices `3,4`.  Both relations disappear and the quotient is the
hereditary path algebra

```text
0 -> 1 -> 2,       0 -> 2,                           (5.7)
```

whose underlying graph is affine `A~_2`.  It is representation-infinite, and
therefore so is the original algebra.  Equivalently, its triangular Tits form
has the isotropic positive vector `(1,1,2,1,1)`.

There is also a clean schurian version of the same warning.  Let `P` be the
face poset of the six-vertex triangulation of the real projective plane.  Its
incidence algebra is triangular and schurian, and its order complex is the
barycentric subdivision of `RP^2`.  Hence

```text
H_1(P,Z)=Z/2,
```

so in odd characteristic its vertex-fixing outer scaling group contains
`Hom(Z/2,k^x)=mu_2`.  Bretscher--Gabriel's freeness theorem immediately
certifies that this incidence algebra cannot be representation-finite.  This
shows that the torsion obstruction is genuine rather than an artifact of the
five-vertex non-schurian presentation.

## 6. Exact campaign consequence

No representation-finite non-diagram component survived.

- For every representation-finite monomial algebra, hence every
  representation-finite string algebra, disconnected components are exactly
  bound-quiver diagram components, and all finite-field forms are diagram
  forms by (3.1).
- For every triangular schurian representation-finite algebra, even binomial
  contour relations cannot create a disconnected simple-fixing component.
- The first exact `mu_2` relation cage is already representation-infinite by
  the affine quotient (5.7); the schurian `RP^2` torsion model is excluded by
  integral homology freeness.

Therefore no action was sent to the committed Galois descent engine.  Doing so
would either repeat a diagram fold already covered by the campaign or use a
representation-infinite algebra outside OP.  The genuine residual scope is
non-monomial, non-schurian representation-finite algebras with oriented cycles;
any future candidate must exhibit a finite component of the simple-fixing
kernel that is not removed by the contraction or homology arguments above.

## Proposed ledger changes

1. Record Theorem 2.1 as `proved/agent`: for split basic
   representation-finite monomial algebras, the simple-fixing automorphism
   kernel is connected and `pi_0 Aut(B)` is exactly the bound-quiver diagram
   group.  This includes representation-finite string algebras.
2. Record Theorem 3.1 as `proved/agent`: finite-field Galois forms of these
   monomial algebras are classified by diagram cocycles; connected
   path-substitution cocycles are killed by twisted Lang--Steinberg.
3. Record Theorem 4.1 as `proved/agent`, with the checked
   Bretscher--Gabriel input: triangular schurian representation-finite
   algebras have connected simple-fixing kernel because their integral first
   homology is free.
4. Record the five-vertex parity cage only as a structural dead-end/correction:
   binomial relations can create a genuine non-diagram `mu_2` component, but
   the selected minimal cage is representation-infinite by its affine
   `A~_2` quotient.  Do not record it as OP computational evidence.
