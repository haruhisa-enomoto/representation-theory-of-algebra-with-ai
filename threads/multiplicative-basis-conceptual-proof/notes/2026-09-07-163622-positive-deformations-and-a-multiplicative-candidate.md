Date: 2026-09-07T16:36:22+09:00
Agent: Codex
Status: proved/agent

# Positive deformations of a categorically graded algebra

The later [almost split Ext proof](2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md),
Section 4, replaces the degree-one extension argument by factorization
through an almost split sequence. With minimal graded projective covers
it strengthens the vanishing bound to Extⁿ(M_i,M_j)_d=0 for d>−2n.
The lifting arguments below continue to use only the nonnegative range.

## 1. A module-lifting theorem

Let k be algebraically closed, in any characteristic. Let A0 be a basic
representation-finite algebra with a finite nonnegative grading and
semisimple degree-zero part. Suppose its indecomposable modules have
graded representatives M_1,...,M_h, including the projectives with their
regular gradings, such that

```text
Hom_A0(M_i,M_j)_r=0 for r<0,
Hom_A0(M_i,M_j)_0=k identity if i=j, and 0 otherwise.     (1)
```

Suppose also that the category C with these graded Hom spaces is generated
in degree one and has its usual homogeneous mesh presentation. These
hypotheses hold for the graded projective companion in the
[projective-ray comparison](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md):
take M_i(x)=C(P_x,M_i) under the independently established module
realization of C. Full faithfulness identifies all their graded Hom
spaces with C itself. This is the categorical grading, which need not
be the ordinary radical grading of A0.

Let B be a finite-dimensional algebra with a finite decreasing
multiplicative filtration F and a specified graded identification
gr_F B=A0. Its degree-zero vertex algebra is lifted to orthogonal
primitive identities. Such a lift exists because F^1 is nilpotent and
B/F^1 is split semisimple. Thus, after a vector-space splitting, its
multiplication is that of A0 plus terms of strictly positive internal
degree. Call this a positive filtered deformation.

Then the following hold.

1. Each M_i lifts to a filtered B-module M_i^B with grading M_i.
   The lift is unique up to a filtered isomorphism inducing the identity
   on M_i.
2. Every homogeneous map M_i→M_j lifts, with its specified leading
   form, to a filtered B-linear map M_i^B→M_j^B. The associated
   graded Hom spaces, for the filtration by map degree, are exactly
   Hom_A0(M_i,M_j).
3. B is representation-finite. The modules M_i^B form its full set of
   indecomposables, and the associated grading of ind(mod B) in its
   categorical radical is C.

In particular every positive filtered deformation of a categorically
graded projective companion is covered by the mesh-deformation theory
already developed. No representation-finiteness openness theorem is used.

We then construct a specific positive deformation with an explicit
normed multiplicative basis. It has the same ray category and graded
module category as the original algebra. Identifying its marking, or
obtaining the original algebra from it with a multiplicative basis,
remains open.

## 2. Graded decompositions and vanishing of extensions

Our shift convention is (M<a>)_q=M_(q−a). A degree-zero map
M<a>→N<b> is therefore an underlying homogeneous map M→N of
degree a−b. Ext^n(M,N)_t denotes the homogeneous degree-t part;
for n=1 it is represented by graded exact sequences

```text
0 -> N<−t> -> X -> M -> 0.                             (2)
```

First every finite-dimensional graded A0-module is a direct sum of
shifts of the selected M_i. Here is a proof that does not assume
that a graded indecomposable stays indecomposable after forgetting
the grading. Decompose the module in the graded category into
indecomposables, and consider one such summand X. Ungraded, it is
a sum of the M_i. Write a corresponding splitting of its identity
as sum_i f_i g_i, and take homogeneous degree-zero parts:

```text
1_X = sum_(i,r) (f_i)_r (g_i)_(−r).                   (3)
```

The degree-zero endomorphism algebra of the graded indecomposable X
is local, by finite-dimensional Krull–Schmidt. One summand in (3)
is therefore a unit. It exhibits X as a graded direct summand of
a shift of M_i. Since M_i is ungraded indecomposable, this summand
is the whole module. The same argument shows that two gradings of
one underlying indecomposable differ by a shift: decompose an
ungraded isomorphism and its inverse into homogeneous components
and use locality to obtain a homogeneous isomorphism.

We claim that (1) implies

```text
Ext^n_A0(M_i,M_j)_t=0 for all n≥1 and t≥0.              (4)
```

For n=1, consider (2) with M=M_i, N=M_j and t≥0. Decompose its
middle term as sum_l Z_l<a_l>, with each Z_l a selected module.
If the component p_l:Z_l<a_l>→M of the surjection is nonzero,
then a_l≥0 by (1). A nonzero component of the injection into
that same summand requires −t−a_l≥0. These inequalities force
t=a_l=0; in that case its underlying map N→Z_l has degree zero,
so it is a scalar isomorphism by (1), splitting the sequence.

In a nonsplit sequence, therefore, the injection has zero component
on every summand where the surjection is nonzero. Let X' be their
sum and X'' the sum of the remaining summands. Then the image of N
is contained in X'', and X'' is contained in the kernel of the
surjection. Exactness gives image N=X'', and the surjection
restricts to an isomorphism X'→M. This again splits the sequence,
proving (4) for n=1.

To pass to higher n, take graded projective covers. A cover of a
selected M has summands P<a> with a≥0, because its nonzero
components are maps from normalized projectives to M. Decompose
its kernel into shifts Z<b>. A nonzero component of its inclusion
into some P<a> has underlying degree b−a≥0, so b≥a≥0.
Inductively every graded syzygy of M is a sum of Z<b> with b≥0:
projective covers of such sums again use only nonnegative shifts,
and the same inclusion argument applies to their kernels.

Dimension shifting now gives (4), since

```text
Ext^1(Z<b>,N)_t = Ext^1(Z,N)_(t+b)=0
when t≥0 and b≥0.                                     (5)
```

This extension-vanishing lemma uses the positive Hom category, not
a table of extension groups or a characteristic-dependent average.

## 3. Lifting the module structures

Choose vertex-compatible vector-space splittings of B and M_i, and
write the algebra multiplication as mu_0+mu_1+mu_2+..., where mu_t
has internal degree t and t>0 for its correction terms. Seek a
right action on the vector space M_i of the form

```text
rho=rho_0+rho_1+rho_2+...,
rho_t has internal degree t.                          (6)
```

All cochains can be taken normalized relative to the split vertex
algebra S. The relative bar resolution of the right module M has
terms M tensor_S (A0/S)^(tensor_S n) tensor_S A0. They are
projective right modules. Applying Hom_A0(−,M) computes the graded
Ext groups in (4).

Suppose (6) satisfies the action identity through degree t−1.
The defect in degree t is a relative degree-two bar cocycle with
values in M, of internal degree t. Its cocycle identity follows
by expanding the action identity on three algebra factors and
using associativity of B and the action identities already imposed.
Its obstruction class lies in Ext^2_A0(M,M)_t, which is zero by
(4). A degree-one cochain rho_t therefore removes it. This is the
ordinary linear obstruction equation; it requires no division by
an integer. The vertex action is kept fixed by normalization.

Iterate in increasing internal degree. All module and algebra vector
spaces have finite graded support, and algebra inputs have
nonnegative degrees. Consequently only finitely many positive-degree
cochains in (6) can be nonzero. The construction gives an actual
filtered B-module, with associated grading the specified M.

If two lifts have already been identified through degree t−1, their
degree-t difference is a relative one-cocycle in Ext^1_A0(M,M)_t.
Its vanishing in (4) supplies a degree-t change of module coordinates
that removes the difference. Each coordinate change is 1 plus a
strictly degree-raising map, hence invertible. The same finite
induction proves uniqueness with the specified leading identity.

## 4. Lifting Hom spaces and recovering the whole module category

Let f:M_i→M_j be homogeneous of degree r. If nonzero then r≥0.
Seek a B-linear lift f+f_1+f_2+..., where f_t has degree r+t.
After the equations hold through r+t−1, their next defect is a
relative one-cocycle representing a class in

```text
Ext^1_A0(M_i,M_j)_(r+t)=0.                             (7)
```

A degree-(r+t) linear map removes it. As before, the action identities
make the defect a cocycle, and finite graded support terminates the
process. Every homogeneous map therefore lifts.

Conversely, the least-degree part of a nonzero B-linear map is
A0-linear. This embeds each associated graded Hom space into the
corresponding Hom space for A0. The lifting just proved makes these
embeddings surjective. There are no negative-degree maps, and the
degree-zero category is the product of the identity fields.

Put G=sum_i M_i^B and let E be its full endomorphism category.
We have gr_F E=C. Since C is generated in degree one, the map-degree
filtration F on E is its categorical radical filtration. Indeed F^1
is nilpotent with semisimple quotient, so it is the radical; generation
of gr_F E in degree one gives F^q=(F^1)^q by descending induction
through the finite filtration. Each M_i^B is indecomposable, since
its endomorphism algebra is filtered with local associated grading.
Distinct i give nonisomorphic modules: an isomorphism and its inverse
would have nonnegative leading degrees whose sum must be zero,
contradicting the degree-zero part of (1).

The normalized projectives lift to the actual indecomposable
projectives of B. To verify this, compare their constructed lifts
with the corresponding e_i B and use the uniqueness in Section 3.
The same holds for injectives. The graded dual of A0 e_i is a
grading of its underlying indecomposable injective and differs by
a shift from its normalized representative, by Section 2. Give
D(B e_i) the correspondingly shifted dual filtration. Its grading
is that representative, and multiplication corrections still raise
degree under this dual filtration. Uniqueness identifies it with
the constructed lift. Thus G is a generator and a cogenerator.

It remains to prove there are no other B-modules. The algebra of C
has global dimension at most two, with its arrow-prefix mesh
presentations as resolutions of the right simples: these are the
usual almost split resolutions and their injective boundary cases.
Lift its arrows to E. Successive correction of the homogeneous
relations gives a completed presentation of E by its meshes plus
higher terms. The completion dimension argument proves this
presentation exact. The general perturbation theorem in Section 4
of the [binary-forms note](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md)
then gives global dimension at most two for End_B(G), with the
opposite convention if required by the chosen right representables.

For completeness, the generator-cogenerator implication can be
proved directly. For any B-module X take an injective copresentation
0→X→I_0→I_1. Both I_0 and I_1 belong to add G. Applying
Hom_B(G,−) gives

```text
0 -> Hom(G,X) -> Hom(G,I_0) -> Hom(G,I_1).              (8)
```

The last two terms are projective over End_B(G), so Hom(G,X) is
a second syzygy. The global-dimension bound makes it projective.
It is consequently Hom(G,G_X) for some G_X in add G. Because G
contains the regular module B, Hom(G,−) is fully faithful on B-modules:
an endomorphism-module map restricts on the B summand to a B-linear
map X→Y, and compatibility with maps B→G determines its values
on every other summand. It follows that X≅G_X. Hence mod B=add G,
proving all three assertions of Section 1.

## 5. An explicit multiplicative positive deformation

Now let A be any basic representation-finite algebra over algebraically
closed k, and let A0=kP be its categorically graded projective
companion, where P=ray(A). Its normed ray basis and categorical
degrees g(r) have already been proved in every characteristic.
The endpoint bimodules form chains: for a nonzero ray r:x→y, let

```text
U_r = A0(x,x) r A0(y,y) subset A0(x,y).                 (9)
```

Here r also denotes its normed basis representative. The nonzero
endpoint subbimodules are exactly these U_r. Each U_r has basis
the rays at or below r in its endpoint chain. Write r'≥r to mean
that U_(r') is contained in U_r. Then g(r')≥g(r), strictly if
r'≠r. These are the endpoint-chain facts established in the
projective-ray comparison, applied to A0.

For composable U_r,U_s take the vector-space span of their actual
products in A0. It is an endpoint subbimodule of A0(x,z), hence
is zero or a unique U_t. Define

```text
U_r * U_s = U_r U_s.                                  (10)
```

Span multiplication is associative, and U_(1_x)=A0(x,x) acts as an
identity. The U_r with this multiplication therefore form a finite
category with zero. Let S(P) be its k-linearization, with one basis
symbol [U_r] for each nonzero U_r. This already supplies a normed
multiplicative basis containing the primitive identities.

The definition depends just on P: U_r is spanned by its endpoint
ray interval, and U_r U_s is spanned by the nonzero products r's'
in P with r'≥r and s'≥s. It requires no choice of representatives
in the original deformed A.

Give [U_r] degree g(r), and filter S(P) by the spans of basis
symbols whose degrees are at least a given threshold. Every nonzero
product contributing to (10) has degree

```text
g(r's') = g(r')+g(s') ≥ g(r)+g(s).                      (11)
```

If rs is nonzero, equality is attained by rs, and all other
contributors have strictly greater degree. Thus U_r U_s=U_(rs)
in this case. If rs is zero, every nonzero contributor has r'≠r
or s'≠s, so its degree is strictly greater than g(r)+g(s).
The same is then true for the leading ray t of the product
subbimodule. Consequently

```text
gr_g S(P) ≅ kP = A0,                                  (12)
```

with the specified basis symbols as leading representatives. All
nonidentity symbols have positive degree; hence their span is
nilpotent and the filtration is finite and multiplicative. Thus
S(P) is a positive filtered deformation of A0 in the exact sense
of Section 1.

Applying that theorem proves that S(P) is representation-finite and
that the associated graded category of its indecomposable modules
is C, with the same projective labels. The map-degree filtration
on its projective corner is the supplied filtration in (12): one
may choose the actual filtered projectives e_i S(P) in Section 4,
so their Hom filtration is the original corner filtration. The
projective-ray comparison therefore identifies ray(S(P)) with P,
and the basis symbol [U_r] lies in its ray corresponding to r.

It follows that this explicit basis has exactly one representative
of every nonzero ray. The endpoint-chain theorem makes any such
transversal adapted to every two-sided ideal and hence to every
ordinary radical power. We have constructed a normed, radical-adapted
multiplicative basis of a representation-finite algebra with the
same P and C as A. In characteristic two this determines some
intrinsic binary marking on C, by the already established classification.

## 6. The remaining distinction from the original algebra

The construction supplies one explicitly multiplicative algebra S(P).
It does not show that its intrinsic marking equals that of A, or
that it is the full support of the residual components of C. Nor
has a construction preserving a multiplicative basis been given for
all the other supports. These are precise remaining questions.

The product in (10) includes products of deeper representatives at
the intermediate endpoint. Accordingly it can be nonzero when rs
is zero in P. This is permitted and essential. Identifying the
basis symbols with rays does not identify their literal multiplication
with the multiplication of P.

The full original-algebra goal therefore remains open. The result
does remove one earlier obstacle to this candidate: its finite
representation type is now a consequence of an elementary positive
deformation theorem, not an imported openness or stem-category theorem.
No classification of possible ray folds has entered this argument.

## Canonical implications

There is a reusable positive-extension-vanishing and deformation-lifting
theorem for categorically graded representation-finite algebras. It
constructs the entire module category of every positive filtered
deformation. Applied to endpoint subbimodule multiplication, it proves
finite representation type of the explicit multiplicative candidate
S(P), with the same graded module category and rays as the original A.
These are proved/agent results, not a solution of the active basis
goal for an arbitrary marking. No manuscript or computation artifact
has been changed.
