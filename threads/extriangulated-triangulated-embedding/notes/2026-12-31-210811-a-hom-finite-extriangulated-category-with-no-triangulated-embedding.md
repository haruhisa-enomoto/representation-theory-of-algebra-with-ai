# A Hom-finite extriangulated category with no triangulated embedding

Date: 2026-12-31T21:08:11+09:00
Agent: Codex
Status: refuted by a symbolic counterexample, proved/agent

## The result

For every prime p set F = 𝔽_p(x,y) and k = 𝔽_p(xᵖ,yᵖ). There is a small
idempotent-complete Hom-finite k-linear extriangulated category with four
indecomposables and finite-dimensional extension spaces such that **no**
fully faithful additive functor to a triangulated category takes even its
one elementary nonsplit conflation to a distinguished triangle. The target
can be arbitrary and the functor need not be k-linear. The category has
enough projectives and injectives and projective and injective dimensions
at most one.

The finite purely inseparable extension F/k is used to give two objects
the same residue field but different commutators. A triangulated realization
would identify the commutators via the cone of a component of a deflation.
This implements the composition obstruction of
[the earlier cone analysis](2026-09-16-054317-visible-composition-obstruction.md)
directly. We prove the contradiction using only the usual triangle axioms.

## The additive category

Use ordinary functional composition, writing uv for u after v. On one
object W use the commutative ring

    R_W = F ⊕ F z_W,        z_W² = 0.

On another object D use the k-algebra R_D = F ⊕ F z_D with product

    (r + u z_D)(s + v z_D)
       = rs + (rv + us + (∂ₓr)(∂ᵧs)) z_D.

The two derivations kill k. The Leibniz rule gives associativity, since
the extra term m(r,s) satisfies

    m(r,s)t + m(rs,t) = r m(s,t) + m(r,st).

The unit is 1, and the square-zero ideal F z_D is the radical with residue
field F. Write [r] for the vector-space lift r + 0 z_D. Then

    [x][y] − [y][x] = z_D ≠ 0.                         (1)

In particular the noncommutativity holds even as a ring, independent of
the choice of ground field for linearity.

Take the additive category of finite sums of four objects W,I,P,D.
Rows are sources, columns are targets, and each displayed individual
letter outside the diagonal denotes a one-dimensional F-space.

    from/to       W          I          P          D
    W             R_W        α          b          s
    I             c          F          t          a
    P             0          0          F          β
    D             0          0          h          R_D

All off-diagonal spaces are ordinary F-bimodules via the residues of
the two endomorphism rings. The complete list of nonzero composites of
two off-diagonal generators is

    a α = s,       β b = −s,        c α = z_W,
    b c = t,       h a = t,        β h = z_D.           (2)

Extend these products F-bilinearly on the indicated spaces. Products
of three radical entries vanish in either bracketing. Indeed s,t,z_W,z_D
annihilate all radical entries on both sides. In products involving
endomorphisms and off-diagonal entries, the only scalar actions needed
on off-diagonal entries and on products in (2) are residues. This verifies
associativity including mixed products with R_D.

The category is k-linear and Hom-finite, since [F:k] = p². It is
Krull–Schmidt and idempotent complete. For example the four displayed
objects correspond to the four primitive projectives of the finite-dimensional
endomorphism algebra of their sum (the quotient by the stated nilpotent
radical is F⁴), and every finite projective is a sum of those. Use the
matrix skeleton throughout.

## Extension data

Put B = I ⊕ P and use the sequence

    W —j→ B —n→ D,      j = (α,b)ᵗ,     n = (a,β).      (3)

By (2), n j = 0. Let E vanish on indecomposable pairs other than
E(D,W) = F κ, with the two actions by residues. Equivalently E(C,A)
is the rectangular matrix space from the D multiplicity of C to the
W multiplicity of A in the semisimple quotient. This is a biadditive
k-linear bifunctor.

To realize an extension put its matrix in rank normal form. For the
identity block use that many copies of (3), labelled κ, and for the
zero block use the split sequence. Lift changes of bases to endpoint
isomorphisms and transport. We justify independence of all choices
and the axioms below. In particular this does not presume a field section
of R_D → F.

Here are the elementary exactness facts used in the verification.

- j is a weak kernel of n and n a weak cokernel of j.
- The maps into D factoring through n are exactly the maps with zero
  D-residue, or equivalently those annihilating κ by pullback.
  The maps out of W factoring through j are exactly the maps with zero
  W-residue, or equivalently those annihilating κ by pushforward.

For clarity the following table gives the dimensions over F of the
middle Hom spaces and the images on both sides for (3). For R_D the
coordinates refer to its displayed vector space. The maps in the
calculation act by residues or by (2).

    X    dim Hom(X,B)   rank j∘−   rank n∘−    dim Hom(B,X)   rank −∘n   rank −∘j
    W         2            1          1              1            0          1
    I         2            1          1              1            0          1
    P         1            0          1              2            1          1
    D         1            0          1              2            1          1

For example maps I → B have basis the inclusion and the column (0,t)ᵗ,
and j c is the second column. Dually the two maps B → P are the
projection and h n = (t,0). The sum of the ranks equals the middle
dimension in each row on each side. The outer images have the stated
descriptions directly from (2).

## Realization and the lifting axioms

For a morphism of extensions between two normal forms one can fill the
middle map entry by entry. Between copies of (3) the outside maps have
the same residue λ. Use λ times the identity of B. For a map from (3)
to a split sequence X → X ⊕ Y → Y, the given map W → X annihilates
κ, so it extends across j, and the component to Y is the given D → Y
after n. Dually a map from a split sequence to (3) uses the lift of
Y → D across n. Two split summands use the diagonal map. This proves
the morphism-of-extensions condition on all normal forms.

In particular compatible endpoint isomorphisms lift to a middle
isomorphism. To see this, fill both them and their inverses. Each
composite on a middle term differs from the identity by a map killing
the first arrow and killed by the second. Such a map squares to zero
by the weak-cokernel property, which holds also on direct sums with
split sequences. Both composites are therefore invertible. This proves
independence of the choices, and the direct-sum rule gives additivity.

For (ET3) consider a commuting square on first arrows. Between copies
of (3) the middle map is of the form

    [ λ    0 ]
    [ μt   ν ].

Commutativity forces λ = ν equal to the W-residue of the first map,
since t α = 0. Its composite with n on the left is λ n since β t = 0.
Use any lift of λ at D. This gives the required morphism of extensions.
The dual square forces the same diagonal condition and uses any lift
at W. For a square from (3) to a split sequence, the component to Y
kills j, hence factors through n, and the component to X witnesses
that the first map annihilates κ. In the opposite direction the last
map from Y is n times the given middle map restricted to Y, hence
annihilates κ. Split-to-split is immediate. The dual statements use
the weak kernel in place of the weak cokernel. Filling blockwise and
transporting gives (ET3) and its dual in general.

## The composition and base-change axioms

We use the equivalent form of (ET4) for pre-extriangulated categories
proved by Kong–Lin–Wang, [arXiv:2112.06445v1](https://arxiv.org/abs/2112.06445v1),
Theorem labelled thm3, (a) ⇔ (c), with (ET4-2) and (ET0) as in their
TeX lines 260–270 and 500–521. We verify both conditions and their
duals. One can also use the [base-change conventions in the September
note](2026-09-16-065422-mixed-characteristic-isotypic-base-change.md).

**Composition.** A map f:X → Y is an inflation exactly when every map
from X to an object of add(I ⊕ P ⊕ D) extends over f. Necessity follows
from (3) and the outer image calculation. For sufficiency, cancel
invertible entries to leave a radical matrix. The extension property
passes to this remainder. Its source must be Wᵐ, since a projection
onto any of the other indecomposables cannot factor through a radical
map. Its components to I and P are matrices of multiples of α and b,
respectively. Both coefficient matrices must have column rank m. For
maps to I this follows by extending all rows of multiples of α, and
for maps to P by extending all rows of multiples of b. Indeed
composites through other target summands contribute nothing to these
rows, by (2). Change bases in the I- and P-summands independently.
This displays jᵐ among the components of f. Every remaining component
factors through jᵐ by the zero-residue condition and can be cleared by
a shear. Thus f is an inflation. The criterion gives composition closure.
Dually a deflation is tested by lifting maps from add(W ⊕ I ⊕ P).
After cancellation the target is Dᵐ, and the a- and β-matrices must
both have row rank m by lifting from I and P. This proves the dual
composition condition too.

**Base change.** Write an input sequence as A —i→ M —q→ C with label η.
Given f:A → L and an output L —d→ N —e→ C of label f_*η we need g:M → N
with g i = d f and e g = q such that

    A —(−f,i)ᵗ→ L ⊕ M —(d,g)→ N

has label e*η (pullback along e). The condition is invariant under
isomorphisms of the sequences and under replacing f by f + m i.
For the latter, the output label is unchanged, replace g by g + d m
and use the shear (l,u) ↦ (l − m u,u) of L ⊕ M.

In normal form remove all components on split source summands by this
shear. On the remaining Wʳ only the residue matrix to the W-part of
L matters, since every zero-residue difference extends over jʳ.
Change bases on Wʳ and at L to put that residue matrix in rank normal
form. All domain changes lift to automorphisms of the elementary
sequence with its label, using the same matrix on the two middle
multiplicities and any lift with the same residue at D. Any errors
left after lifting are again removable by the shear. This argument
uses no multiplicative choice of representatives.

We are left with direct sums of the identity, zero and unused output
summands. For f the identity take the input itself as output and g
the identity. The displayed sequence is split with label q*η = 0.
For f = 0 the output is L → L ⊕ C → C and g = (0,q)ᵗ works. The
displayed sequence is the sum of the input and 0 → L → L, with exactly
the pullback label. This also handles unused summands. The same proof
in the opposite category reduces the residue matrix at D instead, using
the dual outer image calculation and lifts of invertible residue matrices
over the local ring R_D. Thus the dual base-change axiom holds. This
finishes (ET4) and its dual for all multiplicities.

The projectives are add(W ⊕ I ⊕ P) and the injectives are add(I ⊕ P ⊕ D).
Sequence (3) supplies the remaining projective presentation and injective
copresentation. This gives the stated dimension bounds.

## No triangulated embedding

Suppose a fully faithful additive functor takes (3) to a distinguished
triangle with connecting map δ:D → ΣW. Identify all old objects and
maps with their images.

Apply the octahedral axiom to the inclusion I → I ⊕ P followed by n.
The inclusion has split cone P and their composite is a. Taking the
rotation of (3) as the triangle for n gives two triangles

    I —a→ D —u→ X → ΣI,
    P —uβ→ X —v→ ΣW → ΣP,              v u = δ.          (4)

The last equation and the first map of the second triangle are the two
commuting squares in that octahedron. A simultaneous sign change in the
chosen identification of the split cone has no effect below.

For r = x,y the equality [r] a = a (r id_I) lets us extend this square
by (TR3) to an endomorphism T_r of X with

    T_r u = u [r].

Moreover v T_r u β = δ [r] β = δ β (r id_P) = 0. By the second triangle
in (4), v T_r therefore factors through v as

    v T_r = (Σw_r) v

for an endomorphism w_r of W. Fullness and the commutativity of R_W
imply that the w_r commute. For H = T_x T_y − T_y T_x we get

    v H = 0,                       H u = u z_D           (5)

by (1). The first equality factors H = u β l for some l:X → P. But
l u:D → P kills a. By fullness l u is a multiple of h and h a = t ≠ 0,
so l u = 0. Hence H u = 0. Finally u z_D cannot vanish, since the first
triangle in (4) would then factor z_D through a and Hom(D,I) = 0.
This contradicts (5).

Only old Hom groups were identified by fullness. In particular we did
not assume that unspecified triangles between old objects come from
E, or that new Hom groups are vector spaces.

## Canonical implications

This refutes the general Hom-finite field-linear realization assertion,
even with finite representation type and finite-dimensional first
extensions. The ground field used here is imperfect. No conclusion about
all algebraically closed fields, perfect fields or finite fields follows
from this example. The infinite interval construction retains its
arbitrary-field scope.
