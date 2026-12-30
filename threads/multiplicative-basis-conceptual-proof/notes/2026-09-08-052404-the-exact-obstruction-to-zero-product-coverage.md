Date: 2026-09-08T05:27:58+09:00
Agent: Codex; partial-derivation group and bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the vanishing required for the full theorem remains open

# The exact obstruction to zero-product coverage

## 1. A group defined by surviving products

Let A_R=R P be the fixed categorical companion over R=Z_2, and
write F=F2. Fix a positive primitive character chi in the integer
ray-weight lattice. Products are composed left to right. A nonidentity
ray r is shiftable if there is a ray r^+ with the same endpoints
and character ell(r)+chi. Such a ray is unique. The endpoint-chain
theorem and primitivity identify it with one first endpoint action.

Define the finitely presented abelian group G_chi as follows. There
is a generator [r] for every shiftable nonidentity ray. For every
nonzero product rs=t with shiftable t impose

```text
[t] = epsilon_L [r] + epsilon_R [s],                 (1)
```

where epsilon_L is one if r is shiftable and r^+s=t^+,
and zero otherwise. Define epsilon_R by rs^+=t^+. An absent
generator contributes zero. Identity factors impose only tautologies
and are omitted. If t is not shiftable, every possible shifted
input product is zero, so that pair imposes no equation.

A vertex-normalized weight-chi cochain has the form D(r)=d_r r^+,
with value zero on unshiftable rays and on identities. Consequently
the cochains satisfying Leibniz on nonzero ray products are exactly

```text
Hom(G_chi,R), or Hom(G_chi,F), respectively.          (2)
```

Let V=G_chi/2G_chi. Define two subspaces of V:

* K is spanned by [r]+[s] for active zero pairs (r,s) of
  character chi: rs=0 and r q_y s is their nonzero stem,
  with c_y=chi.
* T is the image in V of the full 2-primary torsion subgroup
  of G_chi.

The full subgroup in the definition of T matters. For example,
the subgroup of elements of order at most two in Z/4 has zero
image modulo two, whereas the full 2-primary torsion has nonzero image.

Let U_chi denote the image in HH^2(A_F)_chi of the indicator
cocycles of active zero-pair classes constructed in
[the affine-family theorem](2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md).
There is an exact sequence of F-vector spaces

```text
0 -> U_chi -> HH^2(A_F)_chi
  -> Hom_F(T/(T intersect K),F) -> 0.                (3)
```

Thus the explicit normed families cover this cohomology space if and
only if T is contained in K. On a residual character, the
last space has dimension at most one. The criterion does not
assert the containment; proving it for every residual character remains
a sufficient completion of the full basis theorem.

## 2. The equations on zero pairs

The [first-insertion theorem](2026-09-08-044232-two-local-diagrams-bound-opposite-endpoint-controls.md),
Section 5, says that an active zero pair consists of whole
Hom generators and has exactly one surviving middle insertion, of
exponent one. For a weight-chi cochain, a shifted factor is a
first action at one of its endpoints. On a zero pair, an
outside shift still gives zero: q_x(rs)=0 or (rs)q_z=0.
The only possible surviving terms are the equal middle insertions

```text
D(r)s=d_r r q_y s,       r D(s)=d_s r q_y s.         (4)
```

They are available exactly for active pairs with c_y=chi. Both
shiftable inputs exist in this case. Since D(rs)=0, the extra
ordinary derivation equation is precisely d_r+d_s=0. Every other
zero pair imposes no equation. It follows that the actual normalized
derivations over F are

```text
Der_F(A_F)_chi = Hom_F(V/K,F).                       (5)
```

The structure theorem for finitely generated abelian groups shows
that reductions of Hom(G_chi,R) are exactly the functionals on V
annihilating T. Free summands admit arbitrary lifts. Odd torsion has
zero reduction, and every 2-primary torsion summand is killed by
every homomorphism to the torsion-free R.

Therefore an actual derivation over F has a partial integral lift
if and only if its functional in (5) annihilates T. Restriction
of these functionals gives a surjection

```text
Der_F(A_F)_chi -> Hom_F(T/(T intersect K),F).         (6)
```

Surjectivity follows by extending a functional from the image of T
in V/K to all of that finite-dimensional vector space. In particular
all actual derivations admit partial integral lifts exactly when T⊂K.
Absence of 2-torsion in G_chi would be sufficient, but is stronger
than the condition needed here.

## 3. Passing from derivations to ordinary cohomology

The [integral obstruction theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md)
gives a surjective Bockstein

```text
beta: Der_F(A_F)_chi -> HH^2(A_R)_chi,
beta(Dbar)=[dD/2],                                  (7)
```

where D is any integral normalized homogeneous lift. It also gives
2 HH^2(A_R)_chi=0 and identifies this group by reduction with
HH^2(A_F)_chi. If chi is not residual, both groups are zero.

The kernel of beta is exactly the reductions of actual integral
derivations. Indeed beta(Dbar)=0 means dD/2=dh for an integral
cochain h, so D−2h is an actual derivation lifting Dbar. Conversely
an actual integral lift has zero defect. Cochains can be kept
vertex-normalized and homogeneous: the split vertex algebra permits
normalization, and the differential preserves the fine weight.

Actual integral derivations are partial integral derivations, so (6)
kills ker beta. It descends to the surjection on the right in
(3). We identify its kernel.

Suppose the image of a cohomology class under (3) is zero. Choose
Dbar mapping to it under beta. Equation (6) is zero, so Dbar
admits a partial integral lift D. Then mu=dD/2 is an integral
ordinary cocycle, zero on every nonzero ray product. Equations (4)
show that on zero pairs it takes values only in their stems.
The affine-family theorem identifies every such integral cocycle with
an integral combination of class indicators. Thus the given class
belongs to U_chi.

Conversely, choose an integral indicator combination mu whose reduction
represents a class in U_chi. The exponent-two conclusion gives
2[mu]=0, hence an integral normalized weight-chi cochain D with

```text
dD=2 mu.                                            (8)
```

Since mu is zero on nonzero ray products, D is a partial
integral derivation. Its reduction is an actual derivation and its
Bockstein is [mu]. Equation (6) therefore vanishes on this class.
This proves (3).

In particular, finding a partial lift for enough Bocksteins to cover
cohomology is equivalent here to partial liftability for every actual
derivation. Their difference lies in ker beta and already has an
actual integral lift. No choice of Bockstein preimage changes the
obstruction in (3).

## 4. A closed subcase: monomial companions

Suppose P has an ordinary-arrow presentation with only monomial zero
relations, so every nonzero ray has a unique surviving arrow path.
Assign arbitrary integral homogeneous successor coefficients to the
shiftable arrows. On a surviving path p, define D(p) by the
Leibniz sum over its arrow occurrences, multiplying each substituted
path in A_R. There is no ambiguity between different surviving
paths. Concatenation partitions the sum into its two factors, so
D satisfies every nonzero-product Leibniz equation.

Here is an integral inverse proving freeness of the abelian presentation
itself. Let E be free abelian on the shiftable ordinary arrows.
Send [r] to the sum in E over the occurrences in its unique
path whose successor substitution survives. Concatenation shows that this
respects (1). The inclusion of arrow generators E→G_chi is inverse:
one composite is the identity on arrows, and induction on path
length using (1) proves the other composite is the identity.
Thus G_chi is free abelian on those arrows, not merely free
after tensoring with R. In particular T=0 and (3) gives
U_chi=HH^2(A_F)_chi.

For a characteristic-two algebra whose categorical companion has this
monomial presentation, the affine-family theorem therefore constructs a
normed basis for every marking of its fixed graded module category.
The binary-form classification transports the appropriate basis to the
given algebra. Primitive identities, the ray transversal, ordinary radical
adaptation, and the original nonbasic matrix sizes follow exactly as
in that theorem. This is a closed subcase, not a reduction of
arbitrary companions to monomial ones.

## 5. What endpoint transfer does and does not supply

There is a useful consequence of the opposite-control bound. Suppose
rs and r q_y s are both nonzero. The whole Homs containing
r,s cannot both be generated only at y: their entire span
would be a single endpoint-socle line, whereas these two products
have distinct categorical degrees. Hence one of the whole Homs is
generated at its outside endpoint. Its middle q_y action then
transfers to an outside power. If c_y=chi is primitive, equality
of weights makes that power exactly one. Thus

```text
r q_y s=q_x(rs) or (rs)q_z.                         (9)
```

This does not identify all masks in (1). For example, a nonzero
contour fg=hk=t could have f^+g=t^+, fg^+=0, and
h^+k=hk^+=t^+. Its row is d_f=d_h+d_k, whereas an ordinary
scalar-weight contour would retain d_g. This describes the unresolved
kind of row; no such entire obstruction configuration is claimed
to have been realized in a companion.

Ordinary first-homology freeness is insufficient to remove a relative
torsion obstruction. As a topological example, a Möbius band retracts
onto a circle, but its boundary circle maps to twice the generator
of H_1. The long exact sequence of the pair therefore gives
H^2(X,∂X;Z)=Z/2 although H_1(X;Z) is free. Likewise a free
deck group can act by −1 on a free rank-one coefficient group,
with coinvariants Z/2. These are warnings about proposed inference
steps, not representations of G_chi or counterexamples to T⊂K.

## 6. Audit and canonical consequence

The independent auditor first formulated G_chi and the criterion for
partial lifting in scratch. The lead identified the exact cohomological
quotient (3); the auditor checked the Bockstein kernel, the use of
the full 2-primary torsion subgroup, functional-extension surjectivity,
and both inclusions identifying its kernel with U_chi. An exact-text
audit passed, including absence of extra relations at unshiftable outputs
and transfer (9). Its requested explicit path-sum inverse is included
in Section 4 to prove freeness over Z, rather than infer it
only from R-valued lifting. No computation or new external theorem is used.

The missing coverage is now measured by an explicit finite-dimensional
quotient of a finitely presented abelian group. Its vanishing for
every actual residual character is open. The full normed-basis goal
remains open; (3) is an exact reformulation and the monomial assertion
is a subcase, not a resolution of that goal.
