Date: 2026-09-08T07:48:47+09:00
Agent: Codex; bounded independent proof audit by /root/audit_two_object_return
Status: proved/agent; the general characteristic-two basis theorem remains open

# External Hom chains and local two-sided obstructions

## 1. Setting and conclusions

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field, with its normed homogeneous
ray basis. Composition is left to right. Fix a positive primitive
ray-weight character chi. At a supporting object b write
R_b=k[q_b]/(q_b^N_b), with c_b=chi. For N_b>=3, let S_b be
the cyclic return corner of
[the primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md).
The cohomological and basis conclusions below assume characteristic two;
the structural arguments and integral presentations hold in every characteristic.

Three consequences of a single chain argument are proved here.

* For N_b>=3, the whole generators f:b→y with q_b f≠0 and
  y outside S_b form a chain under f≤g when f h=g.
  The dual incoming generators form a chain too. This includes external
  two-sided Homs as well as one-sided Homs.
* If b has an external nondeep return, any active zero-product insertion
  through q_b forces the extreme insertion of its return-partner chain
  to survive. The existing three-object detector then applies in characteristic
  two. The original active pair need not consist of return partners.
* If every two-sided chi-shiftable nonidentity ray is local, G_chi is
  free abelian, without any further restriction on one-sided Hom lengths.
  The actual derivation obstruction is also determined exactly: its roots
  are those of local length four with both an external nondeep return
  and an active zero-product insertion.

The last conclusion proves indicator coverage for this chi. If its
no-cross-two-sided hypothesis holds for every residual character of an original
representation-finite algebra, the full normed-basis conclusion follows for that
algebra, including its original nonbasic matrix sizes. No assertion about
arbitrary unrealized filtered forms is needed.

## 2. External active Homs form a chain

Fix N_b>=3, and suppose f:b→y and g:b→z are incomparable whole
generators, with q_b f,q_b g nonzero and y,z outside S_b.
Use the finite thin grading cover and the faithful quotient of its
full projective at (b,0), as in Section 2 of
[the endpoint-action proof](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md).
This quotient is a representation-finite incidence algebra. For
d=g(q_b), E_f=g(f), E_g=g(g), its support contains

```text
Q_0=(b,0), Q_1=(b,d), Q_2=(b,2d),
F_1=(y,E_f+d), G_1=(z,E_g+d).                       (1)
```

Choose the grading modulus greater than twice the maximum nonzero
categorical degree. All displayed heights are degrees of nonzero rays;
their comparisons use the displayed integer degree differences. Distinct
whole generators cannot have the same target, so the five points are
distinct.

The comparisons Q_0<Q_1<Q_2,F_1,G_1 are present. A comparison from
Q_2 to F_1 would require a Hom element below the whole generator
f, and is impossible. Conversely, a surviving comparison F_1→Q_2,
represented by h:y→b, would give

```text
(q_b f)h=q_b^2,   hence f h=q_b.                    (2)
```

Since q_b f≠0, one has h f≠0. Its character is chi, so
primitivity forces h f=q_y and c_y=chi. Thus f q_y=q_b f≠0.
The primitive-factorization argument of the return theorem, Section 7,
places y in S_b, a contradiction. No whole-reverse assumption on h
is needed. The same arguments exclude comparisons between Q_2 and G_1.

A surviving comparison F_1→G_1 gives q_b f h=q_b g and hence
f h=g, contrary to incomparability; the reverse direction is analogous.
Maps from F_1 or G_1 to Q_0,Q_1 have negative degree. Thus the
full subposet on (1) is precisely

```text
Q_0 → Q_1 → Q_2,F_1,G_1.                           (3)
```

Its path algebra has the explicit infinite brick family used in
[the two-branch proof](2026-09-08-063855-two-branches-and-uniqueness-of-controlled-contours.md),
Section 2: put k^2 at Q_1, k at the four leaves, use the
incoming column (1,0)^T and the three outgoing rows
(1,0),(1,1),(1,lambda). The first three fixed lines force the central
endomorphism to be scalar, and the remaining row distinguishes lambda.
This works in every characteristic and contradicts finite type of the
full incidence corner.

The outgoing chain follows; the opposite category gives the incoming
chain. In particular all whole L-only outgoing Homs form a chain,
since their targets lie outside S_b. Dually the R-only incoming Homs
form a chain. Here L and R refer to the surviving left and
right chi-actions, as in
[the labelled-graph theorem](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md).

## 3. Moving an active zero insertion into the return chain

Suppose b has an external nondeep return. The
[nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md)
gives N_b=4 and whole generators

```text
e:b→z, l:z→b,   e l=q_b^2,   z outside S_b.          (4)
```

Let r:x→b and s:b→y be any active zero pair of character chi:

```text
r s=0,   r q_b s≠0.                                (5)
```

The first-insertion theorem makes r,s whole; their outer chi-actions
vanish, so r is R-only and s L-only. The return theorem makes
e L-only and l R-only. In particular x,y lie outside S_b.
Section 2 compares e with s and r with l.

For use below, a constructed factor u:b→x with u r=q_b^2 is
whole. Indeed q_b u≠0. Primitivity makes the entire Hom A0(b,x)
cyclic at b, so u=q_b^h u_0 for a whole generator u_0.
Then u_0 r=q_b^(2-h), with positive exponent. If h>=1, the
exponent is one, putting x in S_b by primitive factorization, a
contradiction. Thus h=0. Dually, s v=q_b^2 forces the constructed
factor v:y→b to be whole.

Let X be the full set of external nondeep-return partners of b,
ordered as in the return-chain theorem. Each possible order of the two
comparisons gives a nonzero insertion between members of X:

| Comparisons | Consequence |
| --- | --- |
| e a=s, r=k l | r q_b s=k(l q_b e)a≠0, so the diagonal insertion at z survives. |
| s a=e, l=k r | q_b^2=s(akr)=(sak)r. The whole factors akr and sak put y,x in X, and r q_b s is their insertion. |
| e a=s, l=k r | (ek)r=q_b^2 puts x in X. Since r q_b s=(r q_b e)a≠0, the insertion from x to z survives. |
| s a=e, r=k l | s(al)=q_b^2 puts y in X. Since r q_b s=k(l q_b s)≠0, the insertion from z to y survives. |

The whole-factor observation just proved applies to each new return
partner in the table. Identity comparison maps and coinciding objects
are allowed.

Every insertion between members of X factors through its extreme
insertion v=l_t q_b e_1, by the return-chain theorem. Thus (5)
forces v≠0. Conversely v≠0 itself supplies an active zero pair
(l_t,e_1), since all products l_i e_j vanish, and X supplies a
nondeep return. We have proved the equivalence

```text
external nondeep return at b and an active zero insertion through q_b
    ⇔ X is nonempty and its extreme insertion v is nonzero. (6)
```

In characteristic two the existing indicator detector on b,x_1,x_t
therefore applies. This preserves its bound of three objects. It does
not prove that the two configurations on the left occur at every
residual character.

## 4. Depth preservation at a root of local length three

Fix N_b=3. A one-sided shiftable outgoing ray has the form
q_b^i f with f a whole L-only generator and i=0 or 1.
The second case occurs only when the Hom has dimension three.
Call i its depth. The incoming statement is dual.

For a product r h=t with r,t both L, the zero-labelled edge
r→t in the labelled-graph presentation preserves depth. A proper-to-whole
product is impossible because (q_b f)h=q_b(fh) is a proper endpoint
layer. Suppose conversely that a whole-to-proper product existed:

```text
f h=q_b g,   f,g whole and L-only.                  (7)
```

By Section 2, either f a=g or g a=f. In the first
case, if a is nonidentity, the rays h and a have the same
endpoints and characters differing by chi. Endpoint chains and primitivity
give h=a^+. But the exact product-mask rule for f a=g, with
f and g of type L, gives f a^+=0, contradicting (7).
If a is an identity, h is the local chi-generator at the
target and f becomes two-sided, again a contradiction.

In the second case g(ah)=q_b g. The local nonidentity ray ah
has character chi and is therefore the local chi-generator. This makes
g two-sided. Thus (7) is impossible in either order.

The remaining possibilities are whole-to-whole and proper-to-proper, which
preserve depth. The R-only statement follows in the opposite category.
This lemma does not assume the absence of two-sided cross Homs.

## 5. Partial lifting with no two-sided cross successor

Assume now that every type-B chi-shiftable nonidentity ray is local.
Use the integral labelled-graph presentation of G_chi, retaining only its
nonzero-product edges. The direct B relations reduce freely to

```text
[q_b^j]=j z_b,   z_b=[q_b],
b with c_b=chi, N_b>=3,   1<=j<=N_b-2.               (8)
```

There is no local variable z_b at N_b=2. Every remaining graph
edge preserves its controlling root b, the source for L and target
for R, since every B input or output is local.

At N_b=2 all graph labels are zero. At N_b>=4, the
[one-sided length bound](2026-09-08-072754-partial-integral-lifts-with-only-local-two-sided-rays.md),
Section 2, makes every one-sided shiftable ray whole in a length-two
Hom. As in Section 3 of that note, the only nonzero graph
labels are 2z_b on edges from R to L coming from external
nondeep returns. Such an edge requires N_b=4. The potential
p_L=2z_b, p_R=0 accounts for every edge at these roots.

At N_b=3, Section 4 makes every zero-labelled same-type edge
preserve depth. The only labelled same-type edges are

```text
f→q_b f with label z_b;
f→f q_b with label -z_b.                            (9)
```

No cross-type edge occurs here. Its B output could only be q_b;
a product rs=q_b with q_b^2≠0 would force a primitive bitransit
return, contradicting the L/R input types. This argument permits
nonwhole inputs and does not rely on the length-two hypothesis of
the preceding note.

At N_b=3 set

```text
p_(q_b^i f)=i z_b on L rays;
p_(f q_b^i)=-i z_b on R rays.                       (10)
```

Equations (9) and depth preservation show that every edge label is
the target potential minus the source potential. Together with the
potentials at the other roots, this eliminates all integral cycle labels.
The integral forest decomposition gives

```text
G_chi ≅ (direct sum_(c_b=chi, N_b>=3) Z z_b)
          ⊕ Z^(number of nonzero-product graph components). (11)
```

Thus G_chi is free without any hypothesis on one-sided Hom lengths.
Its full 2-primary torsion image is zero, and the exact coverage
theorem gives indicator coverage for chi.

## 6. The actual obstruction in this case

Continue to assume that every B ray is local. Let H_chi be
the full integral presentation of normalized derivations, including zero
products. Its generators and equations split by controlling root b.

At N_b=2 all labels remain zero. At N_b=3, every active
zero-pair input is whole by the first-insertion theorem. Its endpoint
potentials in (10) are both zero, so the added zero-labelled edge
is still a potential difference. These root presentations are free.

For N_b>=4 all one-sided variables are whole of length two.
Section 2 identifies all L variables at this root to a common
c_L, when present, and all R variables to a common c_R. The
local B variables reduce to z_b by (8). If there is an
external nondeep return, it gives

```text
c_L-c_R=2z_b.                                      (12)
```

Every active zero pair gives

```text
c_L-c_R=0.                                         (13)
```

These exhaust the remaining equations. A return in (12) requires
N_b=4. With neither or just one kind of equation, the presentation
is free by a unit elimination. With both, it has precisely one
Z/2 summand, generated by z_b, in addition to its free part.

Let O_chi be the set of roots of character chi with N_b=4
having both an external nondeep return and an active zero insertion.
For some integer m>=0, the resulting actual presentation is

```text
H_chi ≅ Z^m ⊕ (Z/2)^(O_chi).                       (14)
```

The integral Bockstein theorem identifies the cokernel of
Hom(H_chi,Z_2)→Hom(H_chi,F2) with HH^2(A_F2)_chi. Hence

```text
dim_F2 HH^2(A_F2)_chi = |O_chi|.                    (15)
```

The existing residual-character calculation bounds this dimension by one,
so O_chi contains at most one root. Section 3 locates its nonzero
class on the existing three-object return-chain detector. In particular
local length three contributes no actual obstruction under the hypothesis
of this section. Formula (11) remains a coverage result even when
(15) is nonzero.

## 7. Basis consequence, audit, and remaining work

If every residual character of an original representation-finite algebra
has only local two-sided successors, Section 5 gives coverage for all
of them. The established independent affine zero-product families then
reach every marking. Their binary fibres have normed ray bases, and
transport through the marking classification supplies the required basis in
the original algebra, containing the primitive identities and adapted to
every ordinary radical power. The existing matrix-unit construction retains
the original nonbasic sizes.

The bounded independent audit checked the external chain proof, every
comparison in its full five-point corner, the depth-preservation argument,
the integral potentials, and the actual root presentations. It also
checked all four return-transport orders, the whole-factor extraction, and
the equivalence (6). The use of the previous detector retains its
already audited ordinary Hochschild and source-dependency scope.
The exact-text audit passed without repair, including the exhaustion of
partial and actual equations, the count (15), and the characteristic and
original-algebra scope of the basis corollary. This was a bounded audit,
not a new full audit of all upstream theorems.

The new chain proof uses one explicit star family. The partial-lifting
application also retains the preceding six-point length bound and the
nondeep-return theorem's declared local-diagram inputs. No old contour
classification, standardness theorem, or multiplicative-basis theorem is imported.
No computation or new literature source is used.

Two-sided cross maps remain in the general problem. They can couple
different controlling roots, so the root decomposition in Section 6
must not be applied to them. Their external whole Homs now satisfy
Section 2's chain restriction, but general indicator coverage and the
full characteristic-two basis theorem remain open.
