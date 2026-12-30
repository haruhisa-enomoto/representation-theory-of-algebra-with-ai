Date: 2026-09-08T07:27:54+09:00
Agent: Codex; bounded independent proof audit by /root/audit_two_object_return
Status: proved/agent; the general characteristic-two basis theorem remains open

# Partial integral lifts with only local two-sided rays

## 1. Statement

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field. Fix a positive primitive
ray-weight character chi. Write R_b=k[q_b]/(q_b^N_b), and put
Y={b:c_b=chi}. Use the types L, R, B from
[the relative lifting theorem](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md):
a shiftable nonidentity ray has type L or R when only its
left or right chi-action survives, and type B when both do.

The nonzero-product equation group G_chi is free abelian under these
two hypotheses:

1. Every type-B ray is an endomorphism: no cross Hom has a
   two-sided chi-successor.
2. Every one-sided shiftable ray is the whole generator of a Hom
   of dimension two.

Consequently the zero-pair indicators cover HH^2(A_F2)_chi in characteristic
two. This proves the full normed-basis conclusion for every representation-finite
algebra whose categorical companion satisfies the two hypotheses for
every residual character, including its original nonbasic matrix sizes.

We also prove a structural bound without hypothesis 1. At any primitive
root b with N_b>=4, a whole one-sided chi-controlled Hom has
dimension at most two. At N_b=2 this bound is immediate. Thus
hypothesis 2 is automatic if no supporting root has N_b=3. Allowing
such roots, it is exactly the exclusion of their one-sided Homs of
dimension three.

Freeness here concerns the equations on surviving products. It does not
assert that the actual Hochschild obstruction vanishes: zero-product equations
can still prevent an actual integral derivation lift.

## 2. A six-point bound on one-sided Hom lengths

Suppose N_b>=4 and a whole Hom A0(b,y) has generator f of
type L and dimension at least three. Its first three rays are
f,q_b f,q_b^2 f. The generating endpoint is b: if the other
endpoint generated the Hom, a surviving b-action would have character
chi=h c_y; primitivity forces h=1 and makes f two-sided.

Use the finite thin grading cover and the faithful quotient of its
full projective at (b,0), as in Section 2 of
[the endpoint-action theorem](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md).
For d=g(q_b), E=g(f), its support contains

```text
Q_i=(b,i d),   i=0,1,2,3;
Y_j=(y,E+j d), j=1,2.                               (1)
```

Choose the cover modulus greater than twice the largest nonzero categorical
degree. All displayed degrees are those of actual nonzero rays, so the
comparisons below involve their integer degrees without wraparound.

The Q_i form a chain. A comparison Q_i<Y_j occurs exactly when
i<=j, by the whole q_b-power basis. A comparison Y_1<Y_2 would
require a local y-ray of character chi. Primitivity makes that ray
q_y with c_y=chi. Its surviving action on q_b f would imply
f q_y=q_b f, contradicting type L. The reverse comparison is
excluded by positive degree.

There are no comparisons Y_j<Q_i. For i<=j, such a map would
have negative degree: its degree is (i-j)d-E. For i>j, a surviving
comparison represented by g:y→b would give

```text
(q_b^j f)g=q_b^i,   hence f g=q_b^a,
a=i-j in {1,2}.                                    (2)
```

The cancellation uses the homogeneous ray chain. Since q_b^(a+1)≠0,
one has g q_b≠0. The reverse whole Hom is generated at b.
Indeed, if initially generated only at y, its nonzero b-action
would have exponent h with h c_y=chi; primitivity forces h=1,
making it generated at b as well. Write g=l q_b^k with l
the whole reverse generator. Then

```text
f l=q_b^(a-k),   a-k>=1,   q_b f l≠0.               (3)
```

The positive exponent follows because a cross product cannot be the
primitive identity. Since f is one-sided, y is outside the cyclic
return corner S_b. The
[external nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md),
Sections 1–3, applies to the whole pair f,l in (3). It forces
both cross Homs to have dimension two, a contradiction.

Thus the full subposet on (1) has exactly the Hasse arrows

```text
Q_0 → Q_1 → Q_2 → Q_3,
        ↓     ↓
       Y_1   Y_2.                                   (4)
```

Its incidence algebra is the path algebra of this tree. It has an
explicit infinite family of bricks. Put k^2 at Q_1,Q_2, the identity
on their joining arrow, and k at the four leaves. Use the incoming
column (1,0)^T from Q_0 and the outgoing rows (1,0),(1,1),(1,lambda)
on the other three arrows, with lambda in k outside {0,1}.
An endomorphism must preserve the incoming line and the kernels of
the first two rows, three distinct lines; hence its central matrix
is scalar. All leaf scalars then agree. An isomorphism between two
parameters must preserve those same three lines and the fourth row
kernel, so the parameters agree. This contradicts finite representation
type of the full incidence corner.

The length bound follows. The opposite category gives the R-only bound.
For N_b=2, generation at b gives length at most two immediately.
For N_b=3 it gives length at most three. These observations justify
the equivalent form of hypothesis 2 in Section 1: a proper one-sided
shiftable ray comes from a whole generator of the same one-sided type,
since equal two-sided actions remain equal on every surviving layer.

## 3. Eliminating the partial equations over the integers

Assume hypotheses 1–2 of Section 1. Work in the integral presentation
of G_chi from the relative lifting theorem, Section 5, keeping only
the nonzero-product graph edges.

By hypothesis 1 the two-sided generators are exactly the local powers

```text
q_b^j,   b in Y,   1<=j<=N_b-2.
```

The direct two-sided product rows reduce freely to

```text
[q_b^j]=j z_b,   z_b=[q_b],   N_b>=3.                (5)
```

There is no z_b when N_b=2. No other direct two-sided rows occur.

A graph edge from a product of types (B,L)→L cannot occur. Its
B input is local, so its output is a proper endpoint layer of
its L input, contrary to hypothesis 2 for that shiftable output.
The dual exclusion removes (R,B)→R. The remaining edges within type
L or within type R have label zero and preserve their controlling
root b: the source for L, the target for R.

Consider a remaining cross-type edge from rs=t of types (L,R,B).
Hypothesis 1 makes t a local power q_b^a. Hypothesis 2 makes
r:b→y and s:y→b the whole cross generators. The shiftability of
t says q_b^(a+1)≠0. The object y is outside S_b because r
is one-sided. The nondeep-return theorem therefore gives

```text
N_b=4,   a=2,   t=q_b^2.                            (6)
```

The graph edge is s→r, from its R vertex to its L vertex,
with label 2z_b by (5). Both endpoints have controlling root b.
All nonzero-product graph components consequently stay at one root, and
their only labels are zero within a type and 2z_b across a
cross-type edge, always oriented from R to L.

These labels are integral potential differences. Assign

```text
p_r=2z_b on L vertices controlled by b;
p_r=0 on R vertices.                               (7)
```

At roots with N_b=2 interpret the first value as zero; such roots
have no edge of type (6). Every edge label is p_target-p_source.
All integral cycle-label sums therefore vanish after the direct rows (5).
The integral forest decomposition gives

```text
G_chi ≅ (direct sum_(b in Y, N_b>=3) Z z_b)
          ⊕ Z^(number of nonzero-product graph components). (8)
```

This is an actual free presentation, not an inference from individually
primitive rows. Equivalently, subtract (7) from the one-sided variables;
every remaining graph equation is a difference, and its component value
is freely chosen.

## 4. Characteristic-two consequence and its limits

Formula (8) gives a partial integral lift of every modulo-two solution
to the nonzero-product equations, in particular of every actual F2
derivation. The full 2-primary torsion image T in G_chi/2G_chi is
zero. The
[exact coverage theorem](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md)
therefore proves that the zero-pair indicators reach HH^2(A_F2)_chi.

If the two hypotheses hold for every residual character of a fixed
companion, its independent affine zero-product families reach every marking.
Their binary fibres have normed ray bases by
[the affine-family theorem](2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md).
The existing marking and transport arguments give the normed basis in
the original algebra, containing its primitive identities and adapted to
every ordinary radical power; the established matrix-unit extension retains
the original nonbasic sizes.

The omitted zero-product equations need not hold on the partial lift.
They can compare a zero-labelled edge with a nonzero-product path of
label 2z_b, thereby obstructing an actual integral lift. This is
consistent with a nonzero characteristic-two parameter. Formula (8) proves
coverage by normed families, not vanishing of that parameter.

The general problem still includes two-sided cross Homs, and roots of
local length three with one-sided Homs of dimension three. No exclusion
or normalization of those cases is proved here. No universal return-chain
detector is inferred from the graph presentation.

## 5. Audit and dependencies

The bounded independent audit checked every comparison in the six-point
corner, the reduction from a possibly nonwhole reverse factor to a whole
nondeep return, and the brick family. It also checked the complete
partial-graph elimination, the free local-power presentation, the potential
(7), and the distinction between partial lifting and actual vanishing.
The exact-text audit checked the variable range, the N_b=2 convention,
the N_b=3 exception, and the basis corollary for original representation-finite
algebras. The latter scope restriction is incorporated in Section 1.

The new bound uses the earlier finite grading-cover realization and the
full-projective incidence quotient, followed by one explicit tree family.
Its nondeep-return input retains the two local diagrams and the explicit
module families identified in the cited return-chain proof. No old contour
classification, multiplicative-basis or standardness theorem is imported.
No computation or additional literature source is used.
