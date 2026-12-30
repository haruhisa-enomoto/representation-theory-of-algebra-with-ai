Date: 2026-09-08T15:45:37+09:00
Agent: Codex; bounded independent proof audit by /root/audit_two_object_return
Status: proved/agent; bounded proof audit and the assembled characteristic-two audit passed

# Returning-arrow rectangles give integral partial lifts

## 1. The result

Let A0=kP be an actual categorical companion of a representation-finite
algebra over an algebraically closed field of any characteristic. Fix a
positive primitive character chi in its integer ray-weight dual. Then the
nonzero-product coefficient group G_chi is free abelian.

In characteristic two, every solution modulo two of the nonzero-product
Leibniz equations therefore lifts integrally. In particular the active zero-pair
indicators cover HH²(A_F2)_chi at every residual character. This is the
coverage hypothesis required by the existing affine normed-family construction.

The proof establishes a stronger structural fact about whole-output equations:
their primitive high cycle classes are part of an integral basis, allowing
repetitions. It uses returning-arrow rectangles and weighted incidence groups.
It does not assume winding numbers equal one, identify these cycles with
generators of a mesh walk cover, or classify low returning cycles.

Throughout, products are left to right. A whole ray generates its entire
endpoint Hom bimodule. Types L,R,B record whether only its left, only
its right, or both endpoint chi-actions survive. In type B the two
actions coincide. The local generator at a supporting vertex is q_x,
with nilpotence index N_x. A high vertex has N_x≥3.

## 2. A free group from the whole-output relations

Let E_B be free abelian on the ordinary B arrows, including ordinary
local q_x when they are shiftable. Let R_B consist of the path-sum
differences for essential all-B whole contours, and put

```text
W0=E_B/R_B.                                             (1)
```

This group is free independently of the present theorem. Section 3 of
[the loop-truncation theorem](2026-09-08-133610-loop-truncation-and-local-return-equations.md)
proves G_whole free by square truncation, with fine quotient characters
allowed to split. Section 2 of
[the independent return-coefficient theorem](2026-09-08-144106-nondeep-returns-split-off-from-cubic-coverage.md)
presents G_whole on nonlocal ordinary shiftable arrows and essential whole
contours. The characteristic-free alternatives in Sections 1–3 of
[the square-zero partial-lifting proof](2026-09-08-115751-square-zero-characters-admit-integral-partial-lifts.md)
say that each essential row is all B on both paths, or has
one all-B path and one path with private effective first L and
last R variables. Eliminate its private L variable. This gives

```text
G_whole ≅ (E_nonlocal B/R_B) ⊕ a free group.
```

An ordinary local loop occurs in no whole-output path. Adjoining those
independent coordinates gives (1), proving W0 free. This uses only the
previous square-zero result and whole-output truncation, not the general G_chi
freeness now being proved.

## 3. Returning arrows have no branches

Call an ordinary nonlocal B arrow a:x→y returning when it has a
primitive reverse g:y→x:

```text
a g=q_x,       g a=q_y.                                (2)
```

The reverse g may be unshiftable. At any vertex at most one
returning ordinary arrow leaves, and at most one enters. Indeed, the
primitive-return chain argument in Section 4 of
[the cyclic-corner theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md)
applies to active B returns at local length at least two. It
requires q_x a≠0, but does not require the reverse action to survive.
Two distinct outgoing ordinary returning arrows would be comparable by a
nontrivial factorization, contradicting ordinariness. The opposite argument handles incoming
arrows. The graph R of returning arrows is therefore a disjoint union
of oriented paths and oriented cycles.

Every ordinary arrow in a whole B primitive-return path is returning.
For detail, write h=u a v, with hk=q_x, kh=q_y and q_xh≠0.
Put g_a=vku. Then

```text
u(a g_a)=q_xu≠0.
```

Thus a g_a is nonzero and has local character chi. Primitivity of
chi makes it the local generator at the source of a. Moreover
q_source(a)a≠0, since its product with the outside context gives the
surviving q_xh. Hence a(g_a a) is nonzero, and g_a a is
the target generator of character chi. These equalities make a B
and give (2). The ordinary path is vertex-simple because h is whole;
all its arrows are nonlocal. No surviving action on g_a was used.

## 4. Every all-B essential whole contour is a rectangle

Take an essential all-B whole common ray f. By Sections 2–3 of
the square-zero partial-lifting proof, write its two paths as

```text
f=gamma alpha=delta beta,
```

where the terminal alpha returns and the opposite prefix delta returns.
The existence of a returning terminal is part of that cited result;
it is not inferred just from the all-B path alternative. Both paths
have length at least two. Their terminal arrows are distinct, so beta
cannot return by the incoming uniqueness in Section 3.

Write the first path as a epsilon and delta=b v. Section 3
makes b returning. Apply the same conditional contour theorem to the
opposite algebra, with returning terminal b. It forces the opposite
prefix epsilon to return. The first arrows a,b are distinct; outgoing
uniqueness therefore makes a nonreturning. Every arrow of delta and
epsilon is returning by Section 3. Thus each all-B essential row
has precisely the form

```text
a epsilon=delta beta,                                  (3)
```

with a,beta nonreturning ordinary B arrows, and delta,epsilon nonempty
paths of returning arrows. There is exactly one nonreturning arrow on
each branch. This statement concerns essential whole contours only.

## 5. Eliminate the nonreturning-arrow coordinates

Let H have as vertices all nonlocal nonreturning ordinary B arrows. For each
rectangle (3), give H an edge a→beta. It imposes

```text
[a]+P(epsilon)-P(delta)-[beta]=0,                       (4)
```

where P is the sum of ordinary-arrow symbols.

Each vertex of H has at most one outgoing edge: its edge's
common ray has the specified controlling source source(a), and such an
essential whole common ray is unique by Section 5 of
[the two-branch theorem](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md).
Each has at most one incoming edge by controlling-target uniqueness. An
essential whole common ray has exactly two paths, so it gives no
further distinct edge. Thus H too is a union of oriented paths
and cycles, including isolated vertices.

Along an edge, delta moves the source coordinate forward in R, and
epsilon moves the target coordinate forward in R. Hence an H-component
has one fixed ordered pair of R-components. Eliminate its arrow variables
along the path, or along all but one edge of a cycle.
Each component leaves one free coordinate. A cyclic component additionally
leaves precisely the period row

```text
Σ P(delta_i)-Σ P(epsilon_i).                           (5)
```

The delta_i concatenate into a nonempty closed directed R-walk. Its
R-component S must therefore be a cycle, and the arrow sum is
m c_S, with m≥1 and c_S the sum of the arrows of that
R-cycle. The target paths similarly give n c_T, n≥1. Consequently
every remaining row has the form

```text
m_e c_S-n_e c_T.                                      (6)
```

No R-path component occurs in such a row. All eliminations used
distinct unit pivots and left the returning-arrow coordinates intact.

The R-cycles have disjoint arrow sets. Their sums c_S are part
of an integral basis on the returning arrows: choose one arrow pivot
per cycle and replace it by the full sum. All other returning-arrow
coordinates and all ordinary local loops are free. Thus

```text
W0 ≅ (Z^{R-cycles}/⟨m_e c_S-n_e c_T⟩) ⊕ Z^d.          (7)
```

Winding numbers m_e,n_e can exceed one. Their exact values will not
be needed.

## 6. Positive weighted incidence and marked primitive cycles

The original positive categorical grading g gives g(c_S)=d_S>0. It
respects the original contour equations and therefore every period row:

```text
m_e d_S=n_e d_T.                                      (8)
```

For S=T this forces m_e=n_e, so that row is zero. Discard
such zero rows. Form a graph on the R-cycles with the remaining
rows as edges. For a connected component C, equations (8) provide
a positive vector in the rational kernel of its row matrix. Connectivity
and the nonzero two-term coefficients force that kernel to be exactly
one-dimensional. Its row rank is |C|−1.

The quotient H_C of Z^C by its rows consequently has rank one.
It is a direct summand of W0 by (7). Since W0 was
already proved free, H_C is free, hence isomorphic to Z. Choose
its generator h_C with positive g-value. Then

```text
c_S=a_S h_C,       a_S a positive integer.             (9)
```

Now mark a high primitive cyclic corner S_x with c_x=chi. If
q_x is nonordinary, Section 2 of
[the scalar-cycle comparison](2026-09-08-151514-cubic-coefficients-as-scalar-weights-with-cycle-identifications.md)
identifies its unique ordinary path p_x with one full cyclic Nakayama
cycle. This uniqueness argument uses only N_x≥3, so applies without
the cubic bound. Each cyclic arrow is active B and has its
complementary cyclic path as a primitive reverse. By Section 3's degree-one
property, this is exactly one entire R-component. Its vector c_S is
the ordinary path sum of q_x. High roots in the same corner
give cyclic rotations and the same vector.

Send every ordinary B arrow to its original character in the free
ray-weight dual L. This respects R_B and defines W0→L. The marked
c_S maps to chi. Equation (9) and primitivity of chi give

```text
a_S=1.                                                (10)
```

Hence any marked cycles in one weighted component equal its positive
generator h_C. Marked cycles in different components are independent basis
coordinates. An ordinary local q_x is one of the separate free
coordinates, and has the same primitive-character property. We have proved:

> The high primitive cycle classes in W0 are part of an integral
> basis, allowing repetitions of a basis element.

Neither a description of low returning cycles as Nakayama corners nor
a winding-one theorem is needed. Positivity ensures the ranks and signs;
the independently known freeness ensures saturation; the original primitive
character makes each marked coefficient one.

## 7. Cubic and general partial lifting

Assume first that all generators supporting chi have local length at
most three. Section 4 of the scalar-cycle comparison gives

```text
G_chi(A0) ≅ (W0/⟨c_x-c_y⟩) ⊕ Z^s,                    (11)
```

with one difference for each original three-dimensional B Hom from x
to y. The c_x are exactly the high primitive cycle classes of
Section 6. They are repeated basis coordinates. Quotienting by any set
of their differences is an ordinary incidence quotient and is free:
choose one coordinate for each connected component of the identification
graph. Thus G_chi is free in the cubic case.

For general local lengths, apply the split-kernel theorem in Sections 3–5
of the independent return-coefficient theorem. If C=A0/(q_x³:c_x=chi), and
Xi is the set of its distinct retained fine generator characters, then

```text
⊕_(eta∈Xi) G_eta(C) ≅ G_chi(A0) ⊕ Z^m.              (12)
```

Each eta is positive primitive and has supporting local lengths at most
three. Each summand on the left is free by the cubic result.
The direct summand G_chi(A0) is therefore free. This proves the
theorem in Section 1.

In characteristic two its full 2-primary torsion subgroup is zero.
The exact coverage sequence in Sections 1–3 of
[the zero-product coverage theorem](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md)
therefore identifies the active zero-pair indicator image with all positive
Hochschild cohomology at each residual character. This proves the input
required in Section 5 of
[the affine normed-family theorem](2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md).
The passage to the original algebra is proved in the
[assembled basis argument](../CHARACTERISTIC-TWO-PROOF.md) and checked by its
[fresh isolated audit](2026-09-08-165705-isolated-characteristic-two-proof-and-source-audit.md).

## 8. Audit and dependency scope

The bounded independent audit checked the primitive-return chain with
unshiftable reverses, the arrowwise return argument, the opposite rectangle
step, both degree-one graph claims, all period signs, rational ranks,
and the primitive coefficient in (10). It also checked the independent
whole-output freeness input, ordinary local coordinates, the identification
of a high cycle with one entire R-cycle, and the cubic and
split-kernel passages. No winding-one assertion is hidden in (7).

The new argument adds no diagram family, computation, or external source.
It retains the previously reconstructed essential-contour alternatives and
uniqueness, primitive-return chains, square-zero partial lifting, whole-output
truncation, and cubic split theorem. Those arguments have their own
explicit finite-type witnesses and source interfaces. This bounded audit
does not certify the downstream binary classification, integration, or
whole characteristic-two proof afresh.

A subsequent bounded check by the same auditor matched the downstream
interfaces: one nonzero F2 indicator per residual character, the free
associative family, prime-field homogeneous splittings giving exactly F_i=t_i,
and the object-fixing classification's restriction to the original projectives.
It checked these uses at their stated scopes, without reopening their
recursive proofs or the full source chain. The polynomial normalization
argument is applied directly over F2[t_i], not through a claimed
specialization of the older middle-parameter family.

## Canonical implications

General integral partial lifting and zero-pair indicator coverage are proved.
The former cycle-saturation gap is closed. The full normed-basis construction
has its coverage input. The assembled original-algebra argument and its
fresh isolated correctness and source audit now complete the full basis goal.
