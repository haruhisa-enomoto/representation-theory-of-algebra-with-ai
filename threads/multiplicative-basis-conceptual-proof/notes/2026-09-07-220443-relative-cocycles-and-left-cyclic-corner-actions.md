Date: 2026-09-07T22:04:43+09:00
Agent: Codex
Status: proved/agent; first-order reduction, not the full basis construction

# Relative cocycles and left actions of cyclic return corners

## 1. The remaining first-order problem

Let A0=kP be the categorical companion over algebraically closed k
of characteristic two. Fix one residual character chi=chi_Gamma.
It is primitive in the integer weight dual. Let

```text
R = direct product_x R_x,
R_x=k[rho_x]/(rho_x^N_x),
```

be the full diagonal endomorphism subalgebra of A0. It contains
all primitive identities; it is not assumed to be semisimple.

Let B_chi be the subalgebra obtained from R by including all
internal Hom spaces of the disjoint cyclic return corners of
character chi with a vertex of N>=3. Thus B_chi is the direct
product of these full cyclic Nakayama corners and the local
rings at the other vertices. It has the same identity as A0.

Every ordinary positive Hochschild class has a representative which
is an R-relative normalized cocycle. For a class of residual
weight chi, that representative can further be chosen to satisfy

```text
mu(b,a)=0                 for b in B_chi, a in A0.      (1)
```

The same choice still has zero correction when either factor
is an endpoint endomorphism, and retains the exact internal
products of every cyclic corner used in B_chi. In particular,
the remaining first-order multiplication has no correction when
its first factor is internal to a cyclic corner of the parameter's
character. Right actions of those corners and products of two
general cross maps remain to be treated.

All assertions here are first-order assertions. No R-separability,
relative-to-ordinary cohomology isomorphism, or normalization relative
to B_chi on both sides is claimed.

## 2. Endpoint normalization gives a relative Hochschild cocycle

By [global endpoint normalization](2026-09-07-214352-global-endpoint-normalization-on-primitive-characters.md),
Section 7, choose a vertex-normalized representative mu with
mu(r,a)=mu(a,r)=0 for every r in R. Apply the ordinary
Hochschild cocycle identity to triples with one entry in R.
It gives

```text
mu(r a,b)=r mu(a,b),
mu(a,b r)=mu(a,b) r,
mu(a r,b)=mu(a,r b).                                   (2)
```

For example the four terms on (a,r,b) reduce to the last
identity. Hence mu factors as an R-bimodule map

```text
(A0/R) tensor_R (A0/R) -> A0.                          (3)
```

The normalized relative cochains
Hom_(R-R)((A0/R) tensor_R ... tensor_R (A0/R),A0)
form the usual relative bar cochain complex, embedded in the
ordinary vertex-normalized cochain complex. Thus its map on
positive degree-two cohomology is surjective onto ordinary positive
HH^2(A0). This follows from the constructed representatives, not
from a general separability theorem. Injectivity is not asserted.

For the rest of the note work in one residual weight chi.
Use the first-order representative obtained from the actual
polynomial one-parameter mesh family after global endpoint
normalization. Its internal cyclic path bases have prescribed
leading values, so all products internal to B_chi are already
unchanged. Its remaining corrections have the support of
[the projective-support theorem](2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
Section 6: a nonzero P-product can correct only to its first
deeper endpoint ray of character chi; a zero P-product can
correct only by one middle insertion, with the stem as output.
Homogeneous triangular ray-basis changes preserve this support.

## 3. Multiplication by an internal path detects its zero products

Fix a cyclic return corner S of character chi, a target y
outside S, and its left module

```text
M_y = direct sum_(x in S) A0(x,y).
```

Write a_i:x_i->x_(i+1) for the successive cyclic arrows of S,
with indices cyclic. Their full cycle at x_i is rho_i.
They commute with the local cycles:

```text
rho_i a_i = a_i rho_(i+1).                            (4)
```

If an internal path p:x->x' and a whole Hom generator f:x'->y
have zero P-product, then every middle insertion is zero as well:
p rho_x'^n f=rho_x^n p f=0. Multiplication by right endpoint
powers is also zero. Therefore the span product U_p U_f is zero.
Its invariance in the actual filtered forms implies that the
literal product of their representatives is zero. In particular

```text
mu(p,f)=0 whenever p f=0 in P.                        (5)
```

This is a special zero-detection assertion for internal paths.
It is not asserted for two arbitrary cross maps. It also
follows directly from the one-middle-insertion support in Section 2
and (4). Our subsequent changes fix the internal paths and
replace cross generators by endpoint units, so they preserve (5).

## 4. The available correction at one Hom generator

Put H_i=A0(x_i,y). A homogeneous map from a ray in H_i to
its next ray of weight difference chi exists only when a
generating endpoint has character chi. Primitivity ensures that
this is its first power: chi cannot be an integer multiple
at least two of another endpoint character.

Call H_i active for this argument when such a next-ray map is
nonzero. It then has a whole generator f_i and a power basis

```text
f_i, q_i f_i, ..., q_i^(l_i-1) f_i,     l_i>=2,        (6)
```

where q_i is the primary endpoint action of character chi.
Its allowed basis change is f_i->f_i+T b_i q_i f_i,
extended along this power basis. Here T^2=0. This is an
R-bimodule change, so its coboundary preserves (2).

We spell out why the internal arrow corrections use one such
operator consistently. If c_y is absent or differs from chi,
any nonzero left action rho_i on H_i must generate H_i.
Otherwise it would be a proper power of the generating right
action, giving chi=a c_y with a>=1 and hence c_y=chi,
a=1 by primitivity. Thus every active H_i in this case uses
q_i=rho_i on the left. On an inactive H_i the left action
is zero. Equation (4) then makes its image left-annihilated;
such an image has no next-ray correction in the active target.

If c_y=chi, an active H_i has left and right radical actions
of one of the following forms: (q_i,0), (q_i,q_i), or (0,q_i).
Equality of nonzero generator characters excludes every other
nonzero power. Multiplication by a_i respects both actions,
by (4) and associativity. Between two different displayed forms
its image is killed by q_i and it kills q_(i+1) on the source.
For example, if the right action changes from zero to q,
right linearity kills q on the image; left linearity gives
the other equality when needed. The other changes are the
same two equations with endpoints exchanged. Such an image is
already in the socle and has no next-ray correction.

Consequently a nonzero correction to a_i f_(i+1) can occur
only between active spaces on which the primary operators commute
with this arrow. Its graded product and correction have the form

```text
a_i f_(i+1) = q_i^p_i f_i
               + T kappa_i q_i^(p_i+1) f_i,
p_i>=0,             p_i+1<l_i.                        (7)
```

The source is active as well, since the nonzero next power of
the image requires a nonzero next power of the source. All
other arrows have zero correction: either (5) applies, the
target has no allowed weight-chi shift, or that shift of the
image is zero. R-relativity determines every action on the other
rays from (7), by moving the generating endpoint power through
the appropriate identity in (2).

Under the changes in (6), the coefficient in (7) becomes

```text
kappa_i -> kappa_i+b_(i+1)-b_i.                        (8)
```

On an arrow where (7) is unavailable, the same changes create
no correction: the corresponding next-power product is zero.

## 5. Solving the equations on the cyclic corner

The arrows where (7) is available form a subgraph of the
single oriented cycle presenting S. If at least one edge is
missing, this subgraph is a forest of paths, and (8) kills
every coefficient by successive choices of b_i. This includes
missing vertices and zero Hom spaces.

Suppose instead every cyclic edge is available. All H_i are
active, and in the case c_y=chi their endpoint-action forms
from Section 4 must be the same throughout the cycle. The
integer ray weights in each nonzero graded product of (7) give

```text
ell(a_i)+ell(f_(i+1))=ell(f_i)+p_i chi.
```

Summing around the cycle cancels the generator weights. Its
arrow product is rho_i of character chi, so

```text
sum_i p_i=1.                                         (9)
```

Thus exactly one p_i equals one and the others are zero.
The target of that edge has l_i>=3 by its availability.

The common endpoint-action form cannot have zero left action:
composing the graded maps around the cycle, which are q-linear,
gives q_i f_i by (9), whereas the full cycle must act as
rho_i f_i=0 in that form. The vector q_i f_i is nonzero.
Truncations do not invalidate this computation; a q-linear map
preserves every relation q^m f=0, so the usual product of the
displayed powers is the actual composite.

The left action is therefore q throughout the cycle. Composing
the first-order maps (7) around it gives

```text
rho_i f_i
  = q_i f_i + T (sum_j kappa_j) q_i^2 f_i.             (10)
```

The internal products of the a_i are unchanged, and the
endpoint action on the left side is normalized. At the target
of the p_i=1 edge, q_i^2 f_i is nonzero. Equation (10)
forces sum_j kappa_j=0. This is exactly the consistency
condition for (8) on a cycle, so all its coefficients can
again be killed. The one-vertex loop and the two-vertex cyclic
corner are included in this argument.

The choices do not divide by a positive integer. The calculation
is characteristic-free once a cocycle with the stated primitive
weight and support has been supplied.

## 6. Normalizing all left corner actions

Perform Section 5 independently for each target y outside S.
The changes act on different spaces H_i and fix the internal
algebra S. They are R-bimodule changes. Thus all endpoint
products remain fixed, all internal products remain fixed, and
mu(a_i,f)=0 for every cyclic arrow and every cross element f.

The cocycle identity now propagates this assertion to every
internal path p. Induct on its number of arrows. For p=a_i q,
the identity on (a_i,q,f) has its other three corrections zero:
the action of q by induction, the action of a_i on every cross
element, and the internal product a_i q. Hence mu(p,f)=0.
Linearity gives the same conclusion for every internal element.

Finally perform this construction for every chi corner S.
These operations have disjoint source Hom spaces and fix each
internal corner, so they do not undo one another. Vertices
outside the corners contribute just their local rings, already
normalized. This proves (1).

The resulting cocycle is also left B_chi-linear in its first
argument. Apply the cocycle identity to (b,a,c), with b in
B_chi, and use (1):

```text
mu(b a,c)=b mu(a,c).                                  (11)
```

Together with (2), it can be viewed as a map

```text
(A0/B_chi) tensor_R (A0/R) -> A0
```

which is left B_chi-linear and right R-linear. This description
is only a statement about the chosen two-cocycle. It does not
identify its cohomology with a smaller complex without further work.

## 7. What still needs to be normalized

The correction now vanishes if its first factor is internal
to a chi corner, or if either factor is an endpoint endomorphism.
Corrections with a general first cross map and a second factor
inside such a corner are not yet known to vanish. Nor have
two general cross maps been normalized. In particular, (1) is
not a claim of B_chi-relative normalization on both sides.

This argument also does not cover arbitrary internal actions
in corners of nonprimitive character m chi. The telescoping
identity there would be sum p_i=m, and the normalized loop
could lie too deep to detect the sum of first-order coefficients.
That is a genuine difference in the argument's scope, not a
license to treat such coefficients as zero. The original target
still includes all vertices and products.

No additional representation-type classification, cleaving argument,
standard-form input, or computation enters. The proof uses the
existing endpoint normalization, intrinsic span products, integer
weights, and one cyclic system of elementary linear equations.

## Canonical implications

Ordinary positive Hochschild classes are represented by normalized
cochains relative to the full local endomorphism subalgebra R.
For each residual weight chi, one can additionally remove every
first-order correction whose first factor lies in B_chi, while
preserving all endpoint and internal-corner products. The residual
cochain is left B_chi-linear. Right internal actions, general
cross products, middle-family nonvanishing, and the full normed-basis
goal remain open.
